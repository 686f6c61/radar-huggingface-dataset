# mlboydaisuke/MiniCPM5-15B-A2.5B-16k-LiteRT

## Resumen

MiniCPM5-15B-A2.5B-16k-LiteRT es una conversión del modelo MiniCPM5-15B-A2.5B de OpenBMB a un único archivo `.litertlm` para el runtime LiteRT-LM de Google, con la ventana de contexto ampliada de 4.096 a 16.384 tokens. El autor del repo, mlboydaisuke, mantiene los pesos del archivo original de OpenBMB sin cambios (expertos enrutados en int4, resto de matrices en int8) y modifica únicamente la sección `tf_lite_prefill_decode`, donde amplía la caché KV, reescribe las operaciones de atención como operaciones compuestas de GPU y añade una firma `prefill_1024` junto a la existente `prefill_128`.

El modelo base es un MoE con 15.000 millones de parámetros totales y 2.500 millones activos por token, lo que permite ejecutarlo en un Mac con Apple Silicon (probado en un Mac Studio M4 Max de 128 GB). La conversión declara activaciones en fp32 en lugar de fp16 porque el cálculo de posición rotatoria en fp16 pierde precisión en enteros por encima de 2.048, lo que degrada la recuperación de información en contextos largos.

Es relevante porque resuelve dos problemas prácticos del despliegue local de agentes: la ventana de 4.096 tokens del archivo original es insuficiente para bucles de agente con código, y el backend de GPU de LiteRT-LM en fp16 falla en contextos largos. El archivo resultante ocupa 8.288.837.552 bytes y está publicado bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sparse, según la model card del modelo base |
| Parámetros totales | 15.000 millones (15B) |
| Parámetros activos | 2.500 millones (2.5B) |
| Longitud de contexto | 16.384 tokens (prompt y respuesta juntos), declarada en el archivo |
| Tipos de cuantización | Expertos enrutados int4; resto de matrices (capas fully connected y tabla de tokens) int8; activaciones fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM, 8.288.837.552 bytes, sha256 `7f32ca272770e667507d30a600c4791b64199c34680baa443fcfffa0a35c7ccc`) |

## Arquitectura y entrenamiento

El modelo base, MiniCPM5-15B-A2.5B de OpenBMB, es un transformer con arquitectura de mezcla de expertos (MoE) dispersa: 15.000 millones de parámetros totales con 2.500 millones activos por token. El archivo LiteRT-LM conserva los pesos del archivo `sparse_mixed/minicpm5-sparse_mixed.litertlm` de OpenBMB en la revisión `45c328c9`, sin modificar los bytes de los pesos (mismo sha256 antes y después de cada paso de conversión). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión realizada por mlboydaisuke consiste en cuatro cambios sobre el grafo `tf_lite_prefill_decode`: elevar la caché KV de 4.096 a 16.384 entradas, reescribir la actualización de caché y las matmuls de atención como operaciones compuestas de GPU de LiteRT-LM, añadir una firma `prefill_1024` junto a `prefill_128` y empaquetar la sección de nuevo con `prefer_activation_type = "fp32"` declarado en la sección y en el embedder, además de `max_num_tokens: 16384` en los metadatos. El tokenizador y los datos del embedder no se tocan. La elección de fp32 en las activaciones responde a un problema concreto: en fp16 el cálculo de la posición rotatoria no puede representar todos los enteros por encima de 2.048 (van de dos en dos hasta 4.096 y luego con saltos mayores), lo que degrada la copia de líneas en entradas largas; en la prueba de copia con prompts de unos 8.000 y 12.000 tokens, el resultado pasa de 0/20 en fp16 a 12/20 en fp32.

## Capacidades

- Generación de texto en un único archivo `.litertlm` para LiteRT-LM, con backend de GPU en Apple Silicon.
- Razonamiento con modo thinking activable y desactivable (la model card menciona pruebas con thinking on y `--no-think`).
- Generación de código: el ejemplo oficial es una función Python que determina si un año es bisiesto, y el agente de código incluido corrige tests fallidos de un proyecto Python.
- Uso en bucles de agente: la ventana de 16.384 tokens está pensada para agentes que necesitan más de 4.096 tokens de contexto.
- Recuperación y copia de información en contextos largos (prompts de 8.000 y 12.000 tokens), con rendimiento medido en la model card.
- Aritmética básica: sumas, restas y multiplicaciones, con un problema conocido en sumas (ver limitaciones).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Agente de código local en Mac: el repo enlaza un agente de codificación que intenta arreglar tests fallidos de un proyecto Python; con este archivo, el ejemplo incluido (5 tests fallidos) pasa los 5 en 5 de 5 ejecuciones, frente a 4 ejecuciones fallidas con el archivo de OpenBMB de 4.096 tokens.
- Asistente de programación con contexto de repositorio: la ventana de 16.384 tokens permite incluir varios archivos o un historial de conversación largo sin reiniciar la conversación, algo imposible con el límite de 4.096 tokens del archivo original.
- Procesamiento de documentos largos en local: la prueba de copia con prompts de 8.000 y 12.000 tokens (12/20 aciertos en fp32) indica que el modelo puede localizar y reproducir líneas concretas dentro de entradas extensas, útil para extracción de campos en ficheros de código o texto.
- Razonamiento matemático de nivel escolar: en GSM8K, con decodificación greedy (top-k 1) y thinking desactivado, obtiene 97/100 en las preguntas 0–99 con un máximo de 2.048 tokens nuevos, por delante de los 96/100 del archivo original de OpenBMB.
- Despliegue offline en Apple Silicon sin dependencias de nube: un único archivo de 8,3 GB más unos 8 GB de caché de GPU en el primer arranque, ejecutable con el paquete `litert-lm-nightly` en Python 3.10 o superior.
- Evaluación de cuantización y contextos largos en GPU móvil: el archivo sirve como referencia para comparar fp32 frente a fp16 en el backend de GPU de LiteRT-LM, un problema documentado en el issue #3913 del proyecto.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en la GPU de un Mac (M4 Max), con decodificación greedy (top-k 1) y thinking desactivado salvo donde se indica:

| Prueba | Este archivo (fp32) | Este grafo en fp16 | Archivo de OpenBMB (4.096 tokens) |
|---|---:|---:|---:|
| GSM8K, preguntas 0–99, máximo 2.048 tokens nuevos | 97/100 | — | 96/100 |
| Copiar la línea siguiente a una línea citada, prompts de ~2.400 y ~3.600 tokens (80) | 46/80 | — | 45/80 |
| La misma prueba, prompts de ~8.000 y ~12.000 tokens (20) | 12/20 | 0/20 | no aplica (límite de 4.096 tokens) |
| Agente de código, ejemplo incluido (5 tests fallidos) | 5 de 5 ejecuciones con los 5 tests en verde | — | 4 ejecuciones fallidas: tras 3 comandos la última respuesta no vacía quedó sin terminar y luego dos respuestas vacías; ningún archivo del proyecto cambió y los tests siguen fallando |

Prueba de aritmética con thinking desactivado y decodificación greedy: 39 de 500 sumas incorrectas (7 de 250 con números de dos cifras y 32 de 250 con números de tres cifras); 250 de 250 restas de dos cifras correctas y 250 de 250 multiplicaciones de dos cifras por una cifra correctas.

## Requisitos de hardware

- Tamaño del archivo: 8.288.837.552 bytes (unos 8,3 GB); el repo de Hugging Face ocupa 8,3 GB.
- Espacio en disco: unos 17 GB libres, porque en el primer arranque LiteRT-LM escribe unos 8 GB de archivos de caché de GPU junto al modelo y los lee en arranques posteriores.
- GPU recomendadas: Apple Silicon con GPU (probado en Mac Studio M4 Max de 128 GB con macOS 27.0 y en un Mac con M4 Max para las pruebas de sumas). No se ha probado en CPU, en teléfonos ni en otras Mac.
- Compatibilidad con GPU de consumo: no disponible; no hay datos de RTX 4090, A100 ni H100, ya que el formato `.litertlm` está orientado al runtime LiteRT-LM.
- Opciones de despliegue: LiteRT-LM con `litert-lm-nightly==0.21.0.dev20261203` (Python 3.10 o superior) y backend `litert_lm.Backend.GPU()`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota operativa: si un mensaje falla por falta de contexto (`RESOURCE_EXHAUSTED`), hay que iniciar una conversación nueva; en la comprobación con el contexto del motor fijado a 2.048 tokens, los dos mensajes siguientes en la misma conversación también fallaron (`Task failed with state: 7`) y una conversación nueva respondió.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-16k-LiteRT (este) | 15B totales / 2,5B activos | 16.384 | `.litertlm` | Apache 2.0 | Activaciones fp32; GSM8K 97/100; agente de código 5/5 |
| openbmb/MiniCPM5-15B-A2.5B-LiteRT | 15B totales / 2,5B activos | 4.096 | `.litertlm` | Apache 2.0 | Archivo original de OpenBMB; GSM8K 96/100; el agente de código falla en 4 de 4 ejecuciones |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | no disponible | Apache 2.0 | Modelo base sin conversión a LiteRT-LM |

## Limitaciones y advertencias

- Sumas incorrectas: con thinking desactivado y decodificación greedy, 39 de 500 sumas fallaron (7 de 250 de dos cifras y 32 de 250 de tres cifras). Ejemplo documentado: a "What is 58 + 84? Answer briefly." respondió 146. La causa no se conoce y no se probó con thinking activado, con la nightly indicada ni con el archivo de OpenBMB.
- Dependencia de versión: solo se ha probado con `litert-lm-nightly 0.21.0.dev20261203` en la GPU de un Mac Studio M4 Max; no se ha probado en otras versiones de LiteRT-LM, otras Mac, CPU ni teléfonos.
- Requisito de Python: los paquetes de LiteRT-LM necesitan Python 3.10 o superior; el `/usr/bin/python3` de macOS 27.0 es 3.9.6.
- Gestión de contexto: al agotarse el contexto, los mensajes posteriores en la misma conversación fallan con `Task failed with state: 7`; hay que abrir una conversación nueva.
- Precisión en contextos largos: la prueba de copia con prompts de 8.000 y 12.000 tokens solo acierta 12 de 20 casos en fp32, y 0 de 20 en fp16, por lo que la recuperación exacta en entradas muy largas no es fiable.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; los fallos aritméticos documentados son un indicador de que la generación no es fiable en tareas de cálculo exacto.
- Licencia: Apache 2.0, la misma que el archivo de OpenBMB; no se indican restricciones adicionales para uso comercial.
- Estado del repo: 394 descargas y 0 likes en el momento de la consulta; el autor no es el desarrollador del modelo base.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-16k-LiteRT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Archivo LiteRT-LM original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-LiteRT
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Issue #3913 de LiteRT-LM (salida incorrecta en fp16 a unos 3.700 tokens): https://github.com/google-ai-edge/LiteRT-LM/issues/3913
- Agente de código MiniCPM5 para Mac: https://github.com/john-rocky/LiteRT-Models/tree/main/minicpm5-agent-mac
