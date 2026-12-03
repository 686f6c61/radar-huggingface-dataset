# domyn/Domyn-Edge-Teacher-IF-delooped

## Resumen

Domyn Edge Teacher IF Delooped es un modelo de lenguaje de tipo transformer decoder-only desarrollado por Domyn, derivado directamente de Domyn Edge Teacher IF mediante un pase corto de Final Token Preference Optimization (FTPO). Su proposito principal es reducir los bucles de repeticion (doom loops) que afectan al modelo base, en los que la generacion repite el mismo texto hasta agotar el limite de tokens. Con aproximadamente 3.928 millones de parametros (3,9B), se posiciona como un modelo compacto orientado a instruction following y function calling, con soporte para 13 idiomas.

El modelo mantiene exactamente la misma arquitectura, tokenizer, chat template y codigo de modelado que su predecesor; unicamente cambian los pesos, que incorporan los adaptadores FTPO fusionados y se almacenan en bfloat16. La innovacion del pase FTPO consiste en entrenar sobre el punto exacto donde la generacion empieza a entrar en bucle, elevando la probabilidad de tokens alternativos que el propio modelo ya consideraba plausibles por encima del token que iniciaba la repeticion, con una penalizacion sobre el cambio en logits para preservar el resto de la distribucion.

Es relevante ahora porque reduce la tasa de bucles del 9,4% al 1,1% en prompts generales y del 31,5% al 11,0% en un conjunto de estres disenado especificamente para provocar repeticiones, sin degradar la suite de evaluacion. Ademas, el modelo esta disenado como "teacher" para distillation on-policy multi-teacher y se libera con licencia Apache 2.0 para investigacion y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura identica a Domyn Edge Teacher IF) |
| Parametros totales | 3.928.787.968 (aprox. 3,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k tokens (servido con vLLM a 128k en la evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, it, es, fr, de, pt, ru, zh, ja, ar, nl, id, tr (13 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la misma arquitectura, tokenizer, chat template y codigo de modelado que Domyn Edge Teacher IF. Los pesos se almacenan en bfloat16 e incorporan los adaptadores FTPO ya fusionados. El entrenamiento especifico de esta version consiste en un pase corto de Final Token Preference Optimization centrado en el punto donde una generacion comienza a entrar en bucle: para cada punto de este tipo, FTPO incrementa la probabilidad de tokens alternativos que el propio modelo clasificaba como plausibles por encima del token que iniciaba la repeticion, aplicando ademas una penalizacion sobre el cambio en logits para mantener la distribucion de salida cercana a la del modelo padre.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO mas alla del pase FTPO descrito. La innovacion tecnica destacable es precisamente el mecanismo FTPO de mitigacion de bucles, que actua sobre la distribucion de probabilidad en el punto de fallo en lugar de aplicar penalizaciones genericas de repeticion durante la inferencia.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128k tokens.
- Razonamiento matematico, incluyendo problemas de competicion (AIME) y matematicas multilingues (MGSM).
- Razonamiento de conocimiento general y cientifico (GPQA Diamond, MMLU-Pro).
- Instruction following estricto, con soporte para formatos estructurados (IFEval, IFBench, IFStruct).
- Function calling y tool calling, incluyendo escenarios multi-turno y con memoria (BFCL v4).
- Generacion de codigo (BigCodeBench, MBPP, LiveBench coding).
- Capacidades multilingues en 13 idiomas: ingles, italiano, espanol, frances, aleman, portugues, ruso, chino, japones, arabe, neerlandes, indonesio y turco.
- Modo thinking (razonamiento extendido) activable, con la posibilidad de desactivarlo.
- Capacidad de mitigacion de bucles de repeticion gracias al pase FTPO.

## Casos de uso

- Destilacion on-policy multi-teacher: el modelo esta disenado explicitamente como "teacher" de dominio para generar trayectorias de alta calidad que sirvan de supervision en pipelines de destilacion hacia modelos mas pequenos o especializados.
- Generacion de codigo en produccion: con un pass@1 de 42,0 en BigCodeBench y 97,7 en MBPP, puede integrarse en pipelines de CI/CD para generar parches, tests o documentacion tecnica, apoyandose en su soporte de function calling.
- Agentes con tool calling multi-turno: su rendimiento en BFCL v4 (44,1 en multi-turno y 26,0 en memoria) lo hace adecuado para agentes que encadenan llamadas a herramientas manteniendo estado entre turnos.
- Razonamiento matematico asistido: con un 80,0 de avg@10 en AIME 2025 y 90,2 en MGSM multilingue, sirve para tutoria o verificacion de problemas matematicos en varios idiomas.
- Atencion al cliente automatizada multilingue: la ventana de 128k tokens permite gestionar conversaciones largas con historial extenso en 13 idiomas, y la reduccion de bucles evita respuestas degeneradas en produccion.
- Evaluacion y benchmarking de instruction following: util como modelo de referencia en investigacion sobre adherencia a instrucciones y formatos estructurados (IFEval 91,7, IFStruct 92,4).
- Generacion de datos sinteticos para fine-tuning: su condicion de teacher y su baja tasa de bucles lo hacen apropiado para producir grandes volumenes de respuestas sin repeticiones degeneradas.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando Teacher IF y Teacher IF Delooped en el mismo setup (vLLM, bfloat16, 128k contexto, thinking on, temperature 1.0, top-p 0.95, top-k 20). Todos los valores en porcentaje.

| Grupo | Benchmark | Metrica | Teacher IF | Teacher IF Delooped | Delta |
|---|---|---|---:|---:|---:|
| Matematicas | AIME 2025 | avg@10 | 74,7 | 80,0 | +5,3 ± 7,9 |
| | AIME 2026 | avg@10 | 74,0 | 73,7 | -0,3 ± 7,5 |
| Matematicas multilingues | MGSM (de, en, es, fr, ru) | accuracy | 89,3 | 90,2 | +1,0 ± 1,2 |
| Conocimiento y razonamiento | GPQA Diamond | avg@4 | 58,0 | 62,6 | +4,7 ± 1,9 |
| | MMLU-Pro | accuracy | 69,7 | 71,3 | +1,5 ± 1,0 |
| Instruction following | IFEval | prompt strict pass@1 | 92,2 | 91,7 | -0,5 ± 1,7 |
| | IFBench | prompt strict pass@1 | 61,7 | 63,7 | +2,0 ± 4,0 |
| | IFStruct | accuracy | 92,5 | 92,4 | -0,1 ± 0,8 |
| Function calling | BFCL v4 (non-live) | pass@1 | 87,0 | 87,0 | +0,1 ± 1,6 |
| | BFCL v4 (live) | pass@1 | 79,1 | 79,9 | +0,8 ± 1,6 |
| | BFCL v4 (multi-turn) | pass@1 | 41,6 | 44,1 | +2,5 ± 2,4 |
| | BFCL v4 (memory) | pass@1 | 25,2 | 26,0 | +0,9 ± 2,8 |
| Codigo | BigCodeBench | pass@1 | 39,4 | 42,0 | +2,6 ± 2,1 |
| | MBPP | pass@1 | 97,7 | 97,7 | 0,0 ± 1,3 |
| | LiveBench (coding) | pass@1 | 69,5 | 76,6 | +7,0 ± 5,6 |

Tasa de bucles (porcentaje de respuestas marcadas como bucles, 4 muestras por prompt, limite de 32k tokens):

| Conjunto | Thinking | Temperatura | Teacher IF | Teacher IF Delooped |
|---|---|---:|---:|---:|
| Estres | on | 0,6 | 31,5 | 11,0 |
| Estres | off | 0,6 | 13,1 | 3,3 |
| Estres | on | 1,0 | 2,3 | 0,0 |
| General | on | 0,6 | 9,4 | 1,1 |
| General | off | 0,6 | 3,7 | 1,9 |
| General | on | 1,0 | 0,5 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,9B parametros en bfloat16, los pesos ocupan aproximadamente 7,9 GB, por lo que se necesita algo mas de 8 GB de VRAM solo para los pesos; el contexto de 128k incrementa notablemente el consumo de memoria KV.
- GPU recomendadas: A100 (40/80 GB) o H100 para servir a 128k de contexto con concurrencia; RTX 4090 (24 GB) para uso individual con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 12-16 GB con contexto limitado o cuantizacion, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: vLLM (utilizado en la evaluacion oficial con bfloat16 a 128k), Transformers, y otras herramientas compatibles con safetensors; la model card remite a la tarjeta de Domyn Edge SFT para el entorno recomendado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Domyn Edge Teacher IF Delooped | 3,9B | 128k | Apache 2.0 | Version con FTPO; reduce bucles del 9,4% al 1,1% en prompts generales |
| Domyn Edge Teacher IF | 3,9B | 128k | Apache 2.0 | Modelo padre; misma arquitectura, mayor tasa de bucles |
| Domyn Edge SFT | no disponible | no disponible | no disponible | Referenciado como modelo con el mismo modo de carga y servicio |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada, por lo que no se incluye comparacion de rendimiento con alternativas externas.

## Limitaciones y advertencias

- Es un "teacher", no un asistente: esta disenado como modelo de dominio para destilacion on-policy multi-teacher y se libera para investigacion y reproducibilidad, no como asistente de proposito general.
- Los bucles se reducen, no se eliminan: en prompts dificiles el modelo puede seguir repitiendo o razonar hasta el limite de generacion; se recomienda limitar la longitud de generacion. En el conjunto de estres con thinking on a temperatura 0,6, cerca del 53% de las respuestas alcanzan el limite de 32k tokens.
- El trabajo de seguridad esta incompleto: no se realizo tuning de seguridad dedicado ni red teaming sobre este modelo.
- Riesgo de alucinacion: no se documentan medidas especificas de mitigacion en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de idioma: aunque soporta 13 idiomas, los benchmarks publicados solo cubren un subconjunto (matematicas multilingues en de, en, es, fr, ru); el rendimiento en el resto no esta medido.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo de investigacion sin tuning de seguridad, su uso en produccion orientada a usuarios finales requiere evaluacion propia.
- Los resultados de benchmarks no son directamente comparables con las tablas de la model card del modelo padre, que se generaron con un setup de evaluacion distinto.

## Enlaces

- Hugging Face: https://huggingface.co/domyn/Domyn-Edge-Teacher-IF-delooped
- Modelo base: https://huggingface.co/domyn/Domyn-Edge-Teacher-IF
- Domyn Edge SFT (instrucciones de uso y entorno): https://huggingface.co/domyn/Domyn-Edge-SFT#how-to-use
- Logo Domyn (recurso de la model card): https://cdn.prod.website-files.com/682dcb35e7fd7a313cae803a/6835ca86622d317630fa3861_domyn-logo-primary.svg
