# howlow3/Rio-9B-GGUF

## Resumen

Rio 9B es un ajuste fino (fine-tune) del modelo Qwen3.5-9B, desarrollado por howlow3 (Arcsteel Reactor Studios), orientado a un asistente local de programación y uso de herramientas (tool calling y function calling). El modelo se distribuye en formato GGUF para su ejecución con llama.cpp en hardware propio, lo que lo convierte en una opción atractiva para entornos donde la privacidad y el coste de inferencia son críticos.

La propuesta de valor es un modelo de 9.197.093.888 parámetros cuantizado a Q4_K_M (5,8 GB) con una ventana de contexto de 262.144 tokens, entrenado mediante QLoRA (r=32) sobre el modelo base y fusionado en él. El entrenamiento se centró en conversaciones de tool use, resolución de problemas de código (con filtrado por tests ocultos) y sesiones de agentes de programación, incorporando datasets como NousResearch/hermes-function-calling-v1, MBPP y nvidia/OpenCodeInstruct.

Su relevancia radica en la combinación de un tamaño manejable para GPU de consumo (9B), una ventana de contexto muy amplia (256K) y la integración del chat template en el propio archivo GGUF, lo que simplifica el despliegue con una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la arquitectura del base Qwen/Qwen3.5-9B; no disponible el detalle interno) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q4_K_M (el fichero distribuido es `rio-9b-q4_k_m.gguf`) |
| Idiomas soportados | Ingles (`language: en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Rio 9B parte del modelo base Qwen3.5-9B y se ajusta mediante QLoRA con rango r=32, incorporando el adaptador al modelo base tras el entrenamiento. El modelo opera sin thinking mode: la model card indica que Rio fue entrenado sin él y la configuración recomendada usa `--reasoning off`. Incluye además una "cabeza de borrador" (draft head) que puede aprovecharse con `--spec-type draft-mtp` para decodificación especulativa en llama.cpp.

Los datos de entrenamiento, según la model card, se componen de conversaciones de uso de herramientas (llamadas simples, paralelas y multi-paso), soluciones de código que solo se conservaban si pasaban tests ocultos, sesiones de agentes de programación (corrección de bugs, exploración de código, sub-agentes), conversaciones de function calling provenientes de Hermes y ejemplos destinados a enseñar al modelo su nombre y funcionamiento. HumanEval se mantuvo fuera del conjunto de entrenamiento para usarse como test de evaluación. No se indica en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, con buenos resultados reportados en matemáticas (GSM8K 95,0 %) y ciencia (ARC-Challenge 94,5 %) en la evaluación del propio autor.
- Tool calling y function calling: selección de herramienta, rellenado de argumentos y llamadas paralelas o multi-paso. El chat template está integrado en el GGUF y se activa con `--jinja`.
- Trabajo de agente multi-paso, recuperación de errores y delegación a sub-agentes.
- Programación: escritura de código, ejecución de tests y corrección de fallos (limitación importante en este punto, ver más abajo).
- Autoconsciencia básica del modelo: los datos de entrenamiento incluyen ejemplos que enseñan su nombre y comportamiento.
- Idiomas: inglés (único idioma declarado en la model card).
- Decodificación especulativa mediante draft head (`--spec-type draft-mtp` en llama.cpp).
- Sin modo de razonamiento extendido (thinking mode desactivado y no entrenado para ello).

## Casos de uso

- Asistente de programación local en entorno de desarrollo: el modelo escribe funciones, genera tests y propone correcciones, ejecutándose sobre una GPU de consumo gracias a sus 5,8 GB en Q4_K_M y a la integración del template de chat en el GGUF.
- Agente de herramientas en pipelines internos: con `--jinja` y el formato OpenAI de `tools`, Rio puede encadenar consultas a APIs (clima, precios, fechas, noticias) de forma multi-paso y paralela, reduciendo el riesgo de inventar datos sensibles al tiempo.
- Automatización de tareas de exploración de código: las sesiones de entrenamiento cubren corrección de bugs y exploración de repositorios, lo que encaja con flujos de revisión o triaje en CI/CD, siempre que la aplicación añada un guard contra repeticiones.
- Orquestación con sub-agentes: la capacidad declarada de delegar trabajo en sub-agentes permite usarlo como nodo planificador en arquitecturas multi-agente locales.
- Procesamiento de documentos extensos: los 262.144 tokens de contexto permiten resumir, analizar o depurar ficheros y logs extensos en una sola conversación, siempre que el despliegue reserve memoria para ese contexto.
- Evaluación de modelos base frente a fine-tunes: el propio autor publica una comparativa detallada frente a Qwen3.5-9B y Qwen4 35B-A3B, útil como punto de partida para experimentos de reproducibilidad con cuantización Q4_K_M y temperatura 0.
- Servidor compatible con OpenAI en local: el arranque con `llama-server` expone `/v1` y permite sustituir un endpoint remoto por inferencia local en prototipos con el SDK de OpenAI.

## Benchmarks y rendimiento

Los resultados provienen de la model card del autor. Todos los modelos se ejecutaron en Q4_K_M con llama.cpp, thinking off y temperatura 0. El autor advierte que las puntuaciones son internas y no comparables con cifras publicadas.

| Test | Rio 9B | Qwen3.5-9B (base) | Qwen4 35B | Rio frente a base |
|---|---|---|---|---|
| Coding con herramientas (HumanEval) | 74/164 (45,1 %) | 140/164 (85,4 %) | 133/164 (81,1 %) | Peor |
| Coding con herramientas, con guard de repetición | 134/164 (81,7 %) | no probado | no probado | Sin diferencia clara |
| Function calling (BFCL v3, 500 preguntas) | 433/500 (86,6 %) | 450/500 (90,0 %) | 388/500 (77,6 %) | Peor |
| Seguimiento exacto de instrucciones (IFEval, 300) | 239/300 (79,7 %) | 259/300 (86,3 %) | 249/300 (83,0 %) | Peor |
| Matemáticas (GSM8K, 300) | 285/300 (95,0 %) | 281/300 (93,7 %) | 288/300 (96,0 %) | Sin diferencia clara |
| Conocimiento general (MMLU, 500) | 367/500 (73,4 %) | 374/500 (74,8 %) | 400/500 (80,0 %) | Sin diferencia clara |
| Razonamiento científico (ARC-Challenge, 400) | 378/400 (94,5 %) | 374/400 (93,5 %) | 380/400 (95,0 %) | Sin diferencia clara |
| Siguiente paso de agente de código (15 tareas propias) | 14/15 | 14/15 | 12/15 | Sin diferencia |
| Uso de herramientas (59 tareas propias) | 58/59 (98,3 %) | 55/59 (93,2 %) | 43/59 (72,9 %) | Sin diferencia |

El autor usa la prueba exacta de McNemar (p < 0,01) para marcar "peor". Con el guard de repetición aplicado por la aplicación, Rio resolvió 64 de los 87 problemas en los que se quedaba atascado, con 4 pérdidas sobre los 74 ya resueltos.

## Requisitos de hardware

- VRAM estimada en Q4_K_M: 5,8 GB de pesos; con KV cache para 32K tokens se recomienda alrededor de 8-10 GB de VRAM (cifra estimada, no publicada por el autor). Para el contexto máximo de 262.144 tokens el consumo crece significativamente y la model card indica que "se necesita más memoria".
- GPU recomendadas: cualquier GPU con al menos 8 GB VRAM para 32K de contexto (RTX 3060 8 GB, RTX 4060, RTX 4070); para contexto máximo se requieren aceleradores con 24 GB o más (RTX 4090, A100, H100) o descarga parcial a CPU.
- Compatible con GPU de consumo: sí, en el rango 8-16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (probado con build b13544), `llama-server` con API compatible con OpenAI; llama.cpp exige `--jinja` para el tool calling. Otros motores GGUF (Ollama, LM Studio) no están declarados como probados.
- Rendimiento: no se publican cifras de latencia ni throughput. Se recomienda usar `--spec-type draft-mtp` con la draft head integrada para acelerar la inferencia.
- Ajustes recomendados por el autor: `temperature 0.3`, `top_p 0.8`, `top_k 20`, `-c 32768`, `-np 1`, `--reasoning off`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|---|
| Rio 9B (este modelo) | 9,2B | 262.144 tokens | Apache-2.0 | GGUF Q4_K_M | GSM8K 95,0 %; IFEval 79,7 %; HumanEval con herramientas 45,1 % sin guard | Hugging Face (howlow3/Rio-9B-GGUF) |
| Qwen/Qwen3.5-9B (base) | 9,2B | no disponible en la información | no disponible en la información | safetensors y cuantizaciones derivadas | HumanEval con herramientas 85,4 %; IFEval 86,3 %; BFCL v3 90,0 % | Hugging Face |
| Qwen4 35B-A3B | 35B totales, 3B activos | no disponible | no disponible en la información | GGUF Q4_K_M (usado en la comparativa) | MMLU 80,0 %; GSM8K 96,0 %; ARC 95,0 % | Hugging Face (referenciado en la model card) |

Rio no supera a su modelo base en ninguno de los benchmarks publicados, aunque mejora en la prueba propia de uso de herramientas (98,3 % frente a 93,2 %), diferencia que el autor no considera significativa. Su principal ventaja frente al base es operativa (chat template integrado, GGUF listo para llama.cpp y contexto de 256K), no de rendimiento bruto.

## Limitaciones y advertencias

- Puede entrar en bucles de repetición: si un test que ha escrito es incorrecto, Rio puede reenviar el mismo código hasta agotar sus pasos. Es la causa principal de sus fallos de codificación (HumanEval cae al 45,1 % sin guard).
- El guard de repetición no forma parte del fichero del modelo, sino de la aplicación que lo ejecuta. Quien construya un agente propio debe implementar las tres reglas descritas por el autor (aviso en el system prompt, recordatorio al segundo fallo idéntico, desactivación de herramientas al tercero) para recuperar rendimiento.
- Llama a herramientas innecesarias: ante preguntas en las que ninguna herramienta encaja, Rio acierta el 67 % de las veces frente al 81 % del base.
- Sigue peor las instrucciones exactas (IFEval 79,7 % frente a 86,3 % del base), incluidas restricciones de longitud o formato.
- No tiene thinking mode, lo que limita tareas de razonamiento extendido que aprovechen el modo de razonamiento de la familia Qwen.
- Idioma: la model card solo declara inglés; el rendimiento en castellano no está evaluado.
- Contexto máximo de 262.144 tokens pero sin datos publicados de degradación a longitudes largas ni de requisitos de VRAM exactos.
- Licencia Apache-2.0 permisiva para uso comercial, pero heredada del modelo base: conviene verificar que Qwen3.5-9B también es Apache-2.0 (la información disponible no lo confirma explícitamente para el base).
- Los benchmarks son propios del autor, con muestras pequeñas (15-500 preguntas) y pruebas internas no comparables con publicaciones externas.
- El tool calling solo solicita la herramienta; la ejecución y devolución del resultado depende de la aplicación.
- Repositorio con muy poca tracción (361 descargas, 1 like al 22 de diciembre de 2026): la comunidad de usuarios y el soporte a largo plazo son limitados.
- La build de llama.cpp debe ser b13544 o posterior; versiones anteriores pueden no cargar modelos Qwen3.5.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/howlow3/Rio-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp (release b13544): https://github.com/ggml-org/llama.cpp/releases
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset google-research-datasets/mbpp: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Documentación de la API de OpenAI (formato de `tools` referenciado en la model card): https://platform.openai.com/docs
