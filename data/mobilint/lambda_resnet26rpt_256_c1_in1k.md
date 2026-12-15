# mobilint/lambda_resnet26rpt_256_c1_in1k

## Resumen

`lambda_resnet26rpt_256_c1_in1k` es un modelo de clasificación de imágenes basado en LambdaNet (una variante de ResNet con operadores de atención tipo lambda) y reempaquetado por Mobilint para su plataforma Aries-RB. El modelo original proviene del repositorio `pytorch-image-models` (timm) de Hugging Face, donde se publica como `timm/lambda_resnet26rpt_256.c1_in1k`, y ha sido convertido al formato propietario MXQv7 para su despliegue en el hardware de Mobilint.

Resuelve la tarea estándar de clasificación de imágenes en ImageNet-1k (1000 clases), con una precisión top-1 declarada de 0,78814 sobre las 50 000 muestras de validación. Su relevancia es acotada: se trata de un artefacto de compilación/validación de la cadena de herramientas de Mobilint (release check 1.5.1) más que de un modelo nuevo, y su interés reside en servir como referencia de rendimiento del backend Aries-RB.

El checkpoint pesa 16 174 405 bytes (aproximadamente 16,2 MB) en formato MXQv7 y soporta los modos de ejecución `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LambdaNet (familia ResNet con atencion lambda); variante resnet26rpt |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (16 174 405 bytes; SHA-256 `ed6148d79cea7bfc84e98420ce2f59f5d9a959b961b6fc7d0759ef746634c6ec`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a LambdaNet, una familia derivada de ResNet en la que se sustituyen ciertos operadores de atención por capas lambda (mapeo de consultas a contextos locales/globales mediante matrices lambda). El identificador `resnet26rpt` indica una variante de 26 capas con repetición de bloques; `256` hace referencia al tamaño de entrada (256x256) y `c1_in1k` al número de canales de entrada (1) y al dataset de entrenamiento (ImageNet-1k).

El entrenamiento se realizó sobre ImageNet-1k según la model card. No se dispone de información sobre número de tokens/épocas, composición del dataset, técnicas de aumento de datos ni procesos de ajuste fino (RLHF/DPO no aplican a un modelo de visión). La innovación destacable no está en el entrenamiento sino en el empaquetado: el checkpoint se compila al formato MXQv7 con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y se valida mediante un release check reproducible (versión 1.5.1, run `20261205T111608Z-ace9e4a2`, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) según la configuración del backend Aries-RB.
- Entrada de un canal (`c1`), lo que sugiere uso con imágenes en escala de grises o preprocesadas a un solo canal.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde (edge): el modelo pesa 16,2 MB en MXQv7 y está compilado para Aries-RB, por lo que es adecuado para inferencia de baja latencia en dispositivos con recursos limitados.
- Validación de pipelines de compilación: sirve como caso de referencia para verificar que la toolchain de Mobilint (release 1.5.1) produce resultados consistentes (retention_percent de top-1 igual a 99,81 %).
- Control de calidad industrial con imágenes en escala de grises: la entrada de un canal (`c1`) encaja con cámaras monocromas en líneas de inspección.
- Filtrado y preetiquetado de datasets: puede usarse para clasificar grandes volúmenes de imágenes antes de un etiquetado humano, gracias a su reducido tamaño.
- Benchmark de hardware Aries-RB: permite medir throughput y latencia de los modos `single`, `multi`, `global4` y `global8` sobre el acelerador.
- Detección de categorías en aplicaciones de visión clásica (por ejemplo, clasificación de documentos escaneados o radiografías simples) donde no se requiere un modelo de visión-lenguaje.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy (ImageNet) | 0,78814 | imagenet-top1@1, 50 000 muestras (val/all-50000) |
| Retention percent (top-1) | 99,81004001823615 | Respecto al checkpoint de referencia |

Datos del release check 1.5.1 (run `20261205T111608Z-ace9e4a2`, toolchain `2ce0bc8a4676`). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el checkpoint MXQv7 ocupa 16,2 MB, pero el consumo en memoria depende del runtime de Aries-RB).
- GPU recomendadas: no disponible; el modelo está orientado al acelerador Aries-RB de Mobilint.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificación de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/lambda_resnet26rpt_256_c1_in1k | no disponible | no aplica | top-1 0,78814 (ImageNet) | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/lambda_resnet26rpt_256.c1_in1k | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (checkpoint timm) |
| Otras variantes ResNet de timm | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparativa se limita al checkpoint original de timm, del que este modelo es una recompilación. No se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes de un solo canal (`c1`); no es adecuado para tareas de texto, generación ni visión-lenguaje.
- La precisión top-1 de 0,78814 es inferior a la de modelos de visión modernos de mayor tamaño; puede no ser suficiente para aplicaciones de alta exigencia.
- El formato MXQv7 es propietario de Mobilint y requiere su runtime; no es directamente cargable en frameworks estándar como PyTorch o ONNX Runtime sin conversión.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales sobre el código de timm ni sobre los términos del dataset ImageNet-1k, que no quedaron registrados en el onboarding.
- Riesgo de sesgos heredados del dataset ImageNet-1k (clases desbalanceadas, sesgos de representación).
- No se dispone de información sobre calibración, robustez ante perturbaciones ni comportamiento fuera de distribución.
- El modelo se publica como artefacto de validación de release check; su mantenimiento y soporte dependen de Mobilint.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/lambda_resnet26rpt_256_c1_in1k
- Checkpoint original en timm: https://huggingface.co/timm/lambda_resnet26rpt_256.c1_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/lambda_resnet26rpt_256_c1_in1k
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
