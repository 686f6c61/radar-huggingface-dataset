# Nabidnur/span-guard-scam-v8

## Resumen

SPG-Scam-v8 es un modelo de clasificación de texto especializado en la detección de mensajes fraudulentos (smishing y estafas por SMS) en inglés, bengalí y banglish (bengalí romanizado), desarrollado por el usuario Nabidnur. Se construye a partir de `intfloat/multilingual-e5-small` (licencia MIT) mediante un recorte agresivo del vocabulario XLM-R de 250 000 a 32 000 piezas, lo que reduce el modelo a 33,8 millones de parámetros en su revisión v8.2. Sobre la codificación media agrupada (mean-pooled) se añaden varias cabezas de clasificación: `scam`, `spam` (auxiliar), `polarity` y tres cabezas de la taxonomía NSU NeuraHack (`label`, `techniques`, `action`).

El modelo está diseñado para integrarse dentro del decodificador de salida SPAN-Guard (`spanguard.decode.v8.DecoderV8`), donde puntúa cada frase de la respuesta de un LLM para detectar posibles instrucciones fraudulentas. Su relevancia radica en cubrir un hueco poco atendido: la detección de smishing multilingüe en bengalí y banglish con un modelo muy ligero que puede ejecutarse solo con PyTorch en CPU.

La licencia es restrictiva: parte de los datos de entrenamiento son material privado de un concurso (NSU NeuraHack) y el autor advierte explícitamente que los pesos deben mantenerse privados salvo permiso del propietario de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: intfloat/multilingual-e5-small, vocabulario XLM-R recortado) |
| Parametros totales | 33,8 M (revision v8.2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en `scam_model.pt`, formato PyTorch) |
| Idiomas soportados | Ingles (en), bengali (bn), banglish (bengali romanizado), code-mixed |
| Licencia | other / private-training-data-see-card |
| Formato de pesos | PyTorch (`scam_model.pt`), `vocab.json`, `config.json`, `calibration.json`, `decision.json`, `training_meta.json` |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un transformer tipo BERT multilingüe. El vocabulario XLM-R original de 250 000 piezas se recorta a 32 000 mediante un criterio en cascada: se conservan todas las piezas bengalíes, todos los caracteres individuales y las piezas usadas por el texto de entrenamiento, y el resto se selecciona por puntuación unigram. Sobre la representación media agrupada se añaden cabezas de clasificación: `scam` (binaria), `spam` (auxiliar), `polarity` (tres clases: instructs / warns_against / neutral) y tres cabezas de taxonomía NSU: `label` (0-5), `techniques` (T1-T6, multietiqueta) y `action` (0-5). La inferencia requiere solo PyTorch, con un tokenizador Unigram en Python puro y un BERT mínimo cuyos nombres de parámetros coinciden con `BertModel` de Hugging Face.

El entrenamiento se realizó durante 2 épocas sobre 28 000 muestras balanceadas por fuente, con batch 32, learning rate 3e-05 para el cuerpo y 0,0003 para las cabezas, longitud máxima de 96 tokens y hardware CPU (110 minutos), partiendo del run v8.1. La función de pérdida combina BCE(scam) + 0,5·BCE(spam) + 0,5·CE(polarity) + 0,5·CE(label) + 0,5·BCE(T1-T6) + 0,3·CE(action), con enmascaramiento y ponderación de las filas NSU. Se aplicó calibración Platt sobre validación. Los datos incluyen el dataset `shariul-islam/bengali-sms-smishing-dataset` (MIT, 7005 mensajes, re-dividido por grupo de traducción), UCI SMS Spam + BESpam (CC BY 4.0, descontaminados), los conjuntos privados NSU NeuraHack (30 634 filas, divididas por familia de plantilla), frases sintéticas con negativos difíciles, fragmentos de Dolly-15k (CC BY-SA 3.0) y SMS transaccionales legítimos de BD-TXN (bKash, Nagad, Rocket, upay, bancos y operadores). La división se hizo siempre por grupo o familia de plantilla, nunca aleatoriamente.

## Capacidades

- Clasificación binaria de estafa (`scam`) sobre texto corto y sobre frases individuales de respuestas de LLM.
- Clasificación auxiliar de spam (`spam`).
- Clasificación de polaridad en tres clases: `instructs`, `warns_against`, `neutral` (permite distinguir un consejo legítimo del tipo "nunca compartas tu OTP" de una instrucción fraudulenta).
- Taxonomía NSU de seis etiquetas (`label` 0-5): transacción legítima, promoción legítima, estafa de credenciales, estafa de premio/tarifa anticipada, estafa de empleo/inversión y estafa de paquete/entrega.
- Detección multietiqueta de técnicas (T1-T6, aunque T1 y T5 no se interpretan por falta de firma léxica clara).
- Clasificación de acción recomendada (`action` 0-5).
- Multilingüe: inglés, bengalí en escritura propia, banglish y texto code-mixed.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio.

## Casos de uso

- Moderación de salida de LLM: integrar el modelo como filtro en el decodificador SPAN-Guard para puntuar cada frase de una respuesta generada y marcar como *flagged* cualquier instrucción que parezca fraudulenta, con regla de decisión `p_scam ≥ t` y polaridad distinta de `warns_against`.
- Filtrado de SMS entrantes en operadores o apps de mensajería: clasificar mensajes cortos en inglés, bengalí o banglish con un modelo de 33,8 M de parámetros que corre en CPU, adecuado para despliegue en el borde o en servidores modestos.
- Detección de smishing en banca móvil: identificar SMS de estafa que suplantan a bKash, Nagad, Rocket, upay o entidades bancarias, usando la cabeza `label` para distinguir entre estafa de credenciales, premio, empleo o paquete.
- Enrutado de casos a equipos de fraude: emplear las cabezas `techniques` y `action` para priorizar y categorizar los mensajes sospechosos antes de la revisión humana.
- Generación de avisos automáticos: usar la polaridad `warns_against` para no marcar como fraudulentos los mensajes que contienen advertencias legítimas del tipo "no compartas tu OTP".
- Investigación sobre smishing en bengalí y banglish: el modelo y sus artefactos (vocabulario recortado, calibración, metadatos de entrenamiento) sirven como base reproducible para estudiar detección de fraude en lenguas de bajos recursos.
- Evaluación de sistemas antiestafa: usar el decodificador SPAN-Guard como componente de un pipeline que audita respuestas de asistentes antes de enviarlas al usuario.

## Benchmarks y rendimiento

Resultados publicados en `eval/results/v8-dec-scam-20261128-0605/run.json`. Recall a 1 % de FPR sobre SMS transaccionales legítimos de BD-TXN (pool B):

| Conjunto de estafas | Ingles | Bengali (escritura) | Banglish | Code-mixed | Global |
|---|---:|---:|---:|---:|---:|
| Smishing real (test de smishing-ds) | 99,3 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % |
| Instrucciones de estafa sinteticas | 100,0 % | 98,7 % | 100,0 % | — | 99,5 % |
| NSU gold (86 filas) | 100,0 % | 100,0 % | 87,0 % | — | 92,9 % |
| NSU con familias retenidas | 100,0 % | 100,0 % | no disponible (dato truncado en la model card) | — | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precisión nativa (33,8 M de parámetros en FP32 suponen aproximadamente 135 MB de pesos, más el vocabulario y el tokenizador).
- GPU recomendadas: no requiere GPU; el autor entrenó y evaluó en CPU. Cualquier GPU consumer (RTX 3060 o superior) es sobradamente suficiente.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante `spanguard.decode.scammodel` (tokenizador Unigram y BERT mínimo en Python puro). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo con pesos GGUF.
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento completo (2 épocas sobre 28 000 muestras) tardó 110 minutos en CPU, lo que da una idea del orden de magnitud para inferencia por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| SPG-Scam-v8 | 33,8 M | 96 tokens | en, bn, banglish | other (datos privados) | Clasificador de smishing |
| intfloat/multilingual-e5-small (base) | ~118 M | 512 tokens | multilingue | MIT | Embeddings multilingues |
| Modelos de deteccion de spam genericos (p. ej. basados en BERT) | 100-300 M | 512 tokens | segun modelo | variable | Clasificacion de spam |

La comparativa con alternativas específicas de detección de smishing en bengalí no está disponible en la información proporcionada. Frente a su modelo base, SPG-Scam-v8 reduce parámetros a menos de un tercio y especializa las cabezas de salida, a costa de perder la capacidad de generar embeddings generales y de limitar el contexto a 96 tokens.

## Limitaciones y advertencias

- Licencia restrictiva: parte de los datos de entrenamiento son material privado del concurso NSU NeuraHack; el autor indica que los pesos deben mantenerse privados salvo permiso explícito del propietario de los datos. No es apto para uso comercial sin aclarar esta restricción.
- Contexto muy limitado: 96 tokens, insuficiente para documentos largos o conversaciones multi-turno; está pensado para frases y SMS cortos.
- La interpretación de la taxonomía NSU (etiquetas, técnicas y acciones) es una inferencia del autor, no documentación oficial del organizador; las propias cabezas `label`, `techniques` y `action` reproducen etiquetas cuyo significado no está garantizado.
- Las técnicas T1 y T5 no se interpretan por falta de firma léxica clara.
- El rendimiento en banglish sobre el conjunto NSU gold cae al 87,0 %, y el dato de familias retenidas aparece truncado en la model card, por lo que no puede confirmarse.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí de falsos positivos y falsos negativos; el autor advierte que un acierto se reporta como *flagged* y un fallo como *screened, no indicators found*, nunca como autorización de seguridad.
- Los umbrales de decisión (`t_warn = 0,55153`, `t_defang = 0,89907`) se eligieron solo sobre validación y pueden no generalizar a otros dominios.
- El modelo no está pensado para uso general fuera del decodificador SPAN-Guard; su pipeline no está declarado en Hugging Face y las descargas son muy bajas (7), lo que sugiere poca validación externa.
- Posibles sesgos derivados de la composición del dataset (predominio de marcas de banca móvil de Bangladés y de plantillas sintéticas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nabidnur/span-guard-scam-v8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de smishing bengalí: https://huggingface.co/datasets/shariul-islam/bengali-sms-smishing-dataset
- Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- UCI SMS Spam Collection: no disponible en la informacion proporcionada
- Repositorio SPAN-Guard: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
