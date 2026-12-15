# minihic/gamma-cvia-spark2024

## Resumen

`minihic/gamma-cvia-spark2024` es un modelo de vision por computador publicado por el usuario `minihic` en Hugging Face. No es un modelo de lenguaje: es una red U-Net de tres cabezas (segmentacion semantica, clasificacion y regresion de caja) entrenada para analizar imagenes satelitales de 1024 × 1024 px del conjunto SPARK-2024, orientado a la deteccion y caracterizacion de naves espaciales. El checkpoint se denomina "R1" en la model card.

La red emplea un encoder ResNet-34 preentrenado en ImageNet con profundidad 5 y un decoder de cinco bloques de upsampling, con 24,44 millones de parametros en total. Predice simultaneamente una mascara de tres clases (fondo, cuerpo de la nave y paneles solares), una de diez clases de nave y una caja delimitadora codificada como cuatro paddings con signo alrededor de la caja ajustada de la mascara.

Su relevancia es acotada: se trata de un artefacto de investigacion vinculado al desafio SPARK-2024 de la Universidad de Luxemburgo (CVIA), con cero descargas y cero likes en el momento de la consulta, y sin licencia abierta. Resulta util como referencia tecnica para tareas de segmentacion y clasificacion de satelites en imagenes sinteticas, pero no esta validado en imagenes reales ni permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de tres cabezas con encoder ResNet-34 (ImageNet), `encoder_depth=5` |
| Parametros totales | 24.462.465 (24,44 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1024 × 1024 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | research-use-only-no-open-license (sin licencia abierta) |
| Formato de pesos | safetensors (`model.safetensors`), libreria PyTorch |
| Canales de decoder | (256, 128, 64, 32, 16) |
| Cabezas de salida | Mascara 16→3 clases (1×1 conv), clasificacion 512→10 con dropout 0,1, caja 512→4 con tanh y padding maximo de 32 px |
| Entrada | 1024 × 1024 RGB, normalizacion media y desviacion tipica de ImageNet |
| Clases de mascara | 0 = fondo, 1 = cuerpo, 2 = paneles solares |
| TTA por defecto | `rot4` (0°, 90°, 180°, 270°); tambien `none`, `flip` y `rot8` |
| Tamano del repo | 0,1 GB |
| Pipeline declarado | image-classification |

## Arquitectura y entrenamiento

El modelo es un `ThreeHeadUNet`: un encoder ResNet-34 con pesos de ImageNet y `encoder_depth=5`, seguido de cinco bloques de upsampling con canales decrecientes (256, 128, 64, 32, 16). Sobre el cuello de botella de 512 canales se conectan tres cabezas: una convolucion 1×1 de 16 a 3 clases para la mascara; un global average pool con dropout 0,1 y capa lineal a 10 clases para la clasificacion; y otro global average pool con dropout 0,1 y capa lineal a cuatro paddings con signo, activados con `tanh` y limitados a 32 px, para la caja.

En inferencia, cada vista aporta su propia mascara, puntuaciones de clase y caja de padding. Las logits de mascara y clase se promedian tras deshacer la geometria de la vista, y la caja de cada vista se remapea a la orientacion original antes de promediar. El TTA por defecto es `rot4`, con `none`, `flip` y `rot8` tambien soportados en el codigo incluido.

El entrenamiento se realizo sobre el split de entrenamiento de SPARK-2024. La model card no detalla numero de tokens (no aplica), composicion del dataset, ni si hubo tecnicas de refinamiento como RLHF/DPO; no se reportan innovaciones como decodificacion especulativa o atencion lineal. El repositorio no incluye imagenes ni mascaras del dataset.

## Capacidades

- Segmentacion semantica de tres clases (fondo, cuerpo de nave, paneles solares) sobre imagenes de 1024 × 1024 px.
- Clasificacion de la imagen en una de diez clases de nave espacial.
- Regresion de caja delimitadora codificada como paddings con signo alrededor de la caja ajustada de la mascara (maximo 32 px).
- Test-time augmentation configurable (`none`, `flip`, `rot4`, `rot8`) con promediado geometrico de mascaras, logits de clase y cajas.
- Inferencia por lotes mediante `cvia.tta.predict_tta_batch`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Segmentacion de naves espaciales en imagenes sinteticas de satelite: el modelo produce mascaras de 1024 × 1024 con tres clases, util para generar anotaciones o validar pipelines de vision en entornos de simulacion.
- Clasificacion de tipo de nave en conjuntos SPARK-2024: la cabeza de clasificacion alcanza una precision de 0,99985 en el split de validacion, adecuada para etiquetado automatico dentro del dominio sintetico del desafio.
- Deteccion con caja delimitadora: la cabeza de caja decodifica paddings alrededor de la mascara, util para localizar la nave en la imagen cuando se dispone de mascaras fiables.
- Evaluacion comparativa de metodos de TTA: el repositorio incluye codigo para `none`, `flip`, `rot4` y `rot8`, lo que permite medir el impacto del aumento en pruebas sobre el conjunto de validacion.
- Investigacion academica en el marco del desafio SPARK-2024: el checkpoint sirve como linea base reproducible para comparar arquitecturas de segmentacion y clasificacion de satelites.
- Generacion de mascaras para entrenamiento de modelos posteriores: las predicciones pueden usarse como pseudoetiquetas en un pipeline de destilacion dentro del dominio sintetico, siempre que se respeten los terminos de investigacion.
- Analisis de errores en objetos pequenos y paneles solares finos: la model card identifica estos casos como principal fuente de error, por lo que el modelo es util para estudiar limites de la segmentacion en imagenes de baja resolucion relativa.

## Benchmarks y rendimiento

Resultados en el split de validacion completo de 20.000 imagenes:

| Metrica | Valor |
|---|---:|
| Deteccion | 0,9793 |
| Deteccion con caja de mascara + 5 px | 0,9651 |
| Segmentacion | 0,9057 |
| Cuerpo | 0,9162 |
| Paneles solares | 0,8951 |
| Precision de clasificacion | 0,99985 |
| Puntuacion final | 0,9425 |

Resultados en Codabench (submissions aceptadas):

| Submission | Deteccion | Segmentacion | Final |
|---|---:|---:|---:|
| #1 `r1_flip` (ID 1111679) | 0,9608 | 0,8989 | 0,9298 |
| #2 `r1_rot4` | 0,9449 | 0,9019 | 0,9234 |
| #3 hibrida (ID 1111805) | 0,9608 | 0,9019 | 0,9314 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 24,44 M de parametros en fp32 (aproximadamente 98 MB de pesos) y entradas de 1024 × 1024, el consumo depende sobre todo de las activaciones y del TTA; el TTA `rot4` multiplica por cuatro el coste de inferencia.
- GPU recomendadas: no disponible. El modelo es lo bastante pequeno para ejecutarse en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: si, por el tamano del checkpoint (0,1 GB de repo); no se detallan modelos concretos.
- Opciones de despliegue: PyTorch con `safetensors` y el codigo `cvia/` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El modelo pertenece a la categoria de segmentacion y clasificacion de naves espaciales en imagenes satelitales sinteticas, y no se han identificado alternativas concretas en la busqueda web realizada.

## Limitaciones y advertencias

- Entrenado unicamente con imagenes sinteticas de SPARK-2024; no esta validado en imagenes reales de naves espaciales.
- La puntuacion de deteccion en el test oculto fue inferior a la de validacion; el split de validacion no es un proxy perfecto del test.
- Los paneles solares finos y los objetos pequenos son la principal fuente de error.
- Predice un unico objeto por imagen; no es un detector multiobjeto general.
- La calidad de la caja depende de los limites de la mascara, ya que la cabeza de caja predice paddings alrededor de la caja de la mascara.
- Sin licencia abierta: los pesos se entrenaron con SPARK-2024, sujeto a los terminos de la Universidad de Luxemburgo, que restringen el dataset a la participacion en el desafio y retienen derechos de investigacion y no comerciales.
- Uso comercial no permitido; se recomienda repositorio privado o con acceso restringido y consultar a los organizadores antes de cualquier publicacion.
- No redistribuir el dataset SPARK-2024.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/minihic/gamma-cvia-spark2024
- Terminos de licencia (PDF): https://cvi2.uni.lu/wp-content/uploads/sites/97/2024/03/SPARK2024_TC_v2.pdf
- No se han encontrado otros enlaces relevantes en la busqueda web; los resultados devueltos corresponden a la localidad francesa de Le Minihic-sur-Rance y no guardan relacion con el modelo.
