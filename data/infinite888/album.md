# Infinite888/ALBUM

## Resumen

ALBUM (Asset Localization By Unified Matching) es un modelo de vision por computador para reconstruccion de escenas 3D desarrollado por Infinite888. A partir de multiples imagenes RGB sin poses de camara (unposed multi-view) y de indicaciones puntuales (point prompts) sobre los objetos, el modelo recupera el asset 3D exacto de una biblioteca de candidatos configurable y estima su layout 3D de 7 grados de libertad (traslacion, escala uniforme y orientacion 3D) en un unico pase feed-forward.

El modelo resuelve un problema clasico de la reconstruccion de escenas: sustituir la generacion de geometria desde cero por la recuperacion de assets reales preexistentes y su alineacion precisa en la escena. Es relevante porque unifica en una sola red la recuperacion del asset y la estimacion del layout, evitando pipelines multi-etapa con optimizacion por objeto. El checkpoint publicado es `album.pt`, que soporta tanto point prompts en la vista ancla como en vistas arbitrarias.

No se dispone de informacion publica sobre el numero de parametros, la arquitectura interna concreta ni los datos de entrenamiento mas alla de la referencia a un dataset propio marcado como "Coming Soon".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red feed-forward de coincidencia de assets y estimacion de layout 7DoF; framework PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre conjuntos de imagenes multi-vista) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision 3D, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`album.pt`) |

## Arquitectura y entrenamiento

La model card describe ALBUM como un modelo unificado que, dada una coleccion de imagenes RGB multi-vista sin poses conocidas y point prompts sobre los objetos de interes, realiza dos tareas conjuntamente: recuperacion del asset 3D desde una biblioteca de candidatos configurable y estimacion del layout 7DoF (traslacion, escala uniforme y orientacion 3D) en un unico pase feed-forward. El checkpoint `album.pt` unifica ambas capacidades y admite point prompts tanto en la vista ancla como en vistas arbitrarias.

No se han publicado en la informacion disponible detalles sobre el backbone concreto, el numero de capas, la funcion de perdida, el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste posteriores como RLHF o DPO (poco habituales en este tipo de modelos). El dataset asociado, `Infinite888/ALBUM-Dataset`, aparece referenciado como "Coming Soon".

## Capacidades

- Reconstruccion de escenas 3D a partir de multiples imagenes RGB sin poses de camara.
- Recuperacion de assets 3D exactos desde una biblioteca de candidatos configurable.
- Estimacion de layout 3D con 7 grados de libertad: traslacion, escala uniforme y orientacion 3D.
- Inferencia en un unico pase feed-forward (sin optimizacion iterativa por objeto).
- Soporte de point prompts en la vista ancla y en vistas arbitrarias.
- Procesamiento multi-vista (conjuntos de imagenes).
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Digitalizacion de interiores: a partir de fotos tomadas desde varios angulos sin calibracion de camara, ALBUM recupera los muebles y objetos de una biblioteca de assets y estima su posicion, escala y orientacion para reconstruir la habitacion en un motor 3D.
- Poblado automatico de escenas virtuales: en produccion de videojuegos o simuladores, el modelo permite sustituir objetos generados por assets reales de catalogo y colocarlos con layout 7DoF coherente en la escena.
- E-commerce y realidad aumentada: dado un conjunto de fotos de un producto y un point prompt, se recupera el asset 3D correspondiente del catalogo y se estima su pose para previsualizacion AR.
- Robtica y manipulacion: estimar la pose 3D de objetos conocidos en el entorno del robot a partir de imagenes multi-vista, usando una biblioteca de assets predefinida.
- Reconstruccion de patrimonio o escenarios reales: recuperar modelos 3D de elementos arquitectonicos o mobiliario desde fotografias y alinearlos en una escena coherente.
- Automatizacion de pipelines de vision 3D: integrar el checkpoint `album.pt` mediante el script `scripts/infer.py` del repositorio oficial para procesar lotes de escenas con una configuracion YAML dada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el numero de parametros ni el tamano del checkpoint).
- GPU recomendadas: no disponible; el ejemplo de uso del repositorio invoca CUDA (`CUDA_VISIBLE_DEVICES=0`), por lo que se asume ejecucion en GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia standalone mediante el script `scripts/infer.py` del repositorio oficial con el checkpoint `album.pt` y un fichero de configuracion (`configs/album_train.yaml`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia cualitativa, la tarea de recuperacion de assets 3D y estimacion de pose 6DoF/7DoF desde imagenes multi-vista se aborda habitualmente con pipelines de correspondencia de caracteristicas mas optimizacion de pose (por ejemplo, enfoques tipo FoundationPose o pipelines de registro de nubes de puntos), pero no se dispone de cifras de comparacion con ALBUM.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALBUM | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (`Infinite888/ALBUM`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado detalles sobre sesgos, dominio de entrenamiento ni robustez fuera de la distribucion del dataset propio.
- Riesgo de alucinacion o recuperacion incorrecta de assets: al elegir de una biblioteca de candidatos, un prompt ambiguo o vistas insuficientes pueden producir una recuperacion erronea; no se dispone de metricas publicadas de precision.
- Dependencia de la biblioteca de candidatos: la calidad del resultado esta acotada por los assets disponibles en la biblioteca configurable.
- No es un modelo linguistico: no soporta idiomas, generacion de texto ni tool calling.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar los terminos del dataset asociado cuando se publique.
- El dataset `ALBUM-Dataset` esta marcado como "Coming Soon", por lo que la reproducibilidad del entrenamiento no esta garantizada en el momento de redactar esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recien publicado y sin validacion comunitaria.
- No se especifican requisitos de VRAM ni latencias, por lo que el despliegue en produccion requiere medir el consumo real del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Infinite888/ALBUM
- Project Page: https://gaohchen.github.io/ALBUM/
- Dataset (Coming Soon): https://huggingface.co/datasets/Infinite888/ALBUM-Dataset
