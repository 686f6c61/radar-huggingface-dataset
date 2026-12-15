# broken-ice/synthetic-image-forensics

## Resumen

ForenRoute es un modelo multimodal desarrollado por el usuario broken-ice, publicado en Hugging Face bajo el identificador `broken-ice/synthetic-image-forensics` (aunque la model card lo denomina internamente ForenRoute). Su tarea principal es la forense de imagenes: predice si una imagen es real o sintetica (generada por IA) y, cuando la clasifica como sintetica, describe los artefactos visibles y los localiza mediante una mascara binaria a nivel de pixel.

El modelo combina un backbone de vision-lenguaje con un modulo de segmentacion para producir simultaneamente una prediccion de clase, una explicacion textual en ingles y una mascara de artefactos. Segun los metadatos del Hub, los pesos suman aproximadamente 7.756 millones de parametros y el repositorio ocupa 35,3 GB, lo que indica un modelo de gran tamano con pesos en formato safetensors. La model card indica que en la primera ejecucion se descarga tambien el modelo CLIP ViT-L/14 a 336 px de OpenAI, lo que sugiere que CLIP forma parte del pipeline de inferencia.

Su relevancia actual radica en la creciente necesidad de detectar y auditar contenido visual generado por IA en contextos de desinformacion, verificacion de medios y moderacion de plataformas. A diferencia de clasificadores binarios simples, ForenRoute aporta explicabilidad (descripcion de artefactos) y localizacion espacial (mascara), lo que facilita la revision humana y el analisis forense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (vision-lenguaje) con modulo de segmentacion; backbone no detallado, dependiente de CLIP ViT-L/14 a 336 px |
| Parametros totales | 7.756.553.795 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible en los metadatos del Hub; la model card remite a los archivos LICENSE y NOTICE del repositorio |
| Formato de pesos | safetensors (pesos fragmentados en shards) |
| Tamano del repositorio | 35,3 GB |
| Dataset de entrenamiento | broken-ice/ForenRoute-Data (in-domain) |
| Dependencia externa | openai/clip-vit-large-patch14-336 |

## Arquitectura y entrenamiento

ForenRoute es un modelo multimodal orientado a la forense de imagenes sinteticas. La model card no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal que predice la clase (real o sintetica), genera una descripcion textual de los artefactos visibles y produce una mascara binaria a nivel de pixel. El pipeline de inferencia depende de CLIP ViT-L/14 a 336 px de OpenAI, que se descarga en la primera ejecucion y se cachea para permitir ejecucion offline con `--local-files-only`.

El entrenamiento se realizo sobre el dataset in-domain `broken-ice/ForenRoute-Data`. No se proporcionan en la informacion disponible el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de ajuste. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card remite a la documentacion del repositorio de GitHub (seccion de resultados y guias de evaluacion) para detalles adicionales sobre deteccion in-domain y localizacion/explicacion de artefactos.

## Capacidades

- Clasificacion binaria de imagenes: predice si una imagen es real o sintetica.
- Explicabilidad textual: para imagenes clasificadas como sinteticas, describe los artefactos visibles en ingles.
- Localizacion a nivel de pixel: genera una mascara binaria que marca las regiones con artefactos.
- Procesamiento multimodal: combina entrada de imagen con salida textual y espacial.
- Inferencia offline: una vez cacheados el modelo y CLIP ViT-L/14, permite ejecucion sin conexion mediante `--local-files-only`.
- Seleccion de revision: soporta `--revision` para fijar una revision concreta del Hub y `--model` para directorios locales.
- Salida estructurada: el script de inferencia guarda la clase predicha, la explicacion y la ruta de la mascara en `predictions.jsonl`, y las mascaras binarias en el directorio `masks/`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun los metadatos.
- Capacidades especiales adicionales (vision, audio, thinking mode): vision si; audio y thinking mode no disponibles.

## Casos de uso

- Verificacion de medios en redaccion: un periodista puede pasar una imagen sospechosa por ForenRoute para obtener una clasificacion real/sintetica, una descripcion de los artefactos detectados y una mascara que senale las regiones sospechosas, lo que acelera la revision editorial antes de publicar.
- Moderacion de contenido en plataformas: el modelo puede integrarse en un pipeline de subida de imagenes para marcar automaticamente contenido generado por IA y priorizar la revision humana gracias a la mascara de localizacion.
- Analisis forense digital: peritos pueden usar la mascara binaria como punto de partida para inspeccionar visualmente artefactos concretos (bordes, texturas, incoherencias) en un informe pericial.
- Auditoria de campanas de desinformacion: al procesar lotes de imagenes, la salida estructurada en `predictions.jsonl` permite agregar estadisticas sobre proporciones de imagenes sinteticas y patrones de artefactos en un conjunto de medios.
- Investigacion academica en deteccion de deepfakes e imagenes generadas: el modelo y su dataset in-domain (`broken-ice/ForenRoute-Data`) sirven como linea base reproducible para comparar metodos de deteccion y localizacion.
- Sistemas de confianza y seguridad en marketplaces: para detectar imagenes de producto generadas por IA que no corresponden a articulos reales, usando la clasificacion y la explicacion textual como senal de alerta.
- Etiquetado asistido de datasets: la descripcion de artefactos y la mascara pueden usarse para preanotar conjuntos de imagenes sinteticas y acelerar la creacion de datasets de entrenamiento para otros detectores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de resultados del repositorio de GitHub (`https://github.com/brokeniceice/ForenRoute#results`) y a las guias de evaluacion in-domain y de localizacion/explicacion, pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 7.756 millones de parametros en safetensors, la inferencia en precision completa (fp32) requeriria del orden de 31 GB solo para pesos, mas overhead de activaciones y del modelo CLIP ViT-L/14 adicional; en fp16/bf16 se situaria alrededor de 15-16 GB para pesos, sin contar CLIP ni activaciones. Estas cifras son estimaciones basadas en el numero de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, serian necesarias GPU de gama alta (A100, H100, o RTX 4090 en cuantizacion) para inferencia comoda, pero el autor no publica requisitos.
- Cabe en consumer GPU: no disponible de forma confirmada; con cuantizacion agresiva podria ser viable en GPUs de 24 GB como la RTX 4090, pero no hay datos oficiales.
- Opciones de despliegue: el autor proporciona un script de inferencia (`scripts/infer.py`) con soporte para `--model`, `--revision` y `--local-files-only`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria. Como referencia cualitativa, la tarea de deteccion de imagenes sinteticas cuenta con clasificadores especializados y detectores forenses, pero no se incluyen en los datos disponibles cifras de parametros, contexto, rendimiento ni licencia de esos modelos para comparar de forma rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| broken-ice/synthetic-image-forensics (ForenRoute) | 7.756 M | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta sesgos en la model card.
- Riesgo de alucinacion: el modelo genera descripciones textuales de artefactos en ingles, por lo que puede producir explicaciones plausibles pero incorrectas; conviene validar la descripcion contra la mascara y la inspeccion visual.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; las explicaciones y la documentacion estan en ingles.
- Restricciones de licencia para uso comercial: la licencia no aparece en los metadatos del Hub; la model card remite a los archivos LICENSE y NOTICE del repositorio, que deben revisarse antes de cualquier uso comercial.
- Dependencia externa: el pipeline descarga CLIP ViT-L/14 a 336 px de OpenAI, lo que anade una dependencia de licencia y de descarga adicional.
- Tamano del repositorio: 35,3 GB, lo que implica requisitos significativos de almacenamiento y ancho de banda para la descarga inicial.
- Uso en produccion: no se documentan latencias, throughput ni requisitos de hardware, por lo que el despliegue en produccion requerira benchmarking propio.
- Madurez del proyecto: el modelo tiene 44 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado en el Hub; conviene tratarlo como un proyecto de investigacion en fase temprana.
- Evaluacion: no se publican cifras de benchmarks en la informacion disponible; las metricas deben obtenerse del repositorio de GitHub y de las guias de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/broken-ice/synthetic-image-forensics
- Repositorio de codigo e instalacion: https://github.com/brokeniceice/ForenRoute
- Dataset in-domain: https://huggingface.co/datasets/broken-ice/ForenRoute-Data
- Resultados: https://github.com/brokeniceice/ForenRoute#results
- Guia de evaluacion (localizacion y explicacion): https://github.com/brokeniceice/ForenRoute/blob/main/docs/evaluation.md
- Dependencia CLIP ViT-L/14 a 336 px: https://huggingface.co/openai/clip-vit-large-patch14-336
