# mobilint/darknet53_c2ns_in1k

## Resumen

`darknet53_c2ns_in1k` es un modelo de clasificacion de imagenes de tipo CNN basado en la arquitectura Darknet-53 (familia CSPNet), derivado del checkpoint `timm/darknet53.c2ns_in1k` del repositorio `pytorch-image-models` (timm) de Hugging Face. Lo publica la organizacion `mobilint` como artefacto compilado para su stack de inferencia (libreria `mobilint`, formato MXQv7, acelerador `aries-rb`), no como pesos entrenables en PyTorch.

El modelo resuelve la tarea estandar de clasificacion de imagen en ImageNet-1k (1000 clases) y su interes practico reside en que se distribuye ya compilado y verificado en un pipeline de release concreto: la ficha reporta una precision top-1 de 0,80244 sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,65 % respecto al modelo de referencia. El artefacto ocupa 42,84 MB (42.844.120 bytes), lo que indica una carga cuantizada/empaquetada orientada a despliegue en hardware de borde del fabricante.

Su relevancia es limitada para la comunidad general de IA generativa: no es un modelo de lenguaje, no tiene capacidades de generacion de texto ni de razonamiento, y su utilidad se circunscribe a pipelines de vision por computador que acepten el formato MXQv7 y el runtime de Mobilint. Para quien necesite un backbone de clasificacion ImageNet en formato ONNX/timm clasico, el checkpoint original de timm es la referencia directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN Darknet-53, categoria CSPNet (segun metadatos del release) |
| Parametros totales | no disponible (el artefacto MXQ pesa 42.844.120 bytes; el numero de parametros del checkpoint original no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); el upstream timm se distribuye en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Darknet-53 en su variante `c2ns` (CSPNet, Cross Stage Partial Network), una red convolucional profunda con bloques residuales y conexiones parciales entre etapas, disenada originalmente como backbone de deteccion (YOLOv3) y reutilizada aqui para clasificacion. El modelo procede del zoo de `timm` (`darknet53.c2ns_in1k`) y se entreno sobre ImageNet-1k (1000 clases), segun declara la model card de origen.

La publicacion de Mobilint no reentrena el modelo: toma el checkpoint de timm, lo compila a su formato MXQv7 y lo somete a una verificacion de release (release 1.5.1, run `20261205T111608Z-08fcbbd6`, toolchain `2ce0bc8a4676`). El artefacto soporta los modos de ejecucion `single`, `multi`, `global4` y `global8`, que corresponden a esquemas de despliegue del runtime (procesamiento de una o varias imagenes, y modos de agregacion global). La retencion de precision reportada frente al modelo de referencia es del 99,65 % en top-1, lo que sugiere una perdida minima por la compilacion/cuantizacion.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales mediante el backbone convolucional (utilizable como feature extractor si el runtime lo expone).
- Inferencia en los modos `single`, `multi`, `global4` y `global8` del runtime Mobilint.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.
- No dispone de modo de vision generativa ni de salida en lenguaje natural; la salida es una distribucion de probabilidad sobre clases.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware de borde: el artefacto MXQv7 de 42,84 MB cabe en memoria de dispositivos empotrados y se ejecuta con el runtime de Mobilint, lo que permite desplegar clasificacion ImageNet sin convertir pesos ni gestionar dependencias de PyTorch.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias predefinidas antes de almacenarlas o publicarlas, usando la precision top-1 del 80,2 % como umbral de confianza para derivar a revision humana.
- Etiquetado automatico de datasets: pre-etiquetar grandes volumenes de imagenes con las clases de ImageNet para acelerar la curacion de datos, aceptando el ruido de un modelo de 80 % top-1 y aplicando umbrales de confianza.
- Backbone para tareas derivadas: usar las caracteristicas de Darknet-53 como base para clasificadores o detectores personalizados en pipelines que ya integren el runtime de Mobilint.
- Verificacion de integridad de despliegue: el artefacto incluye SHA-256 (`032c08e2...bbac1`) y metadatos de release, lo que permite auditar que el modelo ejecutado en produccion es exactamente el validado.
- Benchmarking de hardware: servir como carga de referencia de clasificacion para medir latencia y throughput de los aceleradores `aries-rb` en modos `single`/`multi`/`global4`/`global8`.
- Clasificacion en entornos sin GPU: al ser un modelo CNN pequeno y compilado, es adecuado para CPU o aceleradores dedicados donde no se quiere desplegar un stack de deep learning completo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,80244 | ImageNet (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-08fcbbd6` |
| Retencion top-1 | 99,65 % | ImageNet | Respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto pesa 42,84 MB, por lo que la huella de memoria es del orden de decenas de MB mas las activaciones intermedias.
- GPU recomendadas: no se especifican; el modelo esta orientado al acelerador `aries-rb` de Mobilint y a su runtime propietario.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del artefacto, pero no hay datos publicados de compatibilidad con CUDA/ROCm ni con GPU concretas (RTX 4090, etc.).
- Opciones de despliegue: runtime `mobilint` (libreria declarada en la model card) y formato MXQv7; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|---|
| `mobilint/darknet53_c2ns_in1k` | Darknet-53 (CSPNet) | no disponible | no aplica | 0,80244 | Apache-2.0 | MXQv7 |
| `timm/darknet53.c2ns_in1k` | Darknet-53 (CSPNet) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | PyTorch/safetensors |
| `timm/darknet53.a86_in1k` | Darknet-53 | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | PyTorch/safetensors |
| ResNet-50 (referencia de la categoria) | CNN residual | ~25,6 M | no aplica | ~76-80 % segun variante | variable | PyTorch/ONNX |

La comparativa se limita a los datos disponibles: no se han proporcionado resultados de benchmarks de los modelos alternativos en la informacion de esta busqueda, por lo que las cifras de terceros deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto, no tiene ventana de contexto y no sirve para tareas de lenguaje.
- Precision top-1 del 80,2 %: insuficiente para decisiones automatizadas de alta criticidad sin revision humana o umbrales de confianza.
- Sesgos heredados de ImageNet-1k: el dataset de entrenamiento tiene sesgos conocidos de representacion y etiquetado; el modelo puede degradarse en dominios fuera de distribucion (imagenes medicas, industriales, baja resolucion, etc.).
- Riesgo de clasificacion erronea en clases visualmente proximas y en imagenes con oclusion o iluminacion adversa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte que la licencia upstream de timm sigue siendo aplicable y que la publicacion no concede derechos adicionales; no se registraron terminos del dataset de entrenamiento en el onboarding.
- Dependencia del runtime `mobilint` y del formato MXQv7: el artefacto no es portable a PyTorch, ONNX Runtime o TensorRT sin reconversion, y la compatibilidad con hardware distinto de `aries-rb` no esta documentada.
- El campo de idiomas figura como no disponible en los metadatos de Hugging Face, aunque no es aplicable a un modelo de vision.
- No se detalla el esquema de cuantizacion ni si el artefacto es de precision reducida (int8, fp16), lo que impide estimar el impacto exacto en precision fuera de la retencion reportada.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica una publicacion reciente y sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/darknet53_c2ns_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/darknet53.c2ns_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/darknet53_c2ns_in1k
