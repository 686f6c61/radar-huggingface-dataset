# mobilint/regnety_002_pycls_in1k

## Resumen

`regnety_002_pycls_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura RegNetY, originalmente entrenado en ImageNet-1k por el equipo de `timm` (PyTorch Image Models) y redistribuido por Mobilint como artefacto compilado en formato MXQ para su acelerador NPU ARIES-RB. El modelo no es una creacion nueva de Mobilint: es un paquete de despliegue que empaqueta el checkpoint RegNetY-002 de `timm` en un contenedor MXQv7 (15,3 MB) listo para ejecucion en hardware de inferencia de borde.

Su relevancia es practica: permite ejecutar un clasificador de imagenes de 0,7M de parametros con un 69,95 % de top-1 en ImageNet-1k sobre NPUs ARIES, con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`). No es un modelo de lenguaje ni multimodelo generativo; es un clasificador visual compacto orientado a despliegue en produccion en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional con bloques residuales y Squeeze-and-Excitation) |
| Parametros totales | 0,7 M (aprox., segun variante RegNetY-002) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no texto) |
| Tipos de cuantizacion | MXQv7 compilado; modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (clasificacion de imagenes) |
| Licencia | MIT (checkpoint); codigo de `timm` bajo Apache-2.0 |
| Formato de pesos | MXQv7 (15.309.733 bytes, SHA-256 `c6c740b2...15aeec3`) |

## Arquitectura y entrenamiento

RegNetY es una familia de redes convolucionales disenada por diseno parametrizado (design space exploration) que optimiza profundidad, anchura y resolucion bajo restricciones de computo. La variante `002` es la mas pequena de la familia, con bloques residuales y modulos de Squeeze-and-Excitation. El entrenamiento original se realizo sobre ImageNet-1k con recetas estandar de `timm` (aumento de datos, regularizacion y optimizacion con SGD/AdamW segun la receta `pycls_in1k`), sin RLHF ni DPO (no aplica a un clasificador).

La aportacion de Mobilint no es de entrenamiento sino de compilacion: el checkpoint se convierte a MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-dbe4787b`) para ejecutarse en NPUs ARIES-RB. La retencion de precision declarada es del 99,47 % respecto al modelo de referencia, lo que indica una perdida minima de exactitud tras la compilacion.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia en NPU ARIES-RB mediante el runtime `mobilint`.
- Cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`, orientados a distintos niveles de paralelismo o lotes.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un modelo multimodal ni de vision-lenguaje: solo produce logits de clasificacion.

## Casos de uso

- Clasificacion en dispositivos de borde: el modelo cabe en 15 MB y se ejecuta en NPU ARIES-RB, lo que permite clasificar imagenes en camaras, sensores industriales o dispositivos IoT sin depender de la nube.
- Filtrado previo en pipelines de vision: usar el clasificador como etapa rapida para descartar o etiquetar imagenes antes de pasar a modelos mas costosos (deteccion, segmentacion o VLM).
- Monitorizacion industrial: clasificacion de piezas o defectos visuales en lineas de produccion donde la latencia y el consumo son criticos.
- Clasificacion de fauna o flora en camaras trampa: el bajo coste computacional permite ejecucion continua en dispositivos alimentados por bateria.
- Etiquetado automatico de conjuntos de datos: pre-etiquetar imagenes con las 1.000 clases de ImageNet para acelerar la anotacion manual.
- Prototipado de pipelines de vision en NPU: validar el toolchain MXQv7 y los modos `single`/`multi`/`global4`/`global8` antes de portar modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,6995 (69,95 %) | ImageNet val | 50.000 |
| Retencion top-1 | 99,47 % | ImageNet val | 50.000 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto MXQv7 ocupa 15,3 MB; el modelo cabe holgadamente en cualquier NPU o GPU moderna.
- GPU recomendadas: no aplica directamente; el modelo esta compilado para NPU ARIES-RB de Mobilint. Para ejecucion en GPU seria necesario usar el checkpoint original de `timm` en PyTorch.
- Cabe en GPU consumer: si, en cualquier GPU consumer si se usa el checkpoint `timm` original (0,7M de parametros).
- Opciones de despliegue: runtime `mobilint` sobre ARIES-RB; en GPU/CPU, el checkpoint `timm/regnety_002.pycls_in1k` via PyTorch o exportacion a ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Top-1 ImageNet | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnety_002_pycls_in1k (este) | ~0,7 M | 69,95 % | no aplica | MIT / Apache-2.0 | MXQv7 en HF; checkpoint en timm |
| regnety_004 | ~4,3 M | ~74 % (referencia timm) | no aplica | MIT / Apache-2.0 | timm |
| MobileNetV3-Small | ~2,5 M | ~67,7 % | no aplica | Apache-2.0 | timm, torchvision |
| EfficientNet-B0 | ~5,3 M | ~77,7 % | no aplica | Apache-2.0 | timm, torchvision |

Los datos de comparativas de modelos similares provienen de referencias publicas de `timm` y no de la informacion proporcionada; deben verificarse antes de usarse en produccion.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no generaliza a categorias fuera de ese vocabulario.
- Riesgo de sesgo heredado del dataset ImageNet-1k (sesgos de representacion, etiquetas ruidosas).
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling.
- La licencia del checkpoint es MIT, pero el codigo de `timm` es Apache-2.0; revisar ambas antes de redistribuir.
- El modelo esta compilado para NPU ARIES-RB; fuera de ese hardware requiere usar el checkpoint original de `timm`.
- No hay datos publicados de latencia, throughput ni consumo energetico en la informacion disponible.
- La retencion del 99,47 % indica una perdida minima, pero no se detalla el protocolo de calibracion ni el impacto por clase.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnety_002_pycls_in1k
- Checkpoint original en timm: https://huggingface.co/timm/regnety_002.pycls_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnety_002_pycls_in1k
