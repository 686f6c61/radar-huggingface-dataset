# guidelamuta/the-plan-drawing

## Resumen

`the-plan-drawing` es una versión cuantizada a 4 bits del modelo de generación de imágenes FLUX.2 [klein] 4B de Black Forest Labs, empaquetada específicamente para su ejecución en Apple Silicon mediante MLX. El repositorio lo publica el autor `guidelamuta` como componente de The Plan, una aplicación gratuita de planificación de rodajes para macOS que dibuja fotogramas de storyboard localmente, sin cuentas ni límites diarios y sin enviar datos del proyecto fuera del ordenador.

El modelo conserva la arquitectura original de FLUX.2 [klein] 4B (transformer de difusión con codificador de texto y VAE) y solo modifica el transformer y el codificador de texto, que se guardan ya cuantizados en 4 bits con cuantización afín de MLX y tamaño de grupo 64. El resultado reduce el peso del repositorio de unos 16 GB a 5,3 GB, permitiendo generar un fotograma de 768×432 en unos pocos pasos con aproximadamente 3 GB de memoria.

Su relevancia es práctica: demuestra un flujo de cuantización reproducible para modelos de difusión en hardware de consumo Apple, con pesos en safetensors, shaders Metal incluidos y licencia Apache-2.0, lo que facilita integrar generación de imágenes local en aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (FLUX.2 [klein] 4B) con codificador de texto y VAE; cuantización afín MLX de 4 bits, grupo 64 |
| Parametros totales | 4B (modelo base); no se detalla el desglose por componente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX affine, group size 64) en transformer y text encoder; VAE sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta además a los términos de Black Forest Labs del modelo original) |
| Formato de pesos | safetensors (MLX), más `mlx.metallib` y configuración en directorios `transformer/`, `text_encoder/`, `vae/`, `tokenizer/` |

## Arquitectura y entrenamiento

El modelo es un fine-tune cuantizado de FLUX.2 [klein] 4B de Black Forest Labs. La arquitectura subyacente es un modelo de difusión de tipo transformer para texto-a-imagen, con un codificador de texto que procesa la indicación y un VAE que decodifica la imagen latente. En esta versión solo se han modificado el transformer y el codificador de texto: se guardan ya cuantizados a 4 bits con cuantización afín de MLX (grupo 64), mientras que el VAE, el tokenizador y los ajustes permanecen sin cambios respecto al original.

La cuantización se realizó con Flux2Kit (`icakinser/mlx-flux2-swift`, Apache-2.0) junto con una modificación de The Plan que permite guardar y cargar los pesos cuantizados mediante el comando `theplan-draw quantize <original snapshot> <folder>`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo ajuste con RLHF o DPO; el repositorio no documenta esos datos. El paquete incluye `mlx.metallib`, los shaders Metal de MLX 0.31.1 (MIT), y requiere macOS 14 o superior.

## Capacidades

- Generación de imágenes texto-a-imagen (pipeline `text-to-image`).
- Dibujo de fotogramas de storyboard a partir de indicaciones de texto, orientado a la aplicación The Plan.
- Ejecución local en Apple Silicon mediante MLX, sin conexión a servicios externos ni cuentas.
- Generación rápida: un fotograma de 768×432 en unos pocos pasos con aproximadamente 3 GB de memoria.
- Marcado de imágenes generadas con IPTC (`DigitalSourceType = trainedAlgorithmicMedia`) y crédito al modelo en la aplicación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Planificación de rodajes en macOS: la aplicación The Plan descarga el modelo una sola vez y dibuja fotogramas de storyboard desde el menú de cada fotograma, manteniendo todo el proyecto en el equipo del usuario.
- Generación de imágenes privadas en escritorio: al ejecutarse localmente en Apple Silicon, resulta adecuado para material confidencial que no debe salir del ordenador, como guiones o diseños en fase de preproducción.
- Prototipado rápido de conceptos visuales: con 768×432 y unos pocos pasos, permite iterar sobre ideas de escena sin depender de APIs externas ni de cuotas diarias.
- Integración en aplicaciones de escritorio nativas: el formato MLX con safetensors y `mlx.metallib` facilita incrustar el modelo en apps macOS escritas en Swift, como hace The Plan.
- Educación y experimentación con difusión cuantizada: sirve para estudiar el efecto de la cuantización a 4 bits en modelos de difusión y reproducir el flujo de cuantización con Flux2Kit.
- Flujos de trabajo sin conexión: al no requerir cuenta ni red tras la descarga, es útil en entornos aislados o con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento aportados son operativos: el paquete ocupa 5,3 GB frente a unos 16 GB del original, un fotograma de 768×432 tarda unos pocos segundos y requiere aproximadamente 3 GB de memoria.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 3 GB para generar un fotograma de 768×432 en pocos pasos.
- Hardware: exclusivamente Apple Silicon (requisito explícito del repositorio); macOS 14 o superior.
- GPU recomendadas: no se especifican modelos concretos; cualquier Mac con Apple Silicon y al menos 3 GB disponibles para el proceso.
- No es compatible con GPU NVIDIA ni con CUDA, al estar empaquetado para MLX.
- Opciones de despliegue: MLX (librería `mlx`), Flux2Kit y la aplicación The Plan; no se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: un fotograma de 768×432 en unos pocos segundos según la model card; no se detallan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| the-plan-drawing (este) | 4B (cuantizado 4 bits) | no disponible | sin benchmarks publicados; ~3 GB de memoria por fotograma 768×432 | Apache-2.0 | Hugging Face, solo Apple Silicon/MLX |
| FLUX.2 [klein] 4B (base) | 4B | no disponible | no disponible en la información | Apache-2.0 | Hugging Face (Black Forest Labs) |
| Otras variantes cuantizadas de FLUX.2 | no disponible | no disponible | no disponible | según el modelo base | no disponible |

La comparación directa más relevante es con el modelo base FLUX.2 [klein] 4B: este repositorio reduce el peso de 16 GB a 5,3 GB mediante cuantización a 4 bits, a cambio de restringirse a MLX y Apple Silicon. No se dispone de datos de benchmarks que permitan comparar la calidad de salida frente al original ni frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS 14 o superior; no es utilizable en GPU NVIDIA, Linux ni Windows.
- La cuantización a 4 bits puede degradar la calidad de imagen respecto al modelo base; no se documenta una evaluación comparativa.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación visual.
- El uso está sujeto a la licencia Apache-2.0 y además a los términos de Black Forest Labs aplicables al modelo original, que deben revisarse antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- La versión indicada es 2026.12.18; no se detalla política de mantenimiento ni cambios futuros.
- El paquete incluye shaders de MLX bajo licencia MIT (`LICENSE-MLX`) y código de Flux2Kit bajo Apache-2.0 (`LICENSE-Flux2Kit`), cuyas condiciones deben respetarse al redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guidelamuta/the-plan-drawing
- Modelo base FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio de The Plan: https://github.com/guidelamuta/the-plan
- Flux2Kit (mlx-flux2-swift): https://github.com/icakinser/mlx-flux2-swift
