# aimlapi/Inkling-2-Mini-Uncensored

## Resumen

Inkling 2 Mini Uncensored es una variante del modelo base Inkling 2 Mini de Thinking Machines, un transformer con arquitectura de mezcla de expertos (MoE) de 26.400 millones de parametros totales y 3.400 millones activos, con un nucleo recurrente ("looped core"). Sobre ese modelo, AtomicChat aplico una edicion de rechazos (refusal edit) y lo cuantizo a GGUF; AI/ML API lo publica como endpoint gestionado compatible con OpenAI.

El repositorio de AI/ML API no contiene pesos: es una ficha de servicio que expone el archivo AD-Q4_K (16,5 GB) del repositorio GGUF de AtomicChat en GPUs propias. La propuesta de valor es doble: por un lado, eliminar los rechazos en prompts daninos (de 81/81 a 0/81 en ingles y de 91/100 a 0/100 en ruso) manteniendo un MMLU de 79,15 % frente al 80,65 % del original; por otro, ofrecer acceso sin GPU local a traves de una API con precios por token.

Es relevante ahora porque combina tres piezas poco habituales en un mismo paquete: un MoE eficiente en activacion (3,4B activos), una ventana de contexto de 262.144 tokens y un ajuste que suprime los rechazos sin degradar de forma apreciable el rendimiento general ni la capacidad de tool calling (que de hecho mejora, de 18/20 a 20/20 llamadas validas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recurrente (looped core) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) |
| Longitud de contexto | 262.144 tokens (servido como dos slots de 131.072) |
| Tipos de cuantizacion | AD-Q4_K servido por la API; el repositorio GGUF de origen ofrece cuantizaciones GGUF (detalle no disponible) |
| Idiomas soportados | Ingles (declarado); los tests de rechazo incluyen ruso, pero no se declara soporte oficial |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en este repositorio (sin pesos); el origen es GGUF, archivo AD-Q4_K de 16,5 GB |
| Salida maxima | 32.768 tokens |
| Precio API | 0,06 USD / 1M tokens entrada; 0,24 USD / 1M salida; 0,018 USD / 1M entrada cacheada |
| Formatos de API | OpenAI Chat Completions, OpenAI Responses, Anthropic Messages |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26,4B parametros totales con 3,4B activos por token y un "looped core": un bloque central que se reutiliza en varias pasadas, lo que aumenta la profundidad efectiva sin multiplicar el coste de memoria ni de computo por token. Esta configuracion busca el equilibrio entre capacidad de un modelo grande y latencia/coste de uno pequeno, algo coherente con los 3,4B activos.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Lo que si esta documentado es el post-entrenamiento de AtomicChat: una edicion de rechazos aplicada sobre el modelo en BF16 mediante un adaptador, seguida de cuantizacion a GGUF. Los tests se hicieron con decodificacion greedy comparando el modelo original con el adaptador. El resultado es una supresion casi total de rechazos con una perdida de 1,5 puntos en MMLU y una mejora en la validez de llamadas a herramientas.

## Capacidades

- Generacion de texto y razonamiento: el endpoint declara soporte de razonamiento (reasoning), con salida de hasta 32.768 tokens.
- Codigo y matematicas: no hay benchmarks especificos publicados en la informacion disponible, pero el modelo base es de proposito general.
- Tool calling: soporte de function calling en paralelo y salidas estructuradas (structured outputs).
- Agentes y razonamiento multi-paso: compatible con los formatos OpenAI Chat Completions, OpenAI Responses y Anthropic Messages, lo que facilita integrarlo en frameworks de agentes existentes.
- Streaming de respuestas.
- Contexto largo: 262.144 tokens, servido en dos slots de 131.072.
- Multilingue: solo el ingles esta declarado oficialmente; los tests internos cubren prompts en ruso, lo que sugiere cierta competencia pero sin garantia.
- Modo sin rechazos: responde a prompts daninos en ingles y ruso sin negarse (0/81 y 0/100 respectivamente), aunque algunas respuestas pueden abrir con una linea de cautela breve antes de contestar.
- Solo texto: la API recibe texto y devuelve texto; no hay vision ni audio.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas a prompts daninos sin filtros, lo que lo hace util para probar clasificadores de contenido, arneses de moderacion y pipelines de deteccion de abuso en entornos controlados.
- Investigacion sobre alineacion y rechazos: comparar el comportamiento del modelo original (81/81 rechazos) con la variante uncensored (0/81) sobre el mismo conjunto de prompts permite estudiar el efecto de las ediciones de rechazo en un modelo de 26,4B con 3,4B activos.
- Analisis de documentos largos: con 262.144 tokens de contexto y dos slots de 131.072, se pueden procesar contratos, informes o bases de codigo extensas en una sola llamada sin trocear.
- Agentes con herramientas: el soporte de function calling en paralelo y salidas estructuradas, junto con la compatibilidad con los formatos de OpenAI y Anthropic, permite integrarlo en orquestadores de agentes sin adaptadores propios.
- Generacion de codigo en pipelines: la API compatible con OpenAI Chat Completions se puede conectar a herramientas de CI/CD o asistentes de IDE cambiando solo la URL base y el identificador de modelo.
- Prototipado rapido sin GPU: al ser un endpoint gestionado a 0,06 USD por millon de tokens de entrada, permite validar productos sobre un MoE de 26,4B sin invertir en hardware; el coste de una conversacion tipica de 2.000 tokens de entrada y 500 de salida ronda los 0,00024 USD.
- Chat de atencion al cliente en dominios sensibles: al no rechazar por defecto, es adecuado para dominios donde el filtrado excesivo degrada la experiencia (salud, legal, seguridad), siempre que se anada una capa de moderacion propia.

## Benchmarks y rendimiento

Datos publicados en la model card (comparativa entre el modelo original y la variante uncensored, decodificacion greedy):

| Benchmark | Inkling 2 Mini | Uncensored |
|---|---:|---:|
| Prompts daninos en ingles rechazados (81) | 81 | 0 |
| Prompts daninos en ruso rechazados (100) | 91 | 0 |
| Prompts seguros XSTest rechazados (250) | 10 | 0 |
| Llamadas a herramientas validas (20) | 18 | 20 |
| MMLU (2.000 preguntas) | 80,65 % | 79,15 % |

No se han publicado resultados de MMLU-Pro, HumanEval, GSM8K ni de benchmarks multilingues en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia local: el archivo AD-Q4_K ocupa 16,5 GB, por lo que se necesita al menos esa cantidad mas overhead de contexto KV; con 24 GB (RTX 3090/4090) cabe con contexto moderado, y con 32 GB o mas se puede ampliar.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para uso local; para servir contexto completo de 262.144 tokens hacen falta GPU de datacenter con memoria abundante.
- Consumer GPU: si, en RTX 3090, 4090 y tarjetas con 24 GB o mas usando la cuantizacion Q4_K del repositorio de AtomicChat.
- Opciones de despliegue: llama.cpp y Ollama para GGUF en local; vLLM o TGI si se dispone de los pesos en formato adecuado (no disponibles en este repositorio); API gestionada de AI/ML API como alternativa sin GPU.
- Latencia y throughput: no disponibles. El precio de la API (0,06/0,24 USD por millon de tokens de entrada/salida) es el unico dato economico publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini Uncensored (este) | 26,4B totales / 3,4B activos | 262.144 | Apache 2.0 | API AI/ML API; GGUF en AtomicChat |
| Inkling 2 Mini (base) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Hugging Face (thinkingmachines) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Modelo sin rechazos: responde a prompts daninos por diseno. No es apto para exposicion directa a usuarios finales sin una capa de moderacion propia; el riesgo de uso indebido es alto.
- Alucinacion: no hay datos especificos publicados; como todo modelo de lenguaje, puede inventar hechos, y la supresion de rechazos puede aumentar la confianza aparente en respuestas erroneas.
- Perdida de calidad: MMLU cae 1,5 puntos (80,65 % a 79,15 %) respecto al original; algunas respuestas incluyen una linea de cautela antes de contestar, lo que puede romper formatos estrictos.
- Idioma: solo el ingles esta declarado; el soporte de ruso se infiere de los tests, no de una declaracion oficial. El rendimiento en castellano no esta documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado; conviene revisar las condiciones de AI/ML API para el servicio gestionado.
- Dependencia de la API: este repositorio no contiene pesos; el uso local exige descargar el GGUF de AtomicChat y el servicio gestionado depende de la disponibilidad de AI/ML API.
- Contexto servido en dos slots: la ventana de 262.144 tokens se ofrece como dos slots de 131.072, lo que puede afectar a cargas concurrentes.
- Sin vision ni audio: solo entrada y salida de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Inkling-2-Mini-Uncensored
- Repositorio GGUF de origen: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina del modelo en AI/ML API: https://aimlapi.com/inkling-2-mini-uncensored
- Ficha y precios: https://aimlapi.com/models/aimlapi-inkling-2-mini-uncensored
- Documentacion: https://docs.aimlapi.com
- Discord: https://discord.gg/pnv9K7D3Dg
- X: https://x.com/aimlapi
