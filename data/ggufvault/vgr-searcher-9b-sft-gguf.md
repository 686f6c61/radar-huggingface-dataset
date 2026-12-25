# ggufvault/VGR-Searcher-9B-SFT-GGUF

## Resumen

VGR-Searcher-9B-SFT-GGUF es la version cuantizada en formato GGUF del modelo multimodal meituan-longcat/VGR-Searcher-9B-SFT, publicada por el usuario ggufvault. El modelo subyacente esta construido sobre Qwen/Qwen3.5-9B y emplea la arquitectura Qwen3_5ForConditionalGeneration, con capacidad de procesar entradas de texto e imagen (pipeline image-text-to-text). El repositorio incluye archivos cuantizados estaticos K-Quant (Q6_K, Q5_K_M, Q4_K_M) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Con 9,41B parametros (8.953.803.264 en los metadatos del Hub) y un template de chat ChatML de Qwen con soporte para "etiquetas think" (modo razonamiento) y tool calling, el modelo esta orientado a tareas de busqueda y recuperacion de informacion con entrada visual, ademas de conversacion general, matematicas y codigo. Su relevancia actual radica en que permite desplegar localmente un modelo multimodal de casi 9.000 millones de parametros en hardware de consumo, sin necesidad de GPUs de datacenter.

La licencia Apache 2.0 y la disponibilidad de cuantizaciones en un rango de 4 a 6 bits lo hacen particularmente util para desarrolladores que necesitan un modelo de busqueda visual y conversacional ejecutable en equipos propios, con un tamano de repositorio total de 22,0 GB para todas las variantes combinadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye archivo mmproj para vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal derivado de Qwen/Qwen3.5-9B que procesa texto e imagenes (y potencialmente video, segun el template de chat con `<|vision_start|>` y `<|video_pad|>`). El template ChatML incluye soporte nativo para razonamiento intermedio con "etiquetas think" y para tool calling mediante bloques `<tool_call>`. La cuantizacion se realizo con llama.cpp mediante conversion K-Quant estatica.

El proceso de calibracion de las cuantizaciones utilizo el corpus "bartowski_v6" (GGUFVault v6 Hybrid), una mezcla de datos de chat multiturno, function/tool calling, matematicas con chain-of-thought y codigo. La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se dispone de informacion detallada sobre el entrenamiento del modelo base original (tokens de entrenamiento, tecnicas de RLHF/DPO, composicion del dataset de preentrenamiento).

## Capacidades

- Generacion de texto conversacional multiturno con formato ChatML.
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj incluido.
- Posible soporte de entrada de video (segun el template de chat con tokens de vision para video).
- Razonamiento intermedio con modo thinking ("etiquetas think").
- Tool calling / function calling con formato JSON estructurado y bloque `<tool_call>`.
- Razonamiento matematico y stepping (calibrado sobre gsm8k).
- Generacion de codigo (calibrado sobre python_code_instructions).
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Busqueda visual asistida local: el modelo puede analizar una imagen proporcionada por el usuario y responder preguntas sobre ella, combinando comprende visual con generacion de texto para tareas de recuperacion de informacion, gracias a su pipeline image-text-to-text.
- Atencion al cliente con imagenes: en un chatbot de soporte que recibe capturas de pantalla o fotos de productos, el modelo procesa la imagen y responde en conversacion multiturno, con tool calling para consultar sistemas internos.
- Automatizacion de agentes con acceso a herramientas: integrado en frameworks de agentes, el modelo invoca funciones externas mediante `<tool_call>` y encadena varios pasos de razonamiento (modo thinking) para tareas de busqueda y recuperacion.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en flujos de revision de codigo o generacion de scripts en Python, aprovechando la calibracion del modelo sobre datos de codigo y su capacidad de tool calling.
- Analisis de documentos escaneados: extraccion de informacion y respuestas sobre imagenes de documentos (facturas, formularios) en entornos locales con llama.cpp u Ollama, sin dependencias de nube.
- Asistente tecnico de escritorio en LM Studio u Open WebUI: modelo ejecutable en hardware de consumo para un asistente personal que combina conversacion, razonamiento matematico y vision, con privacidad total al ejecutarse localmente.
- Evaluacion de modelos en investigacion: investigadores pueden reproducir experimentos de VQA (visual question answering) y busqueda multimodal usando las cuantizaciones Q4_K_M/Q5_K_M para ahorrar VRAM manteniendo el comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una imagen de benchmarks del modelo Qwen/Qwen3.5-9B, pero no se incluyen cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (9,41B parametros):
  - Q6_K: aproximadamente 7,5-8 GB de VRAM para pesos, mas overhead de contexto y vision (estimacion, no confirmada en la ficha).
  - Q5_K_M: aproximadamente 6,5-7 GB mas overhead.
  - Q4_K_M: aproximadamente 5,5-6 GB mas overhead.
- GPUs recomendadas: A100/H100 para produccion; RTX 4090 (24 GB) para ejecucion holgada con contexto largo y vision.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con el formato original. El repo incluye archivo mmproj para vision.
- Latencia y throughput estimados: no disponible.
- Requiere `--jinja` en llama.cpp para el template de chat, y archivo mmproj para componentes de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGR-Searcher-9B-SFT-GGUF (este) | 9,41B | no disponible | Si (imagen) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (linea upstream) | ~9B | no disponible | Si (linea Qwen3.5) | no disponible | HF original |
| meituan-longcat/VGR-Searcher-9B-SFT (base) | 9,41B | no disponible | Si | Apache 2.0 | HF original |

No se dispone de datos de rendimiento cuantitativos de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a especificaciones estructurales y licencia.

## Limitaciones y advertencias

- No se dispone de informacion detallada sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a modelos de ~9B con modo de razonamiento; no hay datos de evaluacion de fidelidad.
- Los datos de benchmarks no estan disponibles en la ficha, por lo que no se puede verificar el rendimiento real de esta cuantizacion frente al modelo base en punto flotante.
- Las cuantizaciones K-Quant pueden introducir degradacion en tareas de vision y razonamiento de cadena larga; conviene validar Q4_K_M frente a Q6_K en el caso de uso concreto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base original meituan-longcat y de la linea Qwen3.5 (no disponibles en esta ficha).
- El template de chat requiere `--jinja` en llama.cpp; sin el, el formato de prompt y tool calling puede no funcionar correctamente.
- Para capacidades de vision es imprescindible cargar tambien el archivo mmproj; omitirlo deshabilita la comprension de imagenes.
- El repositorio combinado ocupa 22,0 GB, por lo que conviene descargar solo la variante de cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones iMatrix iQuants: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Figura de benchmarks Qwen3.5: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
