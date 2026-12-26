# napocastudio/tinychaucer-assistant-1.5b

## Resumen

TinyChaucer Assistant 1.5B es un modelo de chat derivado de Qwen2.5-1.5B que responde en prosa en inglés medio de finales del siglo XIV, imitando el estilo de Chaucer y de *The Forme of Cury*. Lo desarrolla napocastudio y se publica bajo licencia Apache 2.0, con pesos en safetensors y GGUF, además de una variante lista para Ollama. Su función es servir como modelo docente: responde en inglés medio tanto a preguntas formuladas en inglés moderno como en inglés medio.

El proyecto documenta todo el pipeline de adaptación sobre una única GPU L4 de Google Colab en unos 35 minutos: preentrenamiento continuado con QLoRA sobre corpus de inglés medio, ajuste supervisado (SFT) con 945 pares de preguntas y respuestas sintéticos, ajuste por preferencias con DPO (337 pares) y conversión final a GGUF Q4_K_M (986 MB). Es relevante como referencia reproducible de un flujo completo de fine-tuning con datos escasos y para experimentos de estilo lingüístico histórico, aunque el propio autor advierte de que el modelo inventa hechos y no debe usarse como fuente histórica.

El modelo tiene 1.5B parámetros declarados (recuento no verificado por el autor), ventana de contexto de 32.768 tokens heredada de Qwen2.5, y soporte de inglés medio (código `enm`) e inglés moderno (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1,5B (recuento sin verificar; el repo ocupa 4,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-1.5B; no se documenta contexto efectivo tras el fine-tuning) |
| Tipos de cuantizacion | GGUF Q4_K_M (986 MB); pesos safetensors en 16 bits |
| Idiomas soportados | Inglés medio (enm) e inglés moderno (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B, un transformer causal denso, y se adapta en tres etapas con QLoRA: base cuantizada en 4 bits NF4, rango LoRA r=16, alpha=32, dropout 0,05 aplicado a todas las proyecciones de atención y MLP, lo que supone 18,5M parámetros entrenables (1,2 % del total). La primera etapa, preentrenamiento continuado, usa 5.394 pasajes de unos 1.500 caracteres extraídos de 11 volúmenes de Project Gutenberg en inglés medio (Chaucer, Gower, Langland, *Sir Gawain*, Malory, *The Forme of Cury*), empaquetados en secuencias de 512 tokens, con learning rate 1e-4 coseno, batch 16 y 1 época (25 minutos en L4).

La segunda etapa (SFT, 4 minutos) emplea 945 pares sintéticos de preguntas y respuestas, la mitad formuladas en inglés moderno, con la plantilla ChatML de Qwen y pérdida calculada solo sobre la respuesta, lr 2e-4 y 2 épocas. La tercera (DPO, 2 minutos) compara 337 pares de respuestas en inglés medio frente a alternativas en inglés moderno o pseudoconsultas arcaicas, con beta 0,1, lr 2e-5, pérdida sigmoide más una pérdida SFT de igual peso sobre la respuesta elegida (RPO) y el modelo SFT como referencia. Posteriormente, el adaptador DPO se fusiona en la base en 16 bits en CPU y se convierte con las herramientas de llama.cpp (`convert_hf_to_gguf.py` y `llama-quantize ... Q4_K_M`).

## Capacidades

- Generación de texto conversacional en inglés medio (prosa del siglo XIV) y comprensión de preguntas tanto en inglés medio como en inglés moderno.
- Plantilla de chat ChatML integrada, con prompt de sistema por defecto: "Thou art a wise clerk of fourteenth-century Engelond. Answere alle questiouns in trewe Middel Englissh prose."
- Las etiquetas `think` se mencionan en la documentación del proyecto, pero el autor indica que el modelo no razona: no tiene modo de pensamiento real.
- Estilo específico de prosa medieval (recetas, consejo moral, remedios, temas de vida cotidiana de la época).
- Detención de generación en `<|im_end|>` o `<|endoftext|>`.
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni razonamiento multi-paso.
- Multilingüismo limitado: códigos `en` y `enm`; no se documentan otros idiomas.
- Instrucciones dedicadas para el error de `<|im_end|>` y detalles del proceso en el tutorial del repositorio.

## Casos de uso

- Aplicaciones educativas de historia del inglés: el modelo responde en inglés medio a preguntas planteadas en inglés moderno, lo que permite a estudiantes comparar formas y vocabulario con textos fuente.
- Generación de material didáctico para asignaturas medievales: se puedes pedir al modelo respuestas o textos de ejemplo en un estilo consistente con el siglo XIV para prácticas de lectura.
- Experimento reproducible de fine-tuning: el repositorio incluye notebooks ejecutados que permiten replicar el pipeline completo (QLoRA, CPT, SFT, DPO, GGUF) en una GPU L4 de Colab en menos de una hora.
- Prototipado rápido de chat sobre modelos pequeños: la variante Q4_K_M de 986 MB se puede ejecutar en local con Ollama o llama.cpp en portátiles, útil para probar interfaces de chat y plantillas antes de escalar a modelos mayores.
- Investigación sobre adaptación de estilo lingüístico: los datos de evaluación (perplejidad, marcadores de inglés medio, preferencia en DPO) permiten medir el efecto de cada etapa sobre un corpus histórico, como caso de estudio metodológico.
- Modelo de referencia para demostraciones de fine-tuning: los resultados de las tres etapas se comparan con el modelo base, por lo que puede servir como ejemplo didáctico en cursos sobre ajuste de LLMs.
- Benchmark de pipelines de cuantización: permite comparar la calidad de la respuesta en GGUF Q4_K_M frente a los pesos en 16 bits usando el ejemplo de Ollama y llama.cpp Además, la etiqueta `endpoints_compatible` sugiere uso tras endpoints compatibles con Hugging Face.

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluaciones propias sobre 67 preguntas retenidas y 166 pasajes de inglés medio retenidos, no a benchmarks estándar (MMLU, HumanEval, GSM8K no están disponibles).

| Metrica | Base | + CPT | + SFT | + DPO |
|---|---|---|---|---|
| Perplejidad en pasajes ME retenidos | 43,1 | **25,3** | 52,1 | 59,0 |
| Proporción de marcadores ME en las palabras de la respuesta | 0,09 | 0,14 | 0,36 | **0,42** |
| Respuestas con alguna palabra moderna | 15 % | 1,5 % | 0 % | 0 % |
| Respuestas que terminan solas (≤160 tokens) | 27 % | 34 % | 100 % | 97 % |
| Prefiere la respuesta en ME frente a la moderna (log-prob) | 4 % | 27 % | 100 % | 100 % |
| Prefiere la respuesta en ME frente a la pseudoarcaica | 58 % | 90 % | 100 % | 100 % |

Los marcadores ME son palabras del corpus real de inglés medio que no aparecen en las respuestas en inglés moderno (`whan`, `nat`, `swich`, `eek`, `thou`, `y-cleped`, etc.); las respuestas de referencia del conjunto de datos obtienen 0,40, por lo que el modelo final iguala a sus datos de entrenamiento. El acierto de recompensa DPO en datos retenidos fue del 100 % (margen 5,9). La subida de perplejidad en pasajes tras SFT es esperada porque el modelo pasa a esperar turnos de chat y no texto continuo.

## Requisitos de hardware

- VRAM estimada: entre unos 1,5 y 2 GB en GGUF Q4_K_M (el archivo pesa 986 MB) y bastante menos de 4 GB en pesos en 16 bits (el repo completo ocupa 4,1 GB), por lo que necesita cuantización o precision media para una única GPU pequeña. El autor no especifica cifras exactas.
- GPU recomendadas: el entrenamiento se completó en una Google Colab L4; para inferencia basta una GPU consumer (RTX 3060 6 GB o superior) en 16 bits o cualquier portátil en Q4_K_M.
- Cabe en GPU consumer: sí; en Q4_K_M incluso puede ejecutarse en CPU con Ollama o llama.cpp.
- Opciones de despliegue: Ollama (`ollama run napocastudio/tinychaucer-assistant`), llama.cpp con `tinychaucer-assistant-1.5b-Q4_K_M.gguf` (plantilla ChatML integrada), transformers 4.57 o 5.x y text-generation-inference (etiqueta `text-generation-inference`).
- Latencia y throughput: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| napocastudio/tinychaucer-assistant-1.5b | 1,5B (sin verificar) | 32.768 | en, enm | Apache 2.0 | HF, GGUF, Ollama |
| napocastudio/tinychaucer-15m | 15M | no disponible | en, enm | Apache 2.0 (según el proyecto) | HF |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 | inglés y multilingüe | Apache 2.0 | HF, GGUF, Ollama |
| Qwen3-1.7B | 1,7B | no disponible | multilingüe | Apache 2.0 (según el proyecto) | HF |

La comparativa con modelos similares de otra categoría (asistentes especializados en inglés medio) no está disponible; el único pariente publicado por el autor es `tinychaucer-15m`, que se entrena desde cero en lugar de partir de un base amplio, y la documentación lo cita como la "otra ruta" del proyecto. Qwen3-1.7B se menciona en el tutorial como prueba de que el modelo no razona.

## Limitaciones y advertencias

- El modelo inventa hechos: el estilo está aprendido, pero los conocimientos no. Los remedios, fechas, festividades de santos y consejos agrícolas suelen ser ficticios, y la ortografía es una mezcla plausible y no la de un manuscrito concreto.
- No debe usarse como fuente histórica ni para remedios médicos; el texto es una voz de época, no un documento.
- La perplejidad en pasajes de texto plano empeora tras SFT y DPO (52,1 y 59,0 frente a 25,3 en CPT), por lo que el modelo está pensado para formato de chat, no para completado de texto libre.
- No se documenta razonamiento, tool calling, function calling ni capacidad de agentes; no debe asignársele uso en pipelines automatizados con herramientas.
- Cobertura lingüística limitada a inglés medio e inglés moderno; no hay evaluación en castellano ni en otros idiomas.
- Licencia Apache 2.0: uso comercial permitido, pero conviene conservar avisos de atribución y revisar las condiciones del modelo base Qwen2.5-1.5B (también Apache 2.0).
- El recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni de VRAM a partir de ese dato.
- Riesgo de degeneración o respuestas sin sentido en contextos muy largos: no se documenta el rendimiento efectivo en la ventana completa de 32.768 tokens.
- Los datos de evaluación son internos al proyecto y no se han comparado contra benchmarks estándar, lo que limita la comparación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/napocastudio/tinychaucer-assistant-1.5b
- Modelo hermano: https://huggingface.co/napocastudio/tinychaucer-15m
- Conjunto de datos: https://huggingface.co/datasets/napocastudio/middle-english-qa-synthetic
- Curso interactivo: https://learn.napoca.studio/hf/tinychaucer-assistant
- Repositorio con notebooks: notebook/tinychaucer_assistant.ipynb y notebook/tinychaucer_assistant_executed.ipynb (en el repositorio de Hugging Face)
- Tutorial para principiantes: tutorial/README.md (en el repositorio de Hugging Face)
- Gráfica de métricas por etapa: results/stages.png (en el repositorio de Hugging Face)
