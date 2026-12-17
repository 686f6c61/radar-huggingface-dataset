# creative-graphic-design/birefnet-dis

## Resumen

BiRefNet (Bilateral Reference Network) es un modelo de segmentación de imágenes orientado a la extracción de máscaras de primer plano (foreground masks) para tareas de recorte, segmentación dicotómica de imágenes (DIS), detección de objetos salientes (SOD) y matting. Lo desarrollan Zheng Peng y colaboradores, y esta réplica concreta la publica el usuario `creative-graphic-design` como un paquete de conversión a `transformers` que agrupa 16 checkpoints oficiales bajo un único repositorio.

El modelo emplea una arquitectura de referencia bilateral que combina información de alto y bajo nivel para localizar el objeto de interés y refinar los bordes de la máscara. Los checkpoints oficiales usan backbones Swin-L o Swin-T, según la tarea y el equilibrio entre precisión y coste computacional.

Es relevante porque ofrece una implementación compatible con la librería `transformers` de Hugging Face de un modelo de segmentación de alta resolución (entrada de 1024x1024), lo que facilita su integración en pipelines de diseño gráfico, eliminación de fondos y flujos de recorte automatizados sin depender de código de terceros fuera del ecosistema estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de referencia bilateral (BiRefNet) con backbone Swin-L o Swin-T según checkpoint |
| Parametros totales | no disponible (varía según checkpoint; el repo completo ocupa 12.0 GB con 16 checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024x1024 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (tarea de visión; la model card declara `en` a nivel de metadatos) |
| Licencia | `other` / `upstream-license-review-needed` (15 checkpoints declaran MIT; `BiRefNet-DIS5K-TR_TEs` sin licencia especificada) |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación de imágenes que utiliza información de referencia bilateral para localizar objetos de primer plano y refinar los límites de la máscara. Los checkpoints oficiales emplean backbones Swin-L o Swin-T y se entrenaron para distintas tareas de segmentación (DIS, SOD, matting, recorte de alta resolución). La entrada de inferencia es una imagen RGB de 1024x1024 y la salida es una máscara de primer plano de la misma resolución.

Los detalles de entrenamiento varían por checkpoint: la model card indica que las mezclas de datos de entrenamiento difieren según la tarea y utilizan datasets publicados con términos de licencia propios. No se especifica en la información disponible el número de tokens ni si hubo etapas de RLHF o DPO (no aplica en un modelo de visión). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal, al no tratarse de un modelo de lenguaje.

## Capacidades

- Predicción de máscaras de primer plano (foreground masks) sobre imágenes RGB.
- Segmentación dicotómica de imágenes (DIS) de alta resolución (1024x1024).
- Detección de objetos salientes (SOD).
- Matting de imágenes (checkpoint específico `BiRefNet-matting`).
- Flujos de recorte (cutout) y eliminación de fondo.
- Integración con `transformers` mediante `BiRefNetImageProcessor` y `BiRefNetModel`.
- Soporte de 16 checkpoints oficiales bajo un mismo repositorio, cada uno bajo `checkpoints/<checkpoint-name>/`.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Eliminación de fondo en imágenes de producto: el modelo genera una máscara de primer plano a 1024x1024 que se aplica como canal alfa para recortar el producto sobre fondo transparente, adecuado para catálogos de e-commerce.
- Automatización de recortes en diseño gráfico: integrado en un pipeline que procesa lotes de imágenes y produce PNG con transparencia, revisando manualmente los bordes finos antes de publicar.
- Segmentación de objetos salientes en publicidad: para aislar el sujeto principal de una fotografía y recomponerlo sobre nuevos fondos o plantillas.
- Matting de retratos y cabello: usando el checkpoint `BiRefNet-matting`, útil en flujos de composición donde los bordes finos (pelo, tejidos) requieren mayor precisión.
- Preprocesado para modelos generativos: generar máscaras que condicionen inpainting o composición de imágenes en pipelines de diseño generativo.
- Segmentación dicotómica en investigación de visión por computador: como baseline reproducible para comparar métodos de DIS sobre datasets estándar.
- Extracción de siluetas para animación o vídeo: procesar fotogramas individuales para obtener máscaras consistentes antes de componer capas.

## Benchmarks y rendimiento

Los datos declarados por el autor en el `model-index` son los siguientes:

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Foreground-mask segmentation | Three fixed 1024x1024 RGB images | Vendor parity | not-verified | No |

No se han publicado resultados de benchmarks cuantitativos (mIoU, F-measure, etc.) en la información disponible. El único registro del `model-index` indica que la paridad con el proveedor no está verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 12.0 GB con 16 checkpoints, por lo que un checkpoint individual (Swin-T o Swin-L) es sustancialmente menor.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los backbones Swin, se espera que quepa en GPUs consumer de gama alta (RTX 3090/4090) y en GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU consumer: previsiblemente sí para checkpoints Swin-T; no confirmado para Swin-L en la información disponible.
- Opciones de despliegue: `transformers` (clase `BiRefNetModel` con `BiRefNetImageProcessor`), con soporte de CUDA (`model.to("cuda")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa del mismo dominio (segmentación de primer plano y eliminación de fondo) podrían considerarse modelos como U2-Net, IS-Net o SAM, pero no se dispone de cifras comparativas verificadas en esta ficha.

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet (este repo) | no disponible | Imagen 1024x1024 | other / review-needed | Hugging Face, `transformers` |
| Alternativas (U2-Net, IS-Net, SAM) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las predicciones no son anotaciones ground-truth ni deben usarse para verificación de identidad, segmentación médica ni como sustituto de revisión humana de los recortes.
- Licencia ambigua: el repositorio declara `other` / `upstream-license-review-needed`; 15 checkpoints declaran MIT pero `BiRefNet-DIS5K-TR_TEs` no especifica licencia. Los derechos de uso comercial de los datasets de entrenamiento no están establecidos de forma independiente.
- Los términos de los datasets de entrenamiento (incluido PPM-100 para matting) pueden diferir de la licencia del checkpoint; el autor recomienda revisarlos.
- Riesgo de bordes imprecisos en imágenes con fondos complejos o sujetos poco contrastados; se recomienda revisar las máscaras en límites finos antes de publicar.
- Cada checkpoint está entrenado para una tarea concreta; debe evaluarse el checkpoint adecuado sobre el dominio de imagen previsto.
- El `model-index` declara paridad con el proveedor como `not-verified`, por lo que no hay garantía de equivalencia numérica con la implementación original.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento; los metadatos de idioma (`en`) no implican capacidades lingüísticas.

## Enlaces

- Hugging Face: https://huggingface.co/creative-graphic-design/birefnet-dis
- Repositorio upstream: https://github.com/ZhengPeng7/BiRefNet
- Paper (arXiv:2401.03407): https://arxiv.org/abs/2401.03407
- Matriz de checkpoints y reproducción: https://github.com/creative-graphic-design/design-generators/blob/main/models/birefnet/REPRODUCING.md
- Documentación de `transformers`: https://huggingface.co/docs/transformers/index
