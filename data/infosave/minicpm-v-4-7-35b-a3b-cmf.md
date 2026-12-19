# infosave/MiniCPM-V-4.7-35B-A3B-cmf

## Resumen
MiniCPM-V-4.7-35B-A3B-cmf es una redistribución cuantizada del backbone de texto del modelo multimodal OpenBMB MiniCPM-V 4.7 35B-A3B, publicada por el usuario infosave en el formato CMF (Cortiq Model Format) para su uso con el runtime `cortiq`. No es un lanzamiento completo de MiniCPM-V: el modelo incluido aquí es únicamente el componente de lenguaje, sin torre de visión, sin proyector visual ni ruta de inyección de tokens visuales, por lo que no procesa imágenes ni vídeo.

El backbone es un transformer híbrido de tipo MoE con 40 capas: 30 capas de atención lineal Gated DeltaNet y 10 capas de atención completa, con 256 expertos enrutados (top-8) más un experto compartido. El checkpoint original se publica en BF16 y esta versión ofrece dos cuantizaciones directas del backbone de texto, empaquetadas en archivos CMF con pesos, tokenizador y plantilla de chat en un único archivo mapeado en memoria.

Su relevancia práctica radica en que permite ejecutar un modelo MoE de gran tamaño en hardware con límites de memoria: el archivo q4tp ocupa 19,37 GB y alcanza 108–116 tok/s de decodificación en una RTX A5000 de 24 GB con CUDA, lo que lo hace viable en GPUs de consumo alto y estaciones de trabajo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet de atención lineal + 10 de atención completa), 256 expertos enrutados (top-8) + 1 experto compartido |
| Parametros totales | No disponible de forma explícita; el nombre del modelo indica 35B totales |
| Parametros activos | Aproximadamente 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | No disponible en la información proporcionada (el benchmark usa `--ctx 4096`) |
| Tipos de cuantizacion | q4tp (matrices de expertos enrutados y compartidos en 4 bits; esqueleto siempre activo en q8_2f; controles sensibles en F16) y q8_2f (matrices 2D ordinarias en q8_2f; controles en F16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format): pesos, tokenizador y plantilla de chat en un único archivo mapeado en memoria |

## Arquitectura y entrenamiento
El modelo base es un transformer híbrido con dos tipos de capa de atención: 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención completa estándar, combinadas con una capa MoE de 256 expertos enrutados con selección top-8 más un experto compartido siempre activo. Esta configuración reduce el coste computacional por token al activar solo una fracción de los parámetros, manteniendo una capacidad de almacenamiento alta.

El checkpoint original se publica en BF16. Aunque su configuración declara una capa MTP (multi-token prediction), el checkpoint no incluye tensores físicos `mtp.*`, por lo que esta versión no dispone de cabeza de decodificación especulativa. En la cuantización se mantienen en F16 los controles sensibles: el router MoE, la puerta del experto compartido, `in_proj_a` e `in_proj_b` de Gated DeltaNet, convoluciones y tensores escalares/de norma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Generación de texto en modo texto únicamente (pipeline `text-generation`).
- Razonamiento y generación de contenido general mediante el backbone de lenguaje de MiniCPM-V 4.7.
- No soporta visión: no acepta ni procesa imágenes o vídeo; los tokens `<|image_pad|>` y `<|video_pad|>` no activan capacidades visuales en esta versión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- No incluye cabeza MTP ni decodificación especulativa.

## Casos de uso
- Inferencia de texto en GPU de 24 GB: el archivo q4tp (19,37 GB) cabe en una RTX A5000 y decodifica a 108–116 tok/s con CUDA, lo que permite servir un MoE de 35B en estaciones de trabajo de gama alta.
- Despliegue en Apple Silicon con memoria unificada: el formato CMF está pensado para mapeo en memoria en macOS; conviene validar el rendimiento Metal en la máquina objetivo antes de depender de él.
- Aplicaciones de chat en modo texto: la plantilla de chat va empaquetada en el archivo CMF y se ejecuta directamente con `cortiq run`, simplificando el despliegue de asistentes conversacionales sin infraestructura adicional.
- Evaluación comparativa de cuantizaciones: disponer de q4tp y q8_2f del mismo backbone permite medir el compromiso fidelidad/memoria en una tarea concreta antes de elegir el perfil de producción.
- Prototipado de pipelines de generación de texto en CI o entornos de desarrollo: la verificación de integridad con `cortiq verify` y las sumas SHA-256 publicadas permiten automatizar la validación de artefactos.
- Sustitución de modelos densos en entornos con VRAM limitada: al activar solo los expertos top-8, el coste por token es menor que el de un modelo denso de tamaño equivalente, útil para cargas de generación de texto de alto throughput.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, perplejidad) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad del propio autor:

| Escenario | Modo | Resultado |
|---|---|---|
| RTX A5000 24 GB, CUDA, q4tp | Decodificación | 108–116 tok/s |
| RTX A5000 24 GB, Vulkan, q4tp | Decodificación | 87–90 tok/s |
| RTX A5000 24 GB, CUDA, q4tp | Prompt de 4096 tokens | 2.395 tok/s; primer token en 1,71 s |
| RTX A5000 24 GB, Vulkan, q4tp | Prompt de 4096 tokens | 768 tok/s; primer token en 5,33 s |
| RTX 4090, Vulkan con ruta MoE dinámica opt-in | 512 tokens greedy | 23,8–24,3 tok/s; primer token en 17,9–18,1 s |

El autor advierte de que estas cifras corresponden a una sola máquina y no son garantía para otras GPUs, drivers, prompts o longitudes de contexto. La ruta MoE dinámica en Vulkan para RTX 4090 es opt-in (`CMF_MINICPM_DYNAMIC_TAIL=1`) y superó una puerta de regresión de 16 tokens con coincidencia 16/16 en argmax y una diferencia máxima de logit de 4,005e-05.

## Requisitos de hardware
- VRAM/almacenamiento: el archivo q4tp ocupa 19.372.423.311 bytes (unos 19,37 GB) y el q8_2f ocupa 34.994.075.791 bytes (unos 34,99 GB). Hay que sumar buffers del runtime, estado KV y margen de memoria unificada en macOS.
- El nombre "35B-A3B" no implica que el banco completo de expertos quepa en 3 GB: hay que planificar el archivo CMF completo más el estado de contexto.
- GPU recomendadas: RTX A5000 de 24 GB (medición con CUDA y Vulkan), RTX 4090 (medición con Vulkan y ruta MoE dinámica opt-in). Para q8_2f se necesita más almacenamiento y memoria unificada.
- Cabe en GPU de consumo de gama alta con 24 GB o más para el perfil q4tp.
- Opciones de despliegue: runtime `cortiq` (librería `cortiq`, con soporte CUDA, Vulkan y Metal). No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Throughput y latencia: según las mediciones de la sección anterior; el autor no garantiza resultados fuera de las configuraciones probadas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| infosave/MiniCPM-V-4.7-35B-A3B-cmf (este) | ~35B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face, formato CMF para cortiq | Solo texto; cuantizado q4tp/q8_2f |
| openbmb/MiniCPM-V-4.7-35B-A3B | ~35B totales, ~3B activos | No disponible | No disponible en la información | Hugging Face, BF16 | Modelo base completo con visión |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias
- Solo texto: no procesa imágenes ni vídeo. No enviar contenido visual ni confiar en `<|image_pad|>` o `<|video_pad|>`.
- Sin cabeza MTP ni decodificación especulativa, pese a que la configuración del modelo base la declara.
- Los perfiles de cuantización mezclan tipos por tensor (q4tp con controles en F16), lo que puede afectar a la fidelidad frente al checkpoint BF16; el autor recomienda q8_2f cuando la fidelidad prima sobre el almacenamiento.
- Las mediciones de rendimiento son de una sola máquina y no constituyen garantía general; la ruta MoE dinámica en Vulkan es opt-in y experimental.
- En Apple Silicon/Metal, el autor recomienda validar el rendimiento en el Mac objetivo antes de depender de él.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Riesgo de alucinación, sesgos y limitaciones idiomáticas: no disponibles en la información proporcionada.
- Requiere el runtime `cortiq`; no hay información sobre compatibilidad con otros motores de inferencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/infosave/MiniCPM-V-4.7-35B-A3B-cmf
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
