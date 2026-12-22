# jjwsl/lfm3-vl-2b-llamafile

## Resumen

LFM3-VL-2B es un modelo multimodal de vision-lenguaje de 2.000 millones de parametros desarrollado por Liquid AI, disenado para tareas de razonamiento visual, OCR y comprension de documentos, capturas de pantalla e interfaces graficas. Esta ficha corresponde a un empaquetado no oficial en formato llamafile (un unico ejecutable autocontenido con modelo, proyector de vision y runtime) creado por el usuario jjwsl a partir de los pesos Q8_0 publicados por Liquid AI y el runtime llamafile 0.10.7 de Mozilla.

El modelo acepta texto e imagenes y devuelve texto, con una longitud de contexto de 128.000 tokens (entrada mas salida), aunque el bundle arranca por defecto con 8.192 tokens. Su relevancia actual radica en que permite desplegar un modelo multimodal de 2B en un solo archivo ejecutable para Windows y Linux x86-64, con soporte opcional de GPU via CUDA o Vulkan, sin necesidad de instalar un stack de inferencia completo.

Al estar empaquetado como llamafile Q8_0, el peso del artefacto es de aproximadamente 2,4 GB, lo que lo hace viable en equipos de consumo y en entornos aislados donde interesa un binario portable con servidor HTTP compatible con la API de chat completions.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-VL-2B; transformer multimodal con proyector de vision, detalles no especificados en la informacion disponible) |
| Parametros totales | 2B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (entrada + salida); valor por defecto del bundle: 8.192 tokens |
| Tipos de cuantizacion | Q8_0 (modelo y proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | llamafile (GGUF embebido en ejecutable); librerias opcionales ggml-cuda.so y ggml-vulkan.so |
| Tamano del bundle | 2.416.794.966 bytes (~2,4 GB) |
| Libreria | llamafile 0.10.7 |
| Pipeline | image-text-to-text |
| Modelo base | LiquidAI/LFM3-VL-2B |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM3-VL-2B (tipo de bloque, atencion, composicion del dataset o proceso de entrenamiento). El empaquetado llama la atencion sobre tres piezas: el modelo de lenguaje, un proyector de vision y el runtime llamafile 0.10.7, todo embebido en un ejecutable x86-64 para Windows y Linux. El formato de pesos es GGUF cuantizado a Q8_0 para ambos componentes (modelo y proyector).

El bundle incluye parametros de muestreo recomendados por Liquid AI: temperatura 0,1, top-k 50, top-p 1,0, min-p 0,0 y penalizacion de repeticion 1,1. La model card menciona que el CLI puede imprimir un bloque de razonamiento (etiquetas think) antes de la respuesta final, y advierte de que un limite de salida demasiado corto puede cortar la generacion antes de que aparezca la respuesta. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text: acepta texto e imagenes y devuelve texto.
- Razonamiento visual y OCR: lectura de texto visible en imagenes, documentos y capturas de pantalla.
- Comprension de documentos: la model card reporta 83,9 en la categoria Documents (referencia del modelo base).
- Razonamiento matematico sobre imagenes: 68,8 en Math and reasoning (referencia del modelo base).
- Comprension de interfaces graficas (GUI): 83,1 en GUI understanding (referencia del modelo base).
- Localizacion visual (visual grounding): 77,3 (referencia del modelo base).
- Modo de razonamiento previo a la respuesta mediante etiquetas think en la salida del CLI.
- Servidor HTTP local con endpoint `/v1/chat/completions` y `/health`, compatible con el esquema de mensajes de chat completions.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio o habla: no disponibles en este modelo (la model card remite a LFM3-Omni-2B para tareas con entrada de voz).

## Casos de uso

- OCR y extraccion de texto en documentos: el modelo acepta imagenes y devuelve texto, y la categoria Documents obtiene 83,9 en la referencia del modelo base; es adecuado para digitalizar facturas, formularios o capturas sin depender de un servicio en la nube.
- Comprension de capturas de pantalla e interfaces: con 83,1 en GUI understanding, puede describir pantallas, identificar controles y leer etiquetas, util para documentacion de producto o asistencia a usuarios.
- Asistencia a personas con discapacidad visual: el CLI puede describir imagenes y leer texto visible con un unico ejecutable, lo que simplifica el despliegue en equipos personales.
- Procesamiento local de documentos sensibles: al ser un binario autocontenido que corre en local con servidor en loopback, permite procesar imagenes medicas, legales o financieras sin salida a internet.
- Integracion en pipelines de vision por lotes: el servidor local `/v1/chat/completions` permite enviar imagenes desde scripts o servicios internos para clasificar, describir o extraer informacion de imagenes.
- Razonamiento matematico sobre figuras y diagramas: con 68,8 en Math and reasoning, puede resolver problemas con graficos o diagramas en entornos educativos o de analisis tecnico.
- Localizacion visual para anotacion: con 77,3 en visual grounding, puede apoyar tareas de etiquetado de objetos o regiones en imagenes dentro de flujos de anotacion.
- Despliegue en entornos aislados o air-gapped: el bundle incluye runtime y librerias, por lo que puede ejecutarse en maquinas sin acceso a internet ni instalacion de dependencias.

## Benchmarks y rendimiento

La model card recoge puntuaciones de vision del modelo base publicadas por Liquid AI en la Table 50 del LFM3 Technical Report. Son resultados del modelo de referencia, no de este build Q8_0 concreto.

| Categoria de vision | VL-2B | Omni-2B |
|---|---:|---:|
| Documents | 83,9 | 69,6 |
| Math and reasoning | 68,8 | 37,6 |
| GUI understanding | 83,1 | 69,3 |
| Visual grounding | 77,3 | 64,0 |

La model card advierte de que el informe no ofrece puntuaciones equivalentes de solo texto para VL en esa tabla, por lo que estos resultados de vision no permiten establecer la cercania de VL al modelo de texto en recall factual o tool calling. No se han publicado resultados de benchmarks de texto (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle Q8_0 pesa ~2,4 GB; con offload completo de capas (`-ngl 999`) se requiere espacio en GPU para el modelo y el proyector, aproximadamente 2,5-3 GB de VRAM, mas el coste del contexto activo (8.192 tokens por defecto, hasta 128K si se amplia).
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA (backend `ggml-cuda.so`) o GPU AMD/Intel con soporte Vulkan (`ggml-vulkan.so`). En la verificacion local del autor, con AMD Radeon 8060S se offloadearon 25/25 capas via Vulkan.
- Cabe en GPU de consumo: si, con cuantizacion Q8_0 y contexto por defecto; en GPUs con menos memoria puede reducirse `-ngl` o el tamano de contexto, o ejecutar en CPU con `--gpu disable`.
- Opciones de despliegue: llamafile (CLI y servidor HTTP embebido), con backends CUDA y Vulkan; en Windows usa DLLs embebidas, en Linux x86-64 las librerias opcionales deben colocarse junto al bundle. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de seguridad: el runtime informa de que el sandboxing esta desactivado en modo GPU, y el servidor de ejemplo no define API key; la model card recomienda mantenerlo en loopback.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B (este bundle, Q8_0 llamafile) | 2B | 128K | Vision-lenguaje, OCR, GUI | lfm-open-license-1.0 | Hugging Face (repo jjwsl/lfm3-vl-2b-llamafile) |
| LFM3-1.7B (llamafile de jjwsl) | 1,7B | no disponible | Solo texto | no disponible | Hugging Face (repo jjwsl/lfm3-1.7b-llamafile) |
| LFM3-Omni-2B (llamafile de jjwsl) | 2B | no disponible | Vision + voz | no disponible | Hugging Face (repo jjwsl/lfm3-omni-2b-llamafile) |

La comparativa con modelos de otros fabricantes de la misma categoria (2B multimodal) no esta disponible en la informacion proporcionada. Segun la model card, dentro de la familia LFM3 conviene elegir LFM3-1.7B para trabajo solo texto, VL para razonamiento visual y OCR, y Omni para tareas que requieran entrada de voz.

## Limitaciones y advertencias

- Empaquetado no oficial: el bundle es independiente de Liquid AI y de Mozilla; no es un lanzamiento oficial de ninguno de los dos.
- Licencia: lfm-open-license-1.0 (etiquetada como "other"); deben revisarse las condiciones de uso comercial antes de desplegarlo en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de texto en la informacion disponible; los resultados de vision no permiten extrapolar el comportamiento en recall factual.
- Modo de razonamiento: el CLI puede imprimir un bloque de razonamiento (etiquetas think) antes de la respuesta; un limite de salida corto puede cortar la generacion antes de que aparezca la respuesta final.
- Contexto por defecto reducido: aunque el modelo soporta 128K, el bundle arranca con 8.192 tokens; ampliarlo incrementa el consumo de memoria.
- Idiomas: no se especifican los idiomas soportados en la informacion disponible.
- Seguridad del servidor: el runtime reporta sandboxing desactivado en modo GPU y el ejemplo de servidor no define API key; debe mantenerse en loopback o anadir autenticacion propia.
- Verificacion de integridad: la model card exige comprobar el hash SHA-256 del bundle antes de ejecutarlo y verificar las librerias opcionales con SHA256SUMS.
- Compatibilidad de plataforma: el bundle cubre Windows y Linux x86-64; no se menciona soporte para macOS ni ARM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jjwsl/lfm3-vl-2b-llamafile
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Pesos Q8_0 y proyector de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF/tree/1add221a5ea6c047fcf1eaaf2d247939d7cf8849
- Licencia LFM Open License 1.0: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF/blob/1add221a5ea6c047fcf1eaaf2d247939d7cf8849/LICENSE
- Lanzamiento de llamafile 0.10.7: https://github.com/mozilla-ai/llamafile/releases/tag/0.10.7
- Librerias de llamafile 0.10.7 en Hugging Face: https://huggingface.co/mozilla-ai/llamafile_0.10/tree/63665790973b3c12a799a450b1b9570be72f1eba
- LFM3 Technical Report: https://arxiv.org/html/2612.00514v1
- LFM3-1.7B llamafile (solo texto): https://huggingface.co/jjwsl/lfm3-1.7b-llamafile
- LFM3-Omni-2B llamafile (vision + voz): https://huggingface.co/jjwsl/lfm3-omni-2b-llamafile
