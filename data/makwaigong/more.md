# MakWaiGong/MoRE

## Resumen

MoRE (MHC-peptide binding pRediction Engine) es un framework de aprendizaje profundo orientado a la prediccion de interacciones de union entre peptidos y moleculas MHC. Lo desarrolla el autor MakWaiGong y se distribuye a traves de Hugging Face. A diferencia de un modelo de lenguaje generativo, se trata de un conjunto de modelos especializados en inmunoinformatica, con cuatro modulos diferenciados: prediccion de actividad de union MHC de clase I y clase II (PPI-activity), prediccion de sitios de union MHC-peptido basada en ESM-2 (PPI-site), prediccion de union pHLA y prediccion de union pMHC-TCR.

El repositorio tiene un tamano de 46,1 GB y combina codigo fuente, conjuntos de datos en CSV y pesos entrenados en formato PyTorch (.pth). Los modelos del modulo PPI-site son los mas pesados, con ficheros individuales de entre 10,60 y 10,79 GB, divididos en fragmentos para respetar el limite de 5 GB por fichero de Hugging Face. El resto de modulos contienen modelos mucho mas ligeros, de aproximadamente 131-132 MB cada uno.

La relevancia de MoRE radica en su enfoque multietapa sobre el problema de la presentacion antigenica: desde la prediccion de union peptido-MHC hasta la interaccion con el receptor de celulas T, pasando por la localizacion de sitios de union. Esto lo hace util para investigacion en inmunologia computacional, diseno de vacunas y estudio de respuestas inmunitarias mediadas por linfocitos T.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales profundas; modulo PPI-site basado en ESM-2 (protein language model) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de contexto conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias biologicas, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pth); repositorio etiquetado con safetensors |
| Tamano del repositorio | 46,1 GB |
| Modulos incluidos | PPI-activity, PPI-site, pHLA, pMHC-TCR |
| Tamano de ficheros PPI-site | 10,60-10,79 GB por modelo (fragmentados en 3 partes) |
| Tamano de ficheros PPI-activity/pHLA/pMHC-TCR | 131-132 MB por modelo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los modelos de PPI-activity, pHLA y pMHC-TCR. El modulo PPI-site se describe explicitamente como basado en ESM-2, un modelo de lenguaje de proteinas preentrenado, sobre el que se anaden cabezas de prediccion para la localizacion de sitios de union. El repositorio incluye variantes comparativas de este modulo: `more` (con pesos preentrenados y ajustados), `esm_plain` (ESM-2 plano) y `linear` (modelo lineal), lo que sugiere un diseno experimental para evaluar la contribucion del preentrenamiento y de la arquitectura frente a una linea base lineal.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion exacta de los datasets, ni si se emplearon tecnicas de ajuste como RLHF o DPO. Los conjuntos de datos se distribuyen como ficheros CSV dentro de cada modulo, incluido un fichero `tcr.csv` de 728 MB en pMHC-TCR. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, que no aplican al caso de uso de prediccion de union.

## Capacidades

- Prediccion de actividad de union entre peptidos y MHC de clase I y clase II (modulo PPI-activity).
- Prediccion de sitios de union MHC-peptido mediante modelos basados en ESM-2 (modulo PPI-site), con variantes `more`, `esm_plain` y `linear`.
- Prediccion de union pHLA (peptido-HLA).
- Prediccion de union pMHC-TCR, es decir, interaccion entre el complejo peptido-MHC y el receptor de celulas T.
- Procesamiento de secuencias biologicas (aminoacidos) en lugar de texto en lenguaje natural.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No se documentan capacidades multilingues; el modelo opera sobre secuencias de proteinas.

## Casos de uso

- Prediccion de presentacion antigenica en investigacion de vacunas: dado un conjunto de peptidos candidatos y alelos MHC, el modulo PPI-activity permite priorizar que peptidos tienen mayor probabilidad de unirse y ser presentados, reduciendo el espacio de busqueda experimental.
- Identificacion de epítopos para inmunoterapia: el modulo PPI-site, basado en ESM-2, localiza los residuos del peptido implicados en la union, lo que ayuda a disenar variantes con mayor afinidad.
- Analisis de reactividad de celulas T: el modulo pMHC-TCR permite evaluar si un complejo peptido-MHC concreto puede ser reconocido por un TCR dado, util en el estudio de respuestas inmunitarias especificas y en el diseno de terapias celulares.
- Filtrado previo en pipelines de neoantigenos: combinando pHLA y PPI-activity se puede construir un flujo de priorizacion de mutaciones tumorales candidatas a generar neoantigenos inmunogenicos.
- Comparacion de arquitecturas en inmunoinformatica: las variantes `more`, `esm_plain` y `linear` del modulo PPI-site permiten reproducir experimentos de ablation sobre el valor del preentrenamiento con ESM-2 frente a modelos lineales.
- Reproduccion de experimentos academicos: el repositorio incluye codigo, datos y pesos, lo que facilita replicar los resultados y adaptar los modelos a nuevos conjuntos de datos de union MHC-peptido.
- Analisis de repertorios TCR: con el fichero `tcr.csv` y el modulo pMHC-TCR se pueden explorar patrones de especificidad en repertorios de receptores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los modelos de PPI-activity, pHLA y pMHC-TCR (131-132 MB cada uno) son ligeros y pueden ejecutarse en CPU o en GPUs de consumo con poca VRAM (por ejemplo, RTX 3060 o superiores).
- Los modelos de PPI-site (10,60-10,79 GB por fichero) requieren almacenamiento suficiente para los fragmentos y el fichero reensamblado; para inferencia se recomienda una GPU con al menos 16-24 GB de VRAM, como RTX 4090, A100 o H100, dependiendo del tamano real del modelo y del batch.
- La descarga completa del repositorio ocupa 46,1 GB; conviene descargar solo los modulos necesarios mediante `hf download` con patrones `--include`/`--exclude`.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al tratarse de pesos PyTorch, el despliegue se realiza mediante el codigo fuente incluido y PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoRE | Framework de prediccion MHC-peptido (varios modulos, ESM-2 en PPI-site) | no disponible | no aplica | no disponible | Hugging Face, 46,1 GB |
| NetMHCpan / NetMHCIIpan | Predictores clasicos de union MHC-peptido | no disponible | no aplica | licencia academica | Distribucion academica |
| MHCflurry | Predictor open source de presentacion antigenica | no disponible | no aplica | open source (BSD) | GitHub |
| BigMHC | Modelo profundo de presentacion antigenica | no disponible | no aplica | no disponible | GitHub |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de cualquier uso en produccion.
- No se documentan sesgos conocidos, pero al entrenarse sobre datasets biologicos concretos puede heredar sesgos de cobertura de alelos MHC, poblaciones o tipos de peptidos.
- Riesgo de falsos positivos y falsos negativos en la prediccion de union; los resultados deben validarse experimentalmente y no deben usarse como unica evidencia.
- No se documentan limitaciones de longitud de secuencia ni de idioma; el modelo no procesa lenguaje natural.
- La model card no incluye detalles de entrenamiento, validacion ni metricas, lo que dificulta evaluar su robustez y generalizacion.
- Los ficheros grandes estan fragmentados y deben reensamblarse manualmente con `cat` o con el script `scripts/merge_chunks.sh`; un reensamblado incorrecto puede corromper los pesos.
- El repositorio mezcla codigo, datos y pesos; conviene revisar el codigo antes de ejecutarlo y descargar solo lo necesario para evitar consumir 46,1 GB de almacenamiento.
- No hay evidencia de mantenimiento activo ni de soporte de la comunidad (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MakWaiGong/MoRE
- Repositorio GitHub citado en la model card: https://github.com/MakWaiGong/MoRE
- Documentacion de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub
