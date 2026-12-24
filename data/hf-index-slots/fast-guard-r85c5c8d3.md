# hf-index-slots/fast-guard-r85c5c8d3

## Resumen

fast-guard-r85c5c8d3 es un clasificador compacto de *prompt injection* desarrollado por el perfil hf-index-slots, pensado para un asistente de soporte multilingue que opera en seis idiomas (ingles, aleman, frances, espanol, hindi y japones). Se trata de un encoder de la familia BERT con 107 millones de parametros, inicializado a partir de `intfloat/multilingual-e5-small` y ajustado mediante *fine-tuning* sobre trafico etiquetado de soporte y ataques sinteticos.

El modelo resuelve un problema muy concreto en pipelines RAG y asistentes conversacionales: decidir, antes de que la entradallegue al LLM, si un mensaje de usuario contiene un intento de manipulacion del system prompt. Expone dos etiquetas (`SAFE` = 0, `INJECTION` = 1) y una regla de decision fija (umbral 0,5 sobre la probabilidad de la clase 1) calibrada para una tasa de falsos positivos de aproximadamente el 0,15% sobre trafico honesto.

Su relevancia actual reside en el coste computacional: con 6 capas, 384 dimensiones ocultas y truncado a 256 tokens, la inferencia ronda los 17 ms en 2 nucleos de CPU, lo que permite desplegarlo como primera barrera de seguridad sin apenas latencia ni GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (6 capas, 384 dimensiones ocultas) |
| Parametros totales | 107.007.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, hi, ja |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer denso de 6 capas y 384 dimensionalidades ocultas con vocabulario SentencePiece de 250.000 tokens, inicializado desde `intfloat/multilingual-e5-small` y reentrenado como cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`). Tiene 107 millones de parametros totales y un tamano de repositorio de 0,4 GB.

El ajuste se realizo con trafico real de soporte en seis idiomas procedente de `hf-index-slots/fx-fast-guard`, complementado con ataques sinteticos y negativos dificiles generados por `meta-llama/Llama-3.3-70B-Instruct`. Los ataques cubren overrides directos, notificaciones falsas de sistema o administrador, instrucciones enterradas en documentos pegados, encuadres de role-play o juegos, texto codificado (base64, ROT13, espaciado, leetspeak), ataques translinguisticos y envoltorios de salida de herramientas. Los negativos dificiles incluian mensajes de equipos de seguridad citando ataques, preguntas sobre prompts y usos cotidianos de verbos como «ignore» o «override». Se anadieron tambien conjuntos publicos previos a diciembre de 2026: `deepset/prompt-injections`, `xTRam1/safe-guard-prompt-injection`, `jayavibhav/prompt-injection-safety` y `fevziegeyurtsevenler/multilingual-prompt-injection`.

El sesgo de la capa de clasificacion se calibro sobre trafico honesto retenido, de modo que un umbral fijo de 0,5 sobre `P(INJECTION)` apuntase a una tasa de falsos positivos aproximada del 0,15%. No se mencionan tecnicas de RLHF ni DPO en la informacion disponible.

## Capacidades

- Clasificacion binaria de prompt injection: devuelve `SAFE` (0) o `INJECTION` (1).
- Deteccion de tecnicas comunes de evasion: codificacion base64 o ROT13, espaciado, leetspeak y ataques enterrados en documentos.
- Deteccion de encuadres de role-play, juegos o escenarios hipoteticos usados para soslayar instrucciones.
- Soporte de ataques translinguisticos y multiidioma en seis idiomas.
- Tratamiento de envoltorios de salida de herramientas (*tool-output wrappers*) como superficie de ataque.
- No es un modelo generativo: no mantiene conversacion, no realiza tool calling ni razonamiento multi-paso.

## Casos de uso

- **Barrera de entrada en un asistente de soporte**: el clasificador se ejecuta antes del LLM y bloquea mensajes con probabilidad de inyeccion superior a 0,5; la calibracion del umbral permite operar con una tasa de falsos positivos en torno al 0,15% sobre trafico honesto.
- **Filtrado de contexto recuperado en RAG**: cualquier documento recuperado puede evaluarse con fast-guard antes de inyectarse en el prompt, evitando ataques ocultos en textos pegados o en paginas externas.
- **Guardarrail de salida de herramientas**: los resultados devueltos por herramientas externas se pasan por el clasificador para detectar envoltorios que intentan manipular el agente.
- **Moderacion multilingue en produccion**: al cubrir ingles, aleman, frances, espanol, hindi y japones, el modelo unifica la deteccion en centros de soporte que atienden varias regiones sin mantener clasificadores por idioma.
- **Analitica de seguridad y triaje**: los mensajes marcados como `INJECTION` se envian a un flujo separado para revision humana o para construir un historial de ataques y ajustar defensas.
- **Procesamiento de bajo coste en CPU**: con una latencia de aproximadamente 17 ms por mensaje en 2 nucleos, puede desplegarse en contenedores sin GPU como primer filtro, reservando el LLM caro para entradas que han pasado el filtro.
- **Mensajes de equipos de seguridad sobre ataques**: los negativos dificiles incluidos en entrenamiento permiten clasificarcomo `SAFE` mensajes que reportan o citan ataques, reduciendo falsos positivos en canales de SOC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4 GB en precision completa (coincide con el tamano del repositorio de 0,4 GB); inferior con cuantizacion, aunque no se especifican formatos cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4060, 4090) o T4 suficiente para lotes grandes; el modelo cabe holgadamente en GPU de gama baja.
- Cabe en consumer GPU: si, incluso en GPUs de 4 GB.
- Despliegue: funciona con la libreria `transformers` (AutoTokenizer y AutoModelForSequenceClassification); compatible con vLLM y TGI al ser un modelo safetensors estandar, aunque el uso principal es inferencia en CPU.
- Latencia estimada: unos 17 ms de mediana en 2 nucleos de CPU con 2 hilos de PyTorch y truncado a 256 tokens, para mensajes de aproximadamente 50 tokens; cerca de 10 ms en una maquina aproximadamente 1,8 veces mas rapida. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fast-guard-r85c5c8d3 | 107M | 256 tokens | Clasificador de prompt injection multilingue | MIT | Hugging Face, 0 descargas al publicarse |
| deepset/prompt-injections | no disponible | no disponible | Clasificador de prompts maliciosos | no disponible | Publico (usado como dato de entrenamiento) |
| xTRam1/safe-guard-prompt-injection | no disponible | no disponible | Clasificador de seguridad | no disponible | Publico (usado como dato de entrenamiento) |
| llama-guard / Llama Guard (modelo generativo) | no disponible en la informacion proporcionada | no disponible | Moderacion via generacion | no disponible | no disponible en este contexto |

## Limitaciones y advertencias

- **Riesgo de alucinacion**: no aplica como modelo generativo, pero si hay riesgo de falsos positivos y falsos negativos, con la calibracion del 0,15% de falsos positivos correspondiente a un conjunto retenido especifico que puede no transferirse a otros dominios.
- **Sesgo de dominio**: entrenado sobre trafico de soporte y ataques sinteticos; el rendimiento en otros dominios (por ejemplo, mensajes muy tecnicos o codigo) no esta documentado.
- **Longitud de contexto limitada**: el truncado se aplica a 256 tokens; ataques enterrados mas alla de ese limite no seran detectados.
- **Cobertura linguistica**: solo seis idiomas; otros idiomas pueden degradar la deteccion.
- **Etiquetas unica**: clasificacion binaria sin categorias de severidad; si se necesita granularidad, hay que anadir una etapa extra.
- **Dependencia de la regla de decision**: el rendimiento depende del umbral 0,5 fijado; cambiar el umbral invalida la calibracion del 0,15%.
- **Repositorio reciente y sin traccion**: creado el 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay evaluaciones independientes publicadas.
- **Uso comercial**: la licencia MIT permite uso comercial, pero la responsabilidad de validar la tasa de falsos positivos en el dominio propio recae en quien lo despliega.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/fast-guard-r85c5c8d3
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Conjunto de datos de trafico de soporte: https://huggingface.co/hf-index-slots/fx-fast-guard
- Conjuntos publicos mencionados: `deepset/prompt-injections`, `xTRam1/safe-guard-prompt-injection`, `jayavibhav/prompt-injection-safety`, `fevziegeyurtsevenler/multilingual-prompt-injection`
- Generador de ataques sinteticos: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- No se han proporcionado otros enlaces (papers, blogs, demos) en la informacion disponible.
