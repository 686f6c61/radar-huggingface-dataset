# aimlapi/River-1-Base-GGUF

## Resumen

River-1-Base-GGUF es una cuantización en formato GGUF del modelo base River-1-Base, desarrollado por riverai-org y distribuida por aimlapi en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) con 2,66 billones de parámetros totales, pensado para continuar texto y código y no entrenado para mantener conversaciones. El paquete completo ocupa 673,67 GB frente a los 5,32 TB de los pesos originales en BF16, lo que hace viable ejecutarlo en un servidor con CPU y almacenamiento SSD local.

La relevancia de esta ficha radica en el propio formato: la cuantización reduce el tamaño aproximadamente ocho veces, pero exige un runner específico (llama-river1, incluido en un fork de llama.cpp junto con project-maya) y no funciona con llama.cpp estándar. Según las pruebas publicadas por el autor, el modelo rinde aproximadamente 0,612 tokens por segundo en un Xeon Platinum 8480+ con 12 hilos y 221 GiB de RAM, lo que lo sitúa en un escenario de evaluación más que de producción interactiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas del repositorio |
| Parametros totales | 2.661.500.656.025 (2,66 T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S e IQ2_XXS para expertos; IQ4_NL para tablas de busqueda (engram); BF16 y FP32 para el resto |
| Idiomas soportados | no disponible |
| Licencia | River Open Model License |
| Formato de pesos | GGUF (130 archivos) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 62 archivos de expertos cuantizados en IQ1_S e IQ2_XXS (480,97 GB), cuatro tablas de búsqueda deno-minadas "engram" en IQ4_NL (132,00 GB) y 64 archivos en BF16 y FP32 para el resto de componentes (60,70 GB). No se detalla en la información disponible el número de parámetros activos por token, la dimensión de la atención ni la longitud máxima de contexto.

Los datos de entrenamiento, la composición del dataset y si hubo RLHF, DPO u otras técnicas de alineación no están disponibles en la información proporcionada. El autor indica que el modelo es de base, orientado a continuación de texto y código, y que no está entrenado para chat.

## Capacidades

- Generación de texto: el modelo continúa una secuencia de texto dada, tal como demuestra el ejemplo de la model card con el prompt "The capital of France is" y 8 tokens generados.
- Generación y continuación de código: el autor lo describe explícitamente como modelo que continúa texto y código.
- Razonamiento y matemáticas: no disponible como capacidad declarada.
- Visión: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información publicada.
- Capacidades multilingües: no disponible.
- Modo conversacional (chat): el autor indica de forma explícita que no está entrenado para chat.

## Casos de uso

- Evaluación en investigación de modelos MoE de gran escala: permite reproducir predicciones top-1 del modelo original con un 93,45% de coincidencia sobre 1.344 posiciones, sin disponer de 5,32 TB de almacenamiento.
- Pruebas de continuación condicionada de texto: útil para experimentar con prompts de texto largo en entornos aislados, siempre que se asuma la latencia de ~70 s hasta el primer token.
- Generación de código en modo completado por lotes: adecuada para tareas no interactivas donde primen la coherencia sobre la velocidad, como lotes nocturnos de evaluación de continuaciones.
- Validación de cuantizaciones: sirve como referencia para comparar esquemas IQ1_S frente a IQ2_XXS sobre un modelo MoE de 2,66 T.
- Pruebas de latencia en hardware de servidor: el autor publica métricas concretas (0,612 tokens/s, 54,8 GiB de memoria pico) que permiten emplearlo en estudios de rendimiento de pipelines CPU+SSD.
- Benchmark de comparación frente a pesos BF16: con la métrica de coincidencia top-1 ya calculada, es útil para investigar el impacto de la cuantización extrema en modelos de gran tamaño.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Velocidad (Xeon Platinum 8480+, 12 hilos, 221 GiB RAM) | 0,612 tokens/s |
| Tiempo hasta el primer token | 70,4 s |
| Memoria pico del proceso | 54,8 GiB |
| Coincidencia top-1 con pesos BF16 | 93,45% sobre 1.344 posiciones |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K y similares no aparecen).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor indica que el runner puede ejecutarse solo en CPU y lee la mayor parte del modelo desde SSD.
- GPU recomendadas: no disponibles; el build publicado desactiva CUDA (`-DGGML_CUDA=OFF`).
- Consumer GPU: no cabe en ninguno de los modelos habituales con 673,67 GB de pesos.
- RAM recomendada: 221 GiB en las pruebas publicadas, con 54,8 GiB de pico proceso.
- Almacenamiento: al menos 673,7 GB disponibles en un único directorio SSD, sin fusionar los 130 archivos.
- Opciones de despliegue: llama-river1 del fork `AtomicBot-ai/llama.cpp` (commit 3b92a537b1f8a2fbc4fa476bbc07a5f72a884606) combinado con `mw00/project-maya` (commit 58ad9406b09306780e809c23f8ec70463f398b73). llama.cpp estándar, vLLM, Ollama y TGI no soportan este formato según la model card.
- Software necesario: Linux, Git, CMake, compilador C++17 y Python 3.10 o superior.
- Latencia y throughput estimados: 0,612 tokens/s, primer token en 70,4 s. Los prompts largos no han sido probados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion extrema | Licencia | Formato |
|---|---|---|---|---|---|
| River-1-Base-GGUF | 2,66 T | no disponible | IQ1_S / IQ2_XXS / IQ4_NL | River Open Model License | GGUF (130 archivos) |
| River-1-Base (original) | 2,66 T | no disponible | BF16 (5,32 TB) | River Open Model License | safetensors presumible (no confirmado) |
| Modelos MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite identificar alternativas directamente comparables en tamaño y formato GGUF con cuantizaciones de este nivel.

## Limitaciones y advertencias

- El modelo no está entrenado para chat: solo realiza continuación de texto.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe.
- Alto riesgo de alucinación esperado al tratarse de un modelo base sin ajuste conversacional, aunque no hay análisis específico en la documentación.
- La licencia River Open Model License obliga a que cualquier modelo entrenado con estos archivos y publicado incluya "River" en su nombre; el texto completo está en el archivo LICENSE del repositorio.
- El despliegue requiere un runner específico (llama-river1 + project-maya) y no funciona con llama.cpp estándar.
- La latencia (0,612 tokens/s y 70,4 s hasta el primer token) hace inviable el uso interactivo en producción.
- Los prompts largos son "untested" según el autor, por lo que no hay garantías sobre comportamiento en contextos extensos.
- El modelo tiene 130 archivos que deben mantenerse en un único directorio sin fusionar; cualquier reempaquetado implica riesgo de incompatibilidad.
- La cuantización IQ1_S degrada la fidelidad frente a BF16 (93,45% de coincidencia top-1, es decir, ~6,5% de posiciones con predicción distinta).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/aimlapi/River-1-Base-GGUF
- Modelo base original: https://huggingface.co/riverai-org/River-1-Base
- Registro de cambios de la cuantización: https://huggingface.co/aimlapi/River-1-Base-GGUF/blob/main/CHANGES.md
- Licencia: https://huggingface.co/aimlapi/River-1-Base-GGUF/blob/main/LICENSE
- Guía del modelo (benchmarks, hardware y licencia): https://aimlapi.com/blog/river-1-base
- Fork de llama.cpp usado en el runner: https://github.com/AtomicBot-ai/llama.cpp
- Proyecto project-maya: https://github.com/mw00/project-maya
- Discord de soporte: https://discord.gg/pnv9K7D3Dg
