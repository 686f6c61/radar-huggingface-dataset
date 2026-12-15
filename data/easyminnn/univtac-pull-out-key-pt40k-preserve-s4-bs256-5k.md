# easyminnn/univtac-pull-out-key-pt40k-preserve-s4-bs256-5k

## Resumen

`univtac-pull-out-key-pt40k-preserve-s4-bs256-5k` es un checkpoint de pesos finales (EMA) de una política entrenada dentro del framework `cosmos-framework` (repositorio del autor `jiminlx`, rama `alin-dev`). Por la nomenclatura y el contexto del path interno (`cosmos3-tactile-wam/univtac/...`), se trata de un modelo de tipo "world action model" (WAM) con entrada táctil, orientado a la tarea concreta de "pull out key" (extraer una llave) en un entorno de manipulación robótica, entrenado con el dataset `univtac` y en el paso de optimización 5000 (iteración `iter_000005000`).

El repositorio pesa 32,0 GB y contiene únicamente los pesos de la política en formato `bf16` y `torch DCP` (distributed checkpoint), sin estado del optimizador, lo que indica que está pensado para inferencia o para reanudar evaluación, no para continuar el entrenamiento desde el optimizador. El nombre codifica hiperparámetros del run: `pt40k` (probablemente preentrenamiento sobre 40k pasos o 40k muestras), `preserve-s4` (posible esquema de preservación de capas o de estado con stride 4), `bs256` (batch size 256) y `5k` (5000 iteraciones).

No hay información pública sobre arquitectura interna, número de parámetros, contexto, licencia ni idiomas; la model card se limita a trazar la procedencia del checkpoint y el comando de lanzamiento. Es relevante ahora únicamente para quien reproduzca el pipeline de `cosmos-framework` en robótica táctil, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el path interno sugiere un world action model táctil `cosmos3-tactile-wam`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (modelo de política robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | torch DCP (distributed checkpoint), precisión bf16; sin estado del optimizador |
| Tamano del repositorio | 32,0 GB |
| Checkpoint | `iter_000005000/model` (pesos EMA finales, escritos por `FinalEMAWeights`) |
| Framework de entrenamiento | `cosmos-framework` @ commit `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura más allá de identificar el checkpoint como "final EMA policy weights". El path de origen (`cosmos3-tactile-wam/univtac/univtac_pull_out_key_pt40k_preserve_s4_bs256_5k`) apunta a un modelo de política condicionada por observaciones táctiles dentro de la familia Cosmos 3, con entrenamiento sobre el dataset `univtac` y la tarea `pull_out_key`. Los pesos publicados son medias móviles exponenciales (EMA) de la política al final de 5000 iteraciones, con batch size 256, lo que sugiere un ajuste fino o continuación de un preentrenamiento de 40k pasos (`pt40k`).

No se dispone de información sobre el número de tokens o episodios de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco probable en un modelo de política robótica) ni innovaciones técnicas concretas. El repositorio incluye referencias a `config.yaml` y `launch_info.yaml` en el directorio de origen, pero esos ficheros no están descritos en la información disponible.

## Capacidades

- Generación de acciones de política para manipulación robótica en la tarea `pull_out_key`, condicionada por observaciones táctiles (`tactile-wam`).
- Integración con el framework `cosmos-framework` para carga de checkpoints DCP en bf16.
- No hay evidencia de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.
- No se documenta modo de pensamiento, audio ni otras modalidades distintas de la táctil.

## Casos de uso

- Evaluación de políticas táctiles en simulación: cargar `iter_000005000/model` en `cosmos-framework` para medir la tasa de éxito de la tarea `pull_out_key` sobre el benchmark `univtac` y comparar contra checkpoints intermedios.
- Reproducción de experimentos: el commit exacto (`b903e790...`) y los hiperparámetros codificados en el nombre (`pt40k`, `preserve-s4`, `bs256`, `5k`) permiten reconstruir el run y verificar resultados de ablación.
- Punto de partida para ajuste fino: al ser pesos EMA sin optimizador, sirven como inicialización limpia para nuevas tareas táctiles en el mismo framework.
- Despliegue en brazos robóticos con sensor táctil: la política puede ejecutarse en inferencia sobre observaciones táctiles para la maniobra de extracción de llave, siempre que el entorno coincida con el de entrenamiento.
- Generación de datos sintéticos en un world action model: si el checkpoint forma parte de un WAM, puede usarse para rodar episodios y ampliar el dataset de entrenamiento.
- Análisis de robustez táctil: comparar el comportamiento del EMA final frente a checkpoints sin EMA para estudiar la estabilidad de la política en contacto físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 32,0 GB en bf16, por lo que la inferencia requiere al menos ese orden de magnitud de memoria si se carga completo en GPU; no se especifica si hay sharding o paralelismo.
- GPU recomendadas: no disponible. Por tamaño de checkpoint, encajan GPUs de datacenter (A100 80 GB, H100 80 GB) o configuraciones multi-GPU; no hay confirmación del autor.
- GPU de consumo: no confirmado; 32 GB en bf16 no cabe en RTX 4090 (24 GB) sin cuantización o sharding, y no se documentan métodos de cuantización.
- Opciones de despliegue: carga mediante `cosmos-framework` (formato torch DCP). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia (`cosmos3-tactile-wam`) ni checkpoints alternativos del mismo autor para la tarea `pull_out_key`.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor o al repositorio `cosmos-framework`.
- Modelo de política específico para una única tarea (`pull_out_key`) y un único dataset (`univtac`); no es un modelo de propósito general y no debe evaluarse como tal.
- Pesos EMA sin estado del optimizador: no aptos para reanudar entrenamiento de forma directa.
- Dependencia estricta del commit `b903e790b5e76ecc11e06003b60994137860e930` de `cosmos-framework` (rama `alin-dev`); cambios posteriores en el código pueden romper la carga.
- Sin documentación de sesgos, alucinación, contexto o idiomas: no aplica en el sentido habitual, pero tampoco hay garantías de robustez fuera de la distribución de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes de terceros.
- El tamaño de 32 GB y la ausencia de cuantizaciones publicadas limitan el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-pull-out-key-pt40k-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
