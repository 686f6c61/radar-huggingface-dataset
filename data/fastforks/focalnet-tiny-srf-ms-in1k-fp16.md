# fastforks/focalnet-tiny-srf-ms-in1k-fp16

## Resumen

`fastforks/focalnet-tiny-srf-ms-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/focalnet_tiny_srf.ms_in1k` de Microsoft, publicado por el usuario `fastforks`. No se trata de un modelo nuevo ni reentrenado: es el mismo conjunto de pesos de FocalNet Tiny (variante SRF, entrenada en ImageNet-1k) con los tensores convertidos a FP16 y los vectores y tensores sensibles a precisión mantenidos en FP32. El objetivo es exclusivamente reducir el tamaño del checkpoint (de 113,73 MB a 57,00 MB) para abaratar descarga y almacenamiento en inferencia CUDA FP16.

FocalNet (Focal Neural Network) es una arquitectura de visión por computador propuesta por Microsoft Research que sustituye la autoatención de los Vision Transformer por un mecanismo de "focal modulation" con agregación jerárquica multi-escala. La variante `tiny_srf` corresponde a un modelo pequeño con campos receptivos pequeños ("small receptive field"), pensado para tareas de clasificación de imágenes y como backbone para detección y segmentación.

Su relevancia es práctica y acotada: sirve a quienes ya usan el modelo original de `timm` y quieren un artefacto más ligero con salidas numéricamente equivalentes en FP16, según la validación del propio autor. No aporta capacidades nuevas respecto al checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FocalNet (focal modulation, vision backbone tipo transformer sin autoatencion) |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; el checkpoint FP16 pesa 57,00 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles a precision en FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es `timm/focalnet_tiny_srf.ms_in1k`, un FocalNet de tamano tiny con configuracion SRF (small receptive field) entrenado por Microsoft sobre ImageNet-1k (1.000 clases). FocalNet reemplaza la autoatencion global de los ViT por un modulo de focal modulation que agrega informacion visual de forma jerarquica mediante convoluciones profundas y compuertas de modulacion, lo que reduce el coste computacional respecto a la atencion cuadratica. La variante SRF emplea ventanas de agregacion mas pequenas, adecuada para resoluciones moderadas.

Esta publicacion concreta no incluye entrenamiento adicional: es una conversion de precision realizada el 2026-12-17 sin reentrenamiento. El autor indica que los vectores y determinados tensores sensibles a la precision permanecen en FP32. La validacion se hizo en una RTX 5060 Ti comparando el checkpoint original cargado en CUDA FP16 con esta copia, obteniendo tensores de salida y salidas golden identicos en dos modos: "portable" (212 tensores, 1 llamada golden) y "kernels" (294 tensores, 2 llamadas golden).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (modelo base `ms_in1k`).
- Extraccion de caracteristicas visuales como backbone para tareas downstream (deteccion, segmentacion, clasificacion fine-tuned).
- Inferencia en CUDA FP16 con salidas equivalentes al checkpoint original, segun la validacion del autor.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling: es un modelo puramente visual.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en las 1.000 clases de ImageNet con un checkpoint de 57 MB, adecuado para entornos con restricciones de almacenamiento o ancho de banda.
- Backbone para fine-tuning en dominios especificos: al ser un FocalNet tiny, puede reentrenarse o adaptarse para clasificacion medica, industrial o de producto con coste computacional bajo.
- Inferencia en GPU de gama media: su tamano reducido y su formato FP16 permiten desplegarlo en tarjetas consumer como la RTX 5060 Ti citada por el autor, sin necesidad de GPUs de datacenter.
- Pipelines de vision embebidos en servidores con VRAM limitada: al ocupar 57 MB en disco y una fraccion minima de VRAM, es viable ejecutar varias instancias en paralelo en una sola GPU.
- Prototipado rapido con `timm`: al mantener la compatibilidad con el checkpoint base y la misma salida en FP16, sirve para validar pipelines de vision antes de escalar a modelos mayores.
- Deteccion y segmentacion como feature extractor: el modelo puede integrarse como columna vertebral en frameworks como Detectron2 o MMDetection para tareas de vision densa.
- Reduccion de costes de almacenamiento en registries internos: la conversion reduce el checkpoint a la mitad (113,73 MB a 57,00 MB), util para espejos locales de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia numerica en CUDA FP16 frente al checkpoint original en una RTX 5060 Ti (tensores de salida y salidas golden identicos en los modos "portable" y "kernels"), sin metricas de precision como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint FP16 pesa 57,00 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre, dependiendo del tamano de lote y resolucion de entrada.
- GPU recomendadas: cualquier GPU CUDA moderna; el autor valido en una RTX 5060 Ti. Tambien es viable en GPUs consumer como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con soporte CUDA FP16.
- Opciones de despliegue: el modelo se distribuye en safetensors y libreria `fastforks`; al derivar de `timm`, puede cargarse con la libreria `timm` de PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/focalnet-tiny-srf-ms-in1k-fp16 | no disponible (checkpoint 57,00 MB) | no aplica (vision) | equivalente al base en FP16 segun autor | MIT | Hugging Face |
| timm/focalnet_tiny_srf.ms_in1k | no disponible (checkpoint 113,73 MB) | no aplica (vision) | referencia original en ImageNet-1k | MIT | Hugging Face |
| Otros backbones tiny de vision (p. ej. ViT-tiny, Swin-tiny) | no disponible en la informacion proporcionada | no aplica (vision) | no disponible | variable | Hugging Face / timm |

La comparativa se limita al checkpoint original de `timm`, del que esta publicacion es una conversion directa sin cambios de arquitectura ni de rendimiento esperado. No se dispone de datos de benchmarks para comparar con otras arquitecturas de vision de tamano similar.

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: no aporta mejoras de rendimiento ni capacidades respecto a `timm/focalnet_tiny_srf.ms_in1k`.
- La equivalencia numerica solo se valido en CUDA FP16 en una RTX 5060 Ti; en otros modos (CPU, FP32, otros kernels) no se garantiza identidad exacta con el original.
- Los vectores y tensores sensibles a la precision se mantienen en FP32, por lo que la reduccion de tamano no es completa.
- Modelo puramente visual: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright del publicador original (Microsoft) incluido en el fichero LICENSE.
- El modelo base esta entrenado en ImageNet-1k, por lo que hereda los sesgos de ese dataset y su dominio de clases cerrado.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas fuera de la distribucion de entrenamiento; no hay datos de calibracion publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la libreria `fastforks` es poco comun; conviene verificar la integridad del checkpoint (SHA-256 esperado `54147be8fd0588ff958a430990b0b45635916616129ee12e6a329ec60631b31c`) antes de usarlo en produccion.
- No se especifica el pipeline de Hugging Face ni los idiomas soportados, lo que confirma que no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/focalnet-tiny-srf-ms-in1k-fp16
- Modelo base: https://huggingface.co/timm/focalnet_tiny_srf.ms_in1k
- README del modelo base: https://huggingface.co/timm/focalnet_tiny_srf.ms_in1k/blob/de75c3a73e9ed84fee554a7138d4bac119751645/README.md
- Checkpoint original: https://huggingface.co/timm/focalnet_tiny_srf.ms_in1k/resolve/de75c3a73e9ed84fee554a7138d4bac119751645/model.safetensors
- Licencia original de Microsoft: https://raw.githubusercontent.com/microsoft/FocalNet/e8514bdcfe1eb6e7e110403e9f2972c67dfed1c3/LICENSE
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
