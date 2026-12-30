# Nanthasit/sakthai-context-3b-merged-v8.1-GGUF

## Resumen

SakThai Context 3B merged v8.1 (GGUF) es la versión cuantizada en formato GGUF de un modelo de 3B parámetros especializado en tool calling y function calling, desarrollado por Nanthasit y ajustado (fine-tuned) a partir de Qwen2.5-3B-Instruct. El repositorio contiene únicamente los ficheros comprimidos GGUF; los pesos originales en fp16 (safetensors), el tokenizador, los ficheros de entrenamiento y las respuestas de evaluación se alojan en el repositorio principal `Nanthasit/sakthai-context-3b-merged-v8.1`.

El modelo resuelve el problema de ejecutar llamadas a herramientas (tool calling) con un presupuesto de cómputo reducido: con aproximadamente 3.086 millones de parámetros y cuantizaciones de 1,93 GB (Q4_K_M) y 2,54 GB (Q6_K), puede ejecutarse en CPU mediante llama.cpp o en GPUs de consumo. Es relevante porque demuestra que un ajuste fino sobre una base pequeña de 3B puede alcanzar una tasa de acierto elevada (53/62 en un conjunto de validación de preguntas difíciles con Q6_K, frente a 54/62 del modelo fp16 completo) en tareas de llamada a funciones.

La información disponible indica que el modelo está orientado a inglés, se distribuye bajo licencia Qwen Research (uso no comercial) y está destinado a generación de texto conversacional con soporte de function calling. No se han publicado datos sobre longitud de contexto nativa más allá del contexto de 4.096 tokens utilizado en las pruebas, ni detalles de la arquitectura interna distintos de su base Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-3B-Instruct); detalles internos no disponibles |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 4.096 tokens en las pruebas publicadas; longitud nativa no disponible |
| Tipos de cuantizacion | GGUF Q6_K y Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | GGUF (llama.cpp, Ollama); pesos fp16 en safetensors en el repositorio base |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct y ha sido ajustado mediante un proceso de fusión (merge) de adaptadores o checkpoints, según indica el nombre "merged v8.1". La model card no detalla la arquitectura interna más allá de la base Qwen2.5, que es un transformer decoder-only con atención estándar. Los parámetros totales registrados en los metadatos del Hub son 3.085.938.688.

El conjunto de datos de entrenamiento citado es `Nanthasit/sakthai-cycle-suite-v1`, orientado a tool calling y function calling. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó sobre 62 preguntas de validación difíciles: el modelo fp16 completo obtiene 54 aciertos, Q6_K obtiene 53 y Q4_K_M obtiene 51. No se ha ejecutado la suite completa BFCL. Las pruebas de cuantización se realizaron en CPU con llama.cpp build 13499 y contexto de 4.096 tokens, sin llamadas rotas o truncadas.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling: es la capacidad principal para la que fue ajustado el modelo, con soporte de llamadas estructuradas.
- Integración con llama.cpp (incluido `llama serve` con descarga directa desde Hugging Face) y con Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la API de chat de llama-cpp-python (`create_chat_completion`).
- Ejecución en CPU con memoria moderada (aproximadamente 2,6 GB en una prueba corta con Q6_K usando `--cache-ram 0 --no-repack`).
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente como inglés.
- Razonamiento avanzado, visión, audio o modo de razonamiento explícito (etiquetas think): no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de llamadas a herramientas en asistentes locales: el modelo puede decidir qué función invocar y con qué argumentos en entornos con presupuesto de memoria reducido (menos de 3 GB en Q4_K_M), lo que permite desplegarlo en un portátil o en un servidor sin GPU.
- Prototipado de agentes con llama.cpp u Ollama: la compatibilidad directa con `ollama run hf.co/...` y `llama serve -hf ...` permite levantar un endpoint de chat con tool calling en un solo comando para pruebas de concepto.
- Automatización de tareas internas en CPU: al ejecutarse en CPU con llama.cpp y consumir alrededor de 2,6 GB en una prueba corta, es adecuado para pipelines batch de extracción o clasificación con llamadas a funciones en máquinas sin acelerador.
- Evaluación y benchmarking de function calling: el modelo publica resultados sobre 62 preguntas de validación, lo que permite usarlo como referencia comparativa en experimentos de tool calling con modelos de 3B.
- Investigación académica sobre ajuste fino de modelos pequeños: al estar disponible el repositorio base con pesos fp16, tokenizador y ficheros de entrenamiento, sirve como caso de estudio reproducible de fusión y cuantización.
- Integración en aplicaciones de chat con Python: mediante `llama_cpp.Llama.from_pretrained` con `n_gpu_layers=-1` se puede incorporar el modelo en scripts de Python para generar respuestas con temperatura 0 y salida estructurada.
- Despliegue en entornos con restricciones de licencia no comercial: al distribuirse bajo Qwen Research License, encaja en proyectos de investigación o personales, no en productos comerciales.

## Benchmarks y rendimiento

| Modelo / Cuantizacion | Aciertos en 62 preguntas de validacion dificiles | Memoria usada | Tamano del fichero |
|---|---:|---:|---:|
| SakThai 3B v8.1 (fp16 completo) | 54 | no disponible | no disponible |
| SakThai 3B v8.1 Q6_K | 53 | aprox. 3,5 a 4,2 GB | 2,54 GB (2.538.167.008 bytes) |
| SakThai 3B v8.1 Q4_K_M | 51 | aprox. 3,5 a 4,2 GB | 1,93 GB (1.929.911.008 bytes) |

Pruebas realizadas en CPU con llama.cpp build 13499 y contexto de 4.096 tokens. No se han ejecutado benchmarks estándar como MMLU, HumanEval, GSM8K ni la suite completa BFCL. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,5 a 4,2 GB de memoria para Q6_K y Q4_K_M según la model card; una prueba corta con Q6_K y las opciones `--cache-ram 0 --no-repack` usó unos 2,6 GB.
- GPU recomendadas: no se especifican GPU concretas en la información disponible. Al ser un modelo de 3B en GGUF, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 y RTX 4090.
- Cabe en GPU de consumo: sí, con 4 GB o más de VRAM para Q4_K_M y con margen holgado para Q6_K.
- Opciones de despliegue: llama.cpp (build 13499 probado, comando `llama serve -hf ...`), llama-server (con `--jinja` en builds antiguas), Ollama (`ollama run hf.co/...`), llama-cpp-python (`Llama.from_pretrained`).
- Latencia y throughput: no disponibles; las pruebas publicadas se realizaron en CPU sin medir latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B v8.1 GGUF | 3,09 mil millones | 4.096 en pruebas; nativo no disponible | Tool calling / function calling | Qwen Research (no comercial) | Hugging Face, llama.cpp, Ollama |
| Qwen2.5-3B-Instruct (base) | 3,09 mil millones (aprox.) | no disponible en esta ficha | Chat e instrucciones generales | Qwen (según la base) | Hugging Face |
| Otros modelos de 3B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada, aparte del propio modelo fp16 frente a sus cuantizaciones.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial. No es apta para productos comerciales sin permiso adicional; hay que revisar `LICENSE` y `NOTICE`.
- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- La evaluación se limita a 62 preguntas de validación; no hay resultados en BFCL completo ni en benchmarks estándar, por lo que la fiabilidad general en producción no está demostrada.
- Riesgo de alucinación en llamadas a funciones no verificadas: no se han publicado tasas de error en escenarios fuera de la validación descrita.
- La longitud de contexto nativa no está documentada; las pruebas se hicieron con 4.096 tokens y se desconoce el comportamiento más allá de ese límite.
- La model card no describe sesgos conocidos ni datos de entrenamiento detallados, lo que dificulta evaluar riesgos éticos y de sesgo.
- El modelo es una fusión experimental (v8.1) de un proyecto personal; no hay garantía de mantenimiento, soporte ni actualizaciones.
- Las cuantizaciones Q4_K_M y Q6_K pierden 3 y 1 aciertos respectivamente frente al fp16 en la validación; en tareas sensibles a precisión conviene usar Q6_K.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1-GGUF
- Repositorio base (pesos fp16): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia (Qwen Research License): fichero `LICENSE` en el repositorio GGUF
- Aviso legal: fichero `NOTICE` en el repositorio GGUF
- Historia del proyecto: fichero `STORY.md` en el repositorio GGUF
