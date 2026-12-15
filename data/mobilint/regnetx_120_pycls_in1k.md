# mobilint/regnetx_120_pycls_in1k

## Resumen

RegNetX-120 (`regnetx_120_pycls_in1k`) es un modelo de clasificación de imágenes de la familia RegNetX, originalmente entrenado por el equipo de Facebook AI Research sobre ImageNet-1k y distribuido en formato PyTorch mediante la librería `timm`. Esta ficha concreta corresponde a la republicación realizada por Mobilint, que convierte el checkpoint original a su formato propietario MXQ (versión 7) para su despliegue en sus aceleradores Aries-RB.

El modelo resuelve el problema clásico de clasificación de imágenes en 1.000 categorías de ImageNet. Su relevancia radica en que permite ejecutar un backbone RegNetX de tamaño medio (unos 24,7 millones de parámetros) sobre hardware de inferencia especializado de Mobilint, con modos de compilación `single`, `multi`, `global4` y `global8`, y con una precisión top-1 verificada de 0,79554 sobre las 50.000 imágenes de validación de ImageNet.

No es un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento. Es un clasificador de imágenes puro, pensado para integración en pipelines de visión por computador y despliegue en edge o en aceleradores dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX (red convolucional con diseño de espacios de diseño, sin bloques de atención) |
| Parametros totales | 24,7 M (arquitectura RegNetX-120 de timm; no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin idioma) |
| Licencia | MIT (el código de timm es Apache-2.0; el checkpoint declara MIT) |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el upstream de timm es safetensors/PyTorch |
| Resolución de entrada | no disponible explícitamente (típicamente 224x224 en la familia RegNetX de timm) |
| Numero de clases | 1.000 (ImageNet-1k) |
| Tamano del checkpoint | 167.777.124 bytes (~160 MB) |
| SHA-256 | 093aeaf0e6b078863f9c6e04a2503479404cd64c79f367535b3bc08ea4eea79e |

## Arquitectura y entrenamiento

RegNetX es una familia de redes neuronales convolucionales propuesta en el paper "Designing Network Design Spaces" (Radosavovic et al., 2020). A diferencia de los transformers, emplea bloques residuales con convoluciones agrupadas y un diseño de espacio de parámetros que permite escalar de forma sistemática anchura y profundidad. La variante `regnetx_120` corresponde a un modelo de aproximadamente 24,7 millones de parámetros con una profundidad de 120 bloques lógicos en el espacio de diseño.

El entrenamiento original se realizó sobre ImageNet-1k con el pipeline estándar de `timm` (data augmentation con RandAugment, Mixup, CutMix y entrenamiento con optimizador SGD). No se dispone de información sobre el número exacto de tokens o épocas, ni sobre el uso de técnicas de regularización específicas, en la información proporcionada. La conversión a MXQv7 realizada por Mobilint no modifica los pesos, sino que los empaqueta para su ejecución en el toolchain de Aries-RB; la retención de precisión top-1 respecto al modelo original es del 99,94 %, lo que indica una pérdida mínima por la conversión.

## Capacidades

- Clasificación de imágenes en 1.000 categorías de ImageNet-1k.
- Inferencia en modo `single` (una imagen), `multi` (lote), `global4` y `global8` (modos de paralelismo o agregación del acelerador Aries-RB).
- Ejecución sobre el toolchain de Mobilint (release check 1.5.1, toolchain hash `2ce0bc8a4676`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No soporta visión generativa, audio ni modos de "thinking".

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Aries-RB: el modelo se compila a MXQv7 y se ejecuta en los modos `single`, `multi`, `global4` o `global8`, lo que permite desplegar clasificación de ImageNet con precisión top-1 de 0,79554 en hardware dedicado de Mobilint.
- Filtrado y etiquetado automático de imágenes en pipelines de datos: usar el backbone RegNetX-120 como extractor de características o clasificador para etiquetar grandes volúmenes de imágenes antes de entrenar otros modelos.
- Moderación de contenido visual: clasificar imágenes en categorías de ImageNet para detectar contenido no deseado en plataformas de usuario, aprovechando el tamaño reducido del checkpoint (~160 MB) para despliegue en edge.
- Sistemas de visión embebidos: integrar el modelo en dispositivos con acelerador Aries-RB para tareas de reconocimiento de objetos y escenas en tiempo real, dado que RegNetX-120 es un backbone convolucional ligero.
- Benchmarking de hardware de inferencia: usar el modelo como referencia reproducible (SHA-256 y run ID documentados) para validar el rendimiento del toolchain de Mobilint en nuevas versiones.
- Base para fine-tuning en dominios específicos: partir del checkpoint RegNetX-120 de timm (formato original) y adaptarlo a tareas de clasificación médica, industrial o agrícola, aprovechando que la licencia MIT permite uso comercial.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,79554 | imagenet/val/all-50000 | 50.000 |
| ImageNet-1k | Retencion top-1 tras conversion MXQ | 99,94 % | — | — |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el checkpoint MXQv7 ocupa 167.777.124 bytes (~160 MB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; el modelo está compilado para el acelerador Aries-RB de Mobilint, no para GPU estándar. Para ejecutar el checkpoint original de timm se puede usar cualquier GPU con PyTorch (por ejemplo, RTX 3060 o superior).
- Cabe en consumer GPU: sí, el checkpoint original de timm (~100 MB en fp32) cabe en cualquier GPU consumer; el formato MXQv7 requiere el runtime de Mobilint.
- Opciones de despliegue: toolchain de Mobilint (release check 1.5.1) para MXQv7; PyTorch/timm para el checkpoint original; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnetx_120_pycls_in1k (esta ficha) | ~24,7 M | 224x224 (típico) | 0,79554 (verificado en MXQ) | MIT | Hugging Face (mobilint y timm) |
| regnetx_064_pycls_in1k | ~12,3 M | 224x224 | no disponible en esta ficha | MIT | Hugging Face (timm) |
| regnetx_160_pycls_in1k | ~54,3 M | 224x224 | no disponible en esta ficha | MIT | Hugging Face (timm) |
| ResNet-50 | ~25,6 M | 224x224 | ~0,76 (referencia pública) | Apache-2.0 / BSD | Amplia |

Los datos de los modelos comparables no provienen de la información proporcionada en esta ficha; se indican como referencia de categoría. No se dispone de comparativas de throughput o latencia en el material disponible.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado solo con ImageNet-1k, hereda los sesgos de etiquetado y representación de ese dataset; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la clasificación se limita a las 1.000 clases de ImageNet-1k.
- Restricciones de licencia: el checkpoint declara MIT, pero el código de timm es Apache-2.0; la model card advierte que "la licencia upstream sigue siendo aplicable; la publicación no otorga derechos adicionales". Verificar términos del dataset ImageNet-1k para uso comercial.
- Caveat para producción: el formato MXQv7 es propietario de Mobilint y requiere su toolchain y hardware Aries-RB; no es portable a GPU estándar sin reconvertir al checkpoint original de timm. El modelo fue publicado el 2026-12-15 y tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria.
- No se registraron términos del dataset en el onboarding ("No dataset terms finding was recorded at onboarding").

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/mobilint/regnetx_120_pycls_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/regnetx_120.pycls_in1k/tree/9648e182d256b4a9915d93327db88d5ff8e3a717
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetx_120_pycls_in1k
