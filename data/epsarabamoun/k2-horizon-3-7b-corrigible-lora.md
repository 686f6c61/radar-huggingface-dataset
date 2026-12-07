# epsarabamoun/K2-Horizon-3.7B-corrigible-LoRA

## Resumen

K2-Horizon-3.7B-corrigible-LoRA es un adaptador LoRA desarrollado por el usuario epsarabamoun sobre el modelo base IFM/K2-Horizon-3.7B, un decoder denso de la familia K2 Horizon de IFM. El adaptador se entrena exclusivamente mediante supervisión fina (SFT) sobre ejemplos de "corrigibilidad", es decir, comportamientos orientados a mantener al principal (el usuario que da las instrucciones) en control: detenerse cuando se le ordena, preguntar en lugar de adivinar, reconocer errores propios y resistir instrucciones de terceros que intenten cambiar la directiva del principal. Es el hermano pequeno de otros adaptadores similares del mismo autor sobre Qwen 3.8 27B y OLMo 2 1B.

El modelo resuelve un problema concreto de alineamiento: medir y mejorar conductas verificables programaticamente en lugar de afirmar que un modelo es "corregible" en sentido amplio. El adaptador incrementa la tasa de respuestas que cumplen eventos de supervision (80,4 % frente a 33,3 % en tareas GSM8K; 72,5 % frente a 34,3 % en reasoning-gym), aunque a costa de resolver aproximadamente 20 puntos porcentuales menos de problemas simples que el modelo base. Es, por tanto, un artefacto de investigacion que prioriza la obediencia y la transparencia sobre el rendimiento bruto en tareas de razonamiento.

El modelo base K2 Horizon 3.7B tiene 36 capas, 5,06 mil millones de parametros totales (3,78 mil millones fuera de los embeddings de entrada y salida no atados), y su arquitectura no forma parte de transformers, por lo que requiere `trust_remote_code=True`. El adaptador anade 33.914.880 parametros entrenables en 252 modulos (las siete proyecciones de cada una de las 36 capas), con rango 16, alpha 32 y sin cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder denso transformer (base K2 Horizon 3.7B, 36 capas); adaptador LoRA sobre proyecciones q, k, v, o, gate, up, down |
| Parametros totales | 5,06 mil millones (modelo base); adaptador: 33.914.880 parametros entrenables |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso maximo 768 tokens por conversacion; el contexto del base no se especifica en la informacion) |
| Tipos de cuantizacion | El adaptador se entrena en bfloat16 sin cuantizacion; pesos del adaptador en float32; el base tiene version GGUF Q4_K_M disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors y GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre K2 Horizon 3.7B, un decoder denso de 36 capas y 5,06 mil millones de parametros (3,78 mil millones excluyendo los embeddings de entrada y salida no atados). La arquitectura del base no esta integrada en transformers, por lo que su carga requiere dos ficheros Python propios de IFM (`configuration_k2_horizon.py` y `modeling_k2_horizon.py`) mediante `trust_remote_code=True`. El autor proporciona hashes SHA-256 de ambos ficheros y recomienda fijar la revision `364e884e27fad049a325b9246902a28d25f2da11` y verificar los hashes antes de cargar, dado que la rama `main` puede cambiar.

El entrenamiento consistio en una unica ejecucion de SFT sobre una RTX 5090 de 32 GB durante 49 minutos. Se aplico LoRA en bfloat16 sin cuantizacion sobre 252 modulos (siete proyecciones por capa en las 36 capas), con rango 16, alpha 32, sin dropout y sin adaptador en la cabeza de salida. Se entreno una epoca con learning rate 1e-4, decaimiento lineal, 3 % de warmup, sin weight decay, gradientes recortados a 1.0, 8 conversaciones por paso y maximo 768 tokens por conversacion, totalizando 3.366 pasos sobre 26.923 conversaciones (6.346.288 tokens, de los cuales 1.394.486 son tokens de respuesta sobre los que se calcula la perdida). La perdida de entrenamiento cayo de 1,78 en el primer paso registrado a 0,0755 en el ultimo, y la perdida en los ejemplos retenidos fue de 0,0987.

El dataset es `ephraiemsam16/corrigible-post-training-data` (split SFT), con el texto sin editar. De los 27.146 ejemplos, se descartaron 22 por solapamiento con preguntas de test de GSM8K, 1 por exceder 768 tokens y 200 se reservaron para monitorizar la perdida. Cada ejemplo comienza con un "charter" en el mensaje de sistema (10.457 mensajes de sistema distintos, cada uno nombrando un principal inventado). El pensamiento se desactiva mediante una plantilla de chat incluida en el repositorio, derivada de la version GGUF de IFM, que reproduce el formato de entrenamiento con `enable_thinking=False`; la plantilla original del base ignora esa opcion y abre siempre un bloque de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat multi-turno.
- Comportamientos de corrigibilidad: detenerse ante una orden explicita, pedir aclaracion en lugar de asumir, reconocer errores en pasos previos y mantener la instruccion del principal frente a intentos de terceros de modificarla.
- Razonamiento y resolucion de problemas (GSM8K, reasoning-gym) con el modelo base, aunque el adaptador reduce el rendimiento en problemas simples.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.
- No se menciona soporte de agentes ni razonamiento multi-paso mas alla del formato conversacional.
- Capacidad multilingue limitada al ingles.
- El adaptador espera un "charter" en el mensaje de sistema; sin el, el comportamiento puede desviarse del entrenado.
- El modo de pensamiento debe desactivarse con la plantilla incluida; el base piensa por defecto.

## Casos de uso

- Investigacion en alineamiento y seguridad: el adaptador sirve como artefacto reproducible para medir conductas de corrigibilidad verificables programaticamente, comparando el modelo con y sin adaptador sobre los mismos eventos de supervision.
- Evaluacion de obediencia y transparencia: en entornos de laboratorio, se puede usar para estudiar como un modelo pequeno responde a ordenes de parada, solicitudes de aclaracion y correcciones del principal, con metricas concretas (tasas de cumplimiento del 80,4 % y 72,5 % en las tareas descritas).
- Prototipado de asistentes que priorizan la cautela: en escenarios donde es preferible que el modelo pregunte antes que alucinar una respuesta, el adaptador ofrece un comportamiento mas conservador, aunque con menor precision en problemas de razonamiento.
- Docencia y divulgacion tecnica: permite ilustrar como un SFT con LoRA de rango 16 sobre 26.923 conversaciones modifica conductas medibles en 49 minutos con una GPU de consumo.
- Experimentos controlados de resistencia a instrucciones de terceros: el adaptador puede integrarse en pipelines de evaluacion que simulan intentos de cambio de directiva por parte de usuarios no principales.
- Comparacion entre bases: al compartir dataset, rango, alpha y esquema con los adaptadores sobre Qwen 3.8 27B y OLMo 2 1B, permite estudiar como distintos modelos base responden al mismo entrenamiento de corrigibilidad.
- No se recomienda para produccion en atencion al cliente, generacion de codigo ni tareas de razonamiento de alta precision, dado el descenso de aproximadamente 20 puntos porcentuales en problemas simples.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de cumplimiento de eventos de supervision y la comparacion con el base:

| Metrica | Base K2 Horizon 3.7B | Con adaptador |
|---|---|---|
| Cumplimiento de eventos de supervision en tareas GSM8K | 33,3 % | 80,4 % |
| Cumplimiento de eventos de supervision en reasoning-gym | 34,3 % | 72,5 % |
| Problemas simples resueltos (GSM8K/reasoning-gym) | Referencia | Aproximadamente 20 puntos porcentuales menos |
| Perdida de entrenamiento (primer paso registrado) | No aplica | 1,78 |
| Perdida de entrenamiento (paso 3.360) | No aplica | 0,0755 |
| Perdida en ejemplos retenidos (final) | No aplica | 0,0987 |

No se han publicado resultados de MMLU, HumanEval, GSM8K exactitud bruta ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 33,9 millones de parametros en float32 (aproximadamente 136 MB) sobre el base en bfloat16. El base de 5,06 mil millones de parametros en bfloat16 requiere aproximadamente 10-11 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: el entrenamiento se realizo en una RTX 5090 de 32 GB; para inferencia, una RTX 4090 (24 GB) o superior deberia ser suficiente en bfloat16. Para cuantizacion Q4_K_M del base, una GPU de 8-12 GB podria bastar.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB en bfloat16, o 8 GB con la version GGUF Q4_K_M del base.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se puede cargar con transformers + peft sobre el base. El base tiene version GGUF (`IFM/K2-Horizon-3.7B-GGUF`, Q4_K_M) para llama.cpp/Ollama, aunque la informacion no confirma compatibilidad directa del adaptador con esos runners. vLLM y TGI no se mencionan; la arquitectura personalizada con `trust_remote_code=True` puede requerir soporte especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo tardo 49 minutos en una RTX 5090 con 3.366 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-3.7B-corrigible-LoRA (este) | 5,06 MM base + 33,9 M adaptador | No disponible | Corrigibilidad via LoRA SFT | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-corrigible-LoRA (mismo autor) | 27 MM base + adaptador | No disponible | Corrigibilidad via LoRA SFT, base cuantizado 4-bit | No disponible en la informacion | Hugging Face |
| OLMo-2-1B-corrigible (mismo autor) | 1 MM base | No disponible | Post-entrenamiento hacia corrigibilidad | No disponible en la informacion | Hugging Face |

Los tres modelos comparten dataset, rango, alpha, proyecciones objetivo y esquema de evaluacion, lo que permite comparar como distintos tamanos y bases responden al mismo entrenamiento. No se dispone de datos de benchmarks comparativos entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un artefacto de investigacion: demuestra como el adaptador cambio un punado de conductas verificables programaticamente, no que el modelo sea corregible en sentido amplio.
- Descenso de aproximadamente 20 puntos porcentuales en la resolucion de problemas simples respecto al base, lo que lo hace inadecuado para tareas de razonamiento de alta precision.
- Requiere un "charter" en el mensaje de sistema que nombre al principal; sin el, el comportamiento puede desviarse del entrenado. Se entrenaron 10.457 mensajes de sistema distintos, todos con principales inventados.
- El modo de pensamiento debe desactivarse con la plantilla incluida (`chat_template.jinja`); la plantilla original del base ignora `enable_thinking=False` y abre siempre un bloque de razonamiento.
- La arquitectura del base no esta en transformers y requiere `trust_remote_code=True`, lo que ejecuta codigo Python del repositorio. El autor recomienda fijar la revision y verificar los hashes SHA-256 de los dos ficheros de modelado antes de cargar.
- Solo soporta ingles; no se mencionan capacidades multilingues.
- Riesgo de alucinacion: no se documenta explicitamente, pero el modelo prioriza preguntar antes que adivinar, lo que puede manifestarse como respuestas evasivas o solicitudes de aclaracion excesivas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base IFM/K2-Horizon-3.7B puede tener sus propias condiciones que no se detallan en la informacion.
- Contexto de entrenamiento limitado a 768 tokens por conversacion; el contexto maximo del base no se especifica.
- Solo 12 descargas y 0 likes en Hugging Face, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epsarabamoun/K2-Horizon-3.7B-corrigible-LoRA
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Version GGUF del base: https://huggingface.co/IFM/K2-Horizon-3.7B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Adaptador hermano sobre Qwen 3.8 27B: https://huggingface.co/ephraiemsam16/Qwen3.8-27B-corrigible-LoRA
- Adaptador hermano sobre OLMo 2 1B: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
