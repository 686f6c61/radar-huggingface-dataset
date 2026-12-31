# kingjones777/Ling-3.0-flash-VL-MTP-ROCmFP4-GGUF

## Resumen

Ling-3.0-flash-VL-MTP-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo multimodal `inclusionAI/Ling-3.0-flash-VL` (124.414 millones de parámetros totales, unos 5.500 millones activos), publicada por el usuario `kingjones777`. La ficha empaqueta el modelo en el formato ROCmFP4, un formato de 4 bits diseñado específicamente para GPU AMD, con el objetivo de ejecutarlo en un sistema AMD Strix Halo (Ryzen AI Max+ 395 con GPU Radeon 8060S y 128 GiB de memoria unificada), un hardware sobre el que los pesos BF16 originales no caben de forma cómoda.

La particularidad principal de esta publicación es que el autor injerta una cabeza de predicción multimodal (MTP, multi-token prediction) extraída del hermano textual `inclusionAI/Ling-3.0-flash` dentro del modelo de visión-lenguaje, y añade una corrección del servidor de llama.cpp que permite usar simultáneamente MTP y entrada de imágenes, combinación que, según la model card, no funciona en el llama.cpp estándar. Se ofrecen tres variantes cuantizadas (STRIX_LEAN, FAST y COHERENT) más una versión sin MTP y el proyector multimodal `mmproj` en BF16.

El resultado es relevante para quien necesite servir un modelo multimodal grande en hardware AMD de consumo o semiprofesional con memoria unificada, con métricas medidas sobre los propios archivos (perplejidad sobre wikitext-2 y velocidad de prefill y decodificación en los backends ROCm y Vulkan).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base Mixture of Experts (MoE) multimodal de texto e imagen; el paquete GGUF añade una cabeza MTP injertada. Arquitectura exacta del transformer no disponible |
| Parámetros totales | 124.414.211.552 (124,4 mil millones) |
| Parámetros activos | 5.500 millones (5,5 B) |
| Longitud de contexto | No disponible como límite nativo; la configuración de ejemplo usa `-c 8192`. Ajuste recomendado en la model card: `-c 8192 -b 2048 -ub 1024` |
| Tipos de cuantización | ROCmFP4 de 4 bits (4,25 bpw con una escala por cada 32 pesos, 4,5 bpw con dos escalas por cada 32 pesos); proyector multimodal BF16; routers en FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (librería `gguf`), más un `mmproj` BF16 de 0,88 GB para imágenes |

Detalle de los archivos publicados:

| Archivo | Cuantización | Bits por peso (media) | Tamaño (bytes) |
|---|---|---:|---:|
| `Ling-3.0-flash-VL-MTP-Q4_0-ROCmFP4-STRIX_LEAN.gguf` | 4 bits ROCmFP4 | 4,28 | 68.136.568.224 |
| `Ling-3.0-flash-VL-MTP-Q4_0-ROCmFP4-FAST.gguf` | 4 bits ROCmFP4 | 4,26 | 67.934.440.864 |
| `Ling-3.0-flash-VL-MTP-Q4_0-ROCmFP4-COHERENT.gguf` | 4 bits ROCmFP4 | 4,53 | 72.123.718.560 |
| `Ling-3.0-flash-VL-Q4_0-ROCmFP4-STRIX_LEAN.gguf` (sin MTP) | 4 bits ROCmFP4 | no disponible | 66.492.905.984 |
| `mmproj-Ling-3.0-flash-VL-BF16.gguf` | BF16 | no disponible | 878.174.144 |

El tamaño total del repositorio es de 275,6 GB. La model card advierte que la etiqueta que muestra Hugging Face puede diferir porque la plataforma no reconoce aún los tipos de tensor ROCmFP4; los valores de la tabla se leen de las cabeceras de los propios archivos.

## Arquitectura y entrenamiento

El modelo subyacente, `inclusionAI/Ling-3.0-flash-VL`, es un modelo multimodal nativo de tipo visión-lenguaje con arquitectura Mixture of Experts: 124,4 mil millones de parámetros totales de los que se activan unos 5,5 mil millones por token. La model card de esta cuantización no detalla el número de expertos, la composición del dataset de entrenamiento, el número de tokens procesados ni el uso de RLHF o DPO, por lo que esos datos figuran como no disponibles. Sí se menciona la existencia de capas recurrentes (recurrent layers) entre las que se cuantizan, lo que sugiere un diseño híbrido con componentes recurrentes además de atención, aunque el detalle de la arquitectura no se especifica.

La innovación técnica de esta publicación es el injerto de la cabeza MTP (multi-token prediction) procedente del modelo hermano textual `inclusionAI/Ling-3.0-flash`, que sirve como borrador para decodificación especulativa en llama.cpp (`--spec-type draft-mtp`). Además, el autor aplica una corrección del servidor que hace compatible el uso simultáneo de MTP y de imágenes; según la model card, en el llama.cpp estándar ambas funciones no pueden operar a la vez. La cabeza MTP se almacena en 4,25 bits (ROCmFP4) en las variantes con MTP, y los routers se mantienen en FP32.

Las mediciones de perplejidad sobre wikitext-2 (`wiki.test.raw`, 20 fragmentos, `-c 2048 -b 2048`, ROCm0) muestran que la variante STRIX_LEAN obtiene la mejor puntuación (9,2579 ±0,208), seguida de FAST (9,4640 ±0,213) y COHERENT (10,0590 ±0,233). Es destacable que COHERENT, la de mayor tamaño y más bits por peso (4,53 frente a 4,28), resulta la peor de las tres, con 0,80 de perplejidad adicional frente a STRIX_LEAN, lo que approximately equivale a 3,5 desviaciones típicas. La model card subraya que el orden de calidad depende del modelo y debe medirse, no asumirse.

## Capacidades

- Generación de texto conversacional multi-turno (`conversational`, `image-text-to-text`).
- Comprensión de imágenes: el pipeline es de imagen-texto a texto y requiere el archivo `mmproj-Ling-3.0-flash-VL-BF16.gguf` para procesar entradas visuales.
- Decodificación especulativa mediante cabeza MTP, con ganancia medida de hasta un 12,9 % en velocidad de decodificación con `--spec-draft-n-max 1`.
- Compatibilidad con servidor de tipo OpenAI (`endpoints_compatible`), con plantilla Jinja (`--jinja`).
- Uso simultáneo de MTP y entrada de imagen gracias a la corrección del servidor incluida por el autor (no funcional en llama.cpp estándar según la model card).
- Ejecución en backends ROCm y Vulkan sobre GPU AMD (gfx1151, Strix Halo).
- Capacidades de razonamiento, código, matemáticas y tool calling: no se documentan de forma explícita en la información disponible; la fila correspondiente queda como no disponible.

## Casos de uso

- Asistente multimodal local en estación de trabajo AMD Strix Halo: el modelo, con sus 124,4 B totales y 5,5 B activos cuantizados a 4,28 bpw, cabe en los 128 GiB de memoria unificada del Ryzen AI Max+ 395 y permite conversaciones con imágenes sin depender de la nube. Es adecuado por la combinación de tamaño y formato ROCmFP4 optimizado para esa GPU.
- Atención al cliente con soporte de imágenes: el modelo puede gestionar conversaciones multi-turno con capturas o fotos de producto gracias a la ventana configurada de 8192 tokens y al proyector multimodal BF16. La decodificación con MTP a `n-max 1` mejora el rendimiento en turnos conversacionales, que es el escenario donde la model card mide la ganancia (+12,9 %).
- Procesamiento por lotes de documentos con imagen y texto largo: el backend ROCm0 ofrece el mejor prefill (560,5 tok/s en STRIX_LEAN con un prompt de 659 tokens), por lo que es la opción recomendada para tareas de ingesta de documentos o análisis de capturas en lote. En este caso conviene desactivar o minimizar MTP, ya que cuesta un 7,4 % de prefill.
- Generación larga de texto en local: si la carga es chat o generaciones extensas, el backend Vulkan0 rinde entre un 9 % y un 11 % más en decodificación (38,04 tok/s en STRIX_LEAN, 40,43 tok/s en FAST), lo que lo hace preferible para respuestas largas.
- Prototipado de agentes con herramientas: la combinación de servidor compatible con endpoints OpenAI, plantilla Jinja y decodificación especulativa permite montar un bucle agente en local con llamadas a funciones. La velocidad de prefill de ROCm0 (hasta 560,5 tok/s) favorece prompts de contexto medio.
- Evaluación e investigación de cuantizaciones ROCmFP4: el repositorio incluye tres variantes con métricas de perplejidad y rendimiento medidas, lo que lo convierte en un banco de pruebas para estudiar el impacto de distintos esquemas de cuantización de 4 bits en modelos MoE multimodales sobre AMD.
- Despliegue sin MTP en runtimes que no soportan `draft-mtp`: la variante `Ling-3.0-flash-VL-Q4_0-ROCmFP4-STRIX_LEAN.gguf` (66,49 GB) permite usar el modelo en versiones de llama.cpp sin decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se publican mediciones propias de perplejidad y velocidad realizadas sobre los archivos entregados en un Ryzen AI Max+ 395 (Radeon 8060S, 128 GiB unificados):

Perplejidad sobre wikitext-2 (`wiki.test.raw`, 20 fragmentos, `-c 2048 -b 2048`, ROCm0):

| Variante | Perplejidad ↓ |
|---|---:|
| STRIX_LEAN | 9,2579 ±0,208 |
| FAST | 9,4640 ±0,213 |
| COHERENT | 10,0590 ±0,233 |

Velocidad de prefill (PP) y decodificación (TG) en tokens por segundo, prompt de 659 tokens, 128 tokens generados, MTP con `n-max 1`, equipo en reposo:

| Variante | ROCm0 PP | Vulkan0 PP | ROCm0 TG | Vulkan0 TG |
|---|---:|---:|---:|---:|
| STRIX_LEAN | 560,5 | 413,4 | 35,03 | 38,04 |
| COHERENT | 506,1 | 404,6 | 34,46 | 38,14 |
| FAST | 541,8 | 402,7 | 36,33 | 40,43 |

Efecto de la configuración MTP sobre STRIX_LEAN en ROCm0 (prompt de 337 tokens, 160 tokens generados):

| Ajuste MTP | Decodificación (tok/s) | Diferencia frente a desactivado | Aceptación del borrador |
|---|---:|---:|---:|
| Desactivado | 33,29 | — | — |
| `--spec-draft-n-max 1` | 37,58 | +12,9 % | 0,722 |
| `--spec-draft-n-max 2` | 31,92 | −4,1 % | 0,475 |
| `--spec-draft-n-max 3` | 30,62 | −8,0 % | 0,369 |

El coste de MTP en prefill medido en la misma prueba fue de 576,7 a 534,3 tok/s (−7,4 %).

## Requisitos de hardware

- Memoria estimada: los pesos ocupan entre 66,49 GB (sin MTP) y 72,12 GB (COHERENT), a los que se suman 0,88 GB del proyector multimodal BF16 y el espacio de caché KV para el contexto configurado. En la configuración de ejemplo (`-c 8192`) y con 128 GiB de memoria unificada, el margen es amplio.
- GPU objetivo: AMD Strix Halo (gfx1151), en concreto Ryzen AI Max+ 395 con Radeon 8060S. Las etiquetas del repositorio apuntan también a Ryzen AI Max y a la familia Radeon RX 8060S.
- Backends: llama.cpp con soporte ROCm (`-dev ROCm0`) para mejor prefill o Vulkan (`-dev Vulkan0`) para mejor decodificación. No se documenta compatibilidad con vLLM, TGI ni Ollama; con Ollama no disponible.
- Compatibilidad con GPU de consumo: no hay datos sobre GPUs NVIDIA o AMD de gama consumer con 66-72 GB de memoria; quedaría limitado a modelos con suficiente VRAM o a memoria unificada (por ejemplo, configuraciones multi-GPU no documentadas).
- Rendimiento medido: prefill de 402,7 a 560,5 tok/s y decodificación de 34,46 a 40,43 tok/s con MTP a `n-max 1`. La model card advierte que un solo hilo de CPU ocupado altera de forma medible estas cifras.
- Ajustes recomendados: `-ngl 999 -fa on --jinja --parallel 1 -c 8192 -b 2048 -ub 1024`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-VL-MTP-ROCmFP4-GGUF (este) | 124,4 B totales / 5,5 B activos | Configurable, ejemplo con 8192 | PPL 9,26 en STRIX_LEAN; 560,5 tok/s PP y 35 a 40 tok/s TG | MIT | GGUF en Hugging Face, 2443 descargas, 5 likes |
| inclusionAI/Ling-3.0-flash-VL (modelo base) | 124,4 B totales / 5,5 B activos | No disponible | No disponible | No disponible en la información proporcionada (heredada: MIT según la cuantización) | Pesos originales, presumiblemente no ROCmFP4 |
| inclusionAI/Ling-3.0-flash (hermano textual, fuente de la cabeza MTP) | No disponible | No disponible | No disponible | No disponible | Texto únicamente, sin capacidades de visión documentadas |

No se han encontrado en la información proporcionada otros modelos cuantizados en ROCmFP4 para Strix Halo con los que comparar directamente; la comparativa con alternativas del mismo tamaño o tarea queda como no disponible en lo relativo a rendimiento.

## Limitaciones y advertencias

- La variante COHERENT, pese a ser la mayor y de mayor bit-width (4,53 bpw), obtiene peor perplejidad (10,06) y es más lenta que STRIX_LEAN y FAST; no debe asumirse que "más bits = mejor calidad" en este modelo.
- La cuantización ROCmFP4 no es reconocida por Hugging Face, por lo que la etiqueta de precisión que muestra la plataforma puede ser incorrecta; hay que consultar las cabeceras de los archivos.
- MTP solo aporta ganancias con `--spec-draft-n-max 1`; con `n-max 2` o `3` el rendimiento cae por debajo de no usar MTP (−4,1 % y −8,0 %), y además penaliza el prefill un 7,4 %.
- Sin el archivo `mmproj-Ling-3.0-flash-VL-BF16.gguf` el modelo no procesa imágenes.
- El uso simultáneo de MTP y visión requiere la corrección del servidor incluida por el autor; en llama.cpp estándar no funciona según la model card.
- No hay datos sobre sesgos del modelo, idiomas soportados ni riesgo de alucinación medido; dado que es una cuantización de 4 bits de un modelo de 124 B, pueden darse degradaciones adicionales frente al modelo base original.
- El modelo base `inclusionAI/Ling-3.0-flash-VL` y el injerto de la cabeza MTP provienen de terceros; la licencia MIT de este repositorio debe verificarse contra las condiciones del modelo base antes de uso comercial.
- Las mediciones de rendimiento se realizan en un único sistema (Ryzen AI Max+ 395, 128 GiB) y con la máquina en reposo; los números pueden variar en otros entornos.
- El tamaño del repositorio (275,6 GB) y los archivos individuales de 66 a 72 GB exigen espacio en disco y tiempos de descarga considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-VL-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Hermano textual (fuente de la cabeza MTP): https://huggingface.co/inclusionAI/Ling-3.0-flash
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
