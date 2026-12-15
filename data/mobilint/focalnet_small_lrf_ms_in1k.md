# mobilint/focalnet_small_lrf_ms_in1k

## Resumen

`focalnet_small_lrf_ms_in1k` es un modelo de clasificación de imágenes basado en la arquitectura FocalNet (Focal Modulation Networks) en su variante "small" con configuración LRF (low-resolution features) y pesos preentrenados en ImageNet-1k. Lo publica el usuario `mobilint` como una conversión del checkpoint original `timm/focalnet_small_lrf.ms_in1k`, empaquetada en formato MXQv7 para su despliegue en el runtime Aries-RB de Mobilint (aceleradores NPU).

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia radica en que ofrece un checkpoint de FocalNet ya compilado y verificado para un backend de inferencia específico (Aries-RB), con métricas de precisión registradas en el propio repositorio: 83,442 % de top-1 accuracy sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,93 % respecto al modelo de referencia.

El repositorio ocupa aproximadamente 0,1 GB y el fichero MXQ tiene un tamaño exacto de 63.378.564 bytes. No es un modelo generativo ni multimodal: es un clasificador de imagen puro, pensado para integrarse en pipelines de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FocalNet (Focal Modulation Network), variante small LRF |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propio del runtime) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (63.378.564 bytes; SHA-256 `8289f2e2d64d13a3e8ec578bf6d4d1daf0d7a32b7449a04fb3342378d43aceb8`) |

## Arquitectura y entrenamiento

FocalNet sustituye la self-attention de los transformers de visión por un mecanismo de "focal modulation": en lugar de calcular matrices de atención densas, agrega contexto mediante modulación focal jerárquica con ventanas locales y globales. La variante `small_lrf` reduce la resolución de las características en las primeras etapas para abaratar el coste computacional. El checkpoint original proviene de `timm` (PyTorch Image Models) y fue entrenado sobre ImageNet-1k con los hiperparámetros estándar de la familia FocalNet.

La publicación de Mobilint no reentrena el modelo: lo compila al formato MXQv7 para el runtime Aries-RB y verifica la precisión tras la conversión. El release check 1.5.1 (run `20261205T111608Z-9da9233e`, toolchain `2ce0bc8a4676`) reporta una retención del 99,9258 % en top-1 accuracy respecto al checkpoint de referencia, lo que indica que la cuantización/compilación introduce una degradación mínima. El modelo soporta cuatro modos de ejecución del core: `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el runtime Aries-RB de Mobilint en formato MXQv7.
- Ejecución en cuatro modos de core (`single`, `multi`, `global4`, `global8`) para adaptarse a distintos presupuestos de cómputo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo etiqueta cada imagen con una de las 1.000 clases de ImageNet, adecuado para triaje rápido en pipelines de visión con hardware NPU Aries-RB.
- Moderación de contenido visual: como primer filtro para detectar categorías de objetos o escenas antes de pasar a modelos más costosos.
- Organización y etiquetado de bibliotecas de imágenes: clasificación por lotes de fotografías para indexación automática en sistemas de gestión documental.
- Control de calidad industrial: detección de categorías de producto o defectos visuales cuando las clases de interés coinciden con las de ImageNet.
- Investigación en visión por computador: línea base reproducible para comparar arquitecturas de modulación focal frente a ViT o Swin en tareas de clasificación.
- Despliegue en dispositivos edge con NPU: al estar compilado para Aries-RB, permite inferencia de bajo consumo en equipos con acelerador Mobilint.
- Benchmarking de runtimes: referencia para medir la retención de precisión tras compilación MXQ frente al checkpoint original de timm.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,83442 (83,442 %) | ImageNet val | 50.000 |
| Retencion top-1 | 99,9258 % | ImageNet val | 50.000 |

Protocolo: `imagenet/imagenet-top1@1`, release check 1.5.1. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el fichero MXQ ocupa 63,4 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el modelo está compilado para el runtime Aries-RB de Mobilint (NPU), no para GPU estándar.
- Cabe en GPU consumer: no disponible; el formato MXQv7 no es directamente ejecutable en CUDA sin conversión.
- Opciones de despliegue: runtime Aries-RB de Mobilint con los modos `single`, `multi`, `global4` y `global8`. Para el checkpoint original en timm puede usarse PyTorch/ONNX, pero no es el artefacto publicado aquí.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| focalnet_small_lrf_ms_in1k (este) | no disponible | no aplica | 83,442 % (MXQ) | MIT | Hugging Face (mobilint) |
| timm/focalnet_small_lrf.ms_in1k | no disponible | no aplica | no disponible en la info | MIT | Hugging Face (timm) |
| ViT-Small (referencia de la misma escala) | no disponible | no aplica | no disponible en la info | Apache-2.0 (timm) | Hugging Face (timm) |
| Swin-Small (referencia de la misma escala) | no disponible | no aplica | no disponible en la info | MIT | Hugging Face (timm) |

No se dispone de cifras comparativas de los modelos alternativos en la informacion proporcionada; la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet; no generaliza a categorías fuera de ese vocabulario.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase y sesgos de anotación).
- No es un modelo generativo: no produce texto ni descripciones, solo etiquetas.
- El formato MXQv7 está atado al runtime Aries-RB; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La licencia del checkpoint es MIT según la model card, pero el código de timm es Apache-2.0; conviene revisar ambas condiciones para uso comercial.
- No se registraron términos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding; verificar antes de uso comercial.
- No hay datos publicados de latencia, throughput ni requisitos de memoria más allá del tamaño del fichero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/focalnet_small_lrf_ms_in1k
- Checkpoint original en timm: https://huggingface.co/timm/focalnet_small_lrf.ms_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/focalnet_small_lrf_ms_in1k
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
