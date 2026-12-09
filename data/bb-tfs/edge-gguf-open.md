# bb-tfs/edge-gguf-open

## Resumen

edge-gguf-open no es un modelo entrenado por su autor, sino una coleccion de archivos GGUF derivados de nueve modelos instruct pequenos (entre 270M y 600M parametros) publicados por distintos laboratorios. El repositorio, alojado por el usuario bb-tfs, existe para permitir una comparacion de velocidad de inferencia justa en telefonos y portatiles usando llama.cpp (build b12138): todos los modelos se convierten y cuantizan con el mismo procedimiento, de modo que las diferencias de rendimiento reflejen el modelo y no la cadena de conversion.

El paquete incluye pesos de Qwen2.5-0.5B-Instruct, Qwen3-0.6B, SmolLM2-360M-Instruct, LFM2.5-350M, Falcon-H1-0.5B-Instruct, gemma-3-270m-it, MiniCPM4-0.5B, MobileLLM-R1-360M y granite-4.0-350m, en formato F16, Q8_0 y Q4_0. Cada archivo conserva la licencia y los terminos de uso del modelo original, por lo que la licencia efectiva es "per-model": no existe una licencia unica para el repositorio.

Su relevancia es practica: ofrece un conjunto homogeneo y reproducible para medir latencia y throughput en hardware de borde, algo poco habitual porque las publicaciones GGUF de cada laboratorio aplican criterios de cuantizacion distintos. El autor advierte explicitamente de que estos archivos no sustituyen a las publicaciones oficiales para uso normal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion de 9 modelos con arquitecturas distintas; no se detalla por modelo) |
| Parametros totales | 521.411.104 en safetensors del repo; los modelos individuales van de 270M a 600M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_0 (generadas con `llama-quantize --pure`) |
| Idiomas soportados | no disponible |
| Licencia | per-model (cada modelo conserva su licencia: Apache-2.0, LFM Open License v1.0, TII Falcon License, Gemma Terms of Use, FAIR Noncommercial Research License) |
| Formato de pesos | GGUF (convertidos con `convert_hf_to_gguf.py`); tamano del repo 13,7 GB |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo ni aporta datos sobre los datasets originales. Su unico proceso tecnico es la conversion de los pesos oficiales a GGUF en F16 mediante `convert_hf_to_gguf.py` y la posterior cuantizacion con `llama-quantize --pure` a Q8_0 y Q4_0. La opcion `--pure` mantiene todos los pesos, incluida la capa de embedding y la capa de salida, en el mismo tipo de cuantizacion, lo que difiere de las publicaciones GGUF de los laboratorios, que suelen conservar la capa de salida en mayor precision.

Hay dos modificaciones documentadas: en Qwen3-0.6B se elimino una copia redundante de `lm_head` (identica a los embeddings) y en MobileLLM-R1-360M se uso la forma Qwen3 exacta del modelo denso Llama-4, con logits que coinciden dentro de 6e-5. El archivo `manifest.json` recoge el tamano y el sha256 de cada fichero. No se aportan datos de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion, ya que corresponden a los modelos de origen.

## Capacidades

- Generacion de texto conversacional: los nueve modelos son variantes instruct, pensadas para dialogo de un solo turno o multi-turno corto.
- Razonamiento basico y respuesta a instrucciones a escala reducida (270M-600M parametros).
- Generacion de codigo limitada, propia de modelos de este tamano.
- Soporte de tool calling: no disponible de forma general; depende del modelo de origen y no se documenta.
- Capacidades de agente multi-paso: no disponibles de forma fiable a este tamano.
- Multilingue: no disponible; no se declaran idiomas en el repositorio.
- Modo thinking: Qwen3-0.6B admite etiquetas think en su modelo original, pero el repositorio no documenta su comportamiento tras la conversion.
- Vision y audio: no disponibles.
- Ejecucion en llama.cpp: todos los archivos estan preparados para el runtime de llama.cpp, con compatibilidad declarada con endpoints.

## Casos de uso

- Benchmark de velocidad en moviles: cargar los nueve GGUF Q4_0 en un telefono con llama.cpp y medir tokens por segundo con el mismo prompt para comparar arquitecturas en igualdad de condiciones.
- Evaluacion de latencia en portatiles sin GPU: usar los archivos Q8_0 y Q4_0 para medir el coste de la cuantizacion en CPU y decidir que modelo integra una aplicacion de escritorio.
- Seleccion de modelo para prototipos de borde: probar Qwen2.5-0.5B, SmolLM2-360M y gemma-3-270m-it con el mismo conjunto de prompts para elegir el que mejor equilibra calidad y velocidad en el dispositivo objetivo.
- Pruebas de regresion de llama.cpp: verificar que una nueva build (posterior a b12138) mantiene el rendimiento y la coherencia de salida sobre un conjunto fijo de modelos y cuantizaciones.
- Docencia e investigacion sobre cuantizacion: comparar F16, Q8_0 y Q4_0 del mismo modelo para ilustrar la perdida de calidad y la ganancia de velocidad con la opcion `--pure`.
- Validacion de pipelines de conversion: usar `manifest.json` y los sha256 para comprobar la reproducibilidad de un flujo `convert_hf_to_gguf.py` + `llama-quantize` antes de adoptarlo en produccion.
- Investigacion no comercial con MobileLLM-R1-360M: experimentos academicos con el unico modelo del paquete cuya licencia restringe el uso a investigacion no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. El repositorio esta orientado a medir velocidad, pero no incluye tablas de tokens por segundo ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: para modelos de 270M-600M parametros, Q4_0 ocupa aproximadamente 0,2-0,4 GB y Q8_0 aproximadamente 0,3-0,7 GB, sin contar el contexto; F16 ronda 0,5-1,2 GB. Son estimaciones a partir del numero de parametros, no datos publicados en el repositorio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) ejecuta estos modelos con holgura; tambien A100 o H100 para lotes grandes, aunque el modelo es demasiado pequeno para aprovecharlas.
- GPU consumer: si, caben en practicamente cualquier GPU consumer e incluso en iGPU y en CPU.
- Despliegue: llama.cpp (build de referencia b12138), Ollama y cualquier runtime compatible con GGUF; el repositorio declara compatibilidad con endpoints. vLLM y TGI no son el objetivo de estos archivos.
- Latencia y throughput: no disponibles; el repositorio no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| edge-gguf-open (Qwen2.5-0.5B-Instruct) | 0,5B | no disponible | Apache-2.0 | GGUF en este repo y pesos oficiales |
| edge-gguf-open (Qwen3-0.6B) | 0,6B | no disponible | Apache-2.0 | GGUF en este repo y pesos oficiales |
| edge-gguf-open (SmolLM2-360M-Instruct) | 360M | no disponible | Apache-2.0 | GGUF en este repo y pesos oficiales |
| edge-gguf-open (gemma-3-270m-it) | 270M | no disponible | Gemma Terms of Use | GGUF en este repo y pesos oficiales |
| edge-gguf-open (MobileLLM-R1-360M) | 360M | no disponible | FAIR Noncommercial Research License | GGUF en este repo y pesos oficiales |

La comparativa relevante no es frente a otros modelos, sino frente a las publicaciones GGUF oficiales de cada laboratorio: este repositorio usa cuantizacion `--pure` homogenea, mientras que las oficiales mantienen la capa de salida en mayor precision. Para uso en produccion, el propio autor recomienda las publicaciones oficiales.

## Limitaciones y advertencias

- No es un modelo unico: es un paquete de nueve modelos con licencias distintas; el uso comercial depende del modelo concreto y algunas licencias (FAIR Noncommercial Research License) lo prohiben expresamente.
- El archivo F16 de granite-4.0-350m genera texto incorrecto porque sus valores exceden el rango de F16; solo su velocidad es valida como referencia.
- La cuantizacion `--pure` degrada la capa de salida respecto a las publicaciones oficiales, con posible perdida de calidad en la generacion.
- No se documentan sesgos, idiomas soportados ni comportamiento de alucinacion; al ser modelos de 270M-600M parametros, la tasa de alucinacion y los errores factuales son esperables y elevados.
- Ventana de contexto no documentada; no se recomienda para tareas que requieran contexto largo.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creacion futura (2026-12-09), lo que sugiere que no ha pasado por validacion de la comunidad.
- No apto para produccion sin evaluacion previa: el autor lo define como material de prueba de velocidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bb-tfs/edge-gguf-open
- Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- LFM2.5-350M: https://huggingface.co/LiquidAI/LFM2.5-350M
- Falcon-H1-0.5B-Instruct: https://huggingface.co/tiiuae/Falcon-H1-0.5B-Instruct
- gemma-3-270m-it: https://huggingface.co/google/gemma-3-270m-it
- MiniCPM4-0.5B: https://huggingface.co/openbmb/MiniCPM4-0.5B
- MobileLLM-R1-360M: https://huggingface.co/facebook/MobileLLM-R1-360M
- granite-4.0-350m: https://huggingface.co/ibm-granite/granite-4.0-350m
