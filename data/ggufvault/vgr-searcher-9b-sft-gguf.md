# ggufvault/VGR-Searcher-9B-SFT-GGUF

## Resumen

VGR-Searcher-9B-SFT-GGUF es la version cuantizada en formato GGUF del modelo multimodal meituan-longcat/VGR-Searcher-9B-SFT, generada por ggufvault mediante llama.cpp. El modelo base pertenece a la familia Qwen3.5 (linea heredada de Qwen/Qwen3.5-9B) y esta orientado a tareas de busqueda y razonamiento con entrada de imagen y texto (pipeline image-text-to-text), con soporte de plantilla ChatML preparada para modo thinking y para invocacion de herramientas.

Con 8.953.803.264 parametros en los pesos completos segun los metadatos del Hub (el autor indica 9.41B en la model card), el modelo se distribuye en cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M, Q4_K_M, ademas de Q8_0) junto con un proyector multimodal mmproj, lo que permite ejecutarlo localmente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El repositorio ocupa 22,0 GB y acumula 1.021 descargas desde su publicacion el 21 de diciembre de 2026.

Su relevancia actual radica en que ofrece una via de despliegue local de un modelo de 9B con vision y tool calling bajo licencia Apache 2.0, con cuantizaciones de 4 a 6 bits que reducen los requisitos de VRAM frente a los pesos originales en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector vision) |
| Parametros totales | 8.953.803.264 (metadatos del Hub); la model card indica 9,41B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj para el proyector multimodal |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto y genera texto. Incluye un proyector multimodal distribuido como archivo mmproj en el repositorio GGUF, necesario para la inferencia con vision en llama.cpp. La plantilla de chat es ChatML (estilo Qwen, preparada para modo thinking) con 7.756 caracteres, compatible con `--jinja`, y usa los tokens especiales `<|im_end|>` y `<|im_start|>` como EOS/stop. La plantilla contempla marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) y bloques `<tools>` para function calling.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base meituan-longcat/VGR-Searcher-9B-SFT. La cuantizacion se realizo con llama.cpp usando un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes y texto (image-text-to-text) mediante proyector multimodal mmproj.
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt.
- Plantilla preparada para modo thinking (etiquetas think) heredada de Qwen3.5.
- Razonamiento matematico y de cadena de pensamiento (CoT), reforzado por la calibracion con GSM8K.
- Generacion y asistencia de codigo, reforzada por la calibracion con instrucciones de Python.
- Posible soporte de entrada de video segun los marcadores `<|video_pad|>` presentes en la plantilla (no confirmado).
- Capacidades multilingues: no disponible (los idiomas no estan especificados en la informacion).

## Casos de uso

- Atencion al cliente automatizada con imagenes: el modelo puede recibir capturas o fotos del usuario junto con texto y responder en conversaciones multi-turno, aprovechando la plantilla ChatML y el proyector mmproj para entornos de soporte con entrada visual.
- Busqueda aumentada con razonamiento visual: al estar orientado a tareas de "searcher" y aceptar imagen y texto, puede integrarse en pipelines de retrieval donde la consulta incluye una captura de pantalla o un documento escaneado y se genera una respuesta o una llamada a herramienta de busqueda.
- Agentes con function calling en local: el formato `<tool_call>` y la seccion `<tools>` permiten construir agentes que invocan APIs (busqueda web, bases de datos) desde llama.cpp u Ollama sin depender de la nube.
- Asistente de codigo en IDE local: con cuantizacion Q4_K_M o Q5_K_M puede ejecutarse en GPU de consumo para autocompletado, explicacion de codigo y generacion de scripts, usando la calibracion con instrucciones de Python.
- Analisis de documentos e imagenes en escritorio: mediante LM Studio, Jan u Open WebUI se puede desplegar un asistente que resuma capturas, diagramas o figuras y responda preguntas sobre ellas.
- Resolucion de problemas matematicos paso a paso: el modo thinking y la calibracion con GSM8K lo hacen adecuado para tutoria o generacion de soluciones razonadas en entornos educativos o de prototipado.
- Prototipado de investigacion con modelos cuantizados: util para comparar el efecto de la cuantizacion K-Quant (Q6_K frente a Q4_K_M) en tareas multimodales sobre un mismo modelo base.

## Benchmarks y rendimiento

La model card no incluye resultados numericos de benchmarks para VGR-Searcher-9B-SFT; unicamente remite a una figura de Qwen/Qwen3.5-9B (qwen3.5_small_size_score.png) como referencia previa a la cuantizacion, sin valores textuales.

| Benchmark | VGR-Searcher-9B-SFT (GGUF) | Qwen3.5-9B (referencia) |
|---|---|---|
| MMLU | no disponible | no disponible (solo figura sin cifras) |
| HumanEval | no disponible | no disponible (solo figura sin cifras) |
| GSM8K | no disponible | no disponible (solo figura sin cifras) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9B, solo texto): aproximadamente 9-10 GB en Q6_K, 6,5-7 GB en Q5_K_M y 5,5-6 GB en Q4_K_M, mas el margen de contexto.
- Con vision: hay que sumar la memoria del proyector mmproj y de los embeddings de imagen, no cuantificados, por lo que se recomienda al menos 1-2 GB adicionales de VRAM.
- GPU recomendadas: A100, H100 o L40S para mayor contexto y concurrencia; RTX 4090 (24 GB) para Q6_K con vision; RTX 3090/4080 (24/16 GB) para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_M en modo texto; para vision conviene 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; formato GGUF compatible con el endpoint compatible de Hugging Face.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad | Benchmark |
|---|---|---|---|---|---|---|
| VGR-Searcher-9B-SFT-GGUF | 8,95B (9,41B segun card) | no disponible | Si (imagen/texto) | Apache 2.0 | GGUF en HF | no disponible |
| meituan-longcat/VGR-Searcher-9B-SFT | no especificado | no disponible | Si | Apache 2.0 | Pesos originales en HF | no disponible |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no confirmado | no disponible en la informacion | HF | solo figura sin cifras |

Los dos primeros comparten base y licencia, diferenciandose solo en el formato (GGUF cuantizado frente a pesos originales). La comparacion numerica de rendimiento con Qwen3.5-9B u otros modelos de 9B no puede establecerse porque no se han publicado cifras en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- La cuantizacion K-Quant introduce perdida de precision, especialmente en Q4_K_M; no hay benchmarks que cuantifiquen esa degradacion en tareas de vision.
- Riesgo de alucinacion propio de modelos de 9B en tareas de busqueda y razonamiento; no hay evaluaciones publicadas que lo acoten.
- La licencia Apache 2.0 permite uso comercial, pero los derechos sobre el modelo base meituan-longcat/VGR-Searcher-9B-SFT deben verificarse en su propio repositorio.
- El proyector mmproj no se cuantiza con el mismo esquema y puede dominar el uso de memoria en despliegues con imagenes de alta resolucion.
- Los metadatos de parametros del Hub (8.953.803.264) difieren de la cifra de la model card (9,41B); conviene verificar el conteo real de capas del modelo base.
- La plantilla incluye soporte de video, pero no hay confirmacion de que el modelo haya sido entrenado para procesar video.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-GGUF
- Repo i1-GGUF (iQuants): https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-i1-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Linea ascendente: https://huggingface.co/Qwen/Qwen3.5-9B
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks de Qwen3.5-9B: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
