# DDGRCF/Docklet-D3-Lite-Social-LiteRT-LM

## Resumen

Docklet-D3-Lite-Social-LiteRT-LM es un modelo de clasificación de texto derivado de `vllm-sr/d3-lite`, publicado por DDGRCF y empaquetado en formato LiteRT-LM para su despliegue en dispositivos. Su función no es generar conversación, sino seleccionar la acción de un "compañero" (partner) en chats individuales y grupales de la aplicación Docklet: recibe un estado estructurado y un conjunto de opciones, y devuelve únicamente un código de opción en mayúsculas.

El modelo reutiliza el tronco textual y la capa de lectura originales del modelo base, con LoRA Q/V fusionado en seis capas de atención completa, tras 4.261 pasos de entrenamiento con datos sintéticos. La cuantización es mixta: INT4 por grupos de 32 pesos en las proyecciones gate y up del MLP, INT8 en embeddings y matrices grandes, y FP32 en matrices pequeñas y en la cabeza de decisión. No admite entradas de imagen ni audio y solo está declarado para chino (`zh`).

Su relevancia radica en el modelo de despliegue: un único archivo `d3.litertlm` de 687.767.577 bytes, ejecutable con LiteRT-LM 0.21.0 en sesiones aisladas de hasta 448 posiciones y 3 tokens de salida, pensado para inferencia en local (CPU o GPU de escritorio) en lugar de servidores. Es un componente de decisión acotado, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `vllm-sr/d3-lite`, con LoRA Q/V fusionado en 6 capas de atencion completa |
| Parametros totales | No disponible (repo de 0,7 GB; archivo `d3.litertlm` de 687.767.577 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Maximo 448 posiciones; ventana efectiva de 444 tokens para el enunciado |
| Tipos de cuantizacion | Mixta: INT4 (grupos de 32 pesos) en gate/up del MLP, INT8 en embeddings y matrices grandes, FP32 en matrices pequenas y cabeza de lectura |
| Idiomas soportados | Zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`d3.litertlm`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de una revisión fijada de `vllm-sr/d3-lite` (commit `6c01fba14e74f63b70e1ef442b0b6d1b934339d5`), de la que conserva el tronco de texto y la capa de lectura original. Sobre ese tronco se aplicó LoRA en las proyecciones Q y V de seis capas de atención completa, que posteriormente se fusionaron en los pesos. El ajuste se realizó con datos sintéticos durante 4.261 pasos. La tarea es de clasificación: el modelo emite un código de opción (A–X en la pregunta de intención, A–M en la pregunta de expresión), no texto libre.

El proceso de cuantización es deliberadamente selectivo para reducir el tamaño sin degradar la cabeza de decisión: las matrices grandes del MLP se comprimen a INT4 con granularidad de 32 pesos, los embeddings y el resto de matrices extensas a INT8, y tanto las matrices pequeñas como la capa de lectura se mantienen en FP32. LiteRT-LM 0.21.0 se usa con una sesión independiente por pregunta; para la pregunta de expresión, el modelo se invoca solo si la intención no ha sido "silencio" (código A). El contexto se gestiona reteniendo como máximo los 8 mensajes más recientes, eliminando primero los más antiguos y recortando por punto de código Unicode la cola del último mensaje si excede el límite.

## Capacidades

- Clasificación de intención y selección de acción a partir de un estado estructurado de conversación (formato `direct`/`group` con campos de rol, herramienta, avatar, personalidad y estado de trabajo).
- Clasificación con múltiples opciones candidatas etiquetadas de A en adelante, con respuesta restringida a un único código.
- Soporte de conversaciones individuales y grupales con hasta dos compañeros (`peer1`, `peer2`) y direccionamiento explícito de mensajes mediante `@`.
- Procesamiento de estados que contienen mensajes en JSON codificado, con escape de caracteres especiales mediante sustitución de `<|` por `<¦`.
- Gestión de ventana mediante truncado por descarte de mensajes antiguos y recorte por punto de código.
- No genera texto conversacional, no razona en cadena abierta y no procesa imagen ni audio.
- Modo de pensamiento desactivado por construcción: la plantilla incluye etiquetas think vacías seguidas de los marcadores de control de formato.

## Casos de uso

- Selección de acción social en chats de uno a uno: el modelo recibe el estado del compañero y del usuario (`direct`, `self=...`, mensaje JSON) y devuelve el código de intención, permitiendo que el sistema elija entre permanecer en silencio o iniciar una acción sin generar texto.
- Coordinación de conversaciones grupales con dos compañeros: la entrada en formato `group` con `peer1` y `peer2` permite decidir a quién dirigirse y con qué intensidad, con la misma numeración de miembros compartida entre la pregunta de intención y la de expresión.
- Control de personajes en aplicaciones de compañía digital: el clasificador aporta la capa de decisión (intención y luego orientación/amplitud) mientras el modelo generativo se reserva únicamente para redactar la respuesta final.
- Enrutado ligero en local para asistentes embebidos: al ocupar un único archivo de 687.767.577 bytes y ejecutarse con LiteRT-LM, es viable incluirlo en una aplicación de escritorio sin infraestructura de servidor.
- Filtrado de intervenciones innecesarias: el código A de la pregunta de intención indica silencio, lo que permite suprimir la generación de respuestas en turnos donde el compañero no debe hablar.
- Evaluación de la capa de decisión de un pipeline mayor: el modelo permite medir por separado la precisión de intención y de expresión (en la tabla del autor, 101/105 en el conjunto diario, 65/72 en escenarios difíciles y 178/212 en multijugador, con 146/212 aciertos conjuntos en multijugador).

## Benchmarks y rendimiento

Resultados de clasificación declarados por el autor en un conjunto sintético de retención, medidos en GPU de escritorio tras la cuantización:

| Particion | Aciertos de intencion | Sin retroalimentacion |
|---|---:|---:|
| Prueba diaria | 101/105 | 0 |
| Escenarios dificiles | 65/72 | 2 |
| Multiples companeros | 178/212 | 0 |

En los escenarios multijugador (dos preguntas por estado) se registran 146/212 estados con ambas respuestas correctas. El autor advierte que estos datos no representan la precisión en conversaciones reales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra declarada; el archivo único ocupa 687.767.577 bytes (aproximadamente 0,64 GiB) y, por el esquema mixto INT4/INT8/FP32, el pico de memoria ronda el tamaño del archivo más el estado de ejecución de una sesión de hasta 448 posiciones.
- GPU recomendadas: no especificadas por el autor; las mediciones se realizaron en GPU de escritorio.
- Uso en GPU de consumo: no tratado específicamente por el autor, pero el tamaño del archivo lo sitúa dentro del rango habitual de VRAM de tarjetas de consumo con 8 GB o más.
- Opciones de despliegue: LiteRT-LM 0.21.0 con sesión raw, activación en FLOAT32, máximo 448 posiciones, 3 tokens de salida y top-k = 1. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF o safetensors.
- Latencia y throughput: no disponibles. El autor indica que existe un sondeo adicional en CPU nativa con 4 preguntas diarias y 4 grupos multijugador, y que los resultados pueden variar según dispositivo y backend; las pesas finales no se han validado en teléfono.
- Latencia percibida: al limitar la salida a 3 tokens y activar top-k = 1, la generación es determinista y acotada, lo que reduce la variabilidad del coste de decodificación por pregunta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Docklet-D3-Lite-Social-LiteRT-LM | No disponible (archivo de 687.767.577 bytes) | 448 posiciones | Clasificacion de intencion/accion en chat social, solo zh | Apache-2.0 | Hugging Face, formato LiteRT-LM |
| `vllm-sr/d3-lite` (modelo base) | No disponible | No disponible | Generacion de texto | No disponible | Hugging Face |
| Modelos de clasificacion de intencion genericos en chino | No disponible | No disponible | Clasificacion por etiquetas fijas | No disponible | No disponible |

No se dispone de datos publicados para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo está declarado para chino; el autor conserva explícitamente el chino en las cadenas de estado, pero no se documenta comportamiento en otros idiomas.
- El modelo no genera respuestas de chat; la salida se restringe a un código de opción, por lo que no es utilizable como asistente conversacional.
- No hay entrada de imagen ni audio.
- La ventana de análisis es de 448 posiciones como máximo (444 tokens de enunciado), y la gestión de contexto descarta los mensajes más antiguos, con posibles pérdidas de información relevante en conversaciones largas.
- Los resultados de evaluación provienen de un conjunto sintético de retención y, según el propio autor, no son representativos de conversaciones reales.
- Existe riesgo de alucinación de opción: el modelo puede emitir un código fuera del conjunto ofrecido o mantener opciones inválidas con su plantilla; el consumo del código debe validarse en la aplicación.
- No se ha verificado el comportamiento de las pesas finales en teléfono ni el rendimiento en distintos backends de LiteRT-LM.
- El repositorio no incluye el conjunto de entrenamiento ni adaptadores por separado, lo que limita la reproducibilidad exacta del ajuste.
- Requiere la versión específica de LiteRT-LM 0.21.0 y una plantilla de prompt concreta (marcadores `<|fim_prefix|>` o `<|fim_middle|>`, etiquetas think vacías y marcadores de control); desviarse de ella degrada la precisión de la clasificación.
- La licencia Apache-2.0 permite uso comercial, pero hereda las obligaciones del modelo base `vllm-sr/d3-lite`, cuyas condiciones no están detalladas en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DDGRCF/Docklet-D3-Lite-Social-LiteRT-LM
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Revision fijada del modelo base: https://huggingface.co/vllm-sr/d3-lite/tree/6c01fba14e74f63b70e1ef442b0b6d1b934339d5
- Archivo de definicion de preguntas: `questions.json` (en el repositorio)
- Sumas de verificacion: `SHA256SUMS` (en el repositorio)
