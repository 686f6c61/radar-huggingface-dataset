# CaiYuanhao/DiffusionGS

## Resumen

DiffusionGS es un modelo de generación y reconstrucción 3D a partir de una sola imagen (image-to-3D), presentado en ICCV 2025 por Yuanhao Cai y colaboradores. Su propuesta central consiste en integrar Gaussian Splatting dentro del denoiser de un modelo de difusión, de modo que la generación de la representación 3D gaussiana ocurre en una única etapa, sin necesidad de pipelines multi-etapa ni de optimización por instancia. Esto lo diferencia de aproximaciones como LRM o InstantMesh, que requieren etapas separadas de generación y refinado.

El modelo se distribuye en tres variantes entrenadas para generación a nivel de objeto y de escena, con resoluciones espaciales de 256x256 y 512x512. Además de nubes de puntos gaussianas, soporta exportación a malla texturizada en el caso de objetos, y permite reconstrucción de escenas y renderizado de vídeo desde una única referencia visual. El repositorio ocupa 11,3 GB e incluye los pesos de las tres variantes.

Es relevante ahora porque reduce la latencia típica de los pipelines image-to-3D al eliminar etapas de optimización costosas, manteniendo una licencia Apache 2.0 permisiva para uso comercial. La información pública disponible no detalla el número de parámetros ni la longitud de contexto, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con Gaussian Splatting integrado en el denoiser (single-stage image-to-3D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el modelo procesa imagenes, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 11,3 GB; la model card no especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

DiffusionGS combina un modelo de difusión con una representación de Gaussian Splatting "horneada" dentro del denoiser. En lugar de generar primero una representación intermedia (por ejemplo, triplanos o NeRF) y luego optimizar gaussianas, el denoiser predice directamente los parámetros de las gaussianas 3D en una sola pasada. Esto permite generación y reconstrucción en una única etapa, con resolución espacial de 256x256 y 512x512 según la variante.

La model card indica que hay tres modelos entrenados: dos para generación a nivel de objeto (256 y 512) y uno para escena. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (poco habituales en modelos de visión 3D). Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. La contribución técnica destacable es precisamente la integración del Gaussian Splatting en el proceso de difusión para eliminar etapas intermedias.

## Capacidades

- Generación 3D a partir de una sola imagen de referencia (image-to-3D) a nivel de objeto.
- Generación y reconstrucción 3D a nivel de escena.
- Exportación de mallas texturizadas en el caso de objetos.
- Producción de nubes de puntos gaussianas descargables.
- Renderizado de vistas nuevas y de vídeo a partir de la representación generada.
- Reconstrucción de escenas desde una referencia visual.
- Procesamiento de imágenes reales y de imágenes sintéticas (la model card muestra ejemplos con salidas de Stable Diffusion y Flux).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de visión 3D, no un LLM.
- Capacidades multilingües: no aplica; la etiqueta de idioma es "en" pero el modelo no procesa texto.

## Casos de uso

- Prototipado rápido de assets 3D para videojuegos: a partir de un concept art o una foto de referencia se obtiene una malla texturizada en una sola etapa, lo que reduce el tiempo frente a pipelines que requieren optimización por instancia.
- Comercio electrónico y catalogación: generar modelos 3D de productos desde una única fotografía para vistas interactivas en la web, aprovechando la exportación a malla y la licencia Apache 2.0 para uso comercial.
- Reconstrucción de escenas para robótica y simulación: el modelo de escena permite obtener representaciones gaussianas de un entorno desde una imagen, útiles para planificación y renderizado en simuladores.
- Realidad aumentada y experiencias inmersivas: generar nubes gaussianas que se pueden renderizar en visores web (la model card enlaza visores interactivos de malla), adecuadas para previsualización de productos o entornos.
- Creación de contenido para cine y animación: previsualización de objetos y escenas con renderizado de vídeo desde una referencia, útil en etapas tempranas de storyboard 3D.
- Investigación en visión 3D: servir como baseline reproducible (código abierto y pesos publicados) para comparar métodos single-stage frente a pipelines multi-etapa en generación image-to-3D.
- Generación de datasets sintéticos 3D: producir mallas y gaussianas a partir de imágenes sintéticas (por ejemplo, salidas de modelos texto-a-imagen) para aumentar datasets de entrenamiento de otros sistemas 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas con métricas como PSNR, LPIPS, Chamfer Distance ni comparaciones cuantitativas con otros métodos; solo se muestran ejemplos cualitativos en GIF y visores interactivos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo (11,3 GB) incluye tres variantes de pesos, pero no se desglosa la huella por modelo ni por precisión.
- GPU recomendadas: no especificadas en la model card. Por el tipo de modelo (difusión con Gaussian Splatting a 256 y 512 de resolución) es razonable esperar que requiera GPU con memoria dedicada, pero no se confirma en la información disponible.
- ¿Cabe en GPU de consumo? No confirmado. No se indica en la documentación.
- Opciones de despliegue: la model card enlaza un Space de Hugging Face para demo online y un repositorio de GitHub (Open-DiffusionGS) con el código. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La propuesta del paper es reducir la latencia frente a pipelines multi-etapa, pero no se aportan cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Etapas | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionGS | Difusion + Gaussian Splatting | Single-stage | 256 y 512 | Apache 2.0 | Pesos y código abiertos |
| LRM | Transformer image-to-3D | Multi-etapa (generacion + refinado) | no disponible en esta ficha | no disponible | Pesos publicados |
| InstantMesh | Difusion + malla | Multi-etapa | no disponible en esta ficha | no disponible | Pesos publicados |
| TRELLIS | Difusion + representacion estructurada | Multi-etapa | no disponible en esta ficha | no disponible | Pesos publicados |

La comparación cuantitativa de parámetros, contexto y rendimiento no está disponible en la información proporcionada. La diferencia cualitativa principal de DiffusionGS es la integración single-stage del Gaussian Splatting en el denoiser, frente a los pipelines multi-etapa de las alternativas citadas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la model card; al trabajar sobre imágenes, puede heredar sesgos visuales de los datos de entrenamiento (no especificados).
- Riesgo de alucinación geométrica: como modelo generativo, puede producir geometría plausible pero incorrecta en zonas ocluidas o poco visibles de la imagen de entrada.
- Limitaciones de resolución: las variantes están entrenadas a 256x256 y 512x512; no se indica comportamiento fuera de ese rango.
- Idioma: la etiqueta es "en" y el modelo no procesa texto, por lo que no hay capacidades multilingües que evaluar.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (no detalladas) y de las dependencias del código.
- Para producción: no se aportan métricas de latencia, VRAM ni robustez, por lo que es necesario realizar una evaluación propia antes de desplegar.
- El repositorio es grande (11,3 GB) y contiene tres variantes; el despliegue requiere seleccionar la adecuada y verificar los requisitos de memoria.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso, pese a que la ficha estándar contemple esas capacidades para LLM.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/CaiYuanhao/DiffusionGS
- Paper en arXiv: https://arxiv.org/abs/2411.14384
- Repositorio de código (Open-DiffusionGS): https://github.com/caiyuanhao1998/Open-DiffusionGS
- Página del proyecto: https://caiyuanhao1998.github.io/project/DiffusionGS/
- Demo online (Space): https://huggingface.co/spaces/CaiYuanhao/DiffusionGS
- Dataset en Hugging Face: https://huggingface.co/datasets/CaiYuanhao/DiffusionGS
- Artículo en Zhihu: https://zhuanlan.zhihu.com/p/1962623398749372601
