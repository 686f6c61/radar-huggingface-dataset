# mobilint/tf_mixnet_s_in1k

## Resumen

`tf_mixnet_s_in1k` es una implementación empaquetada del clasificador de imágenes MixNet-S de la familia `timm` (PyTorch Image Models), publicada por Mobilint como artefacto listo para su runtime `aries-rb`. El modelo original es una red convolucional de la familia MixNet, diseñada para clasificación de imágenes en ImageNet-1k (1000 clases), y esta versión se distribuye en formato propietario MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8` para distintos niveles de paralelismo o cuantización del acelerador.

El paquete no incluye pesos en safetensors ni GGUF: es un binario MXQv7 de 10.408.712 bytes (aproximadamente 9,9 MiB) con SHA-256 `459e300fc63d26d2c800bef8539e7edc1cf65f2d8d534b4c0e91af08f78ab5bb`. La evaluación registrada en la release check 1.5.1 sobre ImageNet (50.000 muestras) reporta una precisión top-1 de 0,75166, con una retención del 99,32 % respecto al modelo de referencia.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un checkpoint de visión convolucional empaquetado para un runtime de hardware específico (Aries-RB de Mobilint). Resulta útil para quien despliegue inferencia de clasificación de imágenes sobre esa plataforma o necesite una referencia reproducible con métricas de precisión verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MixNet (familia MixNet-S de timm, convoluciones mixtas con kernel sizes variables) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no secuencial) |
| Tipos de cuantizacion | no disponible (formato MXQv7; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | apache-2.0 (checkpoint); código timm Apache-2.0 |
| Formato de pesos | MXQv7 (binario de 10.408.712 bytes) |
| Resolución de entrada | no disponible explícitamente (MixNet-S estándar en timm: 224x224) |
| Número de clases | 1000 (ImageNet-1k) |
| Librería | mobilint |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

MixNet-S es una red convolucional que generaliza la idea de MixConv: en lugar de usar un único tamaño de kernel por capa, cada capa agrupa convoluciones con distintos tamaños de kernel (3x3, 5x5, 7x7, 9x9, 11x11) sobre grupos de canales, lo que mejora la eficiencia parámetro/precisión frente a redes con kernels uniformes. La variante "S" es la de menor coste computacional de la familia MixNet publicada en el paper original de Tan y Le (2019).

El entrenamiento se realizó sobre ImageNet-1k según la model card. No se detallan en la información disponible el número de épocas, el esquema de aumento de datos, el optimizador ni si hubo destilación o técnicas adicionales. La versión publicada por Mobilint no es el checkpoint original de timm, sino una compilación a MXQv7 mediante su toolchain (hash `2ce0bc8a4676`) con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que presumiblemente corresponden a distintos esquemas de paralelización o cuantización del acelerador Aries-RB; la documentación disponible no detalla qué implica cada modo.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Inferencia de una sola imagen o por lotes (pipeline `image-classification`).
- Ejecución sobre el runtime `aries-rb` de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador convolucional.

## Casos de uso

- Clasificación de imágenes en el borde sobre hardware Aries-RB: el modelo está empaquetado específicamente para ese runtime, por lo que es la opción directa si se dispone de ese acelerador y se necesita un clasificador ImageNet-1k ligero (menos de 10 MiB en disco).
- Etiquetado automático de datasets: con una precisión top-1 del 75,17 % en ImageNet, puede usarse para preetiquetar imágenes en pipelines de curación de datos y reducir el trabajo manual de anotación.
- Filtrado de contenido por categoría: clasificación rápida de imágenes entrantes en un servicio para enrutar o descartar según la clase predicha (por ejemplo, separar categorías de producto en un catálogo).
- Prototipado de pipelines de visión: como baseline reproducible con métricas verificadas (release check 1.5.1, run `20261205T111608Z-e4143725`) para comparar frente a modelos propios antes de invertir en entrenamiento.
- Verificación de retención tras cuantización: el campo `retention_percent` (99,32 % en top-1) permite auditar cuánta precisión se pierde al compilar el checkpoint original a MXQv7, útil en procesos de validación de despliegue.
- Benchmarking de hardware: al estar disponible en cuatro modos de ejecución, sirve para medir throughput y latencia de Aries-RB bajo distintas configuraciones de paralelismo.
- Docencia y experimentación con CNNs eficientes: MixNet-S es un caso de estudio clásico de convoluciones con kernels mixtos; este paquete permite ejecutarlo sin depender de PyTorch.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,75166 (75,17 %) | 50.000 muestras (val) | Release check 1.5.1, run `20261205T111608Z-e4143725` |
| ImageNet-1k | Retención top-1 | 99,32 % | — | Respecto al modelo de referencia tras compilación |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El binario MXQv7 ocupa 10.408.712 bytes (aproximadamente 9,9 MiB), por lo que la huella en memoria es muy reducida, pero no se especifica el consumo exacto del runtime.
- GPU recomendadas: no disponible. El modelo está orientado al acelerador Aries-RB de Mobilint; no se indica compatibilidad con A100, H100, RTX 4090 u otras GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. El formato MXQv7 es propietario y no se documenta soporte en CUDA ni en GPUs de consumo.
- Opciones de despliegue: runtime `mobilint` / `aries-rb`. No se menciona soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, pese a que la etiqueta `onnx` aparece en los tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tf_mixnet_s_in1k (este) | no disponible | Imagen 224x224 (estándar MixNet-S) | Top-1 75,17 % en ImageNet-1k | Apache-2.0 | Hugging Face (mobilint), formato MXQv7 |
| timm/tf_mixnet_s.in1k | no disponible en la información | Imagen | no disponible en la información | Apache-2.0 (checkpoint) | Hugging Face (timm), pesos PyTorch |
| Otras variantes MixNet (MixNet-M, MixNet-L) | no disponible en la información | Imagen | no disponible en la información | Apache-2.0 (timm) | Hugging Face (timm) |

La única comparación documentada es con el checkpoint original de timm del que deriva; no se dispone de cifras de otros clasificadores (ResNet, EfficientNet, MobileNet) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: el modelo se entrenó exclusivamente en ImageNet-1k, con las clases y la distribución de ese dataset; hereda sus sesgos de representación y no está validado para dominios fuera de esas 1000 categorías.
- Alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea confiada en imágenes fuera de distribución; la precisión top-1 del 75,17 % implica aproximadamente un 25 % de errores en la primera predicción.
- Limitaciones de contexto e idioma: no hay componente textual ni multilingüe; el modelo solo procesa imágenes.
- Restricciones de licencia: la licencia declarada es Apache-2.0, pero la model card advierte de que la publicación "no otorga derechos adicionales" y que la licencia upstream de timm sigue siendo aplicable. No se registró un hallazgo sobre los términos del dataset de entrenamiento (ImageNet-1k), lo que conviene revisar antes de un uso comercial.
- Formato propietario: los pesos están en MXQv7, no en safetensors ni GGUF; la portabilidad fuera del runtime `mobilint`/`aries-rb` no está garantizada.
- Documentación escasa: no se detallan parámetros totales, resolución de entrada exacta, ni el significado técnico de los modos `single`, `multi`, `global4` y `global8`.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_mixnet_s_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/tf_mixnet_s.in1k/blob/1ed2d414d345ab199428f7ea1e3851fac9a920ed/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_mixnet_s_in1k
