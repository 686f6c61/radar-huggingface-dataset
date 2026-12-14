# iiidevv/nebula-raw-training

## Resumen

Nebula V18 es un experimento publico de entrenamiento de un modelo de lenguaje desarrollado por el usuario iiidevv bajo la etiqueta "nebula". No se trata de un modelo listo para inferencia, sino de un repositorio de artefactos de entrenamiento: shards de tokens empaquetados, indices de fuentes, checkpoints de modelo, optimizador y scaler, y reportes generados durante un pipeline de entrenamiento ejecutado en GPU. El repositorio ocupa 966,5 GB y se distribuye con licencia "other" (per-source-data-licenses), lo que refleja que cada corpus conserva sus terminos originales.

El modelo se entrena sobre un vocabulario a nivel de byte codificado como uint16 little-endian (IDs 0-255 para bytes, BOS=256, EOS=257), con documentos UTF-8 normalizados, deduplicados exactamente y asignados por hash a train o validacion antes del empaquetado. Los corpus declarados son FineWeb-Edu (sample-10BT), Cosmopedia v2, TinyStories y un componente de libros de texto sinteticos derivado de OpenStax.

La relevancia de este repositorio es acotada: no hay model card con arquitectura, numero de parametros, contexto ni benchmarks, y no se ofrece pipeline de inferencia. Es material de investigacion reproducible para quien quiera auditar el proceso de entrenamiento, no un modelo desplegable. Cualquier evaluacion de capacidades queda fuera del alcance de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no declara transformer, MoE ni SSM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se documenta el formato de tokens, no de pesos) |
| Idiomas soportados | no disponible (los corpus son mayoritariamente ingles: FineWeb-Edu, TinyStories, Cosmopedia) |
| Licencia | other, `per-source-data-licenses` (cada corpus conserva sus terminos: ODC-By, CDLA-Sharing-1.0, Apache-2.0) |
| Formato de pesos | checkpoints de modelo, optimizador y scaler en formato propio del runner (libreria pytorch); no se declara safetensors ni GGUF |
| Tamano del repositorio | 966,5 GB |
| Tokenizacion | byte-level, uint16 little-endian, BOS=256, EOS=257 |
| Libreria | pytorch |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del modelo (no indica si es un transformer denso, un MoE o un modelo hibrido), ni el numero de parametros, ni la longitud de contexto. Lo que si documenta con detalle es el pipeline de datos y el regimen de entrenamiento. Los documentos UTF-8 completos se normalizan, se deduplican de forma exacta y se asignan por hash a train o validacion antes del empaquetado en shards de tokens. Se aplican filtros de patrones de credenciales, caracteres de control y tamano, pero el autor advierte explicitamente que no es una auditoria completa de PII, factualidad ni duplicados difusos.

El entrenamiento usa localidad determinista de shards: 64 actualizaciones por shard muestreado, con como maximo dos shards de entrenamiento y dos de validacion cacheados en RAM. Los checkpoints se suben directamente desde memoria, sin escribir datasets ni checkpoints en el sistema de archivos del worker (el codigo Python, los paquetes y el notebook si pueden residir en disco). El autor senala que los snapshots completos del optimizador consumen una cantidad sustancial de RAM del host y de almacenamiento publico, y que la memoria de GPU por si sola no es suficiente. No se documenta uso de RLHF, DPO ni ninguna innovacion de decodificacion.

## Capacidades

- No se declaran capacidades de generacion, razonamiento, codigo, matematicas ni vision en la informacion disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues; los corpus publicados son en ingles.
- No se declara modo thinking ni ninguna capacidad especial.
- El repositorio contiene artefactos de entrenamiento (shards, indices, checkpoints, reportes), no una API de inferencia.

## Casos de uso

- Auditoria de pipelines de datos: los indices comprimidos conservan las URL de los documentos originales de FineWeb, lo que permite reconstruir la procedencia de cada muestra y verificar la deduplicacion por hash.
- Investigacion sobre empaquetado de tokens: el esquema uint16 little-endian con BOS=256 y EOS=257 sirve como referencia reproducible para experimentos de tokenizacion a nivel de byte.
- Estudio de mezclas de corpus: los porcentajes de mezcla declarados (medidos en bytes UTF-8 adquiridos) permiten analizar el efecto de combinar FineWeb-Edu, Cosmopedia, TinyStories y textos sinteticos de OpenStax.
- Reproduccion de entrenamiento en entornos con restricciones de red: la localidad determinista de shards (64 actualizaciones por shard) acota el trafico de red y facilita replicar el regimen en clusters con ancho de banda limitado.
- Analisis de robustez frente a perdida de workers: el diseno de checkpoints confirmados en almacenamiento publico permite estudiar estrategias de recuperacion tras fallos de nodo.
- Formacion y docencia: el repositorio documenta con transparencia las decisiones de filtrado y las limitaciones de la auditoria, lo que lo convierte en material didactico sobre buenas y malas practicas en curacion de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que no se declaran parametros ni arquitectura.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de entrenamiento: el autor indica que los snapshots completos del optimizador consumen RAM del host y almacenamiento publico considerables, y que la memoria de GPU por si sola no basta.
- Almacenamiento: el repositorio ocupa 966,5 GB, por lo que su descarga completa exige espacio en disco del mismo orden.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no permite identificar modelos comparables, ya que se desconocen parametros, contexto y rendimiento del modelo, y el repositorio es un conjunto de artefactos de entrenamiento mas que un modelo publicado para inferencia.

## Limitaciones y advertencias

- Ausencia total de especificaciones: no se declaran arquitectura, parametros, contexto ni idiomas, lo que impide evaluar el modelo tecnicamente.
- Los pesos heredados y los datos web publicos no estan garantizados libres de informacion personal, segun advierte el propio autor.
- El filtrado aplicado (credenciales, caracteres de control, tamano) no constituye una auditoria completa de PII, factualidad ni duplicados difusos.
- El modelo puede haber visto texto publico solapado antes de este experimento.
- Riesgo de alucinacion: no evaluado ni documentado.
- Sesgos conocidos: no documentados, aunque los corpus en ingles de web y textos sinteticos introducen sesgos de dominio y de idioma.
- Restricciones de licencia: la licencia "other" con `per-source-data-licenses` implica que el uso comercial depende de los terminos de cada corpus upstream (ODC-By, CDLA-Sharing-1.0, Apache-2.0); no hay relicenciamiento por parte del autor.
- No hay despliegue web ni aprobacion automatica de calidad habilitados, lo que sugiere que el autor no considera el modelo listo para produccion.
- Solo sobreviven los checkpoints publicos confirmados; el historial puede estar incompleto y el almacenamiento publico no es ilimitado.
- El repositorio tiene 0 descargas y 1 like, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iiidevv/nebula-raw-training
- Licencia del repositorio: https://huggingface.co/iiidevv/nebula-raw-training/blob/main/README.md#licenses
- FineWeb-Edu (sample-10BT, ODC-By): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9
- Cosmopedia v2 (smollm-corpus, ODC-By): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/tree/3ba9d605774198c5868892d7a8deda78031a781f
- TinyStories (CDLA-Sharing-1.0): https://huggingface.co/datasets/roneneldan/TinyStories/tree/f54c09fd23315a6f9c86f9dc80f725de7d8f9c64
- Cosmopedia OpenStax (Apache-2.0): https://huggingface.co/datasets/HuggingFaceTB/cosmopedia/tree/0ae6ec63f91742bd2d1eaef4f02232c55d719385
- Licencia ODC-By 1.0: https://opendatacommons.org/licenses/by/1-0/
- Licencia CDLA-Sharing-1.0: https://cdla.dev/sharing-1-0/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
