# fastforks/shvit

## Resumen

SHViT (Yun and Ro 2024) es una familia de clasificadores de imágenes compactos que combina un tallo convolucional de 16x16 con atención de una sola cabeza aplicada solo sobre una parte de los canales. El repositorio `fastforks/shvit` no contiene pesos: es una model card que documenta cómo el framework fastforks descarga los pesos originales de los repositorios `timm` y los verifica mediante SHA-256. El autor del empaquetado es fastforks; el diseño original del modelo corresponde a los autores del paper SHViT.

El modelo resuelve clasificación de imágenes sobre ImageNet-1k (ILSVRC 2012), devolviendo logits sobre las 1000 clases. Se distribuye en cuatro variantes (`shvit_s1.in1k`, `shvit_s2.in1k`, `shvit_s3.in1k` y `shvit_s4.in1k`), todas con pesos bajo licencia MIT y uso comercial permitido. La relevancia actual reside en su perfil de eficiencia: inferencia en el orden de milisegundos y un consumo de memoria muy bajo, lo que lo hace apto para despliegue en GPUs de consumo y entornos con requisitos estrictos de latencia.

El paquete está marcado como "experimental" y ofrece dos backends (`portable` y `kernels`), además de soporte para `torch.compile` y TensorRT. No es un modelo generativo ni multimodal: su única tarea es clasificación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SHViT: tallo convolucional 16x16 y atención de una sola cabeza sobre un subconjunto de canales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes; entrada fija 224x224 o 256x256) |
| Tipos de cuantizacion | fp32 y fp16 documentados; otras cuantizaciones no disponibles |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT (pesos y uso comercial permitidos); código original Apache-2.0 |
| Formato de pesos | safetensors (pesos alojados en repositorios `timm` externos) |

## Arquitectura y entrenamiento

SHViT sigue el diseño descrito por Yun y Ro (2024): un tallo convolucional de 16x16 que reduce la resolución espacial de forma agresiva y una atención de una sola cabeza restringida a una fracción de los canales, lo que reduce el coste computacional frente a transformers de visión convencionales. El modelo se distribuye en cuatro escalas (s1 a s4), con entradas de 224x224 para s1, s2 y s3 y de 256x256 para s4. En todos los casos la imagen se redimensiona con lado corto 256 (292 para s4) y se recorta centralmente al tamaño fijo.

El entrenamiento se realizó sobre ImageNet-1k (ILSVRC 2012), según la información de la model card. No se detallan en la información proporcionada el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicables a un clasificador). La innovación técnica destacable es la combinación de atención parcial sobre canales con un tallo convolucional grande, orientada a maximizar throughput con un presupuesto de memoria mínimo.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k, con salida de logits.
- Extracción de características visuales a partir de una única imagen RGB.
- Inferencia de baja latencia: entre 0,5 y 1,8 ms por imagen según variante y backend (TensorRT o kernels).
- Ejecución en dos backends: `portable` (PyTorch estándar) y `kernels` (kernels optimizados).
- Compatibilidad con `torch.compile` y exportación a TensorRT (fp16).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües, de visión generativa, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de contenido visual a gran escala: el modelo clasifica imágenes en milisegundos, lo que permite procesar lotes masivos en pipelines de revisión con requisitos de latencia muy bajos.
- Etiquetado automático de catálogos de productos: se puede usar para preclasificar imágenes de inventario en categorías ImageNet y reducir el trabajo manual de anotación.
- Filtrado previo en sistemas de visión más pesados: actuar como clasificador rápido que descarte imágenes irrelevantes antes de pasarlas a un modelo mayor, ahorrando cómputo.
- Clasificación en dispositivos con GPU de consumo: su huella de memoria (menos de 70 MiB en la mayoría de variantes) permite desplegarlo en estaciones de trabajo con RTX 5060 Ti o similares.
- Investigación en eficiencia de arquitecturas de visión: sirve como referencia para comparar latencia y precisión frente a otros clasificadores ligeros en entornos académicos.
- Servicios de inferencia con TensorRT: la variante s1 alcanza 0,510 ms por imagen con TensorRT fp16, adecuada para APIs de clasificación de alta concurrencia.
- Prototipado rápido con `torch.compile`: permite validar pipelines de clasificación con tiempos de compilación de unos 10-11 segundos y latencias de 3-4 ms.

## Benchmarks y rendimiento

Datos de velocidad y memoria publicados en la model card (RTX 5060 Ti 16 GB, sm_120):

| Variante | Entrada | Original fp32 (ms) | Portable (ms) | Kernels (ms) | TensorRT fp16 (ms) | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| shvit_s1.in1k | 224x224 | 8,41 | 6,75 | 0,805 | 0,510 | 47 / 58 |
| shvit_s2.in1k | 224x224 | 8,37 | 6,76 | 0,949 | 0,533 | 56 / 88 |
| shvit_s3.in1k | 224x224 | 9,40 | 8,11 | 1,01 | 0,575 | 62 / 112 |
| shvit_s4.in1k | 256x256 | 11,5 | 9,13 | 1,84 | 0,658 | 67 / 90 |

Aceleración de `kernels` frente a portable: 8,4x (s1), 7,1x (s2), 8,0x (s3) y 5,0x (s4). Tiempos de compilación con `torch.compile`: entre 10,1 y 11,3 s; construcción de ONNX y motor TensorRT: entre 23,3 y 26,3 s.

La model card incluye una tabla de precisión en ImageNet-1k val (5000 imágenes aleatorias, top-1) que aparece truncada en la información proporcionada; no se han podido extraer los valores numéricos de precisión. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: menos de 0,1 GiB de memoria pico asignada por el allocator de PyTorch en todas las variantes (47-68 MiB asignados, 58-112 MiB reservados).
- GPU recomendadas: cualquier GPU moderna con soporte CUDA; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120).
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 y similares, con margen amplio.
- Opciones de despliegue: PyTorch nativo (backend portable), kernels optimizados de fastforks, `torch.compile`, exportación a ONNX y TensorRT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia: 0,510-0,658 ms por imagen con TensorRT fp16; 0,805-1,84 ms con kernels; 6,75-9,13 ms con backend portable.
- Tiempo de carga: 0,20-0,31 s en el código original; 2,16-2,80 s en portable; 2,22-2,91 s en kernels.
- Throughput estimado: a partir de la latencia TensorRT, del orden de 1.500-1.960 imágenes por segundo por GPU en condiciones ideales de lote; no se proporciona una medición de throughput agregado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Latencia documentada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SHViT s1-s4 (este paquete) | no disponible | 224x224 / 256x256 | 0,510-1,84 ms (TensorRT/kernels) | MIT | Pesos en repositorios `timm` |
| Otros clasificadores ligeros de ImageNet | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de parámetros, contexto ni rendimiento de modelos alternativos comparables, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación: no genera texto, no razona y no soporta interacción conversacional.
- Restringido a las 1000 clases de ImageNet-1k; no cubre categorías fuera de ese vocabulario sin reentrenamiento.
- Entrada de tamaño fijo (224x224 o 256x256 según variante); no admite resoluciones arbitrarias sin adaptación.
- El repositorio no aloja pesos: depende de la disponibilidad de los repositorios `timm` externos y de la verificación SHA-256.
- Marcado como "experimental" por el autor; no se documenta un proceso de validación en producción.
- La tabla de precisión de la model card está truncada en la información disponible, por lo que no se pueden verificar los valores de exactitud.
- Riesgo de sesgo heredado de ImageNet-1k: desequilibrios de clase y sesgos culturales y geográficos del dataset original.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en imágenes fuera de la distribución de entrenamiento.
- Licencia MIT para los pesos y Apache-2.0 para el código original; la model card advierte de que se trata de un paquete de uso en investigación y recomienda revisar las licencias antes de otros usos.
- No se documentan limitaciones idiomáticas por tratarse de un modelo de visión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/shvit
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original (pytorch-image-models, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Pesos shvit_s1.in1k: https://huggingface.co/timm/shvit_s1.in1k
- Pesos shvit_s2.in1k: https://huggingface.co/timm/shvit_s2.in1k
- Pesos shvit_s3.in1k: https://huggingface.co/timm/shvit_s3.in1k
- Pesos shvit_s4.in1k: https://huggingface.co/timm/shvit_s4.in1k
- Evidencia de licencia: https://huggingface.co/timm/shvit_s1.in1k/blob/d5c0c27b0d05c630284a3946882590e4054f1108/README.md
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Hashes completos (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/shvit/card.toml
