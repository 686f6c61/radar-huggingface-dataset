# fastforks/depthsplat-small-re10k-fp16

## Resumen

DepthSplat-small-re10k-fp16 es una conversión a float16 del checkpoint DepthSplat en su variante pequeña, entrenada con el conjunto re10k y resolución de entrada de 256x256 con dos vistas. El modelo original lo desarrolla el grupo de investigación cvg (Computer Vision Group) y se publica bajo el identificador haofeixu/depthsplat. Esta versión la distribuye el usuario fastforks, que no tiene relación con los autores originales, y se limita a convertir los pesos de float32 a float16 sin reentrenamiento.

DepthSplat es un sistema de reconstrucción 3D densa a partir de múltiples vistas que combina un modelo de profundidad basado en transformers con representaciones de Gaussian Splatting. El checkpoint pequeño aquí publicado ocupa 78 MB en float16 frente a los 153,7 MB del original en float32, lo que facilita su despliegue en GPUs de consumo. La conversión conserva los nombres de claves, las formas de los tensores y los tensores enteros intactos.

La relevancia de esta ficha radica en que documenta una pieza de infraestructura para pipelines de visión 3D: un checkpoint cuantizado que mantiene la fidelidad numérica verificada contra el original, con licencia MIT y formato safetensors plano, listo para cargarse con load_state_dict o mediante el runner de fastforks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo multivista de profundidad con Gaussian Splatting (DepthSplat) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16 (241 de 567 tensores flotantes convertidos); resto en float32 |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (plano, float16/float32 mixto) |

## Arquitectura y entrenamiento

El modelo base DepthSplat es un sistema de reconstrucción 3D densa que combina un backbone transformer para estimar profundidad y confianza a partir de múltiples vistas con una representación de Gaussian Splatting que modela la escena como un conjunto de gaussianas 3D (medias, opacidades, rotaciones, escalas y armónicos esféricos). La variante small-re10k corresponde a un entrenamiento sobre el dataset re10k con entradas de 256x256 y dos vistas, según la nomenclatura del checkpoint original.

Esta versión fp16 no introduce cambios arquitectónicos ni reentrenamiento: es una conversión determinista de los pesos float32 a float16. La conversión preserva en float32 las estadísticas de normalización, los embeddings de posición y token, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma apreciable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3). El resto de tensores flotantes se redondea a float16. Los nombres de claves, las formas y los tensores enteros permanecen inalterados.

## Capacidades

- Estimación de profundidad densa a partir de dos o más vistas de una misma escena.
- Predicción de mapas de confianza asociados a la profundidad estimada.
- Generación de representaciones Gaussian Splatting (medias, opacidades, rotaciones, escalas y armónicos esféricos) para renderizado de la escena.
- Reconstrucción 3D multivista orientada a síntesis de vistas novel.
- Inferencia en CUDA en float16 con fidelidad verificada frente al checkpoint original.
- Carga directa como safetensors plano mediante load_state_dict, con conversión automática de dtype al dtype del modelo.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Reconstrucción 3D de interiores a partir de dos fotografías: el modelo estima profundidad y confianza y genera las gaussianas necesarias para renderizar la escena desde puntos de vista nuevos, útil en herramientas de visualización inmobiliaria.
- Digitalización de objetos para comercio electrónico: con dos vistas de un producto se obtiene una representación 3D renderizable que puede incrustarse en fichas de producto o configuradores.
- Prototipado rápido en GPUs de consumo: al ocupar 78 MB en float16, el checkpoint cabe holgadamente en tarjetas como la RTX 5060 Ti usada en la verificación, lo que permite iterar en estaciones de trabajo sin GPU de datacenter.
- Integración en pipelines de investigación en visión por computador: sirve como baseline pequeño y reproducible para comparar técnicas de reconstrucción densa o de Gaussian Splatting.
- Generación de activos para motores de render en tiempo real: las gaussianas producidas pueden exportarse a visores compatibles con Gaussian Splatting para experiencias interactivas.
- Evaluación de técnicas de cuantización: el par float32/float16 con métricas de error publicadas permite estudiar el impacto de la precisión reducida en tareas de reconstrucción 3D.
- Docencia y demostraciones: el tamaño reducido y la licencia MIT facilitan su uso en cursos y talleres sobre reconstrucción multivista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (tipo MMLU, HumanEval o GSM8K, no aplicables a este modelo) en la información disponible. La model card sí incluye una verificación de fidelidad numérica de la conversión frente al checkpoint original, con el error medio y máximo por campo de salida:

| Modo | Campo | Error medio / máximo (este archivo) | Cota | Resultado |
|---|---|---|---|---|
| portable | depth | 0,001609 / 0,006435 | 0,0035 / 0,017 | PASS |
| portable | confidence | 0,008517 / 0,05077 | 0,014 / 0,086 | PASS |
| portable | gaussians.harmonics | 0,01031 / 0,1608 | 0,025 / 0,38 | PASS |
| portable | gaussians.means | 0,000691 / 0,004224 | 0,0014 / 0,0092 | PASS |
| portable | gaussians.opacities | 0,000498 / 0,003182 | 0,0012 / 0,0055 | PASS |
| portable | gaussians.rotations | 0,001061 / 0,00597 | 0,0022 / 0,011 | PASS |
| portable | gaussians.scales | 0,002769 / 0,01804 | 0,0053 / 0,036 | PASS |
| kernels | depth | 0,001985 / 0,008961 | 0,0035 / 0,017 | PASS |
| kernels | confidence | 0,01026 / 0,0616 | 0,014 / 0,086 | PASS |
| kernels | gaussians.harmonics | 0,01617 / 0,2491 | 0,025 / 0,38 | PASS |
| kernels | gaussians.means | 0,000857 / 0,005566 | 0,0014 / 0,0092 | PASS |
| kernels | gaussians.opacities | 0,000749 / 0,004145 | 0,0012 / 0,0055 | PASS |
| kernels | gaussians.rotations | 0,001563 / 0,007986 | 0,0022 / 0,011 | PASS |
| kernels | gaussians.scales | 0,003539 / 0,02403 | 0,0053 / 0,036 | PASS |

En ambos modos la salida de este archivo es idéntica a la del original float32. La verificación se realizó el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 78 MB, por lo que el peso de los parámetros es mínimo y el consumo dominante provendrá de las activaciones y del renderizado de gaussianas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y float16; la verificación se ejecutó en una RTX 5060 Ti.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del checkpoint.
- Opciones de despliegue: el runner de fastforks (modos portable y kernels) o carga directa del safetensors con load_state_dict en PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| depthsplat-small-re10k-fp16 (este) | no disponible | no disponible | MIT | Hugging Face (fastforks) | Conversión float16, 78 MB |
| haofeixu/depthsplat (original) | no disponible | no disponible | MIT | Hugging Face (autor) | Checkpoint float32, 153,7 MB |
| Otras variantes de DepthSplat | no disponible | no disponible | MIT | Hugging Face (autor) | Variantes de tamaño y dataset no detalladas en la información disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La conversión la realiza un tercero (fastforks) no afiliado a los autores; la responsabilidad sobre posibles diferencias recae en el publicador de la conversión.
- Aunque la verificación reporta salidas idénticas al original, la conversión a float16 puede introducir diferencias en escenarios de entrada no cubiertos por el test dorado.
- El modelo está especializado en reconstrucción 3D multivista; no es un modelo de lenguaje y no admite prompts textuales ni razonamiento.
- No se documentan sesgos específicos, pero al entrenarse sobre re10k puede heredar los sesgos de composición y dominio de ese dataset (escenas interiores y exteriores concretas).
- Riesgo de artefactos en la reconstrucción ante vistas con poca superposición, oclusiones severas o texturas repetitivas; no se cuantifica en la información disponible.
- La licencia MIT permite uso comercial, pero los derechos de autor permanecen con los autores originales y debe conservarse el texto de licencia.
- El checkpoint es un safetensors plano con los nombres de claves de los autores; requiere el código del modelo DepthSplat para interpretarse, no es autónomo.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/fastforks/depthsplat-small-re10k-fp16
- Modelo base: https://huggingface.co/haofeixu/depthsplat
- Repositorio del modelo base (cvg): https://github.com/cvg/depthsplat
- Licencia upstream: https://github.com/cvg/depthsplat/blob/HEAD/LICENSE
- Herramienta de conversión fastforks: https://github.com/kleinicke/fastforks
