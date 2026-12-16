# mobilint/tinynet_a_in1k

## Resumen

`tinynet_a_in1k` es un modelo de clasificacion de imagenes de la familia TinyNet, originalmente publicado en la biblioteca `pytorch-image-models` (timm) de Hugging Face y empaquetado por Mobilint como artefacto ONNX/MXQ para su ecosistema de despliegue `aries-rb`. Resuelve el problema de clasificacion de imagenes a escala ImageNet-1k con un coste computacional muy reducido, lo que lo hace adecuado para entornos con recursos limitados (dispositivos embebidos, aceleradores de bajo consumo, validacion de pipelines).

El modelo se distribuye en formato MXQv7 (8.533.010 bytes) con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`, y declara una precision top-1 de 0,7709 sobre las 50.000 muestras de validacion de ImageNet. La ficha de Mobilint no documenta parametros, arquitectura interna ni datos de entrenamiento mas alla de la referencia a ImageNet-1k y al repositorio timm.

Su relevancia actual es acotada: no es un modelo de frontera, sino una pieza de infraestructura para verificar que el toolchain de Mobilint (release check 1.5.1) compila y ejecuta correctamente un clasificador de referencia con una retencion de precision del 99,24 % respecto al original. La licencia Apache-2.0 y la procedencia timm facilitan su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyNet (CNN de la familia timm); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen unica) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (no aplica; salida de 1.000 clases ImageNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX-based, ecosistema Mobilint); tamano 8.533.010 bytes |
| Entrada / salida | Imagen RGB -> vector de 1.000 clases (ImageNet-1k) |
| SHA-256 | `cd99ba5cd6c2dfa8811672f3519f69c61ee5b6f79f2ba18b1a5f0cd40f943148` |
| Dataset de entrenamiento | ImageNet-1k |
| Release check | 1.5.1, run `20261205T111608Z-23390158`, toolchain `2ce0bc8a4676` |

## Arquitectura y entrenamiento

El modelo procede de la familia TinyNet incluida en `huggingface/pytorch-image-models` (timm), una coleccion de redes convolucionales disenadas para clasificacion de imagenes con presupuesto computacional bajo. La model card de Mobilint no aporta detalles sobre el numero de capas, canales, funciones de activacion ni sobre el esquema de entrenamiento (epocas, aumentos de datos, optimizador o si hubo destilacion). Lo unico documentado es que el entrenamiento se realizo sobre ImageNet-1k.

El artefacto publicado no es el checkpoint original de timm, sino una compilacion a MXQv7 generada por el toolchain de Mobilint (`inference_scheme: all`), con cuatro modos de ejecucion soportados (`single`, `multi`, `global4`, `global8`). El release check compara la salida compilada frente al modelo de referencia y reporta una retencion de precision top-1 del 99,243 %, lo que indica una perdida minima por la compilacion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni mecanismos de cuantizacion especificos.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia en un unico paso sobre una imagen de entrada; no es un modelo generativo ni multimodal.
- Ejecucion en cuatro modos de compilacion (`single`, `multi`, `global4`, `global8`) que permiten ajustar el esquema de ejecucion al acelerador objetivo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No soporta vision mas alla de la clasificacion de imagen unica (no hay deteccion, segmentacion ni captioning).
- Capacidades multilingues: no aplica.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Validacion de pipelines de compilacion: el modelo sirve como caso de prueba de referencia para verificar que el toolchain de Mobilint (release check 1.5.1) compila y ejecuta correctamente un clasificador estandar antes de desplegar modelos propios.
- Clasificacion de imagenes en dispositivos embebidos: con 8,5 MB de peso y precision top-1 de 0,7709, es adecuado para tareas de etiquetado rapido en hardware con memoria y computo restringidos.
- Filtrado previo en pipelines de datos: clasificar lotes de imagenes para descartar contenido irrelevante o etiquetar categorias gruesas antes de un modelo mayor.
- Pruebas de regresion de precision: comparar la salida del modelo compilado frente al checkpoint original de timm para detectar degradaciones introducidas por cambios en el toolchain.
- Benchmark de aceleradores: medir latencia y throughput de un clasificador pequeno en distintas configuraciones de modo (`single`, `multi`, `global4`, `global8`) para caracterizar el rendimiento del hardware.
- Prototipado de aplicaciones de vision: punto de partida para demos de clasificacion en entornos de investigacion donde no se requiere estado del arte.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,7709 | ImageNet val | 50.000 |
| Retencion de top-1 tras compilacion | 99,243 % | ImageNet val | 50.000 |

Protocolo: `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`. No se han publicado resultados de otros benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto ocupa 8,5 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; el modelo esta orientado al ecosistema `aries-rb` de Mobilint, no a GPU de proposito general.
- Cabe en GPU consumer: previsiblemente si por tamano, pero no hay datos que lo confirmen.
- Opciones de despliegue: runtime `mobilint` con soporte MXQv7; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinynet_a_in1k (Mobilint, MXQv7) | no disponible | no aplica | 0,7709 | Apache-2.0 | Hugging Face, formato MXQv7 |
| tinynet_a.in1k (timm, original) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras CNN pequenas de timm (p. ej. MobileNetV3, EfficientNet-B0) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a la procedencia y al formato, ya que la informacion proporcionada no incluye metricas de los modelos alternativos. No se dispone de datos para comparar parametros, latencia ni precision frente a alternativas concretas.

## Limitaciones y advertencias

- Modelo de clasificacion cerrado a las 1.000 clases de ImageNet-1k; no generaliza a categorias fuera de ese vocabulario.
- Precision top-1 de 0,7709: insuficiente para aplicaciones criticas que requieran alta exactitud; se recomienda validar en el dominio objetivo.
- Sesgos conocidos: no documentados; hereda los sesgos de ImageNet-1k (desequilibrio de clases, sesgos culturales y de representacion).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir etiquetas erroneas con alta confianza en imagenes fuera de distribucion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; el aviso de Mobilint indica que la licencia upstream de timm sigue siendo aplicable y que la publicacion no concede derechos adicionales.
- Los terminos del dataset de entrenamiento (ImageNet-1k) no fueron verificados en el onboarding; conviene revisarlos antes de un uso comercial.
- El artefacto esta compilado para el ecosistema `aries-rb` de Mobilint; no es directamente portable a otros runtimes sin reconversion.
- No hay informacion sobre cuantizacion, precision numerica ni comportamiento en dominios distintos de ImageNet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/tinynet_a_in1k
- Checkpoint original en timm: https://huggingface.co/timm/tinynet_a.in1k/blob/346f3f1c0856281861a993eb97fbf047564474ad/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tinynet_a_in1k
