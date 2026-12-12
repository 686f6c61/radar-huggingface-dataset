# fastforks/eva02

## Resumen

EVA-02 es un modelo de visión por transformer (ViT) desarrollado por Fang et al. en 2023, publicado originalmente por BAAI y empaquetado aquí por fastforks como un contenedor de inferencia reproducible. La ficha corresponde al repositorio `fastforks/eva02`, que no aloja pesos propios: descarga los pesos del autor original (`timm/eva02_large_patch14_448.mim_m38m_ft_in22k_in1k`) y los verifica mediante SHA-256 contra el hash registrado en la model card.

El modelo resuelve clasificación de imágenes sobre ImageNet-1k (1000 clases), devolviendo logits. Su relevancia actual no reside en la arquitectura en sí, sino en el enfoque de empaquetado: fastforks ofrece backends `portable` y `kernels` con paridad numérica verificada frente al código original, mediciones de latencia y memoria, y soporte de `torch.compile` y TensorRT, lo que facilita desplegar un ViT grande con garantías de reproducibilidad.

La arquitectura es un ViT con SwiGLU y embeddings posicionales rotatorios (RoPE), preentrenado con modelado de imágenes enmascaradas (MIM) sobre el mix Merged-38M y afinado en ImageNet. La variante empaquetada es `large` con parche 14 y entrada fija de 448x448; no se dispone del número exacto de parámetros en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT con SwiGLU y embeddings posicionales rotatorios (RoPE), preentrenamiento MIM |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (visión; entrada fija 448x448) |
| Tipos de cuantización | fp32 y fp16 documentados; otras cuantizaciones no disponibles |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas ImageNet-1k en inglés) |
| Licencia | MIT (pesos); código original Apache-2.0 |
| Formato de pesos | safetensors (pesos del autor, no alojados en este repo) |

## Arquitectura y entrenamiento

EVA-02 emplea un transformer de visión con activación SwiGLU en las capas feed-forward y RoPE en la atención, una combinación que el paper introduce para mejorar la eficiencia y la calidad de los representaciones respecto a ViT estándar. El preentrenamiento se realiza con modelado de imágenes enmascaradas (MIM) sobre Merged-38M, un mix que combina ImageNet-22k, CC12M, CC3M, COCO, ADE20K, Objects365 y OpenImages. Posteriormente se afina sobre ImageNet-21k/22k y finalmente sobre ImageNet-1k (ILSVRC 2012).

La variante empaquetada es `eva02_large_patch14_448.mim_m38m_ft_in22k_in1k`, con parche de 14 y resolución de entrada fija de 448x448 (redimensionado del lado corto a 448 y recorte central). No se detalla en la información disponible si hubo RLHF/DPO (no aplica en clasificación) ni el número exacto de tokens o imágenes vistas durante el entrenamiento. La innovación destacable del empaquetado fastforks es la verificación criptográfica de pesos y la paridad numérica frente al código original: en CPU float32 la diferencia máxima absoluta es ≤ 0.002, y en GPU float16 la media ≤ 0.02 con p99 ≤ 0.08 sobre los logits.

## Capacidades

- Clasificación de imágenes en ImageNet-1k: devuelve logits sobre 1000 clases a partir de una única imagen RGB.
- Inferencia con entrada fija de 448x448 (redimensionado y recorte central).
- Backends `portable` (PyTorch) y `kernels` (CUDA con CUDA graphs), seleccionables mediante `mode`.
- Ejecución en fp32 y fp16; fp16 es el modo por defecto en GPU.
- Compatibilidad con `torch.compile` y exportación a TensorRT/ONNX según las mediciones del autor.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni visión generativa: es exclusivamente un clasificador.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet para filtrar contenido no deseado en pipelines de subida, aprovechando la ventana fija de 448x448 y la latencia baja (14-18 ms en RTX 5060 Ti).
- Etiquetado automático de catálogos de producto: asignar categorías coarse a imágenes de e-commerce usando las 1000 clases de ImageNet como taxonomía base, con verificación de integridad de pesos para auditoría.
- Preprocesado en pipelines de visión: usar los logits como features o señal auxiliar antes de un modelo específico de dominio, beneficiándose de la paridad numérica frente al código original.
- Control de calidad en fabricación: detectar clases de objetos y defectos visuales genéricos en líneas de inspección, desplegando en GPU consumer (RTX 5060 Ti 16 GB) con 0.7 GiB de memoria pico.
- Investigación reproducible: replicar resultados de EVA-02 con backends verificados y hashes SHA-256, útil para experimentos que exigen trazabilidad de pesos.
- Despliegue en edge con GPU modesta: inferencia fp16 con 648 MiB de memoria asignada en modo portable, adecuado para servidores con una sola GPU de gama media.
- Benchmarking de kernels: comparar latencia entre backend portable (18.2 ms), kernels (14.1 ms) y TensorRT (12.4 ms) a 224x224 para seleccionar la ruta de despliegue.

## Benchmarks y rendimiento

Resultados de precisión sobre ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| eva02_large_patch14_448.mim_m38m_ft_in22k_in1k | 90.62 / 99.10 | 90.62 / 99.10 | 90.46 / 99.08 | 90.46 / 99.08 | 90.50 / 99.08 |

Latencia y memoria (RTX 5060 Ti 16 GB, sm_120, entrada 224x224):

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| eva02_large_patch14_448 | 83.7 | 32.1 | 18.2 | 14.1 | 2.3x | 648 / 664 | 652 / 786 |

Otras mediciones: `torch.compile` 14.9 ms, TensorRT fp16 12.4 ms; carga 4.54 s (portable) y primera llamada 0.17 s. A 448x448 en portable fp16 el pico asignado es 0.7 GiB (0.8 reservado). No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0.7 GiB pico asignado en fp16 a 448x448 (portable); 648 MiB a 224x224. En fp32 el pico sube a 1819 MiB (original).
- GPU recomendadas: RTX 5060 Ti 16 GB es el hardware de referencia medido; cualquier GPU con ≥ 2 GiB de VRAM debería bastar en fp16.
- Cabe en GPU consumer: sí, en RTX 5060 Ti y previsiblemente en cualquier GPU consumer moderna con al menos 2-4 GiB libres.
- Opciones de despliegue: librería `fastforks` (`pip install fastforks`), backends `portable` y `kernels`, `torch.compile`, TensorRT/ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a clasificación de imágenes).
- Latencia: 18.2 ms (portable), 14.1 ms (kernels), 12.4 ms (TensorRT) a 224x224; 83.7 ms en fp32 original. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EVA-02 large patch14 448 (este) | no disponible | 448x448 | 90.62 % (original fp32) | MIT (pesos) | Hugging Face (timm) + fastforks |
| ViT-L/16 (referencia) | no disponible en la información | 224x224 | no disponible | no disponible | no disponible |
| ConvNeXt-L (referencia) | no disponible en la información | 224x224 | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada; la comparativa se limita a la variante empaquetada frente a su código original.

## Limitaciones y advertencias

- Solo clasificación: no genera texto, no responde preguntas, no soporta tool calling ni agentes.
- Entrada fija de 448x448: no admite resoluciones arbitrarias sin redimensionado y recorte, lo que puede perder información en imágenes muy alargadas.
- Taxonomía cerrada de 1000 clases ImageNet: no cubre categorías fuera de ese conjunto.
- Riesgo de sesgo: los datos de entrenamiento (Merged-38M, ImageNet) presentan sesgos demográficos y geográficos conocidos que se reflejan en los logits.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede asignar alta confianza a clases incorrectas en imágenes fuera de distribución.
- Licencia: pesos MIT y código Apache-2.0, pero la model card advierte que es un paquete de uso investigador y recomienda revisar las cadenas de licencia antes de cualquier otro uso.
- Memoria reservada: el backend `kernels` mantiene CUDA graphs y reserva ~80 MiB adicionales sobre portable; se libera con `cuda_graphs=false` o `release_graphs()`.
- El repositorio no aloja pesos: depende de la disponibilidad del repo del autor y de la verificación SHA-256 para integridad.
- No se documentan cuantizaciones más allá de fp32 y fp16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/eva02
- Pesos del autor (timm): https://huggingface.co/timm/eva02_large_patch14_448.mim_m38m_ft_in22k_in1k
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Código original (pytorch-image-models, commit 0df212b369a5): https://github.com/huggingface/pytorch-image-models
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia (README del autor): https://huggingface.co/timm/eva02_large_patch14_448.mim_m38m_ft_in22k_in1k/blob/fae13da496eea422cb162dfdb693dc125b68f04d/README.md
