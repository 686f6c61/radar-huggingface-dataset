# godss1985/llm-measure-weights

## Resumen

`godss1985/llm-measure-weights` no es un modelo de lenguaje entrenado por su autor, sino un archivo de replicación: un repositorio que contiene los pesos exactos de diez modelos servidos mediante Ollama 0.24.0, tal y como se usaron en los experimentos del artículo «Reproducible LLM-Based Measurement Depends on the Serving Stack». Su función es permitir que terceros verifiquen byte a byte los resultados de un estudio sobre reproducibilidad de mediciones con LLM, no ofrecer un modelo nuevo.

El repositorio aloja manifiestos de Ollama y los blobs referenciados por cada manifiesto, con verificación mediante SHA-256. Incluye modelos de familias como Qwen 3.5, Qwen 3.6, Gemma 4, Granite 4.1, Nemotron 3 Nano, Ministral 3 y gpt-oss, en cuantizaciones Q8_0, Q4_K_M y MXFP4, con un tamaño total de 138,8 GB.

Es relevante ahora porque aborda un problema metodológico concreto: la reproducibilidad de resultados experimentales con LLM depende de la pila de servicio (versión de Ollama, cuantización, parámetros de muestreo), no solo de la identidad nominal del modelo. El archivo fija esas condiciones y las hace auditables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio contenedor de 10 modelos distintos) |
| Parametros totales | no disponible como valor unico; los modelos van de 0,8B a 35B segun su nombre |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion primaria del articulo |
| Tipos de cuantizacion | Q8_0, Q4_K_M, MXFP4 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | mixta: Apache-2.0 en nueve modelos y NVIDIA Nemotron Open Model License en nemotron-3-nano:30b |
| Formato de pesos | GGUF, empaquetado como manifiesto y blobs de Ollama |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido son artefactos de inferencia: para cada modelo, un fichero `manifest` identico al que distribuye Ollama y todos los blobs que ese manifiesto referencia, almacenados bajo su propio SHA-256 en `blobs/sha256-<hex>`. La integridad se comprueba calculando el hash del manifiesto y comparandolo con el digest registrado en los registros de llamadas del archivo de replicacion y en el apendice en linea del articulo.

Los diez modelos incluidos son: qwen3.5-0.8b (Q8_0), qwen3.5-9b (Q4_K_M), qwen3.5-35b (Q4_K_M), qwen3.6-27b (Q4_K_M), gemma4-31b (Q4_K_M), granite4.1-8b (Q4_K_M), granite4.1-30b (Q4_K_M), nemotron-3-nano-30b (Q4_K_M), ministral-3-14b (Q4_K_M) y gpt-oss-20b (MXFP4). La configuracion primaria documentada para las ejecuciones es temperatura 0, top_p 1, top_k 1, semilla 42, contexto de 32.768 tokens y limite de salida de 512 tokens, salvo que el archivo indique otra cosa para un modelo concreto. No se detallan datos de entrenamiento, composicion del dataset ni tecnicas de alineacion, porque no aplican a un repositorio de redistribucion.

## Capacidades

- Redistribucion verificable de pesos: cada blob se valida contra el SHA-256 de su nombre de fichero.
- Reproduccion exacta de inferencias: permite reconstruir la pila de servicio (Ollama 0.24.0) y los parametros de muestreo del articulo.
- Auditoria de resultados: el digest del manifiesto actua como identificador inequivoco del modelo servido en cada llamada registrada.
- Cobertura de diez modelos de 0,8B a 35B parametros, lo que permite replicar comparativas entre tamanos y familias.
- Soporte de cuantizaciones de 8 y 4 bits, ademas de MXFP4 en gpt-oss-20b.
- No incorpora tool calling, agentes, vision ni modo de razonamiento propios: esas capacidades dependen de cada modelo subyacente, no del repositorio.

## Casos de uso

- Replicacion de experimentos publicados: descargar los blobs, colocarlos en `~/.ollama/models/blobs/` y el manifiesto en la ruta correspondiente de `~/.ollama/models/manifests/` para ejecutar exactamente el mismo modelo que el articulo con `ollama run`.
- Auditoria de integridad de artefactos: calcular `sha256sum` sobre manifiesto y blobs y comparar con los digests del apendice en linea, para detectar corrupcion o sustitucion de ficheros.
- Estudios de sensibilidad a la cuantizacion: comparar qwen3.5-9b en Q4_K_M con qwen3.5-0.8b en Q8_0 y con las variantes de mayor tamano para medir el efecto de la precision y la escala en las mismas tareas.
- Analisis de la pila de servicio: usar los manifiestos para documentar que version concreta de Ollama y que blobs produjeron cada resultado, y evaluar la variabilidad al cambiar de release.
- Docencia y formacion en metodologia: emplear el archivo como ejemplo practico de como fijar y verificar condiciones experimentales en trabajos con LLM.
- Archivado a largo plazo: conservar copias locales de pesos que podrian dejar de distribuirse en sus repositorios originales, con verificación criptografica incluida.
- Evaluacion comparativa entre familias: ejecutar los diez modelos bajo parametros identicos (temperatura 0, semilla 42, contexto 32.768) para comparaciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta puntuaciones de MMLU, HumanEval, GSM8K ni metricas equivalentes; su proposito es servir de soporte material a un estudio de reproducibilidad, no de evaluacion de capacidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende de cada modelo. Como referencia orientativa por tamano y cuantizacion, un modelo de 0,8B en Q8_0 ocupa alrededor de 1 GB, uno de 8-9B en Q4_K_M entre 5 y 6 GB, uno de 14B en Q4_K_M en torno a 9-10 GB, uno de 20B en MXFP4 cerca de 12 GB, y los de 27-35B en Q4_K_M entre 17 y 22 GB.
- GPU recomendadas: no especificadas por el autor. Para los modelos de 27B a 35B en Q4_K_M se requiere una GPU con 24 GB o mas, como RTX 4090, A100 o H100, o bien descarga parcial a CPU.
- Cabe en GPU de consumo: si para los modelos de hasta 20B en las cuantizaciones indicadas en GPUs de 12-16 GB; los de 27-35B requieren 24 GB o el uso de CPU offloading.
- Opciones de despliegue: Ollama 0.24.0 es el entorno documentado y el unico con instrucciones explicitas; al ser GGUF, los blobs son compatibles en principio con llama.cpp y otros runners GGUF, aunque el autor no lo garantiza.
- Latencia y throughput: no disponibles; el repositorio no publica mediciones de rendimiento de inferencia.

## Comparativa con modelos similares

No disponible. El repositorio no es comparable con un modelo individual: agrupa diez modelos de familias y tamanos distintos bajo una licencia mixta y un formato de empaquetado propio de Ollama. Cualquier comparacion deberia hacerse contra los repositorios originales de cada modelo (Qwen, Gemma, Granite, Nemotron, Ministral y gpt-oss), para los que no se aportan datos de rendimiento en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe evaluarse como tal ni usarse como sustituto de los repositorios originales de cada modelo.
- Licencia mixta: nueve modelos bajo Apache-2.0 y nemotron-3-nano:30b bajo NVIDIA Nemotron Open Model License; el uso comercial exige revisar el texto de licencia incluido en la carpeta correspondiente.
- Los pesos se redistribuyen sin modificar, pero el autor no ofrece garantias sobre su funcionamiento fuera de la pila Ollama 0.24.0 documentada.
- El repositorio pesa 138,8 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- No se declaran idiomas soportados ni sesgos conocidos; esas caracteristicas dependen de cada modelo subyacente y de sus model cards originales.
- Riesgo de alucinacion: no evaluado en este repositorio; aplica el de cada modelo individual.
- La verificacion solo cubre integridad de ficheros (SHA-256), no correccion de resultados ni equivalencia con otras versiones de Ollama.
- La fecha de creacion del repositorio (2026-09-24) y los nombres de modelo que incluye deben contrastarse con la disponibilidad real de esos modelos en sus fuentes originales antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/godss1985/llm-measure-weights
- Articulo de referencia: «Reproducible LLM-Based Measurement Depends on the Serving Stack» (no se proporciona URL en la informacion disponible)
- Apendice en linea del articulo con los digests: no disponible
- Ollama: no se proporciona URL en la informacion disponible
