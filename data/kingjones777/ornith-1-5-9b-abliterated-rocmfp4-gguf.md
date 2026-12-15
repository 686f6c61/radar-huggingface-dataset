# kingjones777/Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF

## Resumen

Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF es un paquete de cuantizaciones GGUF en formatos ROCmFP4 y ROCmFPX del modelo multimodal Ornith-1.5-9B-Abliterated, un modelo denso de 9B parámetros derivado de ornith-ai/Ornith-1.5-9B y "abliterado" (eliminación de direcciones de rechazo) por PocketAI Model Lab. El repositorio, publicado por kingjones777, no entrena ni modifica los pesos: aporta únicamente la escalera de cuantizaciones de 4 y 8 bits, el build de doble backend (HIP/ROCm y Vulkan) y las mediciones de rendimiento.

Está diseñado específicamente para hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151, Radeon 8060S), donde se han medido unos 42,6 tok/s de generación y casi 2000 tok/s de procesamiento de prompt con un contexto cargado de 131072 tokens. Incluye un proyector de visión F16 (mmproj) que habilita la entrada de imágenes, aunque el build medido con Super Roc no soporta visión.

Su relevancia radica en que permite ejecutar un modelo de 9B multimodal con contexto de 128K en un SoC con memoria unificada, con seis niveles de cuantización documentados con perplejidad y velocidad reales, y una advertencia explícita de que el nivel Q6 está estrictamente dominado por los de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Ornith-1.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131072 tokens (cargado y medido en Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0: LEAN, FAST, COHERENT) y ROCmFPX (Q8_0: AGENT, plain; Q6_0: AGENT); proyector de visión en F16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp/ggml), con backend HIP (ROCm) y Vulkan |
| Tamano del repo | 44.0 GB (siete archivos GGUF) |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | ornith-ai/Ornith-1.5-9B; abliteracion y GGUF original de PocketAiHub/Ornith-1.5-9B-Abliterated-GGUF |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.5-9B, un transformer denso de aproximadamente 9B parámetros con capacidad multimodal (image-text-to-text) y un modo de razonamiento que emite un bloque de pensamiento antes de la respuesta (etiquetas think, activable por petición con `chat_template_kwargs.enable_thinking`). La variante Abliterated procede de PocketAI Model Lab, que aplicó abliteracion sobre los pesos originales de ornith-ai; el autor de este repositorio no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

La contribución técnica de este repositorio es la cuantización en los formatos ROCm-FP4 y ROCm-FPX del equipo ROCmFPX (Carlo Pasquale), integrados en llama.cpp/ggml, más un binario único que cambia de backend en tiempo de ejecución con el flag `-dev` (ROCm0 o Vulkan0) sin recompilar. Se publican seis niveles con perplejidad medida sobre wikitext-2 (100 chunks): Q4_0_ROCMFP4_STRIX_LEAN (4,89 GiB, PPL 9,4313), Q4_0_ROCMFP4_FAST (4,72 GiB, PPL 9,4571), Q4_0_ROCMFP4_COHERENT (5,19 GiB, PPL 9,4576), Q8_0_ROCMFPX_AGENT (8,77 GiB, PPL 9,4163), Q8_0_ROCMFPX (8,64 GiB, PPL 9,4559) y Q6_0_ROCMFPX_AGENT (7,88 GiB, PPL 9,5850). El proyector de visión F16 (0,86 GiB) funciona con todos los niveles.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131072 tokens.
- Modo de razonamiento previo a la respuesta (etiquetas think), desactivable por petición.
- Generación de código: se midió a 43,0 tok/s en dos prompts de código.
- Tool calling / function calling: 7 de 8 llamadas correctas en modo requerido y 7 de 8 en modo automático.
- Caché de prompt: en el segundo turno se reutilizaron 6962 de 6986 tokens.
- Multimodalidad declarada en el pipeline (image-text-to-text) mediante el mmproj F16, aunque el build medido con Super Roc indica visión no soportada.
- Capacidades multilingües: no disponibles (el repositorio no lista idiomas).
- Sin decodificación especulativa activada (drafter off en las mediciones).

## Casos de uso

- Asistente de código local en un Ryzen AI Max+ 395: con 43 tok/s de generación de código y 128K de contexto, el modelo puede mantener conversaciones sobre repositorios completos sin salir del equipo; el nivel STRIX_LEAN es el equilibrio recomendado entre velocidad y perplejidad.
- Agentes con tool calling en local: el 7/8 de llamadas correctas permite integrarlo en flujos de automatización con herramientas (búsqueda, ejecución de comandos, APIs) dentro de un servidor llama-server compatible con la API de OpenAI (`--jinja`, `endpoints_compatible`).
- Procesamiento de documentos largos: los 131072 tokens de contexto y la caché de prompt (6962/6986 tokens reutilizados en el segundo turno) lo hacen adecuado para resumir o consultar contratos, informes o expedientes extensos en varias preguntas sucesivas.
- Despliegue en portátiles o mini-PC con GPU integrada AMD: al caber en 4,72-4,89 GiB para los niveles de 4 bits, puede ejecutarse en memoria unificada de Strix Halo mediante Super Roc o Lemonade sin GPU dedicada.
- Clasificación y extracción de imágenes con el proyector F16: cuando el backend soporte visión, puede etiquetar, describir o extraer datos de capturas y documentos escaneados; conviene verificar antes que el build concreto habilita el mmproj.
- Evaluación de cuantizaciones para investigación: la escalera de seis niveles con perplejidad y tok/s publicados sirve como banco de pruebas para estudiar el efecto de ROCmFP4/ROCmFPX frente a Q8 y Q6 en arquitecturas densas.
- Generación de texto sin restricciones de contenido: al estar abliterado, encaja en aplicaciones donde se requiere evitar rechazos sistemáticos, como narrativa creativa o redacción técnica sensible, siempre bajo la responsabilidad del operador.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Ryzen AI Max+ 395 (128 GB), Super Roc 0.20.0, una petición a la vez, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 7 s |
| Prompt tok/s (p1k) | 1937.8 |
| Prompt tok/s (p8k) | 2026.9 |
| Generación tok/s (p1k) | 42.64 |
| Generación tok/s (p8k) | 39.35 |
| Generación de código tok/s | 43.0 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Caché de prompt, turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131072 tokens |
| Visión | no soportada por este build |
| Drafter | off |

Perplejidad en wikitext-2 (100 chunks) por nivel:

| Nivel | ftype | Tamano | PPL |
|---|---|---|---|
| Q4_0_ROCMFP4_STRIX_LEAN | 106 | 4.89 GiB | 9.4313 |
| Q4_0_ROCMFP4_FAST | 103 | 4.72 GiB | 9.4571 |
| Q4_0_ROCMFP4_COHERENT | 102 | 5.19 GiB | 9.4576 |
| Q8_0_ROCMFPX_AGENT | 115 | 8.77 GiB | 9.4163 |
| Q8_0_ROCMFPX | 111 | 8.64 GiB | 9.4559 |
| Q6_0_ROCMFPX_AGENT | 114 | 7.88 GiB | 9.5850 |

Velocidad por nivel y backend: los niveles de 4 bits rondan 35,5 tok/s; Q6_0_ROCMFPX_AGENT baja a 24,4 tok/s en ROCm y 21,1 tok/s en Vulkan (-13,6 %). En los niveles de 4 bits, ROCm y Vulkan están dentro de un 1 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 4,72-5,19 GiB para los niveles ROCmFP4 de 4 bits; 7,88 GiB para Q6; 8,64-8,77 GiB para Q8; más 0,86 GiB del proyector F16 si se usa visión. La caché KV en q8_0 para 32768 tokens añade memoria adicional no cuantificada en la información disponible.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo), con 128 GB de memoria unificada en la configuración medida.
- Compatibilidad con consumer GPU: los niveles de 4 bits caben en GPUs de 8 GB o más; el repositorio no documenta pruebas en NVIDIA ni en GPUs AMD discretas.
- Backends: HIP/ROCm y Vulkan con el mismo archivo GGUF (flag `-dev`); motor Super Roc para Strix Halo y Lemonade como cliente (`lemonade pull Ornith-1.5-9B-Abliterated-ROCmFP4`). Al ser GGUF estándar de llama.cpp, es compatible con llama-server, aunque los formatos ROCmFP4/ROCmFPX requieren builds con soporte ROCmFPX.
- Latencia y throughput medidos: carga en 7 s; 1937,8-2026,9 tok/s de prompt; 39,35-42,64 tok/s de generación; 43,0 tok/s en código; 35,5 tok/s en niveles de 4 bits según el resumen de la escalera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/licencia | Notas |
|---|---|---|---|---|
| Ornith-1.5-9B-Abliterated-ROCmFP4 (este) | 9B denso | 131072 | GGUF ROCmFP4/FPX, MIT | Optimizado para Strix Halo; visión declarada pero no soportada en el build medido |
| PocketAiHub/Ornith-1.5-9B-Abliterated-GGUF | 9B denso | No disponible | GGUF, licencia no disponible | Mismo modelo sin la escalera ROCmFP4; base de este repositorio |
| ornith-ai/Ornith-1.5-9B | 9B denso | No disponible | No disponible | Modelo original sin abliterar |
| Hermano de 35B (MoE) del mismo autor | No disponible | No disponible | No disponible | Mencionado en la model card; en él el backend pesaba ~10 veces más que el nivel, a diferencia de este 9B |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: es un modelo de 9B con abliteracion; no hay evaluaciones de fidelidad publicadas y el modo de razonamiento puede consumir el presupuesto de tokens.
- Presupuesto de tokens: si `max_tokens` se agota durante el bloque de razonamiento, la respuesta llega con `content` vacío y HTTP 200, lo que parece un fallo del modelo. En STRIX_LEAN un prompt de código consumió 708 tokens de finalización (1221 caracteres de razonamiento y 917 de contenido).
- Visión: el pipeline es image-text-to-text y se incluye mmproj F16, pero el build medido con Super Roc indica visión no soportada; hay que verificar el backend antes de asumir entrada de imágenes.
- Q6_0_ROCMFPX_AGENT está estrictamente dominado: más lento (24,4 frente a ~35,5 tok/s), más grande (7,88 frente a ~4,9 GiB) y con peor perplejidad (9,5850). No se recomienda su uso.
- En Vulkan, el nivel COHERENT tiene una advertencia no detallada en la model card; además, Q6 pierde un 13,6 % frente a ROCm.
- Rankings de backend no generalizables: en este 9B denso ROCm y Vulkan difieren menos de un 1 % en 4 bits, al contrario que en el MoE de 35B.
- Abliteracion: elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o inseguro; requiere filtros y políticas propias en producción.
- Idiomas: no se documenta el soporte multilingüe; el rendimiento fuera de inglés no está verificado.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los modelos base (ornith-ai/Ornith-1.5-9B y PocketAiHub), cuya licencia no figura en la información disponible.
- Los formatos ROCmFP4/ROCmFPX requieren builds de llama.cpp con soporte ROCmFPX; no funcionan en el llama.cpp estándar.
- El repositorio ocupa 44 GB por incluir todos los niveles; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF
- Modelo base abliterado en GGUF: https://huggingface.co/PocketAiHub/Ornith-1.5-9B-Abliterated-GGUF
- Modelo original: https://huggingface.co/ornith-ai
- Motor Super Roc: https://github.com/kingjones30/superroc
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
