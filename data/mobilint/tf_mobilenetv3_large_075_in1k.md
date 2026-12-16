# mobilint/tf_mobilenetv3_large_075_in1k

## Resumen

`mobilint/tf_mobilenetv3_large_075_in1k` es una publicacion de Mobilint de un clasificador de imagenes basado en MobileNetV3-Large con factor de anchura 0,75, entrenado sobre ImageNet-1k. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face, y esta ficha corresponde a una compilacion del checkpoint original al formato propietario MXQv7 de Mobilint, orientada a su runtime y a su acelerador Aries-RB.

El modelo resuelve clasificacion de imagenes en 1.000 clases de ImageNet con un coste computacional muy bajo, lo que lo hace adecuado para inferencia en el borde (edge) o en dispositivos con recursos limitados. La publicacion incluye una verificacion de release (release check 1.5.1) con una precision top-1 de 0,72116 sobre las 50.000 imagenes de validacion de ImageNet, y una retencion del 98,19 % respecto al checkpoint de referencia.

Es relevante ahora porque documenta de forma reproducible la conversion de un modelo timm estandar a un formato de despliegue especifico de hardware, con modos de ejecucion (`single`, `multi`, `global4`, `global8`) y hashes verificables, lo que facilita la trazabilidad en pipelines de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large (factor de anchura 0,75), red convolucional con bloques depthwise separable y SE (squeeze-and-excitation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (formato MXQv7 con modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (compilado para runtime Mobilint); checkpoint original en timm |
| Entrada | imagen RGB, 1.000 clases de salida |
| Tamano del artefacto | 5.412.466 bytes (aprox. 5,4 MB) |
| SHA-256 | `7bb47ec66132d07c986ec2287a783920ba8ea9ff360eb075b2c8dfb79951be03` |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV3-Large con factor de anchura 0,75, una red convolucional disenada para eficiencia computacional. Combina convoluciones depthwise separables, bloques con mecanismo de atencion squeeze-and-excitation y funciones de activacion h-swish, lo que reduce el numero de operaciones y parametros frente a redes convolucionales clasicas manteniendo una precision razonable en clasificacion de imagenes.

El entrenamiento se realizo sobre ImageNet-1k (1.000 clases), segun la model card del checkpoint original de timm. No se detallan en la informacion disponible el numero exacto de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino adicionales. La publicacion de Mobilint no reentrena el modelo: compila el checkpoint original al formato MXQv7 y lo valida mediante su release check 1.5.1 (run `20261205T111608Z-4e6b0706`, toolchain `2ce0bc8a4676`). El proceso de compilacion usa el esquema de inferencia `all` y soporta los modos `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia de baja latencia y bajo consumo, orientada a dispositivos de borde y aceleradores Aries-RB.
- Ejecucion en cuatro modos de compilacion (`single`, `multi`, `global4`, `global8`) que permiten ajustar el esquema de ejecucion al hardware.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al ser un modelo exclusivamente de vision.
- No dispone de modo de vision generativa ni de salida de texto; su salida es una distribucion de probabilidad sobre las 1.000 clases.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde: el modelo, con aproximadamente 5,4 MB de artefacto, puede ejecutarse en microcontroladores o SoC con acelerador Aries-RB para etiquetar imagenes localmente sin conexion.
- Filtrado previo en pipelines de vision: usar la clasificacion top-1 como etapa de descarte rapido antes de modelos mas pesados (deteccion, segmentacion) en sistemas de camaras o videovigilancia.
- Organizacion automatica de fototecas: clasificar imagenes en las 1.000 categorias de ImageNet para etiquetado y busqueda basica en aplicaciones de gestion de medios.
- Control de calidad industrial: clasificar imagenes de producto en categorias predefinidas para detectar defectos o verificar tipos de pieza en lineas de produccion.
- Clasificacion de especies o categorias visuales en aplicaciones de campo: con un modelo de 5,4 MB es viable desplegarlo en dispositivos autonomos con bateria para tareas de reconocimiento visual sencillo.
- Validacion de pipelines de compilacion: servir como caso de prueba reproducible (con SHA-256 y precision top-1 documentados) para verificar que el toolchain de Mobilint compila y ejecuta correctamente modelos timm en el formato MXQv7.
- Prototipado de sistemas de vision embebida: al ser un modelo pequeno y con licencia Apache-2.0, es adecuado para pruebas de concepto en hardware con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (validacion, 50.000 muestras) |
| Precision top-1 | 0,72116 (72,12 %) |
| Retencion top-1 respecto al checkpoint de referencia | 98,19 % |
| Protocolo | `imagenet/imagenet-top1@1` |
| Release check | 1.5.1, run `20261205T111608Z-4e6b0706` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa aproximadamente 5,4 MB, por lo que el requisito de memoria es muy bajo (del orden de decenas de MB incluyendo buffers de activacion).
- GPU recomendadas: no disponible. El modelo esta compilado para el runtime de Mobilint y el acelerador Aries-RB; no se documenta compatibilidad con GPU convencionales.
- Cabe en GPU de consumo: no disponible. Por tamano es compatible con cualquier GPU, pero la informacion proporcionada no detalla soporte fuera del ecosistema Mobilint.
- Opciones de despliegue: runtime de Mobilint con formato MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de clasificacion de imagenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision top-1 (ImageNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_mobilenetv3_large_075_in1k | no disponible | no aplica | 0,72116 | Apache-2.0 | Hugging Face (MXQv7) |
| timm/tf_mobilenetv3_large_075.in1k | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| Otras variantes MobileNetV3-Large | no disponible | no aplica | no disponible | Apache-2.0 (timm) | Hugging Face |

La comparativa se limita al checkpoint original de timm del que deriva esta publicacion; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo realiza clasificacion de imagenes en las 1.000 clases de ImageNet; no genera texto ni responde a instrucciones.
- La precision top-1 de 0,72116 implica una tasa de error del 27,9 % en ImageNet; no es adecuado para tareas que requieran alta precision sin validacion adicional.
- Sesgos conocidos: no se documentan en la informacion disponible, pero al entrenarse sobre ImageNet-1k hereda los sesgos de dicho dataset (desequilibrio de clases, sesgos geograficos y culturales en las categorias).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion. La model card indica que la licencia del codigo timm (Apache-2.0) sigue siendo aplicable y que la publicacion no concede derechos adicionales. No se registraron terminos especificos del dataset ImageNet-1k en el onboarding.
- Caveat para produccion: el artefacto esta compilado en formato propietario MXQv7 y depende del runtime de Mobilint y del acelerador Aries-RB; no es un checkpoint generico utilizable directamente en PyTorch, ONNX Runtime o TensorFlow sin el toolchain correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La fecha de creacion y actualizacion registrada (2026-12-16) debe verificarse, ya que puede corresponder a metadatos del proceso de publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_mobilenetv3_large_075_in1k
- Checkpoint original en timm: https://huggingface.co/timm/tf_mobilenetv3_large_075.in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_mobilenetv3_large_075_in1k
