# mobilint/hardcorenas_f_miil_green_in1k

## Resumen

`hardcorenas_f_miil_green_in1k` es un modelo de clasificacion de imagenes publicado por Mobilint, derivado del checkpoint `hardcorenas_f.miil_green_in1k` del repositorio `pytorch-image-models` (timm). Se trata de una red neuronal convolucional de la familia HardCoRe-NAS, entrenada sobre ImageNet-1k, que Mobilint ha reempaquetado en su formato propietario MXQv7 para su despliegue en hardware de aceleracion propio (referenciado como `aries-rb`).

El modelo resuelve la tarea generica de clasificacion de imagenes en 1.000 clases (ImageNet-1k) con un objetivo de eficiencia: la variante "f" y la configuracion "miil_green" apuntan a un punto de compromiso entre precision y coste computacional dentro de la busqueda de arquitecturas HardCoRe-NAS. Es relevante para desarrolladores que necesitan un clasificador ligero y ya compilado para el runtime de Mobilint, con una precision top-1 documentada de 0,77378 sobre las 50.000 imagenes de validacion de ImageNet.

El artefacto publicado pesa aproximadamente 10,1 MB (10.121.646 bytes), lo que corresponde a un modelo muy pequeno en terminos de almacenamiento, coherente con una CNN compacta cuantizada o empaquetada para inferencia en el borde. No es un modelo de lenguaje ni un modelo multimodal generativo: es exclusivamente un clasificador de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de la familia HardCoRe-NAS (hardcorenas_f), variante miil_green; arquitectura exacta de capas no disponible |
| Parametros totales | no disponible (el artefacto MXQ ocupa 10.121.646 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; el formato MXQv7 es un formato compilado propietario de Mobilint |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet en ingles) |
| Licencia | Apache-2.0 (declarada en la model card del checkpoint; codigo timm bajo Apache-2.0) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), con SHA-256 `9775c685bc438d17865333ae4043666a6994c1b9b4e6bd1cff96b5d138105936` |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Tarea (pipeline) | image-classification |
| Dataset de entrenamiento | ImageNet-1k |
| Libreria | mobilint |

## Arquitectura y entrenamiento

El modelo pertenece a la familia HardCoRe-NAS, un metodo de busqueda de arquitecturas neuronales (NAS) orientado a redes convolucionales con restricciones de coste, publicado en el ecosistema timm. La variante `hardcorenas_f` es una de las configuraciones resultantes de esa busqueda, y el sufijo `miil_green` identifica una configuracion concreta de entrenamiento dentro del catalogo de timm. No se dispone en la informacion proporcionada del detalle de capas, numero de parametros, resolucion de entrada ni hiperparametros de entrenamiento.

El entrenamiento se realizo sobre ImageNet-1k, segun indica la model card. No se documenta en la informacion disponible si hubo tecnicas adicionales como destilacion, aumento de datos especifico, recorte de canales o entrenamiento con precision mixta. El artefacto distribuido por Mobilint no son los pesos originales de timm, sino el resultado de compilar el checkpoint al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-b5a76d7f`), con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia compilada para el runtime de Mobilint (formato MXQv7), con cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.
- Precision top-1 documentada de 0,77378 sobre el conjunto de validacion completo de ImageNet (50.000 muestras).
- Retencion de precision del 99,073 % respecto al checkpoint de referencia, segun el campo `retention_percent` del manifiesto de release.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un clasificador puro.
- No dispone de modo de vision generativo ni de salida en lenguaje natural; la salida es una distribucion de probabilidad sobre las clases de ImageNet.

## Casos de uso

- Clasificacion de imagenes en el borde con hardware Mobilint: el modelo se despliega en el acelerador `aries-rb` usando el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8`, lo que permite ejecutar inferencia local sin depender de la nube en aplicaciones de camara o sensores.
- Filtrado previo en pipelines de vision: usar el clasificador como primera etapa para descartar o etiquetar imagenes antes de pasarlas a un modelo mayor (deteccion, segmentacion o un VLM), reduciendo el coste computacional aguas abajo.
- Etiquetado automatico de conjuntos de datos: generar etiquetas ImageNet-1k sobre imagenes no anotadas para preentrenar o curar datasets de vision, aprovechando que el modelo es pequeno (10,1 MB) y rapido de ejecutar.
- Moderacion de contenido basica por categoria: clasificar imagenes entrantes en las clases de ImageNet para activar reglas de negocio (por ejemplo, detectar categorias no permitidas en un foro o marketplace) antes de una revision humana.
- Control de calidad en linea de produccion: inspeccion visual de piezas o productos clasificandolos en categorias conocidas, siempre que las clases de interes esten cubiertas por ImageNet-1k o se haya hecho un ajuste fino previo.
- Clasificacion de bajo consumo en dispositivos empotrados: al tratarse de una CNN compacta, es adecuada para dispositivos con recursos limitados donde no cabe un modelo de vision de mayor tamano.
- Benchmark de referencia en evaluaciones internas: servir como linea base de precision (top-1 0,77378) para comparar el rendimiento de otros modelos o configuraciones de cuantizacion en el mismo hardware.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,77378 (77,378 %) | `imagenet/val/all-50000` (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-b5a76d7f`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | retencion de top-1 | 99,073 % | — | Respecto al checkpoint de referencia |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 10.121.646 bytes (unos 10,1 MB), por lo que el peso en memoria es muy reducido, pero no se documenta el consumo real en el acelerador `aries-rb`.
- GPU recomendadas: no disponible. El modelo esta compilado para el runtime de Mobilint y el hardware `aries-rb`; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible. Al no publicarse pesos en formatos estandar (safetensors, GGUF, ONNX ejecutable fuera del runtime de Mobilint), no se puede confirmar su ejecucion en GPU de consumo.
- Opciones de despliegue: runtime de Mobilint con el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a este clasificador).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de la familia HardCoRe-NAS ni de clasificadores comparables (por ejemplo, otras variantes `hardcorenas_*` de timm) con sus metricas, por lo que la comparativa numerica no esta disponible. Como referencia cualitativa, el checkpoint original del que deriva este artefacto es `timm/hardcorenas_f.miil_green_in1k`, y el modelo se enmarca en la misma categoria que el resto de clasificadores ImageNet-1k de timm.

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/hardcorenas_f_miil_green_in1k` | no disponible (artefacto de 10,1 MB) | no aplica | 0,77378 | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/hardcorenas_f.miil_green_in1k` | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (checkpoint original de timm) |
| Otras variantes HardCoRe-NAS | no disponible | no aplica | no disponible | Apache-2.0 (timm) | Hugging Face / GitHub timm |

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet-1k: no puede describir imagenes, responder preguntas ni generar texto. Cualquier uso fuera de esas clases requiere ajuste fino o una cabeza de clasificacion nueva.
- Sesgos conocidos: no se documentan en la informacion disponible, pero al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset (desequilibrio de clases, sesgos geograficos y culturales en las anotaciones).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en imagenes fuera de distribucion o en clases poco representadas.
- Limitaciones de idioma: no aplica; las etiquetas de salida estan en ingles (nombres de clases de ImageNet).
- Restricciones de licencia: la model card declara Apache-2.0 y el codigo de timm es Apache-2.0; la publicacion no otorga derechos adicionales. No se registro un analisis de terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet-1k para usos comerciales.
- Caveat de despliegue: el artefacto esta en formato MXQv7, un formato compilado propietario de Mobilint, y solo se documenta su ejecucion en el runtime de Mobilint y el hardware `aries-rb`. No hay pesos en safetensors, GGUF ni ONNX estandar en este repositorio, lo que limita la portabilidad a otras plataformas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el artefacto no incluye documentacion de parametros, resolucion de entrada ni preprocesado; habra que consultar el checkpoint original de timm para esos detalles.
- La fecha de creacion y actualizacion del repositorio es 2026-12-15, posterior a la mayoria de referencias publicas; conviene verificar la vigencia del toolchain y del release check antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/hardcorenas_f_miil_green_in1k
- Checkpoint original en timm: https://huggingface.co/timm/hardcorenas_f.miil_green_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hardcorenas_f_miil_green_in1k
