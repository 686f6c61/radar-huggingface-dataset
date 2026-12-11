# gaozijun/he2st-fullpanel-6k

## Resumen

he2st-fullpanel-6k es un modelo de aprendizaje profundo desarrollado por el usuario gaozijun y publicado en Hugging Face, orientado a la prediccion de expresion genica a partir de imagenes de histopatologia (tarea conocida como H&E-to-ST, es decir, de tincion hematoxilina-eosina a transcriptomica espacial). El modelo se ha entrenado sobre datos de la plataforma Xenium y su nombre sugiere un panel completo ("fullpanel") con una ventana de contexto de 6.000 genes o spots, si bien esta informacion no se detalla en la model card disponible.

Con aproximadamente 795,5 millones de parametros, se trata de un modelo de tamano medio dentro de la categoria de modelos biologicos multimodales. Su relevancia actual radica en el creciente interes por inferir perfiles transcriptomicos espaciales sin necesidad de realizar el costoso ensayo experimental, lo que podria abaratar y acelerar estudios de investigacion en cancer y biologia de tejidos.

La informacion publica es muy limitada: no se especifican la arquitectura exacta, los datos de entrenamiento, los idiomas (no aplica en sentido estricto) ni los resultados de benchmarks. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. Esta ficha se ha redactado exclusivamente con los metadatos disponibles y marca como "no disponible" todo aquello que no se ha podido verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente red neuronal profunda para vision y regresion genica; no confirmado) |
| Parametros totales | 795.550.833 |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el sufijo "6k" podria referirse a 6.000 genes o spots, no confirmado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | other (requiere aceptar condiciones; acceso gated) |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Los tags de Hugging Face indican que esta construido con PyTorch y que los pesos se almacenan en formato safetensors. El nombre del repositorio y los tags (histopathology, spatial-transcriptomics, xenium, single-cell) apuntan a un modelo multimodal que toma imagenes de tejido teñido con H&E como entrada y produce como salida un perfil de expresion genica, presumiblemente sobre un panel de genes de la plataforma Xenium de 10x Genomics.

El numero de parametros (795,5 millones) es consistente con un encoder visual de tamano medio (por ejemplo, una variante de ViT o ResNet) combinado con una cabeza de regresion o decodificador genico. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino supervisado o RLHF/DPO. Tampoco se documentan innovaciones tecnicas como atencion lineal o decodificacion especulativa. Toda esta informacion debe considerarse "no disponible".

## Capacidades

- Prediccion de expresion genica espacial a partir de imagenes de histopatologia H&E (inferencia de transcriptomica espacial).
- Modelado de datos de single-cell y de la plataforma Xenium, segun los tags del repositorio.
- Procesamiento de imagenes de tejido (histopatologia) como entrada multimodal.
- Generacion de perfiles de expresion sobre un panel genetico amplio ("fullpanel", presumiblemente el panel completo de Xenium).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingue (no aplica a un modelo biologico).
- No se ha documentado modo de razonamiento (thinking), vision general, audio ni otras capacidades fuera del dominio histopatologico.

## Casos de uso

- Investigacion en cancer: inferir la expresion genica espacial de muestras de tejido tumoral a partir de imagenes H&E ya disponibles en biobancos, evitando el coste del ensayo Xenium y permitiendo reanalizar cohortes historicas.
- Descubrimiento de biomarcadores: correlacionar patrones morfologicos observados por patologos con programas de expresion genica inferidos, para identificar firmas asociadas a subtipos tumorales.
- Priorizacion de experimentos: usar las predicciones del modelo como cribado previo para decidir en que muestras merece la pena realizar transcriptomica espacial real, reduciendo costes experimentales.
- Analisis retrospectivo de cohortes: aplicar el modelo a imagenes de patologia archivadas para generar perfiles transcriptomicos virtuales y estudiar su asociacion con desenlaces clinicos.
- Investigacion en biologia del desarrollo y de tejidos: mapear la organizacion espacial de tipos celulares en secciones histologicas sin necesidad de datos de secuenciacion.
- Docencia y validacion metodologica: emplear el modelo como referencia en estudios que comparan metodos de inferencia de transcriptomica espacial a partir de morfologia.
- Integracion en pipelines de patologia computacional: combinar las predicciones con modelos de segmentacion o clasificacion de tejidos para enriquecer el analisis morfologico con informacion molecular inferida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 795,5 millones de parametros, en precision FP16 se requieren aproximadamente 1,6 GB solo para los pesos; en FP32, unos 3,2 GB. A esto hay que sumar la memoria para las activaciones y el procesamiento de imagenes de tejido, que puede elevar el consumo total a varios GB adicionales segun el tamano de las imagenes y el batch.
- GPU recomendadas: una GPU consumer de gama alta (RTX 3090, RTX 4090 con 24 GB) deberia ser suficiente para inferencia en FP16. Para entrenamiento o lotes grandes se recomendarian A100 (40/80 GB) o H100.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090, RTX 4090 y GPUs con 16 GB o mas, aunque el consumo real depende de las activaciones y del preprocesado de imagenes (no verificado).
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, puede cargarse con la libreria transformers o directamente con PyTorch. No se ha verificado compatibilidad con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no a este tipo de modelo biologico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Existen en la literatura modelos de inferencia de transcriptomica espacial a partir de H&E (por ejemplo, enfoques basados en transformers o en redes generativas), pero no se han podido verificar sus especificaciones ni compararlas con he2st-fullpanel-6k sin datos publicados. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Informacion publica muy escasa: no se documentan arquitectura, datos de entrenamiento, metricas ni limitaciones, lo que dificulta evaluar su fiabilidad.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, y la licencia "other" puede imponer restricciones adicionales para uso comercial o clinico.
- Riesgo de predicciones inexactas: al ser un modelo de inferencia de expresion genica, sus salidas son estimaciones y no sustituyen a la medicion experimental real; no debe usarse con fines clinicos o diagnosticos sin validacion.
- Sesgos potenciales: el modelo se ha entrenado presumiblemente con datos de Xenium y de tejidos concretos; puede generalizar mal a otras plataformas, tipos de tejido, tinciones o poblaciones no representadas.
- Limitaciones de contexto: el sufijo "6k" sugiere una ventana limitada (probablemente 6.000 genes o spots), lo que restringe el numero de genes o regiones que puede modelar simultaneamente (no confirmado).
- Sin soporte documentado de idiomas, tool calling ni agentes: no es un modelo de proposito general y no debe emplearse fuera de su dominio biologico.
- Fecha de creacion inusual (2026): los metadatos indican fechas futuras, lo que puede reflejar un error de registro o un repositorio de prueba; conviene verificar la procedencia antes de usarlo en produccion.
- Numero de descargas muy bajo (4): no hay evidencia de adopcion ni de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gaozijun/he2st-fullpanel-6k
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
