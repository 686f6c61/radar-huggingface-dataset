# medarc/spectra-openmidnight-merged

## Resumen

OpenMidnight-1.0-SPECTRA es un modelo de extraccion de caracteristicas visuales especializado en histopatologia, desarrollado por MedARC en colaboracion con Sophont. Se obtiene adaptando el modelo base OpenMidnight (SophontAI/OpenMidnight) mediante SPECTRA, un procedimiento de entrenamiento contrastivo sobre teselas de imagen PLISM registradas, que alinea las representaciones del mismo tejido a traves de distintos escaneres y tinciones. Las actualizaciones aprendidas se fusionan en los pesos completos del modelo, de modo que el checkpoint distribuido es autosuficiente: no requiere adaptadores, checkpoint base separado ni acceso a un cluster.

El modelo transforma teselas RGB de histologia en embeddings de 1.534 dimensiones (token CLS) pensados para analisis downstream, como clasificacion de tejido, recuperacion por similitud o segmentacion. Es un modelo de vision puro, no generativo, con 1.134.774.272 parametros y una ventana de entrada de 224 x 224 pixeles.

Es relevante para el ecosistema open source de patologia computacional porque ofrece pesos completos bajo licencia Apache 2.0 y una integracion directa con timm (version 1.0.30 o superior), lo que simplifica su uso en pipelines de investigacion. No obstante, el propio autor lo marca como version legacy: recomienda OpenMidnight-1.1-SPECTRA para usos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (timm), extraccion de caracteristicas por token CLS |
| Parametros totales | 1.134.774.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 224 x 224 pixeles |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | no aplica (modelo de vision); la model card declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria timm) |
| Dimension del embedding | 1.534 |
| Preprocesado | redimension completa a 224 x 224, `crop_pct=1.0`, `crop_mode="squash"`, interpolacion bicubica, normalizacion ImageNet |
| Modelo base | SophontAI/OpenMidnight (finetune) |
| Tamano del repo | 13,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de vision cargado mediante timm, con un token CLS cuyo estado final constituye el embedding de 1.534 dimensiones. El preprocesado redimensiona la imagen completa a 224 x 224 sin recorte de tejido: para teselas cuadradas se conserva la relacion de aspecto y las rectangulares se estiran. El recorte central que genera timm es una operacion nula porque la imagen ya llega a 224 x 224. La normalizacion empleada es la de ImageNet, almacenada en `config.json`.

El entrenamiento parte del checkpoint OpenMidnight y aplica SPECTRA: un objetivo contrastivo sobre teselas de imagen PLISM registradas, que fuerza a que las representaciones del mismo tejido coincidan entre escaneres y tinciones distintos. Las actualizaciones resultantes se fusionan en los pesos completos, por lo que el modelo final no depende de un adaptador externo. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas adicionales de alineacion; el paper asociado figura como pendiente de publicacion.

Una innovacion practica relevante es la correccion del preprocesado respecto a configuraciones anteriores: con `crop_pct=0.875` solo se conservaban los 224 x 224 pixeles centrales de una tesela de 256 x 256, lo que desalineaba imagen y mascara en tareas de segmentacion. La version actual usa `crop_pct=1.0` y exige recalcular los embeddings en cache y reentrenar el decodificador de segmentacion para obtener evaluaciones correctas.

## Capacidades

- Extraccion de caracteristicas de imagenes histopatologicas: convierte teselas RGB en embeddings de 1.534 dimensiones.
- Alineacion entre dominios: representaciones robustas a cambios de escaner y de tincion gracias al entrenamiento contrastivo SPECTRA.
- Recuperacion por similitud: los embeddings permiten busqueda de teselas o casos histologicamente similares.
- Clasificacion downstream: sirve como extractor congelado para clasificadores de tejido o subtipo tumoral.
- Segmentacion downstream: los tokens de parche (`tokens[:, model.num_prefix_tokens:]`) pueden alimentar un decodificador, excluyendo CLS y tokens de registro.
- Inferencia en CPU o GPU mediante timm, con un unico checkpoint sin dependencias externas.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de vision.

## Casos de uso

- Recuperacion de casos similares en archivos de patologia: indexar los embeddings de todas las teselas de un archivo y usar busqueda vectorial para localizar tejido morfologicamente parecido a una consulta, aprovechando la invariancia a escaner y tincion que aporta SPECTRA.
- Clasificacion de subtipos tumorales: congelar el extractor y entrenar una cabeza lineal o un modelo ligero sobre los embeddings de 1.534 dimensiones, reduciendo el coste frente a entrenar un modelo de vision desde cero.
- Control de calidad de digitalizacion: comparar embeddings de la misma muestra capturada en distintos escaneres para detectar desviaciones de color o artefactos, ya que el objetivo contrastivo alinea esas representaciones.
- Preprocesado para segmentacion de tejido: extraer tokens de parche y alimentar un decodificador tipo THUNDER, interpolando los logits a la resolucion de la mascara original y usando interpolacion por vecino mas cercano si se redimensionan etiquetas discretas.
- Analisis de cohorts de investigacion: generar embeddings de forma masiva con un pipeline timm reproducible y almacenarlos para estudios de asociacion morfologia-genomica.
- Prototipado rapido en CPU: al no requerir cluster ni checkpoint base, permite validar pipelines de extraccion en una maquina sin GPU antes de escalar a produccion.
- Integracion en herramientas de anotacion: sugerir regiones similares a las ya etiquetadas por un patologo mediante busqueda en el espacio de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion, clasificacion ni segmentacion, y el paper figura como pendiente de publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,3 GB solo para pesos; en FP32, unos 4,5 GB. Con activaciones y lotes pequenos, entre 4 y 6 GB en FP16 es un margen razonable.
- GPU recomendadas: cualquier GPU con 8 GB o mas, como RTX 3070, RTX 4060 Ti o superiores; A100 y H100 para procesamiento masivo por lotes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas, incluidas RTX 3060 de 12 GB.
- Despliegue: timm con `hf-hub:medarc/spectra-openmidnight-merged` (o el identificador indicado en la model card), PyTorch, safetensors y huggingface_hub. Al ser un modelo de extraccion de caracteristicas, no encaja en servidores de generacion como vLLM o TGI; para CPU puede exportarse a ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Embedding | Licencia | Enfoque |
|---|---|---|---|---|---|
| OpenMidnight-1.0-SPECTRA | 1.134 M | 224 x 224 | 1.534 | Apache 2.0 | Histopatologia, alineacion multi-escaner y multi-tincion |
| OpenMidnight-1.1-SPECTRA | no disponible | no disponible | no disponible | no disponible | Version recomendada por el autor, sucesora de la 1.0 |
| SophontAI/OpenMidnight (base) | no disponible | no disponible | no disponible | no disponible | Modelo base sin adaptacion SPECTRA |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Version legacy: el autor recomienda OpenMidnight-1.1-SPECTRA para usos nuevos; la 1.0 se mantiene por compatibilidad.
- Modelo de extraccion de teselas: no produce predicciones a nivel de lamina por si mismo; requiere un modelo downstream.
- Preprocesado critico: configuraciones antiguas con `crop_pct=0.875` desalinean imagen y mascara en segmentacion; es obligatorio recargar la configuracion actual, recalcular embeddings en cache y reentrenar el decodificador.
- Redimensionado con estiramiento en imagenes rectangulares, lo que puede distorsionar morfologia en teselas no cuadradas.
- Riesgo de sesgo por dominio: aunque SPECTRA busca invariancia a escaner y tincion, no se documenta la cobertura de fabricantes, tinciones o poblaciones en el dataset de entrenamiento.
- Riesgo de alucinacion: no aplica en sentido generativo, pero los embeddings pueden producir similitudes espurias fuera de la distribucion de entrenamiento.
- Uso clinico: no se documenta validacion regulatoria ni uso diagnostico; debe tratarse como herramienta de investigacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base OpenMidnight y de los datos PLISM empleados.
- Idioma: no aplica; el tag `en` de la model card no implica capacidades linguisticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medarc/spectra-openmidnight-merged
- Version recomendada: https://huggingface.co/medarc/OpenMidnight-1.1-SPECTRA
- Modelo base: https://huggingface.co/SophontAI/OpenMidnight
- MedARC: https://www.medarc.ai/
- Sophont: https://sophont.med/
- Paper: pendiente de publicacion segun la model card (no disponible)
