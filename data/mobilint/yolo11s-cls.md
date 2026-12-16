# mobilint/YOLO11s-cls

## Resumen

YOLO11s-cls es una version cuantizada del modelo de clasificacion de imagenes YOLO11s de Ultralytics, preparada por Mobilint para su despliegue en hardware acelerador propio (linea Aries-RB). El modelo original es una red convolucional de la familia YOLO11 en su variante de clasificacion, pensada para etiquetar imagenes completas con una unica clase, no para deteccion de objetos. Mobilint distribuye esta variante en formato propietario MXQv7, generado con su toolchain y validado contra ImageNet.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un artefacto de despliegue optimizado para inferencia en un acelerador concreto. Su interes practico reside en que proporciona una precision top-1 verificada sobre las 50.000 muestras de validacion de ImageNet (0,75146) junto con metadatos de reproducibilidad (hash del toolchain, SHA-256 del binario y lista de muestras), lo que permite auditar la integridad del artefacto en pipelines de produccion embebida.

El repositorio ocupa 0,1 GB, el binario MXQ pesa 7.626.325 bytes y el modelo base declarado es Ultralytics/YOLO11. La licencia es AGPL-3.0, heredada del proyecto Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional YOLO11 en variante de clasificacion (YOLO11s-cls) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | variante c0923-asym-gptq (GPTQ asimetrico); formato propietario MXQv7 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | agpl-3.0 |
| Formato de pesos | MXQv7 (propietario de Mobilint); tag onnx en metadatos |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11s en su tarea de clasificacion de imagen, una red convolucional de Ultralytics disenada para producir una distribucion de clases sobre la imagen completa. Mobilint no entrena el modelo desde cero: toma el checkpoint publicado por Ultralytics y lo somete a un proceso de cuantizacion asimetrica GPTQ (variante identificada como `c0923-asym-gptq`) para generar el artefacto MXQv7 que se ejecuta en el acelerador Aries-RB. El binario resultante ocupa 7.626.325 bytes y tiene SHA-256 `7cf948f4fd5d46fc6629d95f48d686c8190c74fe2c3abb130a456145953a914b`.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento original ni sobre si Ultralytics aplico tecnicas de ajuste fino posteriores. La model card solo documenta el proceso de compilacion y evaluacion de Mobilint: release check 1.5.1, run `20261205T101908Z-14d04c63`, toolchain `2ce0bc8a4676`, con esquema de inferencia `all` y modos de nucleo soportados `single`, `multi`, `global4` y `global8`. La retencion de precision tras la cuantizacion se reporta como 99,6975 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes: asigna una clase (entre las clases de ImageNet) a una imagen completa.
- Inferencia en cuatro modos de ejecucion sobre el acelerador Aries-RB: `single`, `multi`, `global4` y `global8`.
- Ejecucion cuantizada en formato MXQv7 con GPTQ asimetrico, orientada a bajo consumo y baja latencia en hardware dedicado.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision para clasificacion.
- No dispone de modo de vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.

## Casos de uso

- Clasificacion de imagenes en dispositivos embebidos: el modelo puede desplegarse en el acelerador Aries-RB de Mobilint para etiquetar imagenes en camaras o sensores con presupuesto de computo reducido, aprovechando el binario MXQ de 7,6 MB.
- Filtrado previo en pipelines de vision: usar la clasificacion top-1 para descartar o enrutar imagenes antes de un modelo de deteccion o segmentacion mas costoso, reduciendo el numero de inferencias pesadas.
- Control de calidad industrial: clasificar imagenes de producto o piezas en categorias predefinidas (si se reentrena o adapta la cabeza de clasificacion) para detectar defectos o tipos de material en linea de produccion.
- Moderacion de contenido basica: clasificar imagenes entrantes en categorias amplias para activar revisiones humanas o bloqueos automaticos en plataformas con alto volumen.
- Organizacion y etiquetado automatico de archivos multimedia: clasificar lotes de imagenes para indexar bibliotecas, archivos fotograficos o catalogos de e-commerce por categoria.
- Validacion de integridad en produccion: usar los metadatos de release check (SHA-256, toolchain hash, lista de muestras) para verificar que el artefacto desplegado coincide con la version auditada en ImageNet con top-1 de 0,75146.
- Benchmark de referencia para cuantizacion: emplear la retencion del 99,6975 % como caso de estudio al evaluar tecnicas de cuantizacion GPTQ en redes convolucionales pequenas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| ImageNet | top-1 accuracy | 0,75146 | imagenet/val/all-50000 | 50.000 |
| ImageNet | retencion top-1 tras cuantizacion | 99,6975 % | imagenet/val/all-50000 | 50.000 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el binario MXQ ocupa 7.626.325 bytes, por lo que el peso en memoria es del orden de decenas de MB incluyendo activaciones, pero no se documenta el consumo exacto.
- GPU recomendadas: el modelo esta compilado para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con otras plataformas.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es propietario y no se documenta ejecucion en CUDA.
- Opciones de despliegue: libreria `mobilint` y toolchain de Mobilint sobre Aries-RB; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO11s-cls | no disponible | no aplica | top-1 0,75146 en ImageNet (50k) | AGPL-3.0 | Hugging Face, formato MXQv7 |
| Ultralytics/YOLO11 (base) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Hugging Face / GitHub Ultralytics |
| Otras variantes YOLO11-cls de Ultralytics | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Hugging Face / GitHub Ultralytics |

La comparativa se limita al modelo base declarado y a variantes de la misma familia, ya que no se proporcionan datos de modelos alternativos de clasificacion de imagen (ResNet, EfficientNet, ViT) en la informacion disponible.

## Limitaciones y advertencias

- El artefacto es especifico del acelerador Aries-RB y del toolchain de Mobilint; no es portable a GPU convencional sin reconversion.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede requerir la publicacion del codigo fuente derivado, lo que condiciona su adopcion en productos comerciales cerrados.
- La precision top-1 de 0,75146 corresponde a un modelo pequeno de clasificacion; es inferior a la de redes de mayor tamano y puede no ser adecuada para tareas de gran granularidad.
- No hay informacion sobre sesgos del dataset de entrenamiento (ImageNet) ni sobre su comportamiento en dominios fuera de distribucion.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza: al ser un clasificador cerrado sobre las clases de ImageNet, no puede rechazar entradas fuera de esas categorias.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- Los metadatos de evaluacion (hashes de anotaciones y lista de muestras) son especificos del release check 1.5.1; cambios de toolchain pueden alterar la precision reportada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11s-cls
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLO11s_cls
- Proyecto Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
