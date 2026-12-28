# einarolafsson/toxoplasma-pv-segmentation-cpsam-r5

## Resumen

Toxoplasma PV v2 es un modelo de segmentacion de imagenes ajustado a partir de Cellpose-SAM (cpsam_v2) para detectar vacuolas parasitoforas (PVs) de *Toxoplasma gondii* en imagenes de fluorescencia de celulas hospedadoras infectadas, con el parasito marcado mediante DsRed o una tincion anti-Toxoplasma. Lo desarrolla el autor de Hugging Face einarolafsson como parte de la libreria spaCR, un conjunto de herramientas para analisis de imagenes de microscopia.

El modelo corresponde a la ronda de entrenamiento 5 (pesos `cpsam_v2_toxo_r5`) del zoo de modelos de spaCR, con clave `toxoplasma_pv_v2`. Fue entrenado el 15 de septiembre de 2026 sobre 556 campos curados procedentes de cuatro cribados de laboratorio de PVs y recortes de figuras publicadas, incluidas 11 pocillos ancla. Se mantiene como version anterior para reproducir ejecuciones registradas, ya que el modelo por defecto para PVs en spaCR es `toxoplasma_pv_v4`.

Su relevancia es acotada pero concreta: ofrece un segmentador especializado y reproducible para un ensayo biologico especifico, con licencia MIT y pesos de 1,2 GB, integrado en un flujo de analisis de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (cpsam_v2), ajuste fino para segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos gestionados por la libreria spacr; el modelo base usa safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `cpsam_v2`, la version Cellpose-SAM publicada en el repositorio `mouseland/cellpose-sam`, un modelo de segmentacion de instancias basado en SAM adaptado al dominio de microscopia celular. Sobre esa base se realizo un ajuste fino (ronda 5, pesos `cpsam_v2_toxo_r5`) para la tarea concreta de segmentar vacuolas parasitoforas de *Toxoplasma gondii*.

El conjunto de entrenamiento consta de 556 campos curados provenientes de cuatro cribados de laboratorio de PVs y de recortes de figuras publicadas, con 11 pocillos ancla incluidos. Las mascaras estan curadas: se encontro un registro de finalizacion ("done") para 335 de los 556 campos. No se dispone de informacion sobre el numero de pasos de entrenamiento, la composicion exacta del dataset, la resolucion de entrada ni el uso de tecnicas como RLHF o DPO, que no aplican a un modelo de segmentacion.

## Capacidades

- Segmentacion de instancias de vacuolas parasitoforas de *Toxoplasma gondii* en imagenes de fluorescencia.
- Deteccion del parasito marcado con DsRed o con tincion anti-Toxoplasma.
- Integracion directa en la libreria spaCR mediante la clave de modelo `toxoplasma_pv_v2` (descarga y verificacion automatica de pesos en el primer uso).
- Reproducibilidad de ejecuciones registradas en versiones anteriores del flujo de spaCR.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, por tratarse de un modelo de vision especializado.

## Casos de uso

- Cribado de alto rendimiento de infectividad: el modelo segmenta PVs en placas de fluorescencia para cuantificar carga parasitaria por celula hospedadora en cientos de campos, sustituyendo el conteo manual.
- Reproduccion de experimentos previos: al ser la ronda 5 conservada para reproducir ejecuciones registradas, permite reejecutar pipelines de spaCR con los mismos pesos y obtener resultados comparables.
- Analisis de figuras publicadas: los recortes de figuras formaron parte del entrenamiento, por lo que puede emplearse para reanalizar imagenes de articulos con un segmentador adaptado a ese estilo de imagen.
- Validacion de ensayos con DsRed y tinciones anti-Toxoplasma: cubre ambos tipos de marcaje documentados en el entrenamiento.
- Control de calidad en laboratorio: comparar las segmentaciones del modelo con las mascaras curadas de los pocillos ancla para detectar derivas en la preparacion de muestras.
- Punto de partida para ajustes finos: con licencia MIT y una base Cellpose-SAM, puede reentrenarse sobre nuevos cribados manteniendo la interfaz de spaCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye imagenes de tarjetas con puntuaciones frente al modelo de referencia ("Page 1: scores against the stock model") y datos de entrenamiento ("Page 2: training facts"), pero los valores numericos no estan disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 1,2 GB, lo que da una cota superior del peso de los artefactos, pero no se detalla el consumo de inferencia.
- GPU recomendadas: no disponibles; al derivar de Cellpose-SAM con backbone SAM, es esperable que requiera GPU con al menos varios GB de VRAM, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: libreria `spacr` (carga los pesos mediante `pathogen_model_name = toxoplasma_pv_v2`); no se documentan otros backends como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Toxoplasma PV v2 (`cpsam_v2_toxo_r5`) | Ajuste fino de Cellpose-SAM | Segmentacion de PVs de *T. gondii* | MIT | Hugging Face y zoo de spaCR |
| Cellpose-SAM (`cpsam_v2`) | Modelo base de segmentacion celular | Segmentacion generica de celulas | no disponible en la informacion | Hugging Face (`mouseland/cellpose-sam`) |
| Toxoplasma PV v4 (`toxoplasma_pv_v4`) | Version posterior del mismo flujo | Segmentacion de PVs de *T. gondii* | no disponible | Modelo por defecto en spaCR |

No se dispone de datos de rendimiento comparativo entre estas versiones en la informacion proporcionada.

## Limitaciones y advertencias

- Version obsoleta: la model card indica explicitamente que es una version anterior conservada solo para reproducir ejecuciones registradas; el modelo por defecto actual es `toxoplasma_pv_v4`.
- Dominio muy restringido: solo segmenta PVs de *T. gondii* en imagenes de fluorescencia con DsRed o tincion anti-Toxoplasma; no es un segmentador general.
- Cobertura del entrenamiento limitada: 556 campos y mascaras curadas solo en 335 casos; el rendimiento fuera de la distribucion de esos cribados y figuras no esta caracterizado.
- Riesgo de alucinacion de instancias: como todo segmentador, puede generar mascaras espurias o fusionar PVs proximos; no hay metricas publicadas en el texto que cuantifiquen este riesgo.
- Sin datos de sesgo, idiomas ni cuantizacion disponibles.
- Licencia MIT: permite uso comercial y modificacion, pero no se ha verificado el cumplimiento de licencias de terceros asociadas al modelo base `cpsam_v2`, cuyo termino no aparece en la informacion.
- Para produccion: fijar la version de spaCR y los pesos exactos, ya que las claves del zoo pueden apuntar a versiones mas recientes.

## Enlaces

- Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-pv-segmentation-cpsam-r5
- Modelo base Cellpose-SAM: https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam_v2
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
