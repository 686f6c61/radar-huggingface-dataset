# bykondr/Low-LLM-0.1

## Resumen

Low-LLM 0.1 es un modelo de lenguaje de 350,8 millones de parametros desarrollado por bykondr (kondrdevv) y entrenado completamente desde cero: tokenizador BPE propio, arquitectura tipo Llama y bucle de entrenamiento en PyTorch sin pesos preentrenados ni APIs externas. El entrenamiento se realizo integramente en una unica GPU AMD Instinct MI300X de 192 GB, con ROCm y bf16, lo que lo convierte en un caso relevante de entrenamiento autosuficiente en hardware AMD.

El modelo esta especializado en ruso: su corpus combina texto web filtrado (FineWeb-2 RU), Wikipedia, Wikisource y datos sinteticos de preguntas y respuestas, con un presupuesto de 7.000 millones de tokens. Su ventana de contexto es de 1024 tokens, por lo que esta pensado para tareas acotadas: generacion de texto, preguntas factuales, aritmetica basica y llamadas a herramientas locales (`<calc>` y `<date>`).

Su interes practico radica en que es una referencia reproducible y pequena (unos 702 MiB en GGUF f16) para estudiar el ciclo completo de entrenamiento de un LLM desde cero, y en que su licencia MIT permite reutilizarlo y modificarlo sin restricciones comerciales. La edicion publicada (0.1) es la version tras SFT, entrenada sobre un millon de pares sinteticos de pregunta-respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 350.802.944 (~350,8 M); los metadatos del Hub informan de 367.580.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | f16 GGUF; pesos PyTorch en fp32 (no se publican cuantizaciones Q4/Q5/Q8) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (`lowllm-0.1-sft-f16.gguf`, ~702 MiB) y PyTorch (`model_weights_sft.pt`, ~1,4 GB, fp32); tokenizador en `bpe.json` (~1 MB) |

## Arquitectura y entrenamiento

El modelo tiene 26 capas, dimension oculta de 1024, atencion con 16 cabezas de consulta de 64 dimensiones y 4 cabezas KV (GQA en proporcion 4:1), RoPE, SDPA y sin sesgos. La FFN usa SwiGLU con tamano interno de 3328, la normalizacion es pre-RMSNorm con dropout 0.0 y los embeddings de entrada y salida estan atados (`tok.weight` actua tambien como cabecera LM). El tokenizador es un BPE propio de 16.384 tokens con marcadores de frontera de palabra.

Preentrenamiento: 213.624 pasos de 32.768 tokens (7.000 millones de tokens en total, aproximadamente el 99,4% del volumen del dataset de 7.041.469.702 tokens, muestreados de forma aleatoria, no por epocas secuenciales). El optimizador es AdamW con lr 3e-4, betas (0.9, 0.95), weight decay 0.1 en matrices y recorte de gradiente 1.0; el schedule es WSD (warmup, estable a 3e-4 y decaimiento lineal a cero). El ultimo 12% de los pasos usa tokens de alta calidad construidos con Wikipedia, Wikisource y Q&A. Datos: ~72% web filtrada (FineWeb-2 RU), ~11% Wikisource RU, ~7% Wikipedia RU y ~10% Q&A sintetico generado con `qa_gen.py` / `qa_wiki.py` (capitales, categorias de palabras, conteo de letras, aritmetica multidigito, fechas y ejemplos de llamadas a `<calc>` y `<date>`). Rendimiento: unos 80,6k tokens/s, 62,7 GB de VRAM, 1448 minutos de reloj y loss final de 2,241.

A continuacion, SFT durante una epoca sobre 1.000.000 de pares sinteticos de pregunta-respuesta (40,25 millones de tokens) con perdida solo sobre la respuesta y un 50% de preguntas aritmeticas en formato de llamada a `<calc>`. Hiperparametros: batch 32, lr 5e-5, AdamW, bf16, 1 epoca; resultado de 30.625 pasos, loss de validacion 0,0195 y 29 minutos 55 segundos. Esa edicion SFT es la version 0.1 publicada. No se publican los pesos base ni el checkpoint completo con estado del optimizador (`model.pt`).

## Capacidades

- Generacion de texto en ruso con ventana maxima de 1024 tokens.
- Respuesta a preguntas factuales basicas extraidas del corpus (capitales, fechas, categorias de palabras).
- Aritmetica multidigito, con soporte de llamada a herramienta `<calc>` en aproximadamente la mitad de las preguntas aritmeticas del SFT.
- Consulta de fechas mediante la herramienta `<date>`.
- Conteo de letras y tareas linguisticas sencillas presentes en los datos sinteticos de Q&A.
- Formato de chat conversacional mediante el wrapper `gguf_chat.py` y los scripts `chat.py` / `generate.py` de PyTorch.
- No dispone de tool calling generico, razonamiento multi-paso, vision, audio, modo de pensamiento ni capacidades multilingues mas alla del ruso.
- No genera codigo de forma fiable ni esta disenado para ello.

## Casos de uso

- Estudio academico de entrenamiento desde cero: reproducir el pipeline completo (tokenizador BPE, arquitectura Llama, bucle de entrenamiento con `torchrun` en ROCm) usando el codigo de GitHub y los pesos SFT como referencia de lo que produce un presupuesto de 7.000 millones de tokens en 350 M de parametros.
- Inferencia local de bajo coste en ruso: con 702 MiB en GGUF f16 y ~1,4 GB en fp32, se puede ejecutar en portatiles y CPU sin GPU dedicada para generar texto corto en escenarios de pruebas y demostraciones.
- Prototipado de asistentes conversacionales acotados en ruso: integracion de `gguf_chat.py` en un servicio que responda preguntas cortas sobre capitales, fechas o categorias de palabras con respuestas de segmentos de 1024 tokens.
- Evaluacion de integracion de herramientas locales: usar `<calc>` y `<date>` como ejemplo minimo de funcionamiento de tool calls con un ejecutor en Python (`calc.py`) y validar el patron en un entorno controlado.
- Banco de pruebas para comparar tokenizacion: permite medir el impacto de un BPE propio de 16.384 tokens frente al tokenizador SPM integrado en llama.cpp, ya que el modelo card advierte de que no coinciden.
- Generacion de datos sinteticos: reutilizar el modelo ajustado y los generadores `qa_gen.py` / `qa_wiki.py` para producir preguntas y respuestas en ruso en pipelines de experimentacion.
- Docencia sobre licencias y distribucion de modelos: ejemplo real de artefactos con licencia MIT, GGUF y pesos PyTorch separados, con dependencias explicitas del codigo del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos de rendimiento son los de entrenamiento y SFT: loss final de preentrenamiento 2,241; loss de validacion de SFT 0,0195; speed de preentrenamiento ~80,6k tokens/s; 62,7 GB de VRAM; 24 h 8 min de preentrenamiento y 29 min 55 s de SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB para el GGUF f16 (702 MiB de pesos mas memoria de contexto y runtime) y en torno a 2,5-3 GB para los pesos PyTorch fp32 (~1,4 GB de archivo mas overhead de framework).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; no requiere A100 ni H100. El modelo se entreno en una AMD Instinct MI300X de 192 GB, pero la inferencia no necesita ese hardware.
- Cabe en GPU consumer: si, incluidas tarjetas de gama de entrada de 4 GB, y tambien en CPU.
- Opciones de despliegue: `llama-cpp-python` con el wrapper `gguf_chat.py` es la via admitida para el GGUF; llama.cpp u Ollama cargan el archivo pero tokenizan mal el BPE propio, por lo que se desaconsejan sin el wrapper. Para PyTorch, `chat.py` / `generate.py` del repositorio con `model.py`, `bpe.py`, `calc.py` y `bpe.json`.
- Latencia y throughput estimados: no disponible para inferencia; los ~80,6k tokens/s corresponden al preentrenamiento en MI300X con bf16 y no son extrapolables a inferencia en consumer.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible, por lo que no se ofrece una comparativa cuantitativa. Como referencia estructural, los modelos de tamano similar (en torno a 300-400 M de parametros, como GPT-2 355 M o Pythia 410 M) tienen contextos mensualmente mayores y soporte multilingue, pero no se dispone de cifras de rendimiento de Low-LLM 0.1 para compararlos; cualquier comparacion seria quedaria sin respaldo.

## Limitaciones y advertencias

- Ventana de contexto muy corta (1024 tokens): no apta para conversaciones largas, documentos extensos ni razonamiento multi-paso.
- Entrenada solo en ruso; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo alto de alucinacion en conocimiento factual: corpus efectivo de 7.000 millones de tokens y un modelo de 350 M de parametros.
- Sesgos derivados del corpus web (FineWeb-2 RU) y de los datos sinteticos generados automaticamente; no se documenta mitigacion.
- Las herramientas `<calc>` y `<date>` no se ejecutan sin `gguf_chat.py`, `bpe.py`, `calc.py` y `bpe.json`; el archivo GGUF solo contiene pesos y metadatos del tokenizador.
- El tokenizador BPE propio no coincide con el SPM integrado en llama.cpp ni con el de Ollama: usados en crudo, la tokenizacion es incorrecta y los resultados no son validos.
- Los formatos no son intercambiables: `model_weights_sft.pt` solo funciona con los scripts PyTorch del proyecto y el GGUF solo con `gguf_chat.py` mas los archivos auxiliares.
- No se publican los pesos base ni `model.pt`; el usuario no puede reproducir el preentrenamiento a partir de checkpoints intermedios.
- El repositorio de Hugging Face no contiene codigo Python; todas las utilidades residen en GitHub.
- Licencia MIT: uso comercial permitido sin restricciones, pero sin garantias de idoneidad para produccion.
- Numero de descargas bajo (87) y validacion externa escasa: modelo experimental, no un sistema listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bykondr/Low-LLM-0.1
- GitHub: https://github.com/kondrdevv/Low-LLM
- Telegram (registro publico de compilacion): https://t.me/lowllm
- Datasets: https://huggingface.co/datasets/krysyuk/fineweb-2-russian-quality-full, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/wikimedia/wikisource
