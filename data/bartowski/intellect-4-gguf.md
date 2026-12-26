# bartowski/INTELLECT-4-GGUF

## Resumen

INTELLECT-4 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por PrimeIntellect, orientado a trabajo agéntico de larga duración. Deriva de un post-entrenamiento sobre DeepSeek-V4-Flash-Base y su rasgo diferencial es que el modelo escribe Python en un kernel persistente, invoca herramientas desde código, compacta su propio contexto y delega subtareas a sub-agentes. El checkpoint fuente declarado ronda los 284.000 millones de parámetros.

La ficha que nos ocupa no es el modelo original, sino la cuantización GGUF publicada por bartowski a partir de PrimeIntellect/INTELLECT-4-BF16, generada con llama.cpp (release b13714) e imatrix. Esto permite ejecutar en entornos locales una arquitectura de ese tamaño en rangos que van de los 122 GB (IQ3_XXS) a los 302 GB (Q8_0).

Es relevante ahora porque combina un paradigma agéntico explícito (RL, verifiers, rlm) con artefactos de cuantización listos para llama.cpp, algo poco habitual en modelos de esta escala. No obstante, la model card advierte de que el render de chat usa la plantilla de DeepSeek V4 incluida en llama.cpp y no el renderer propio de la tarjeta, y que el formato de tool-call de la tarjeta no tiene parser en esa ruta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) basada en transformer; texto únicamente |
| Parametros totales | 284.334.567.511 (checkpoint fuente, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la plantilla de prompt declara `"depth": 128`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q6_K_S, Q5_K_S, Q5_K_M, IQ4_NL, Q4_1, Q4_K_L, Q4_K_S, Q4_K_M, Q4_0, IQ4_XS, Q3_K_L, IQ3_M, Q3_K_M, Q3_K_S, IQ3_XS, IQ3_XXS (imatrix) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (el repositorio base INTELLECT-4-BF16 está en bf16) |

## Arquitectura y entrenamiento

Arquitectura de mezcla de expertos (MoE) de 284.000 millones de parámetros totales, según los metadatos del Hub; el número de parámetros activos no se indica en la información disponible. El modelo es texto únicamente y no emplea decodificación especulativa según la tarjeta de la cuantización.

El post-entrenamiento se realiza sobre DeepSeek-V4-Flash-Base y prioriza trabajo agéntico prolongado. Las etiquetas del repositorio señalan refuerzo (reinforcement-learning), verifiers, prime-agent y rlm. El comportamiento descrito es que el modelo escribe Python en un kernel persistente, llama a herramientas desde el código, compacta su propio contexto y delega subtareas a sub-agentes. La cuantización emplea imatrix y la plantilla de prompt incluye un campo `depth` con valor 128, lo que sugiere un mecanismo de control de profundidad. El razonamiento está desactivado salvo que se solicite; únicamente el nivel máximo modifica el prompt, mientras que los niveles bajo y alto coinciden con el valor por defecto.

## Capacidades

- Generación de texto en inglés, pipeline `text-generation` y etiqueta `conversational`.
- Uso de herramientas mediante sistema de herramientas en el prompt (`<｜tool｜>`, nombre, content con esquema JSON de parámetros).
- Trabajo agéntico de larga duración: el modelo invoca herramientas desde código Python ejecutado en un kernel persistente.
- Compactación de contexto propia: el modelo resume o comprime su ventana de trabajo de forma autónoma.
- Delegación a sub-agentes, según la descripción de la model card.
- Control de razonamiento mediante un parámetro de nivel de profundidad en el prompt (no es un modo de razonamiento continuo, sino una señal declarativa).
- Soporte de cuantización imatrix, con decenas de variantes GGUF.
- No se declara soporte de visión, audio ni multimodalidad.

## Casos de uso

- Agentes autónomos de larga duración: el modelo está entrenado para ciclos extensos con kernel persistente, lo que encaja en tareas que requieren decenas de pasos sin reiniciar el estado de ejecución.
- Orquestación de agentes: la capacidad de delegar subtareas a sub-agentes permite implementar jerarquías de agentes en pipelines de desarrollo, con un agente raíz que descompone y delega.
- Ejecución de código sobre datos: los tool-calls se generan en forma de código Python, de modo que encaja en entornos de análisis de datos donde el modelo puede llamar a funciones locales con esquemas JSON definidos.
- Compactación y gestión de contexto: apropiado en aplicaciones donde la ventana se llena (logs extensos, trazas de depuración), porque el modelo tiene un mecanismo de compresión de contexto propio.
- Razonamiento con nivel configurable: permite ajustar el coste y la profundidad del razonamiento por petición mediante el campo `depth` de la plantilla.
- Exploración y búsqueda instrumentada: con tool-calls para búsqueda web y API, el modelo puede iterar hipótesis y verificar resultados con llamadas intermedias.
- Ejecución en local con llama.cpp: las cuantizaciones publicadas permiten acercar la inferencia a máquinas sin GPUs de 300 GB de VRAM, seleccionando Q4_K_M (166,35 GB) como compromiso por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GGUF: entre ~122 GB (IQ3_XXS) y ~302 GB (Q8_0) para los pesos; la KV cache y el overhead añaden margen adicional, no cuantificado en la documentación.
- Recomendación del cuantizador: Q4_K_M, 166,35 GB, como tamaño por defecto para la mayoría de usos; Q5_K_M (201,15 GB) y Q6_K_S (238,73 GB) para mayor fidelidad.
- Opciones de VRAm muy alta: clústeres multinodo o GPU como H100 de 80 GB en configuración conjunta (el modelo no cabe en una sola GPU de 80 GB en cuantizaciones de 122 GB en adelante).
- En consumer GPU no cabe ni siquiera en cuantizaciones agresivas de 122 GB; para ejemplos de escritorio sería necesario forward en CPU con offload mixto y RAM/VRAM combinadas, no soportado de forma práctica a esta escala.
- Despliegue: llama.cpp (release b13714 o posterior para compatibilidad con las cuantizaciones); el repositorio está marcado como `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| INTELLECT-4 (esta cuantizacion) | 284 B totales | no disponible | MIT | GGUF via bartowski; base en BF16 |
| DeepSeek-V4-Flash-Base | no disponible | no disponible | no disponible | checkpoint base declarado |
| Otros MoE comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de que el render de chat usa la plantilla de DeepSeek V4 incluida en llama.cpp, no el renderer propio de la tarjeta, y que el formato de tool-call descrito en la tarjeta no tiene parser en esa ruta. El soporte de tool calling puede no funcionar igual que en la versión BF16.
- Únicamente se declara inglés (`language: en`); no hay soporte multilingüe documentado.
- El razonamiento está desactivado por defecto; solo el máximo nivel cambia el prompt, y los niveles bajo y alto coinciden con el valor por defecto.
- El campo `"depth": 128` en la plantilla no se acompaña de documentación sobre su efecto en el prompt.
- Tamaño mínimo manejable en GGUF: ~122 GB. La ejecución doméstica es inviable; se requiere infraestructura de clúster o RAM/VRAM muy elevada.
- Licencia MIT permite uso comercial, pero las responsabilidades sobre sesgos y alucinación no se documentan en la información disponible; los sesgos no están cuantificados.
- No hay evidencia de decodificación especulativa ni de benchmarks públicos en esta tarjeta.

## Enlaces

- Cuantización GGUF: https://huggingface.co/bartowski/INTELLECT-4-GGUF
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp utilizada para la cuantización: https://github.com/ggml-org/llama.cpp/releases/tag/b13714
- Descarga Q4_K_M (directorio): https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q4_K_M
- Descarga Q8_0: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q8_0
- Descarga Q6_K: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q6_K
- Descarga Q6_K_S: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q6_K_S
- Descarga Q5_K_S: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q5_K_S
- Descarga Q5_K_M: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q5_K_M
- Descarga IQ4_NL: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-IQ4_NL
- Descarga Q4_1: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q4_1
- Descarga Q4_K_L: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q4_K_L
- Descarga Q4_K_S: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q4_K_S
- Descarga Q4_0: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q4_0
- Descarga IQ4_XS: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-IQ4_XS
- Descarga Q3_K_L: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q3_K_L
- Descarga IQ3_M: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-IQ3_M
- Descarga Q3_K_M: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q3_K_M
- Descarga Q3_K_S: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-Q3_K_S
- Descarga IQ3_XS: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-IQ3_XS
- Descarga IQ3_XXS: https://huggingface.co/bartowski/INTELLECT-4-GGUF/tree/main/INTELLECT-4-IQ3_XXS
