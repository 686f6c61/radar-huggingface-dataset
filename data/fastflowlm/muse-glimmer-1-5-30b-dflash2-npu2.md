# FastFlowLM/Muse-Glimmer-1.5-30B-DFlash2-NPU2

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-NPU2 es un modelo borrador (*draft model*) de decodificación especulativa DFlash 2 para Muse Glimmer 1.5 30B, desarrollado por FastFlowLM a partir del paquete `meta-models/Muse-Glimmer-1.5-30B-assistant` (revisión `f8417c12`). Está convertido específicamente para la NPU AMD Ryzen AI (XDNA 2) y se ejecuta mediante la herramienta `flm` de FastFlowLM.

No funciona por sí solo: es la segunda mitad de la etiqueta `muse-glimmer1.5-dflash2:30b`, cuyos pesos principales son el paquete existente `muse-glimmer1.5:30b` (Muse-Glimmer-1.5-30B-NPU2). Su función es acelerar la decodificación del modelo anfitrión, consiguiendo un incremento medio de 2,5× en velocidad de generación (hasta 4,14× en matemáticas) sobre un conjunto de 104 prompts, sin alterar la precisión final del modelo principal.

El paquete ocupa 1,9 GB, está cuantizado en formato `q4nx` propietario de FLM (basado en Q4_K con repack para NPU) y soporta contexto de 32.768 tokens, entrada de imagen y vídeo, herramientas (*tool calling*) y razonamiento configurable mediante `reasoning_effort`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa DFlash 2: 5 capas de ventana deslizante (ventana 2.048), hidden size 6.656, FFN 19.968, 32 cabezas de query / 8 de key-value de 128, convoluciones dinámicas de dos tomas (grupo 16) y selector de candidatos (top 16, rango 256) |
| Parametros totales | No disponible (borrador; el modelo principal asociado es de 30B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor por defecto del modelo anfitrión) |
| Tipos de cuantizacion | Q4_K (matrices de capa: atención y MLP, repack de la versión de Meta sin recuantizar); BF16 para normas, tensores de convolución dinámica y selector; proyección de salida restringida a las filas de `draft_vocab.txt` (65.536 tokens) |
| Idiomas soportados | No disponible en la ficha; el modelo anfitrión incluye pruebas en chino, japonés y coreano |
| Licencia | Apache 2.0, con la política de uso de Meta (`USAGE_POLICY.md`) |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM, no cargable por otros runtimes); origen en GGUF `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` (revisión `916bf4e6`) |

## Arquitectura y entrenamiento

DFlash 2 es un modelo borrador de decodificación especulativa diseñado para acompañar a Muse Glimmer 1.5 30B. El borrador lee las características del modelo principal tras las capas 2, 14, 26, 38 y 50, y en cada paso propone 7 tokens en una sola pasada. El modelo principal verifica después esos 7 tokens junto con el último token confirmado en una pasada de 8 filas sobre la NPU, conservando el prefijo más largo con el que coincide más un token propio (entre 1 y 8 tokens por paso, unos 3,2 de media).

El entrenamiento del borrador empleó *quantization-aware training* para pesos de 4 bits, y Meta lo publicó como Q4_K en el repositorio GGUF del modelo. FastFlowLM repacka esos pesos para la NPU sin recuantizar, por lo que no se utiliza matriz de importancia. La proyección de salida reutiliza `lm_head` del modelo principal restringido a 65.536 tokens de `draft_vocab.txt`, aunque el modelo principal sigue comprobando cada token sobre el vocabulario completo de 202.048 tokens, de modo que esto solo afecta a la tasa de aceptación del borrador, nunca a la salida final. Las convoluciones dinámicas, el selector y la contabilidad de tokens aceptados se ejecutan en CPU bajo el trabajo de la NPU.

## Capacidades

- Generación de texto y razonamiento con modo *thinking* configurable mediante `reasoning_effort`, heredado del modelo anfitrión.
- Matemáticas y llamadas a herramientas (*tool calling*) con aceleración notable (4,14× y 3,78× respectivamente frente a la decodificación sin especulación).
- Entrada de imagen y vídeo (*image-text-to-text*), igual que `muse-glimmer1.5:30b`.
- Salida estructurada y extracción de datos, con gramáticas `tool_choice` y `response_format` aplicadas a cada posición verificada.
- Procesamiento de documentos largos dentro de la ventana de 32.768 tokens.
- Soporte multilingüe, incluyendo chino, japonés y coreano (con menor aceleración en estos idiomas: 1,57×).
- Decodificación especulativa con retroceso automático a decodificación token a token cuando las respuestas son impredecibles (menos tokens por paso tras 8 pasos, o umbral más alto en contexto largo).

## Casos de uso

- Atención al cliente automatizada: el modelo anfitrión gestiona conversaciones multi-turno con 32.768 tokens de contexto, y el borrador acelera la generación de respuestas de chat 2,31× (2,23× con razonamiento activado), reduciendo el tiempo percibido por el usuario sin cambiar la salida.
- Resolución de problemas matemáticos: con una aceleración de 4,14× (3,75× con *thinking*), es adecuado para servicios de tutoría o resolución de ejercicios donde la latencia en respuestas largas es crítica.
- Agentes y automatización con herramientas: las llamadas a herramientas se aceleran 3,78×, lo que facilita pipelines de agentes con múltiples pasos y llamadas encadenadas ejecutándose en local sobre NPU.
- Extracción de datos y salida estructurada: 3,20× de aceleración en tareas de extracción, útil para procesar lotes de documentos y generar JSON u otros formatos estructurados en pipelines de ingesta.
- Generación de código asistida: 2,82× en código y 2,64× con razonamiento, aplicable a asistentes de programación locales o revisión automatizada integrada en herramientas de desarrollo.
- Resumen y análisis de documentos largos: con 2,37× de aceleración en documentos de 2-3,5k tokens (y 1,9×-2,4× en contextos de 7k-14k), sirve para resumir informes extensos o listar entidades en textos legales o técnicos.
- Inferencia local en dispositivos con NPU AMD Ryzen AI: el paquete está pensado para ejecutarse en equipos como Ryzen AI MAX+ PRO 395 (Strix Halo), permitiendo despliegue de un modelo de 30B en equipos personales sin GPU dedicada.

## Benchmarks y rendimiento

Precisión (distribución del siguiente token en NPU frente al modelo BF16, *teacher-forced*, top-20 logprobs, 3.579 posiciones en 8 familias de tareas):

| Modelo | KL medio vs BF16 | Coincidencia top-1 |
|---|---:|---:|
| `muse-glimmer1.5-dflash2:30b` | 0,0244 | 95,0% |
| `muse-glimmer1.5:30b` | 0,0238 | 95,1% |

Velocidad de decodificación (AMD Ryzen AI MAX+ PRO 395, 128 GB DRAM, Ubuntu 24.04, FLM v1.0.17, modo Performance, greedy, 104 prompts de 256-384 tokens nuevos):

| Grupo | Prompts | `muse-glimmer1.5:30b` (tok/s) | `muse-glimmer1.5-dflash2:30b` (tok/s) | Aceleración |
|---|---:|---:|---:|---:|
| Matemáticas | 12 | 3,5 | 14,4 | 4,14× |
| Llamadas a herramientas | 8 | 3,5 | 13,1 | 3,78× |
| Matemáticas (thinking) | 8 | 3,5 | 13,0 | 3,75× |
| Extracción / salida estructurada | 12 | 3,5 | 11,2 | 3,20× |
| Código | 12 | 3,5 | 9,8 | 2,82× |
| Código (thinking) | 6 | 3,5 | 9,2 | 2,64× |
| Documentos largos (2-3,5k tokens) | 8 | 3,4 | 8,1 | 2,37× |
| Chat | 12 | 3,5 | 8,1 | 2,31× |
| Chat (thinking) | 6 | 3,5 | 7,8 | 2,23× |
| Escritura creativa | 10 | 3,5 | 6,1 | 1,76× |
| Chino / japonés / coreano | 10 | 3,5 | 5,5 | 1,57× |
| Todos (104, total tokens / tiempo total) | 104 | 3,48 | 8,72 | 2,50× |

Contexto largo (resumen y listado de personajes, máximo 512 tokens nuevos):

| Contexto | `muse-glimmer1.5:30b` (tok/s) | `muse-glimmer1.5-dflash2:30b` (resumen / listado) | Aceleración |
|---|---:|---:|---:|
| 7k tokens | 3,4 | 6,3 / 8,1 | 1,9× / 2,4× |
| 14k tokens | 3,3 | 5,4 / 7,6 | 1,6× / 2,3× |

El tiempo hasta el primer token es el mismo que el de `muse-glimmer1.5:30b` (dentro del 2%).

## Requisitos de hardware

- NPU AMD Ryzen AI (XDNA 2), concretamente probado en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB DRAM) con Ubuntu 24.04.
- El borrador ocupa 1,9 GB (archivo `dflash_weight.q4nx` de 1,91 GB más `draft_vocab.txt` de 0,4 MB); debe sumarse al modelo principal `Muse-Glimmer-1.5-30B-NPU2`.
- Requiere FastFlowLM `flm` versión v1.0.17 o superior, la primera que soporta este modelo.
- No es cargable por otros runtimes (no compatible con vLLM, llama.cpp, Ollama o TGI, ya que usa formato `q4nx`).
- Comandos de ejecución: `flm run muse-glimmer1.5-dflash2:30b` o `flm serve muse-glimmer1.5-dflash2:30b`; `flm pull muse-glimmer1.5-dflash2:30b` descarga lo que falte.
- Variable `FLM_DISABLE_SPECULATION=1` desactiva la especulación: carga el borrador pero decodifica token a token, respondiendo igual que `muse-glimmer1.5:30b`.
- Rendimiento medido: 8,72 tokens/s de media con especulación frente a 3,48 tokens/s sin ella en la configuración de prueba.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Velocidad decodificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `muse-glimmer1.5-dflash2:30b` (este paquete + principal) | 30B + borrador DFlash 2, NPU | 32.768 | 8,72 tok/s (2,50×) | Apache 2.0 + política de uso de Meta | HF FastFlowLM |
| `muse-glimmer1.5:30b` | 30B sin especulación, NPU | 32.768 | 3,48 tok/s | Apache 2.0 + política de uso de Meta | HF FastFlowLM |
| `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` | Borrador DFlash 2 en GGUF | No disponible | No disponible | Apache 2.0 + política de uso de Meta | HF meta-models |

No se dispone de datos de otros modelos borradores o cuantizaciones de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el paquete principal `muse-glimmer1.5:30b` no produce salidas.
- Formato `q4nx` propietario de FastFlowLM: no es portable a otros runtimes ni a GPU estándar; solo funciona en NPU AMD Ryzen AI con `flm` ≥ v1.0.17.
- Las respuestas greedy pueden diferir ligeramente de `muse-glimmer1.5:30b` en casos de casi empate, porque la verificación de 8 filas redondea de forma algo distinta a la decodificación token a token.
- La ganancia en contexto largo es menor (1,6×-2,4× en 7k-14k tokens) porque el borrador solo ve los últimos 2.048 tokens mientras la comprobación abarca todo el contexto.
- La aceleración en idiomas asiáticos (chino, japonés, coreano) es la más baja del conjunto (1,57×).
- El vocabulario del borrador se limita a 65.536 tokens: no afecta a la salida, pero reduce la tasa de aceptación en dominios con tokens fuera de ese conjunto.
- La licencia Apache 2.0 incorpora la política de uso de Meta (`USAGE_POLICY.md`); conviene revisarla antes de uso comercial.
- No hay información sobre sesgos ni sobre idiomas oficialmente soportados en la ficha del paquete; deben consultarse en la del modelo anfitrión.
- Riesgo de alucinación heredado del modelo principal; el borrador no lo incrementa porque el modelo anfitrión verifica todos los tokens.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Muse-Glimmer-1.5-30B-DFlash2-NPU2
- Modelo anfitrión: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Paquete principal en NPU: https://huggingface.co/FastFlowLM/Muse-Glimmer-1.5-30B-NPU2
- Repositorio GGUF de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- FastFlowLM (repositorio): https://github.com/ROCm/FastFlowLM
