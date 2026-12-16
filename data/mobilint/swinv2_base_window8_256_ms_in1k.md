# mobilint/swinv2_base_window8_256_ms_in1k

## Resumen

`mobilint/swinv2_base_window8_256_ms_in1k` es una publicacion del modelo de clasificacion de imagenes Swin Transformer V2 (variante base, ventana de 8 y resolucion 256) que Mobilint distribuye en su formato propietario MXQv7 para su acelerador Aries-RB. El modelo original procede de la biblioteca timm (PyTorch Image Models) de Hugging Face, donde se publica como `timm/swinv2_base_window8_256.ms_in1k`, entrenado sobre ImageNet-1k.

El interes de esta ficha no esta en el modelo en si (un backbone de vision bien conocido de 2021-2022) sino en el empaquetado: Mobilint convierte el checkpoint de timm a su formato MXQ (MXQv7) con modos de ejecucion `single`, `multi`, `global4` y `global8`, y publica una verificacion de release con una precision top-1 de 0,84176 sobre las 50.000 imagenes de validacion de ImageNet, lo que supone una retencion del 99,92 % respecto al modelo de referencia. Es, por tanto, un artefacto de despliegue para hardware especifico, no un modelo nuevo.

La relevancia practica es limitada fuera del ecosistema Mobilint: el repositorio ocupa 0,1 GB, no tiene descargas ni likes, y su libreria (`mobilint`) no es estandar en el ecosistema de inferencia. Para quien trabaje con Aries-RB, en cambio, ofrece un clasificador ImageNet validado y con hash verificable; para el resto, conviene usar el checkpoint original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (jerarquica con ventanas desplazadas), variante base, window size 8, resolucion de entrada 256 |
| Parametros totales | no disponible (la variante "base" de SwinV2 ronda los 88 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 256x256) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | MIT (checkpoint); el codigo de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); checkpoint original en timm en formato PyTorch/safetensors |
| Tamano del repositorio | 0,1 GB (114.143.300 bytes, SHA-256 `f07b4185cfa511ea7f15f270845f071351c9bff5da1023abbd0b6d93fabdd151`) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

Swin Transformer V2 es una arquitectura de vision jerarquica que construye representaciones por etapas combinando atencion por ventanas desplazadas (shifted windows) con fusion de parches. La variante `base_window8_256_ms_in1k` usa un tamano de ventana de 8 y una resolucion de entrada de 256 px, y fue entrenada con el recetario "ms" (multi-scale) de timm sobre ImageNet-1k. El checkpoint original es el publicado en `timm/swinv2_base_window8_256.ms_in1k`.

Mobilint no reentrena el modelo: lo convierte al formato MXQv7 para su acelerador Aries-RB y lo valida con su toolchain (release 1.5.1, run `20261205T111608Z-8c38faf4`, hash de toolchain `2ce0bc8a4676`). El esquema de compilacion cubre la inferencia completa (`inference_scheme: all`) y expone cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), que en el contexto de un NPU suelen corresponder a distintas estrategias de paralelismo o reparto de trabajo entre nucleos; la model card no detalla su semantica. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni ajuste posterior: el artefacto es puramente un checkpoint de clasificacion convertido y verificado.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (top-1 de 0,84176 sobre el conjunto de validacion completo de 50.000 imagenes).
- Extraccion de caracteristicas visuales jerarquicas, aprovechable como backbone para tareas posteriores (deteccion, segmentacion, retrieval) si se reutiliza el checkpoint original de timm.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling: es un modelo exclusivamente discriminativo de vision.
- No dispone de capacidades multilingues ni de modalidad de audio.
- No se documenta modo de pensamiento (thinking), agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Aries-RB: el modelo llega ya compilado en MXQv7 con modos de ejecucion predefinidos, de modo que un pipeline de inspeccion visual puede desplegarse sin pasar por la conversion desde PyTorch.
- Control de calidad industrial: clasificar imagenes de linea de produccion en categorias de defecto o producto; la precision top-1 de 0,84176 sobre ImageNet sirve como referencia del comportamiento del backbone antes de un ajuste fino.
- Moderacion y etiquetado automatico de contenido: preclasificar imagenes en categorias amplias para priorizar revision humana, usando el modelo como primera etapa de un pipeline de filtrado.
- Organizacion y busqueda de archivos multimedia: generar etiquetas top-k por imagen para indexar bibliotecas fotograficas y habilitar busqueda por categoria.
- Backbone para transfer learning en vision: partir del checkpoint original de timm (misma arquitectura y pesos) y sustituir la cabeza de clasificacion para tareas especificas con datasets propios mas pequenos.
- Validacion de despliegue en NPU: usar el modelo como referencia de release check (hash SHA-256 y run de evaluacion documentados) para comprobar que el toolchain de Mobilint reproduce la precision esperada tras una actualizacion.
- Clasificacion en dispositivos de borde con Aries-RB: el peso del artefacto (114 MB) y los modos de ejecucion permiten integrarlo en equipos con recursos limitados siempre que cuenten con el acelerador soportado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al release check de Mobilint sobre ImageNet (50.000 muestras de validacion):

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet val, 50.000 muestras) | 0,84176 |
| Retencion de top-1 respecto al modelo de referencia | 99,9193 % |
| Protocolo | `imagenet/imagenet-top1@1` |
| Conjunto de evaluacion | `imagenet/val/all-50000` |
| Release / run | 1.5.1 / `20261205T111608Z-8c38faf4` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, throughput, latencia o precision en datasets distintos de ImageNet) ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa 114 MB en MXQv7, pero no se especifica el consumo de memoria en ejecucion ni el espacio de activaciones para entradas de 256x256.
- GPU recomendadas: el modelo esta empaquetado para el acelerador Aries-RB de Mobilint; no se documenta soporte para GPU convencionales en esta publicacion.
- Compatibilidad con GPU de consumo: no disponible. Para ejecutar el modelo original en GPU (RTX 4090, A100, H100, etc.) habria que usar el checkpoint de timm, no el MXQv7.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`; para el checkpoint original, PyTorch/timm. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a este artefacto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet (referencia) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/swinv2_base_window8_256_ms_in1k | no disponible (variante base de SwinV2) | 256x256 | 0,84176 (release check Mobilint) | MIT (checkpoint), Apache-2.0 (codigo timm) | MXQv7 para Aries-RB |
| timm/swinv2_base_window8_256.ms_in1k | no disponible (misma arquitectura) | 256x256 | no disponible en la informacion proporcionada | MIT (checkpoint), Apache-2.0 (codigo) | PyTorch/safetensors en Hugging Face |
| Otros backbones de vision de tamano comparable (p. ej. ConvNeXt-Base, ViT-Base) | no disponible | 224-256 | no disponible | variable | no disponible |

La comparativa se limita al modelo de origen, porque la informacion proporcionada no incluye datos de rendimiento de alternativas. En la practica, el MXQv7 de Mobilint y el checkpoint de timm son el mismo modelo en dos formatos: el primero solo es util en Aries-RB, el segundo en cualquier entorno PyTorch.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet: no responde a preguntas, no genera texto y no admite instrucciones en lenguaje natural.
- Riesgo de alucinacion en el sentido habitual de los LLM: no aplica, pero si existe el riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de la distribucion de ImageNet.
- Sesgos conocidos: los heredados de ImageNet-1k (desequilibrio de clases, sesgos culturales y de representacion en el dataset de entrenamiento); la model card no documenta analisis de sesgo.
- Restricciones de licencia: el checkpoint declara MIT, pero el codigo de timm es Apache-2.0 y la model card advierte de que "la licencia upstream sigue siendo aplicable; la publicacion no concede derechos adicionales". No se registraron terminos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial.
- Dependencia de hardware propietario: el formato MXQv7 y los modos de ejecucion solo tienen sentido con el toolchain y el acelerador de Mobilint; fuera de ese entorno el artefacto no es directamente utilizable.
- Documentacion escasa: no se detallan esquemas de cuantizacion, requisitos de memoria, latencia ni el significado exacto de los modos `single`, `multi`, `global4` y `global8`.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o de incidencias resueltas.
- Fecha de creacion declarada en 2026-12-16, posterior a la mayoria de referencias del ecosistema; conviene confirmar la vigencia del toolchain asociado antes de integrarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/swinv2_base_window8_256_ms_in1k
- Modelo de origen en timm: https://huggingface.co/timm/swinv2_base_window8_256.ms_in1k
- README del modelo de origen (commit referenciado): https://huggingface.co/timm/swinv2_base_window8_256.ms_in1k/blob/62a4492913c5c64d5b14c9b10c7fd947be4f5a43/README.md
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mobilint/mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swinv2_base_window8_256_ms_in1k
