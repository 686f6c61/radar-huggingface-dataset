# mobilint/rexnet_200_nav_in1k

## Resumen

`mobilint/rexnet_200_nav_in1k` es una publicacion de Mobilint del clasificador de imagenes RexNet-200 entrenado sobre ImageNet-1k por el equipo de `timm` (Hugging Face pytorch-image-models), reempaquetado en formato MXQv7 para su despliegue en el runtime de Movilint (linea `aries-rb`) y acompanado de un fichero ONNX. No es un modelo de lenguaje: es una red convolucional de vision para clasificacion de imagenes en 1.000 clases, con 200 canales base y una precision top-1 de 0,81354 medida sobre las 50.000 imagenes de validacion de ImageNet.

Su relevancia es de infraestructura mas que de investigacion: Mobilint publica el artefacto compilado junto a un manifiesto JSON verificable (hash SHA-256, toolchain, run ID y protocolo de evaluacion), lo que permite auditar la trazabilidad del checkpoint y su retencion de precision tras la compilacion (99,66 % de la top-1 original). Esta pensado para integradores que necesitan un backbone de clasificacion ligero y reproducible sobre aceleradores Aries-RB, no para usuarios que busquen un modelo multimodal o generativo.

El repositorio ocupa 0,0 GB, con 0 descargas y 0 likes en el momento de la consulta, y no incluye idiomas declarados ni datos de arquitectura en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN RexNet (familia RexNet de timm, 200 canales base); detalles de capas no disponibles |
| Parametros totales | no disponible (el artefacto MXQ pesa 22.640.609 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 y como ONNX |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin etiquetas linguisticas) |
| Licencia | MIT declarada en la model card del checkpoint; el codigo de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`) y ONNX |
| Entrada | Imagen RGB (resolucion no especificada en la informacion disponible) |
| Salida | 1.000 clases de ImageNet-1k |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia | `all` |
| SHA-256 del artefacto | `62e860458c4ba59a78e1054e08a7302a36162d9502b2ed4df123defc73cc9634` |
| Release check | 1.5.1, run `20261205T111608Z-74819c88`, toolchain `2ce0bc8a4676` |

## Arquitectura y entrenamiento

RexNet es una familia de redes convolucionales disenada para mejorar la eficiencia de los modelos de clasificacion de imagenes mediante una combinacion de capas de expansion y compresion con conexiones residuales y mecanismos de atencion por canales. La variante `200` hace referencia al numero de canales base de la red, lo que la situa en el extremo de mayor capacidad de la familia RexNet. La informacion proporcionada no detalla el numero de capas, el numero de parametros ni el esquema exacto de atencion de esta variante concreta.

El entrenamiento se realizo sobre ImageNet-1k (1.000 clases) segun la model card upstream de `timm/rexnet_200.nav_in1k`. El sufijo `nav_in1k` indica que el checkpoint procede del pipeline de entrenamiento de `timm` sobre ImageNet-1k. No se han publicado en la informacion disponible datos sobre el numero de tokens o imagenes vistas, la composicion exacta del dataset, el uso de tecnicas de aumento de datos, regularizacion, destilacion o ajuste fino posterior. La innovacion tecnica destacable de esta publicacion no esta en el modelo en si, sino en el empaquetado: el artefacto MXQv7 se acompana de un manifiesto JSON con el hash del fichero, el hash del conjunto de evaluacion (anotaciones y lista de muestras), el protocolo (`imagenet/imagenet-top1@1`) y la retencion de precision tras la compilacion, lo que permite verificar que la conversion no degrada la precision del checkpoint original.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (backbone convolucional), aunque la model card no documenta explicitamente la salida de embeddings intermedios.
- Inferencia sobre el runtime de Mobilint con cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`, orientados a distintos niveles de paralelismo o agrupacion de peticiones.
- Exportacion a ONNX para integracion en pipelines de inferencia genericos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de vision multimodal ni de audio: es un clasificador de imagen a etiqueta.
- La evaluacion declarada se limita a top-1 accuracy; no se proporcionan metricas top-5 ni matriculas por clase.

## Casos de uso

- Moderacion de contenido en plataformas de imagenes: el modelo clasifica cada imagen en una de las 1.000 categorias de ImageNet-1k y puede actuar como filtro de primera etapa para detectar categorias sensibles antes de un revisor humano o de un modelo mas grande. Su tamano (22,6 MB en MXQ) permite desplegarlo en el borde de la red.
- Etiquetado automatico de catalogos de producto: en un pipeline de comercio electronico, el modelo asigna una categoria visual a cada fotografia de producto; la precision top-1 de 0,81354 sobre ImageNet-1k da una referencia razonable para clases que solapan con las categorias de ImageNet.
- Clasificacion en dispositivos con acelerador Aries-RB: al estar compilado para el runtime de Mobilint con modos `single`/`multi`/`global4`/`global8`, es adecuado para escenarios de borde donde se requiere baja latencia y no hay GPU de gran formato disponible.
- Filtrado previo en pipelines de vision por computador: usar el modelo como etapa de descarte para imagenes que no pertenecen a las clases de interes antes de pasar a un detector o a un modelo de segmentacion, reduciendo el coste computacional aguas abajo.
- Verificacion de integridad de despliegues: el manifiesto JSON con SHA-256 del artefacto y hashes del conjunto de evaluacion permite a un equipo de MLOps comprobar que el modelo desplegado en produccion es exactamente el validado en el release check 1.5.1.
- Baseline de referencia en experimentos de vision: para investigadores que necesitan una CNN de clasificacion reproducible y con licencia permisiva (MIT en el checkpoint), el modelo sirve como punto de comparacion frente a arquitecturas mas recientes.
- Clasificacion de imagenes en entornos sin conexion: el formato ONNX y el reducido tamano del artefacto facilitan el despliegue en sistemas air-gapped donde no se puede descargar un modelo de mayor tamano.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles proceden del release check 1.5.1 de Mobilint sobre el conjunto de validacion completo de ImageNet (50.000 muestras):

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,81354 |
| Retencion de top-1 tras compilacion | 99,6619 % |
| Protocolo | `imagenet/imagenet-top1@1` |
| Release check | 1.5.1, run `20261205T111608Z-74819c88` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de top-5, latencia, throughput ni comparaciones con otros modelos del mismo release check. Tampoco se proporcionan metricas del checkpoint original de `timm` para contrastar la posible degradacion por compilacion, mas alla del porcentaje de retencion indicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un artefacto de 22,6 MB en MXQ sugiere un modelo de pocos millones de parametros que cabria holgadamente en cualquier GPU consumer, pero no se confirma el numero de parametros ni el pico de memoria.
- GPU recomendadas: no disponible. El modelo esta compilado para el runtime de Mobilint (linea `aries-rb`), por lo que el hardware objetivo declarado es el acelerador Aries-RB; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: previsiblemente si por tamano del artefacto, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: runtime de Mobilint con los modos `single`, `multi`, `global4` y `global8`; exportacion ONNX para motores compatibles con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos comparativos con otros modelos. Como referencia de categoria, la familia RexNet de `timm` incluye variantes como `rexnet_100`, `rexnet_130` y `rexnet_150`, y existen alternativas de clasificacion de imagen como EfficientNet, MobileNetV3 o ResNet, pero no se dispone de sus cifras en esta ficha para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/rexnet_200_nav_in1k | no disponible | no aplica | 0,81354 (release check 1.5.1) | MIT (checkpoint); Apache-2.0 (codigo timm) | Publico en Hugging Face |
| Otras variantes RexNet (timm) | no disponible | no aplica | no disponible | MIT/Apache-2.0 segun checkpoint | Publico en Hugging Face |
| EfficientNet / MobileNetV3 / ResNet | no disponible | no aplica | no disponible | no disponible | Publico en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible. Al estar entrenado sobre ImageNet-1k, es previsible que herede los sesgos de representacion y etiquetado de ese dataset, pero no hay analisis publicado en la model card.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en imagenes fuera de distribucion o en clases ambiguas; la top-1 de 0,81354 implica aproximadamente un 18,6 % de errores top-1 en ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin contexto textual ni idiomas declarados).
- Restricciones de licencia: la model card del checkpoint declara MIT, mientras que el codigo de `timm` es Apache-2.0. La publicacion de Mobilint no concede derechos adicionales; el uso comercial debe atenerse a la licencia upstream. No se registraron terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial.
- Caveat de produccion: el modelo esta compilado para el runtime de Mobilint (`aries-rb`); fuera de ese runtime solo se garantiza el artefacto ONNX, y no se documenta la equivalencia de precision entre ambos formatos.
- La model card no especifica la resolucion de entrada esperada, la normalizacion de las imagenes ni el preprocesado exacto, datos necesarios para reproducir la top-1 declarada.
- El repositorio no tiene descargas ni likes en el momento de la consulta y ocupa 0,0 GB, lo que sugiere un artefacto de publicacion reciente o de nicho; conviene validar el despliegue en el entorno objetivo antes de adoptarlo.
- La fecha de creacion y actualizacion del repositorio (diciembre de 2026) y el identificador de release check (`20261205T111608Z-74819c88`) indican que la publicacion es muy reciente; no hay historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/rexnet_200_nav_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/rexnet_200.nav_in1k/blob/aba1bbbc03214eab92f030efb88aa43bacd9d6f3/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/rexnet_200_nav_in1k
