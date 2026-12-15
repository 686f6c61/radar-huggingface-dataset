# mobilint/hrnet_w18_ssld_paddle_in1k

## Resumen

`mobilint/hrnet_w18_ssld_paddle_in1k` es una redistribución del modelo de clasificación de imágenes HRNet-W18 con destilación SSLD, originalmente entrenado en PaddlePaddle sobre ImageNet-1k y convertido a formato timm. La publicación la realiza mobilint como artefacto compilado en su formato propietario MXQv7 para su plataforma de aceleración ARIES-RB, no como pesos entrenados desde cero por mobilint.

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases (ImageNet-1k) con una arquitectura HRNet de 18 canales base, caracterizada por mantener representaciones de alta resolución en paralelo a lo largo de toda la red. Su relevancia es limitada: se trata de un artefacto de despliegue para hardware específico, con 0 descargas y 0 likes en el momento de la consulta, y sin model card descriptiva más allá de los metadatos de licencia y evaluación.

La información disponible se limita a los datos de la model card: origen timm/PaddleClas, licencia declarada MIT en la tarjeta del checkpoint (con código Apache-2.0 de timm), formato MXQv7 y una precisión top-1 de 0,8177 sobre las 50.000 muestras de validación de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet-W18 (High-Resolution Network, 18 canales base), destilacion SSLD |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto compilado en MXQv7) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de lenguaje) |
| Licencia | MIT declarada en la tarjeta del checkpoint; codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado de mobilint); origen timm/Paddle |
| Tamano del artefacto | 43.252.065 bytes (SHA-256 `46634d47e546e09850eecd8184943b642dc661cc9cf1739f90e43317b2b53284`) |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de entrenamiento | ImageNet-1k (segun la model card) |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

HRNet (High-Resolution Network) es una red convolucional disenada para tareas de vision densa que mantiene una rama de alta resolucion desde la entrada hasta la salida, fusionando de forma repetida representaciones de distintas resoluciones mediante intercambios entre ramas paralelas. La variante W18 emplea 18 canales base, lo que la sitúa en el extremo ligero de la familia HRNet.

Segun la model card, los pesos proceden de PaddleClas y fueron entrenados con destilacion SSLD (Self-Supervised Learning Distillation) sobre ImageNet-1k en PaddlePaddle, y posteriormente convertidos por timm. No se dispone de datos sobre el numero de tokens (no aplica), composicion exacta del dataset, ni sobre si hubo tecnicas adicionales de aumento o regularizacion. La innovacion destacable es la propia destilacion SSLD, que mejora la precision de una red pequena aprovechando el conocimiento de un modelo profesor mas grande. El artefacto publicado por mobilint es una compilacion a MXQv7 con modos de ejecucion `single`, `multi`, `global4` y `global8`, orientada a su hardware ARIES-RB.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales de alta resolucion gracias al diseno multi-rama de HRNet.
- Ejecucion compilada en hardware ARIES-RB de mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni componente de lenguaje.
- No dispone de modo de pensamiento, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware ARIES-RB: el artefacto MXQv7 esta compilado especificamente para esta plataforma, por lo que se usaria como modulo de inferencia de bajo consumo en dispositivos con ese acelerador.
- Etiquetado automatico de conjuntos de imagenes: con una precision top-1 de 0,8177 en ImageNet-1k, el modelo puede pre-etiquetar lotes de imagenes para revision humana posterior en tareas de curacion de datasets.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes en categorias predefinidas dentro de pipelines de moderacion, aprovechando el bajo coste de una red W18.
- Extraccion de caracteristicas para tareas descendentes: las representaciones de alta resolucion de HRNet pueden servir como backbone congelado para clasificacion, segmentacion o deteccion en dominios especificos tras un ajuste fino.
- Clasificacion en el borde (edge): el tamano del artefacto (43,25 MB) y la arquitectura ligera permiten despliegue en dispositivos con recursos limitados cuando se compila para el acelerador objetivo.
- Benchmarking de la toolchain de mobilint: el modelo se publica como parte de un "release check" con run ID y hash de toolchain, por lo que sirve para validar la cadena de compilacion y evaluacion de la plataforma.
- Verificacion de integridad de despliegue: el SHA-256 y el protocolo de evaluacion documentados permiten reproducir la medicion de precision en un entorno controlado.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del release check 1.5.1 (run `20261205T111608Z-0263d941`, toolchain `2ce0bc8a4676`) sobre el conjunto de validacion de ImageNet con 50.000 muestras:

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,8177 |
| Retention percent (top-1) | 99,6563 % |
| Protocolo | `imagenet/imagenet-top1@1` |
| Conjunto de evaluacion | `imagenet/val/all-50000` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto ocupa 43,25 MB, por lo que el consumo de memoria sera del orden de decenas de MB en funcion del modo y del tamano de lote.
- GPU recomendadas: no disponible; el artefacto esta compilado para el acelerador ARIES-RB de mobilint, no para GPU genericas.
- Cabe en GPU consumer: no disponible; el formato MXQv7 no es un formato estandar de PyTorch/ONNX ejecutable directamente en CUDA sin la toolchain de mobilint.
- Opciones de despliegue: runtime de mobilint para ARIES-RB con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/hrnet_w18_ssld_paddle_in1k | no disponible | no aplica | 0,8177 (segun release check) | MIT (checkpoint) / Apache-2.0 (timm) | Hugging Face, formato MXQv7 |
| timm/hrnet_w18_ssld.paddle_in1k | no disponible | no aplica | no disponible en la informacion | MIT (checkpoint) / Apache-2.0 (timm) | Hugging Face, pesos timm |
| Otras variantes HRNet-W18 de timm | no disponible | no aplica | no disponible en la informacion | Apache-2.0 (timm) | Hugging Face |

La comparativa se limita al modelo upstream de timm, del que este artefacto deriva. No se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto esta compilado en formato MXQv7 para hardware ARIES-RB; no es directamente utilizable en GPU o CPU convencionales sin la toolchain de mobilint.
- La licencia presenta una ambiguedad documentada: la tarjeta del checkpoint declara MIT, mientras que el codigo de timm es Apache-2.0 y PaddleClas es Apache-2.0. La model card indica que "la licencia upstream sigue siendo aplicable; la publicacion no otorga derechos adicionales".
- No se registraron terminos de dataset en el onboarding; el entrenamiento se realizo sobre ImageNet-1k, cuyos terminos de uso deben verificarse por separado.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificacion erronea en clases fuera de la distribucion de ImageNet-1k.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los sesgos de ImageNet-1k.
- Limitaciones de idioma: no aplica (modelo de vision sin componente linguistico).
- No se documentan requisitos de version de runtime, dependencias ni instrucciones de uso en la model card.
- El modelo tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma marca temporal (2026-12-15), lo que sugiere una publicacion automatizada sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hrnet_w18_ssld_paddle_in1k
- Modelo upstream en timm: https://huggingface.co/timm/hrnet_w18_ssld.paddle_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hrnet_w18_ssld_paddle_in1k
