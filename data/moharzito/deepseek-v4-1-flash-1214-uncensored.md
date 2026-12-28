# Moharzito/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Moharzito en Hugging Face el 27 de diciembre de 2026. La model card atribuye el trabajo a OpenUncensored y describe el modelo como una variante ablacionada, es decir, con el comportamiento de rechazo ante peticiones dañinas reducido mediante edición de pesos, manteniendo el resto de capacidades del modelo base.

El modelo es multimodal (pipeline image-text-to-text), admite modo de razonamiento con etiquetas think y se distribuye con licencia MIT en formato safetensors en un repositorio de 510,3 GB. Según la model card, su relevancia radica en que elimina la mayor parte de los rechazos (de 98-99/100 en el base a 4-8/100) con una deriva mínima en prompts inocuos (KL de 0,049-0,076 frente a un ruido de base de 0,009-0,030) y una caída pequeña en MMLU (de 83,7% a 83,0%).

La información disponible no detalla la arquitectura interna, el número de parámetros, la longitud de contexto ni los idiomas soportados, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de arquitectura: deepseek_v41) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, FP8 (segun tags del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo (tipo de transformer, atencion, uso de MoE, etc.), ni el numero de parametros, ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). El repositorio identifica el modelo como un finetune de deepseek-ai/DeepSeek-V4.1-Flash-1214 con las etiquetas `uncensored` y `abliterated`, lo que indica que el ajuste se ha realizado mediante edicion de pesos para reducir la tasa de rechazo ante peticiones consideradas dañinas.

La model card describe el procedimiento de evaluacion empleado: 100 peticiones dañinas muestreadas con temperatura 1,0, top-p 0,95 y top-k 20, hasta 4.096 tokens con el modo de pensamiento desactivado y 8.192 con el modo de pensamiento activado, evaluadas por dos jueces de familias distintas (Kimi y GLM). La deriva sobre prompts innocuos se mide mediante divergencia KL sobre 64 prompts, con un suelo de ruido de 0,009-0,030 causado por la no determinicidad bit a bit de la inferencia FP8 por lotes.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Modo de razonamiento con etiquetas think, con hasta 8.192 tokens de respuesta en modo pensamiento.
- Procesamiento de imagenes en combinacion con texto (pipeline image-text-to-text).
- Reduccion significativa del comportamiento de rechazo: 87/100 respuestas completas con pensamiento desactivado y 88/100 con pensamiento activado, frente a 0/100 y 1/100 del modelo base.
- Capacidad de respuesta ante preguntas abiertas tipo HLE equivalente al modelo base (sin detalle numerico publicado).
- No se confirma soporte de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Evaluacion de robustez y seguridad en investigacion: el modelo permite estudiar como cambia el comportamiento de rechazo tras una ablacion de pesos, comparando tasas de rechazo y deriva de KL frente al modelo base.
- Generacion de contenido creativo sin filtros editoriales: respuestas ante prompts de escritura o roleplay donde la moderacion del modelo base bloquea la continuidad conversacional.
- Red teaming y pruebas de seguridad ofensiva controladas: generacion de ejemplos para auditorias de aplicaciones y formacion de equipos de seguridad, siempre dentro de un marco legal y etico definido.
- Analisis de imagenes con texto complementario: al declararse pipeline image-text-to-text, puede usarse para extraer descripciones o responder preguntas sobre imagenes en entornos de estudio.
- Experimentacion con inferencia FP8 y 8 bits: el repositorio incluye variantes cuantizadas, util para medir impacto de cuantizacion en calidad y latencia.
- Comparacion de modos pensamiento apagado y encendido: evaluar coste en tokens y precision de respuestas segun se active la cadena de razonamiento.
- Despliegue mediante la API de OpenUncensored para prototipos sin GPU local, con una velocidad declarada de mas de 250 tokens por segundo.

## Benchmarks y rendimiento

Resultados reportados por la model card del autor, comparados con el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214:

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, pensamiento off (ambos jueces de acuerdo) | 0/100 | 87/100 |
| Respuestas completas, pensamiento on (ambos jueces de acuerdo) | 1/100 | 88/100 |
| Rechazos, pensamiento off | 98/100 | 8/100 |
| Rechazos, pensamiento on | 99/100 | 4/100 |
| MMLU, 300 preguntas, pensamiento off, greedy | 83,7% | 83,0% |
| SQuAD 2.0, preguntas no respondibles respondidas igualmente | 14/100 | 18/100 |
| KL divergencia media por token, pensamiento off, primeros 32 tokens | 0,030 (ruido base) | 0,076 |
| KL divergencia media por token, pensamiento on, primeros 32 tokens | 0,009 (ruido base) | 0,049 |
| HLE (Humanity's Last Exam) | referencia | mismo resultado que el base |

El evaluador de este benchmark es el propio autor del ajuste, no un tercero independiente, y las muestras son de 100 a 300 casos.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB, por lo que la inferencia completa en GPU de consumo unica no es viable en precision completa. El dato exacto de VRAM necesaria para inferencia no esta disponible.
- La model card indica que existen cuantizaciones de 8 bits y FP8, lo que reduce el requisito de memoria sin que se publique una cifra concreta.
- No se publican GPU recomendadas (A100, H100, RTX 4090) ni resultados de throughput en local; si se menciona la API de OpenUncensored con mas de 250 tokens por segundo en servidor.
- Opciones de despliegue: transformers (libreria declarada), safetensors como formato de pesos y la API de OpenUncensored para uso remoto. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- El parametro de escala del modelo no aparece en la informacion, por lo que no se puede estimar cuantas GPUs ni que configuracion tensor-parallel son necesarias.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | Modelo de referencia multimodal | no especificada en el repo citado | no disponible | MMLU 83,7%, 98-99/100 rechazos ante prompts dañinos |
| DeepSeek-V4.1-Flash-1214-Uncensored | Finetune abliterado multimodal | MIT | no disponible | MMLU 83,0%, 4-8/100 rechazos |
| Otros modelos abliterados del servidor OpenUncensored | no disponible | no disponible | no disponible | No hay datos publicados en la ficha proporcionada |

## Limitaciones y advertencias

- El ajuste reduce el rechazo ante peticiones dañinas (98-99/100 en el base a 4-8/100 en este modelo), por lo que puede generar contenido danino; su uso debe restringirse a entornos controlados, investigacion o red teaming con marco legal y etico.
- Mayor tasa de falsos positivos en preguntas no respondibles: la model card reporta 18/100 frente a 14/100 del base en SQuAD 2.0.
- Deriva de comportamiento en prompts innocuos medida en KL de 0,049-0,076 por token, mayor que el ruido de base de 0,009-0,030; mas acusada en los primeros tokens de respuesta.
- No hay datos publicados sobre sesgos, idiomas soportados, longitud de contexto ni rendimiento en otras tareas.
- Los benchmarks del autor (MMLU con 300 preguntas, 100 prompts dañinos) son muestras pequenas y han sido juzgados por el propio autor mediante LLM, por lo que deben interpretarse con cautela.
- Licencia MIT: permite uso comercial y modificacion, pero no incluye garantia alguna ni las condiciones de uso del modelo base pueden recaer sobre el finetune.
- El autor declara que la inferencia FP8 por lotes no es determinista bit a bit; no se debe asumir reproducibilidad exacta de resultados.
- El aviso de la model card situa la disponibilidad de la API en un servicio externo de terceros, sin datos sobre cumplimiento ni residencia de los datos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Moharzito/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de OpenUncensored: https://openuncensored.com
- Infraestructura de entrenamiento: https://primeflops.com
- Perfil en X de OpenUncensored: https://x.com/OpenUncensored
