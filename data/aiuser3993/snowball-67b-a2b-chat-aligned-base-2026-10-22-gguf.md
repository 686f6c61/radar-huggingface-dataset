# aiuser3993/Snowball-67B-A2B-Chat-Aligned-Base-2026.10.22-GGUF

## Resumen

Snowball 67B-A2B Chat-Aligned Base (2026.10.22) es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 67.000 millones de parametros totales y aproximadamente 2.000 millones activos por token, desarrollado por open-athena. Se trata del modelo base preentrenado Snowball tras un ajuste supervisado (SFT) de tres etapas que le ensena un formato de chat, de razonamiento y de llamadas a herramientas. No es un asistente finalizado: carece de ajuste de preferencias y de seguridad, y el autor lo describe explicitamente como un artefacto de investigacion.

El modelo se construyo para un experimento de Marin sobre como la destilacion on-policy (OPD) y el ajuste fino interfieren entre tareas en arquitecturas MoE. El experimento aplica la misma receta de SFT a cuatro arquitecturas MoE distintas, de modo que los metodos posteriores partan de bases comparables capaces de mantener una conversacion. La version publicada aqui es un export en GGUF del paso final de la tercera etapa.

La relevancia actual reside en su contexto declarado de 262.144 posiciones en `config.json` (aunque el tokenizer limita a 131.072 y la evaluacion se hizo a 131.072), su naturaleza MoE de activacion dispersa y su enfasis en el formato de agente de terminal. La arquitectura propietaria `grug_moe` implica que no funciona con llama.cpp estandar, lo que condiciona su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GrugMoeForCausalLM` (`grug_moe`), MoE con 26 capas, 256 expertos enrutados (top-4) mas 1 compartido, atencion GQA con ventana deslizante (2.048) y global |
| Parametros totales | 67.078.882.816 (67B) |
| Parametros activos | Aproximadamente 2B por token |
| Longitud de contexto | 262.144 posiciones en `config.json`; el tokenizer limita a 131.072; evaluacion a 131.072 |
| Tipos de cuantizacion | GGUF (repo de 30,7 GB); el modelo original en bf16 ocupa 134 GB en 39 shards safetensors |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (esta version); safetensors bf16 en el modelo original |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE denominado `GrugMoeForCausalLM`, con 26 capas, 256 expertos enrutados con enrutamiento top-4 mas un experto compartido, y atencion grouped-query con combinacion de ventana deslizante de 2.048 tokens y atencion global. El tokenizer es el vocabulario de Llama 3 con 128.256 tokens. El modelo emplea aproximadamente 2B parametros activos por token sobre un total de 67B, lo que reduce el coste computacional por token a costa de una huella de memoria completa elevada.

El entrenamiento consistio en tres etapas de SFT, cada una de una epoca sobre secuencias empaquetadas de 32.768 tokens, partiendo cada etapa de los pesos de la anterior con optimizador nuevo. Se uso Adam (beta 0,9/0,95, epsilon 1e-8), tasa de aprendizaje 5e-6 con decaimiento coseno y sin warmup, weight decay 0, clipping de gradiente a 1,0 y 64 secuencias por paso, sobre 64 H100 con Levanter. Las etapas fueron: chat (0,54B tokens sobre wildchat50m-rewild-sft-385700), razonamiento (1,31B tokens sobre llama-nemotron-science-reasoning-on-canonical-think-full) y agente de terminal (2,50B tokens sobre Nemotron-Terminal-Corpus). Las conversaciones de mas de 32.768 tokens se descartaron. No hubo RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de chat definido por plantilla (`<|start_header_id|>` / `<|eot_id|>`).
- Razonamiento con bloque de pensamiento delimitado por etiquetas think, que el propio modelo decide activar o no.
- Llamadas a herramientas en texto plano con la sintaxis `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` y respuestas en `<tool_response>`.
- Uso como agente de terminal, gracias a la etapa de SFT sobre Nemotron-Terminal-Corpus.
- Razonamiento cientifico y de tipo matematico, derivado de la etapa sobre el corpus Nemotron de ciencia.
- Capacidades multilingues: no disponibles (el autor no las documenta).
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Investigacion en post-entrenamiento: sirve como base chat-capable comparable para experimentos de destilacion on-policy y ajuste fino en MoE, que es precisamente el proposito declarado del modelo.
- Agente de terminal automatizado: la tercera etapa de SFT sobre Nemotron-Terminal-Corpus lo orienta a tareas de linea de comandos, con llamadas a herramientas en texto plano que un orquestador puede parsear.
- Prototipado de asistentes con tool calling: el formato `<tool_call>` permite integrarlo en pipelines propios siempre que las herramientas se describan en el mensaje de sistema, ya que la plantilla no renderiza el campo `tools`.
- Razonamiento cientifico asistido: la etapa sobre el corpus de ciencia y razonamiento lo hace adecuado para tareas de analisis y explicacion tecnica en fase de investigacion.
- Generacion de conversaciones sinteticas: util para producir datos de dialogo multi-turno en experimentos de destilacion.
- Evaluacion comparativa de arquitecturas MoE: al compartir receta de SFT con los modelos hermanos de la misma coleccion, permite aislar el efecto de la arquitectura.
- Base para ajuste fino posterior: al no tener ajuste de preferencias ni de seguridad, es un punto de partida limpio para quien quiera aplicar DPO o RLHF propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se realizaron evaluaciones con la configuracion de decodificacion indicada, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: el modelo original en bf16 ocupa 134 GB, por lo que requiere al menos dos GPU de 80 GB o una configuracion multi-GPU. La version GGUF del repo ocupa 30,7 GB, lo que sugiere cuantizaciones de baja precision que podrian caber en una GPU consumer de 32 GB o en 24 GB con cuantizaciones mas agresivas, aunque el autor no detalla los niveles incluidos.
- GPU recomendadas: H100 (usadas en el entrenamiento con Levanter) o A100 de 80 GB para bf16; RTX 4090 de 24 GB solo con cuantizacion GGUF y posiblemente con offload.
- Cabe en GPU consumer: probablemente en RTX 4090 o GPUs de 32 GB con las cuantizaciones GGUF, sujeto a verificacion por parte del usuario.
- Opciones de despliegue: vLLM es la libreria declarada y soportada. llama.cpp estandar no funciona debido a la arquitectura `grug_moe`. Se recomienda aplicar `generation_config.json` (temperatura 0,6, top_p 0,95, repetition_penalty 1,05, stop en `<|eot_id|>` y `<|end_of_text|>`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- Artefacto de investigacion sin probar ni evaluar adecuadamente segun el propio autor; no se garantiza su seguridad.
- Sin ajuste de preferencias ni de seguridad: no debe usarse como asistente de produccion sin post-entrenamiento adicional.
- Riesgo de alucinacion no cuantificado y sesgos no documentados.
- Idiomas soportados no documentados; el tokenizer es Llama 3, pero no se confirma el rendimiento multilingue.
- La plantilla no renderiza el campo `tools`: las herramientas pasadas por esa via se ignoran silenciosamente y deben describirse en el mensaje de sistema.
- Es necesario usar `skip_special_tokens: false` para conservar las etiquetas think y no perder la frontera entre razonamiento y respuesta.
- Si se tokeniza manualmente una plantilla ya renderizada, hay que pasar `add_special_tokens=False` para evitar un segundo token de inicio.
- El runtime debe detener la generacion en `<|eot_id|>` (128009); `config.json` y `tokenizer_config.json` solo nombran `<|end_of_text|>`, por lo que un runtime que ignore `generation_config.json` necesita el stop explicito.
- No funciona con llama.cpp estandar por la arquitectura `grug_moe`.
- La licencia openmdw-1.1 debe revisarse para uso comercial; la informacion disponible no detalla sus terminos.
- El contexto efectivo esta limitado a 131.072 tokens por el tokenizer, pese a los 262.144 de `config.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiuser3993/Snowball-67B-A2B-Chat-Aligned-Base-2026.10.22-GGUF
- Modelo base: https://huggingface.co/open-athena/Snowball-67B-A2B-Chat-Aligned-Base-2026.10.22
- Modelo preentrenado: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175
- Dataset de chat: https://huggingface.co/datasets/nyu-dice-lab/wildchat50m-rewild-sft-385700
- Dataset de razonamiento: https://huggingface.co/datasets/laion/llama-nemotron-science-reasoning-on-canonical-think-full
- Dataset de terminal: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Repositorio Marin: https://github.com/marin-community/marin
