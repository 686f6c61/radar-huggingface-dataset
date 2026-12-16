# deeplumiere/fovit

## Resumen

FoViT (Foveated Vision Transformer), tambien referenciado como RemSViT, es un modelo de clasificacion de imagenes desarrollado por el usuario de Hugging Face deeplumiere. Se trata de una arquitectura Vision Transformer de inspiracion biologica que imita el mecanismo de foveacion y sacadas del sistema visual humano: en lugar de aplicar self-attention de forma uniforme sobre todos los parches espaciales a alta resolucion, ejecuta un examen jerarquico multi-escala recurrente que concentra el computo en las regiones mas informativas de la imagen.

El modelo emplea un backbone recurrente con pesos compartidos de 4 bloques transformer ejecutados en 3 bucles, lo que equivale a la profundidad representacional de un ViT de 12 capas con aproximadamente un tercio de los parametros. Cada bucle refina la resolucion de los parches seleccionados por un mapa de saliencia aprendido (de 16x16 a 8x8 y finalmente a 4x4), y un mecanismo de salida temprana adaptativa permite terminar la inferencia tras el bucle 0 o el bucle 1 cuando la confianza de clasificacion supera un umbral configurable.

Su relevancia actual radica en la eficiencia energetica y computacional: el perfil de GMACs varia entre aproximadamente 2,70 GMACs en la salida temprana del bucle 0 y 14,42 GMACs en el pase completo, con inferencia adaptativa dinamica que ajusta el coste por muestra sin reentrenamiento. Esta orientado a escenarios de "green AI" y despliegue con restricciones de latencia o energia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer recurrente con atencion foveada multi-escala (4 bloques compartidos x 3 bucles) |
| Parametros totales | No disponible de forma explicita; el autor indica aproximadamente 1/3 de un ViT de 12 capas equivalente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes; entrada 224x224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (vision) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

FoViT es un transformer de vision con backbone recurrente de pesos compartidos: 4 bloques transformer ejecutados en 3 bucles, con dimension de embedding de 320, 4 cabezas de atencion (head_dim de 80) y profundidad efectiva equivalente a 12 capas. La innovacion central es el mecanismo de foveacion: el bucle 0 procesa 16x16 tokens gruesos para obtener contexto global y predecir un mapa de saliencia; el bucle 1 selecciona los top-K1 regiones mas salientes y las desempaqueta en tokens de resolucion media (8x8); el bucle 2 selecciona los top-K2 regiones medias y las desempaqueta en parches finos (4x4). Los tokens no seleccionados se retienen como contexto periferico.

Otros componentes tecnicos destacables son los adaptadores LoopAdjuster (cuellos de botella con r=16) que modulan las proyecciones de atencion y MLP segun el indice de bucle; la modulacion de caracteristicas FiLM con parametros gamma y beta para propagar la saliencia entre escalas; embeddings posicionales rotatorios 2D (2D RoPE) para coordenadas espaciales continuas e invariantes a escala entre resoluciones (14x14, 28x28, 56x56); un Top-K diferenciable con Straight-Through Estimator y perturbaciones Gumbel-Softmax para retropropagar gradientes a traves del enrutamiento discreto de parches; y una difusion con compuerta de CLS a parches que propaga semantica global actualizada.

El entrenamiento usa supervision multi-salida con autodestilacion (las distribuciones suaves del bucle 2 guian las salidas tempranas con temperatura T_dist entre 2,0 y 4,0) y regularizacion de entropia sobre el mapa de saliencia. Se optimiza con AdamW (LR 1e-4, weight decay 0,1, beta1 0,9, beta2 0,999, gradient clip 1,0), warmup lineal de 5 epocas seguido de Cosine Annealing hasta 1e-5. El dataset indicado es ILSVRC/imagenet-1k. Las aumentaciones incluyen MixUp (alpha 0,5), CutMix (alpha 0,5), RandAugment (2 operaciones, magnitud 9), ColorJitter y RandomErasing (p 0,25), con Label Smoothing 0,1, DropPath 0,1 y SWA/EMA con decay 0,9999. El parametro de temperatura Gumbel se anelea linealmente de 1,0 a 0,1.

## Capacidades

- Clasificacion de imagenes en 1000 clases (ImageNet-1k) sobre entradas de 224x224 píxeles y 3 canales.
- Inferencia adaptativa con salida temprana configurable mediante el umbral de confianza tau_exit en el rango [0,5, 1,0], sin reentrenamiento.
- Extraccion de mapas de saliencia y de indices de parches foveados (coarse y medium) para visualizacion e interpretabilidad.
- Procesamiento jerarquico multi-escala con enrutamiento discreto de parches aprendido de forma diferenciable.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni modalidades distintas de la vision.

## Casos de uso

- Clasificacion de imagenes en produccion con latencia variable: el modelo puede terminar tras el bucle 0 en muestras faciles (aproximadamente 2,70 GMACs) y reservar el pase completo (14,42 GMACs) para muestras dificiles, ajustando tau_exit segun el presupuesto de latencia del servicio.
- Despliegue en dispositivos con restricciones energeticas: la reduccion de computo en inferencia adaptativa lo hace adecuado para sistemas embebidos o edge donde el consumo por inferencia es un criterio de diseno.
- Moderacion de contenido visual a gran escala: la salida temprana permite filtrar rapidamente imagenes claramente benignas o claramente problematicas, derivando solo los casos ambiguos a la pasada completa.
- Analisis de imagenes medicas o industriales con regiones de interes: el mecanismo de foveacion concentra la resolucion en las zonas mas salientes, lo que resulta util cuando la senal discriminativa ocupa una fraccion pequena de la imagen.
- Investigacion en eficiencia de transformers de vision: el modelo sirve como referencia reproducible para estudiar enrutamiento discreto, salida temprana y computo dinamico en ViT.
- Sistemas de vision con presupuesto de computo variable por peticion: la inferencia adaptativa permite asignar mas bucles a peticiones criticas y menos a peticiones de baja prioridad con el mismo modelo desplegado.
- Clasificacion interpretable: la extraccion de indices de parches foveados y mapas de saliencia facilita explicar que regiones guiaron la decision del clasificador.

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Solo se incluye un perfil computacional y cualitativo de precision:

| Etapa de inferencia | Bucles activos | GMACs medios | Precision Top-1 | Descripcion |
|---|---|---|---|---|
| Stage 1 (salida en bucle 0) | 1 | ~2,70 | Alta (rapida) | Clasificacion periferica gruesa para muestras faciles |
| Stage 2 (salida en bucle 1) | 2 | ~5,52 | Muy alta | Zoom sacadico con foco a resolucion media |
| Pase completo (bucle 2) | 3 | ~14,42 | Mejor | Resolucion foveal fina |
| Inferencia adaptativa | Variable (1-3) | Dinamico | Pareto-optimo | Ajuste de tau_exit en [0,5, 1,0] en tiempo de ejecucion |

El perfilado se realizo con `fvcore.nn.FlopCountAnalysis` sobre imagenes de 224x224 (1 MAC = 1 FLOP). No se han publicado valores numericos concretos de precision Top-1 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con dimension de embedding 320 y 4 bloques compartidos, el modelo es compacto; el autor indica aproximadamente un tercio de los parametros de un ViT de 12 capas equivalente, lo que sugiere un consumo bajo, pero no se proporcionan cifras de memoria.
- GPU recomendadas: no disponible. Por su perfil de computo (2,70 a 14,42 GMACs por imagen), es plausible su ejecucion en GPU consumer, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: la model card solo documenta uso con PyTorch (`fovit` como paquete Python, clase `FoViT` y `Config`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Solo se reportan GMACs por etapa, no tiempos medidos.

## Comparativa con modelos similares

No se proporcionan comparativas con modelos concretos en la informacion disponible. Como referencia estructural, el autor senala que el backbone recurrente de 4 bloques x 3 bucles iguala la profundidad representacional de un ViT de 12 capas con aproximadamente un tercio de los parametros, pero no se ofrecen nombres, cifras ni resultados de modelos alternativos.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoViT (deeplumiere) | ~1/3 de un ViT-12 equivalente (no cuantificado) | 224x224 | No disponible (solo GMACs por etapa) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse sobre ImageNet-1k hereda los sesgos de dicho dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con confianza alta, especialmente en las salidas tempranas que dependen del umbral tau_exit.
- Limitaciones de contexto o idioma: el modelo solo procesa imagenes de 224x224 con 3 canales; no soporta texto ni otras modalidades.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion y sin garantia.
- Caveats para produccion: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar publicados o el modelo es muy reciente. No hay benchmarks numericos publicados que permitan validar la precision real. El paquete `fovit` debe instalarse por separado y no se documenta su disponibilidad en PyPI. La salida temprana introduce variabilidad en la prediccion segun tau_exit, lo que requiere calibracion por caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/deeplumiere/fovit
- Dataset: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
