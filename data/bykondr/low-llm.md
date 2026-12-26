# bykondr/Low-LLM

## Resumen

Low-LLM 0.1 es un modelo de lenguaje de tipo decoder-only Transformer, con arquitectura de estilo Llama, desarrollado íntegramente desde cero por el autor independiente bykondr (repositorio GitHub kondrdevv/Low-LLM). Cuenta con 350 802 944 parámetros (unos 350,8 millones), 26 capas, tamaño oculto de 1024, atención con GQA 4:1 y ventana de contexto de 1024 tokens. No parte de pesos preentrenados ni de una API externa: incluye un tokenizador BPE propio de 16 384 tokens y un bucle de entrenamiento PyTorch propio.

El modelo resuelve el problema de disponer de un LLM pequeño entrenado de forma completamente abierta y reproducible en ruso, entrenado sobre unos 7,00B de tokens procedentes de FineWeb-2 RU filtrado, Wikipedia, Wikisource y pares de preguntas y respuestas sintéticos. Es relevante ahora porque sirve como referencia educativa y de investigación sobre el entrenamiento completo de un LLM, y porque publica artefactos utilizables en formato GGUF y PyTorch con licencia MIT.

La edición publicada (0.1) es la versión tras SFT: se afinó durante una época sobre 1 000 000 de pares sintéticos de preguntas y respuestas (40,25M de tokens), e incorpora llamadas a herramientas simbólicas mediante las etiquetas `calc` y `date` (ejecutadas por scripts externos, no por el propio GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama, con GQA, RoPE, SwiGLU, pre-RMSNorm y embeddings atados |
| Parametros totales | 350 802 944 (~350,8M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | f16 (GGUF publicado); pesos fp32 en la exportacion PyTorch. No se publican cuantizaciones int4/int8/GGUF Q* |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (f16) y PyTorch (.pt, fp32); tokenizador en bpe.json |

Otras características detalladas en la model card: 26 capas, hidden size 1024, 16 cabezas de consulta de 64 dimensiones y 4 cabezas KV (GQA 4:1), FFN SwiGLU con tamaño interno 3328, sin biases, dropout 0.0 y embeddings de entrada/salida atados (`tok.weight` actúa también como LM head).

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only denso de estilo Llama con 26 capas, atención con GQA 4:1 (16 cabezas de consulta y 4 KV), RoPE y SDPA, FFN SwiGLU de dimensión interna 3328, pre-RMSNorm y embeddings atados. El tokenizador es un BPE propio de 16 384 tokens con marcadores de frontera de palabra; es incompatible con el tokenizador SPM integrado en llama.cpp, por lo que la card insiste en usar `gguf_chat.py` para una tokenización correcta.

El entrenamiento se realizó desde cero en una sola AMD Instinct MI300X (192 GB) con ROCm y PyTorch en bf16, vía `torchrun`. El presupuesto total fue de 213 624 pasos × 32 768 tokens = 7,00B de tokens, extraídos por muestreo aleatorio de un dataset de 7 041 469 702 tokens (24,62B de caracteres). La composición por caracteres es: ~72% web filtrada (FineWeb-2 RU), ~7% Wikipedia RU, ~11% libros de Wikisource RU y ~10% pares sintéticos de preguntas y respuestas generados con `qa_gen.py` y `qa_wiki.py` (capitales, categorías de palabras, conteo de letras, aritmética multidígito, fechas y ejemplos de llamada a las herramientas `calc` y `date`). El optimizador fue AdamW con lr 3e-4, betas (0.9, 0.95), weight decay 0.1 en matrices y clipping de gradiente 1.0, con un schedule WSD (warmup, fase estable y decaimiento lineal). El último 12% de los pasos se ejecutó sobre tokens de mayor calidad (`tokens_hq.npy`, 1,42B de tokens). Rendimiento de entrenamiento: ~80,6k tokens/s, ~62,7 GB de VRAM, 1448 minutos (24 h 8 min) y pérdida final de 2,241.

Tras el preentrenamiento base, la edición 0.1 se afinó (SFT) durante una época sobre 1 000 000 de pares sintéticos (40,25M de tokens) con pérdida solo sobre la respuesta; el 50% de las preguntas aritméticas usan el formato de llamada a `calc`. Hiperparámetros del SFT: batch 32, lr 5e-5, AdamW, bf16; 30 625 pasos, pérdida de validación 0,0195 y 1795 s (29 min 55 s). No se han publicado pesos del modelo base ni el checkpoint completo `model.pt` con estado del optimizador.

## Capacidades

- Generación de texto en ruso con un modelo pequeño y entrenado íntegramente desde cero.
- Conversación multi-turno básica en modo chat mediante `gguf_chat.py` o `chat.py`.
- Llamada a herramientas específicas: las etiquetas `calc` y `date`, que el modelo emite y que los scripts `calc.py` y `gguf_chat.py` ejecutan de forma externa para aritmética y fechas.
- Razonamiento aritmético y de fechas asistido por herramientas; el formato de llamada a tools cubre el 50% de las preguntas aritméticas del SFT.
- Conocimiento enciclopédico ruso limitado, derivado de Wikipedia y Wikisource rusas.
- Respuestas a tareas generadas sintéticamente: capitales, categorías de palabras, conteo de letras, aritmética multidígito y fechas.
- No se documentan capacidades de visión, audio, código, uso general de tool calling ni razonamiento agente multi-paso más allá de las herramientas `calc` y `date`.
- No dispone de modo de razonamiento explícito ("thinking") documentado.

## Casos de uso

- Demostración educativa de entrenamiento de un LLM desde cero: el proyecto publica tokenizador BPE, bucle de entrenamiento y pesos SFT, lo que permite reproducir y estudiar cada etapa (datos, schedule WSD, cooldown con datos de calidad) en una sola GPU MI300X.
- Investigación en modelos pequeños en ruso: sirve como baseline reproducible de ~350M parámetros y 1024 tokens de contexto para comparar técnicas de tokenización BPE personalizada, GQA y pre-RMSNorm.
- Pruebas de infraestructura ROCm y PyTorch: al entrenarse en AMD MI300X con ROCm, es un caso de referencia para validar flujos de entrenamiento e inferencia en GPUs AMD.
- Chat en ruso de propósito limitado con cálculo asistido: mediante `gguf_chat.py` el modelo genera respuestas y delega operaciones aritméticas y de fechas en `calc.py`, lo que resulta útil para experimentos de tool calling simbólico en modelos pequeños.
- Evaluación de tokenizadores personalizados: permite estudiar cómo un BPE propio de 16 384 tokens con marcadores de frontera de palabra difiere de los tokenizadores SPM integrados en llama.cpp y cómo afecta a la calidad.
- Integración experimental en prototipos con llama-cpp-python: el GGUF f16 (~702 MiB) se puede cargar en entornos de desarrollo para pruebas de generación, siempre usando el wrapper y el `bpe.json` del proyecto.
- Docencia y talleres sobre preentrenamiento y SFT: el repositorio de GitHub y el registro público en Telegram (@lowllm) documentan el proceso completo, útil para explicar presupuestos de tokens, pérdida y coste de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de rendimiento documentada es la pérdida de entrenamiento final (2,241) y la pérdida de validación del SFT (0,0195), junto con la velocidad de entrenamiento (~80,6k tokens/s en MI300X, 62,7 GB de VRAM). No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF f16 pesa ~702 MiB (~736 MB) y los pesos PyTorch fp32 ~1,4 GB; con 350,8M de parámetros, la inferencia cabe holgadamente en GPUs de consumo (por ejemplo, RTX 3090/4090 o incluso GPUs con 4-8 GB de VRAM) incluso en f16.
- GPU de entrenamiento documentada: 1× AMD Instinct MI300X (192 GB) en AMD Developer Cloud, con ~62,7 GB de VRAM usados durante el entrenamiento y ~80,6k tokens/s.
- GPU recomendadas: no se especifican requisitos mínimos oficiales; por tamaño de pesos, cualquier GPU NVIDIA o AMD con al menos ~2 GB de memoria libre es suficiente para el GGUF f16 en inferencia.
- Opciones de despliegue: llama-cpp-python a través de `gguf_chat.py` (con `bpe.py`, `calc.py` y `bpe.json`) para el GGUF; scripts PyTorch `chat.py` y `generate.py` con `model.py`, `bpe.py`, `calc.py` y `bpe.json` para `model_weights_sft.pt`. La card advierte de que llama.cpp y Ollama sin el wrapper no tokenizan correctamente el BPE propio, aunque el GGUF cargue.
- Latencia y throughput de inferencia: no disponibles; solo se publica el throughput de entrenamiento (~80,6k tokens/s).
- Contexto de ejecución: ventana de 1024 tokens, lo que limita el tamaño de las conversaciones y de las respuestas en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Low-LLM 0.1 | 350,8M (denso) | 1024 | Ruso | MIT | GGUF f16 y pesos PyTorch en Hugging Face; código en GitHub |
| Modelos de ~350M comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría, por lo que no es posible establecer una comparación cuantitativa fiable con MMLU, HumanEval u otras evaluaciones.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: 1024 tokens, insuficiente para diálogos largos, documentos extensos o tareas de razonamiento con mucho contexto.
- Modelo monolingüe en ruso: no está entrenado ni validado para otros idiomas.
- Riesgo alto de alucinación y de errores factuales fuera del dominio de Wikipedia y Wikisource, y en preguntas abiertas no cubiertas por los datos sintéticos.
- Las herramientas `calc` y `date` no se ejecutan dentro del GGUF: sin `gguf_chat.py`, `bpe.py`, `calc.py` y `bpe.json`, las etiquetas de llamada a herramientas no se ejecutan y la aritmética y las fechas no son fiables.
- Incompatibilidad de tokenización: llama.cpp y Ollama por sí solos usan un tokenizador SPM que no coincide con el BPE propio; es obligatorio usar el wrapper del repositorio de GitHub para una tokenización correcta.
- Los formatos de artefactos no son intercambiables: `model_weights_sft.pt` solo funciona con los scripts PyTorch del proyecto y el GGUF solo con `gguf_chat.py` más las dependencias del repositorio.
- No se publican el checkpoint completo `model.pt` con estado del optimizador ni los pesos del modelo base, lo que limita la reproducibilidad parcial del preentrenamiento.
- No se documentan sesgos específicos, pero el entrenamiento sobre web filtrada y datos sintéticos puede introducir sesgos propios de esas fuentes y de los generadores de Q&A.
- Aunque la licencia MIT permite uso comercial, el tamaño, la ventana de contexto y la ausencia de evaluaciones sugieren que no es un modelo adecuado para producción generalista sin validación previa.
- El modelo es la edición SFT de la versión 0.1; el autor no publica pesos base ni evaluaciones de seguridad, por lo que el despliegue en entornos sensibles requiere filtrado y supervisión externos.

## Enlaces

- Hugging Face: https://huggingface.co/bykondr/Low-LLM
- Repositorio GitHub: https://github.com/kondrdevv/Low-LLM
- Canal público de Telegram con el registro de construcción: https://t.me/lowllm
- Dataset FineWeb-2 ruso filtrado: https://huggingface.co/datasets/krysyuk/fineweb-2-russian-quality-full
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Wikisource: https://huggingface.co/datasets/wikimedia/wikisource
