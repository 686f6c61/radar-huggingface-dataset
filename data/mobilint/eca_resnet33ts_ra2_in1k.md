# mobilint/eca_resnet33ts_ra2_in1k

## Resumen

`mobilint/eca_resnet33ts_ra2_in1k` es una conversión y validación del clasificador de imágenes `eca_resnet33ts.ra2_in1k` del proyecto timm (PyTorch Image Models) de Hugging Face, publicada por Mobilint dentro de su archivo de modelos (`mblt-model-arxiv`). Se trata de una red convolucional ResNet-33 con módulos ECA (Efficient Channel Attention) y entrenamiento con el esquema de aumento de datos RandAugment2 sobre ImageNet-1k, empaquetada en el formato propietario MXQv7 para su ejecución en el runtime de Mobilint.

El modelo no es un modelo generativo ni un LLM: es un backbone de clasificación de imágenes de 1.000 clases de ImageNet, pensado para despliegue en hardware de aceleración de Mobilint. La ficha resulta relevante porque documenta una conversión verificada con métricas reproducibles (top-1 de 0,8008 sobre las 50.000 imágenes de validación de ImageNet) y porque su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

El tamaño del repositorio es de 0,0 GB según la metadata de Hugging Face, mientras que el artefacto MXQ declarado ocupa 21.485.058 bytes (aproximadamente 20,5 MiB). No se proporcionan datos de parámetros totales ni de longitud de contexto, ya que no aplica a un modelo de visión de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-33 con módulos ECA (Efficient Channel Attention), variante `eca-mul-a16-setcal` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detallan niveles de cuantización |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto `aries-rb/`); el checkpoint original de timm está en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet de 33 capas en la que se han insertado módulos ECA, un mecanismo de atención de canal eficiente que recalibra las activaciones mediante convoluciones 1D sobre el pooling global, sin reducir el número de canales. La variante `ra2_in1k` indica entrenamiento con RandAugment2 sobre ImageNet-1k, un esquema de aumento de datos que aplica dos transformaciones aleatorias por imagen con magnitud y probabilidad configuradas. El checkpoint procede del repositorio oficial de timm (`huggingface/pytorch-image-models`), en el commit `fbc79c0dc41cba7dab98881bc211562553bb2f14`.

Mobilint ha convertido el checkpoint original a su formato MXQv7 y lo ha validado con su toolchain (hash `2ce0bc8a4676`) en la release 1.5.1, ejecución `20261205T111608Z-62c3880e`. El artefacto soporta cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, que corresponden a distintas configuraciones de paralelismo o agregación en el runtime de Mobilint. La retención de precisión declarada respecto al modelo original es del 99,27 % en top-1, lo que indica una pérdida mínima por la conversión y cuantización. No se documentan detalles sobre el número de tokens de entrenamiento (no aplica), la composición exacta del dataset más allá de ImageNet-1k, ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales mediante el backbone convolucional, aprovechable para tareas de transferencia (detección, segmentación, recuperación de imágenes) si se reutiliza el checkpoint original de timm.
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) según el runtime de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües, por su naturaleza de clasificador.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificación automática de imágenes en pipelines de producción: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen con un top-1 del 80,08 % sobre validación, suficiente para filtrado previo, etiquetado asistido o moderación de contenido en escenarios donde las categorías coinciden con las de ImageNet.
- Etiquetado masivo de datasets: al ser un clasificador ligero (artefacto de ~20,5 MiB), puede ejecutarse sobre grandes volúmenes de imágenes para preetiquetar y reducir el coste de anotación manual antes de una revisión humana.
- Despliegue en hardware de borde con aceleración Mobilint: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` están pensados para ejecutarse en el runtime de Mobilint, lo que permite integrar el clasificador en dispositivos con aceleradores dedicados y presupuesto de cómputo reducido.
- Base para transferencia de aprendizaje: el checkpoint original de timm (`eca_resnet33ts.ra2_in1k`) puede reutilizarse como backbone congelado o ajustado fino para tareas de clasificación con menos clases, aprovechando que la licencia Apache-2.0 no impone restricciones comerciales.
- Verificación de pipelines de conversión: el repositorio incluye métricas reproducibles (SHA-256 del artefacto, hashes de anotaciones y de la lista de muestras, retención del 99,27 %), por lo que sirve como referencia para auditar la fidelidad de conversiones de modelos timm a MXQ.
- Filtrado en sistemas de recuperación de imágenes: las características del backbone pueden emplearse para descartar imágenes fuera de dominio antes de etapas más costosas de búsqueda o generación.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,8008 | ImageNet, 50.000 muestras de validación (`imagenet/imagenet-top1@1`) |
| Retención top-1 frente al modelo original | 99,27 % | Cálculo interno de Mobilint sobre la misma evaluación |
| Muestras evaluadas | 50.000 | `imagenet/val/all-50000` |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 21.485.058 bytes (~20,5 MiB), por lo que el peso en memoria es muy reducido y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el formato MXQv7 está orientado al runtime de Mobilint y a sus aceleradores, no a GPUs convencionales.
- Cabe en GPU consumer: sí, por tamaño del artefacto, aunque la ejecución requiere el runtime de Mobilint o la conversión al checkpoint original de timm para usar PyTorch.
- Opciones de despliegue: runtime de Mobilint (modos `single`, `multi`, `global4`, `global8`); para el checkpoint original de timm, PyTorch/timm, ONNX Runtime, TensorRT o cualquier framework que soporte ResNet. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/eca_resnet33ts_ra2_in1k` | no disponible | no aplica | 0,8008 | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/eca_resnet33ts.ra2_in1k` | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (checkpoint PyTorch) |
| Otras variantes ECA-ResNet de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas concretas (por ejemplo, ResNet-50 o EfficientNet) más allá de la referencia al checkpoint original de timm del que deriva.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; no es adecuado para categorías fuera de ese conjunto sin ajuste fino.
- No se han publicado análisis de sesgos ni evaluaciones de robustez frente a dominios desplazados, imágenes corruptas o adversariales.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con confianza alta en imágenes ambiguas o fuera de dominio.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales sobre el checkpoint upstream de timm, cuya licencia sigue siendo aplicable.
- El formato MXQv7 es propietario de Mobilint y requiere su runtime; para uso fuera de ese ecosistema es necesario recurrir al checkpoint original de timm.
- No se documentan términos del dataset de entrenamiento (ImageNet-1k) más allá de la mención en la model card; conviene revisar las condiciones de uso de ImageNet para aplicaciones comerciales.
- Los modos `single`, `multi`, `global4` y `global8` no están descritos en detalle en la información disponible, por lo que su impacto en latencia y precisión no puede evaluarse.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/eca_resnet33ts_ra2_in1k
- Checkpoint original de timm: https://huggingface.co/timm/eca_resnet33ts.ra2_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Archivo de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/eca_resnet33ts_ra2_in1k
