# ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal MiMo-V2.6-Distill-Qwen-9B desarrollado por XiaomiMiMo y distribuida por el usuario ggufvault. Se trata de un modelo de 9.410 millones de parametros (8.953.803.264 segun los metadatos del Hub) construido sobre la arquitectura Qwen3_5ForConditionalGeneration, con capacidad image-text-to-text, lo que le permite procesar imagenes y texto de forma conjunta.

El modelo resuelve el problema de desplegar localmente un sistema multimodal con capacidades agenticas, de tool calling y de generacion de codigo sin requerir infraestructura de GPU de datacenter. La cuantizacion GGUF generada con llama.cpp permite ejecutarlo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con ficheros mmproj para la torre de vision.

Su relevancia actual radica en que combina una linea base Qwen3.5-9B destilada (mediante supervised fine-tuning) con soporte multimodal y un template ChatML preparado para modo de razonamiento (etiquetas think), todo bajo licencia MIT, lo que facilita su adopcion comercial y su integracion en pipelines de agentes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9,41B (8.953.803.264 segun el Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (static K-quants); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

El modelo base es XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, cuya ascendencia es Qwen/Qwen3.5-9B. La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer multimodal con torre de vision (fichero mmproj en el repositorio GGUF) y soporte para entradas image-text-to-text. El template Jinja2 embebido incluye marcadores para imagen (`<|vision_start|><|image_pad|><|vision_end|>`), video (`<|vision_start|><|vision_pad|><|vision_end|>`) y audio (`<|mimo_audio_start|><|audio_pad|><|mimo_audio_end|>`), aunque el pipeline declarado en el Hub es image-text-to-text.

El proceso de destilacion se basa en supervised fine-tuning segun las etiquetas del repositorio, orientado a capacidades agenticas, tool use y codigo. La cuantizacion se ha realizado con llama.cpp usando cuantizacion estatica K-quant y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40 --chunk 512` (aproximadamente 20.480 tokens de calibracion). Los parametros de generacion por defecto del modelo fuente son `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Capacidades

- Generacion de texto y razonamiento multi-turno con template ChatML preparado para modo thinking (etiquetas think).
- Comprension de imagenes y texto de forma conjunta (pipeline image-text-to-text) mediante mmproj.
- Tool calling / function calling con formato estructurado `<tool_call><function=...><parameter=...>` definido en el template.
- Uso en entornos agenticos y razonamiento multi-paso, segun las etiquetas `agentic` y `tool-use`.
- Generacion de codigo, respaldada por el corpus de calibracion con instrucciones Python y las etiquetas `code`.
- Matematicas y chain-of-thought, con gsm8k incluido en el corpus de calibracion.
- Soporte multilingue: no disponible (el repositorio no declara idiomas).
- Compatibilidad con endpoints y despliegue local via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistentes de codigo locales: el modelo puede integrarse en IDE o herramientas CLI mediante Ollama o llama.cpp para autocompletar y generar codigo en Python y otros lenguajes, aprovechando su entrenamiento de SFT en instrucciones de codigo y su soporte de tool calling para invocar linters o ejecutar tests.
- Agentes autonomos en local: con tool calling estructurado y etiquetas think, el modelo puede orquestar llamadas a APIs, busqueda web o ejecucion de comandos en flujos multi-paso sin exponer datos a la nube.
- Analisis de imagenes en entornos privados: al disponer de torre de vision (mmproj), puede describir capturas, extraer texto de imagenes o responder preguntas sobre documentos escaneados en despliegues on-premise.
- Atencion al cliente automatizada: el template ChatML y el soporte de system prompt permiten construir bots multi-turno con contexto gestionado por el servidor de inferencia y tool calling para consultar bases de datos o sistemas de ticketing.
- Generacion aumentada por recuperacion (RAG) con imagenes: combinando el pipeline image-text-to-text con un recuperador externo, el modelo puede responder preguntas sobre documentacion tecnica que incluya diagramas o figuras.
- Educacion y tutoria tecnica: el modo de razonamiento con etiquetas think y el entrenamiento en gsm8k lo hacen adecuado para explicar paso a paso problemas de matematicas y programacion en un entorno local sin coste de API.
- Prototipado rapido en LM Studio o Jan: para investigadores que quieran evaluar el comportamiento multimodal y agentico de la familia MiMo-V2.6 en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara el corpus de calibracion y los parametros de muestreo, sin cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (no confirmada en la informacion disponible): para un modelo de 9,41B en GGUF, Q8_0 requiere del orden de 10-11 GB, Q6_K en torno a 8-9 GB, Q5_K_M aproximadamente 7 GB y Q4_K_M alrededor de 6 GB, mas el overhead del contexto y del fichero mmproj de vision.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, tarjetas con 12-16 GB o mas permitirian ejecutar las cuantizaciones medias y altas.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8-12 GB o superiores en cuantizaciones Q4_K_M o Q5_K_M; no confirmado en la documentacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles con llama.cpp; el repositorio declara `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-GGUF | 9,41B | no disponible | Si (image-text-to-text) | MIT | Hugging Face (GGUF) |
| Qwen/Qwen3.5-9B (modelo ascendente) | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base) | ~9B | no disponible | Si | MIT | Hugging Face |
| ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF (variante iQuant) | ~9B | no disponible | Si | MIT | Hugging Face |

No se dispone de datos de rendimiento comparado en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks; el rendimiento real en tareas concretas no esta verificado en la documentacion.
- Riesgo de alucinacion inherente a modelos de 9B destilados; conviene validar salidas en dominios sensibles.
- Longitud de contexto no declarada; no se puede asumir una ventana concreta sin consultar la model card del modelo base.
- Idiomas soportados no disponibles; aunque el template ChatML es compatible con multilingue, no hay declaracion explicita.
- Las capacidades de audio y video aparecen en el template Jinja2, pero el pipeline declarado es image-text-to-text; no se garantiza soporte efectivo de audio o video.
- Las cuantizaciones GGUF introducen perdida de precision respecto al modelo original, especialmente en Q4_K_M; para tareas de razonamiento fino se recomienda Q8_0 o Q6_K.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y de Qwen3.5-9B por si imponen condiciones adicionales.
- El modelo es una distribucion de terceros (ggufvault), no oficial de XiaomiMiMo; conviene verificar la integridad de los ficheros y los parametros de calibracion antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo ascendente: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iQuant: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
