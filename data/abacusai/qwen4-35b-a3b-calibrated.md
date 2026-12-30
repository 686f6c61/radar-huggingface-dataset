# abacusai/Qwen4-35B-A3B-calibrated

## Resumen
Qwen4-35B-A3B-calibrated es una variante calibrada de Qwen/Qwen4-35B-A3B, publicada por Abacus.AI el 22 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y alrededor de 3.000 millones activos, con arquitectura orientada a razonamiento, herramientas, vision y contexto largo. La version calibrada mantiene exactamente la misma arquitectura y tokenizer, pero modifica 80 tensores de las capas decoder.

La innovacion principal es DIAL (Dynamic Inference-Time Activation Levels), un conjunto de niveles de activacion de 21 MB, ya fusionado en los pesos. Su objetivo es reducir la tasa de alucinacion sin degradar la precision: en 300 preguntas publicas de AA-Omniscience, el indice de omnisciencia pasa de 2,2 a 8,0 a temperatura 1,0, mientras la tasa de alucinacion baja del 20,3% al 15,0% y la precision se mantiene en torno al 20%.

Es relevante porque ofrece un modelo MoE de nivel 35B convertido en bf16 de 113,7 GB, con variantes GGUF cuantizadas desde IQ4_XS hasta Q8_0, y porque permite desplegar un asistente con menor propension a inventar respuestas mediante una modificacion de pesos, sin adaptadores ni prompts adicionales. El repositorio tiene 73 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4, transformer decoder con expertos y MTP |
| Parametros totales | 56.823.261.843 segun metadatos del Hub; 35B segun la model card (base Qwen4-35B-A3B) |
| Parametros activos | 3B, segun la model card |
| Longitud de contexto | 65.536 tokens en el ejemplo de vLLM; 32.768 en los ejemplos GGUF |
| Tipos de cuantizacion | BF16, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; pesos no cuantizados en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF para llama.cpp, Ollama y LM Studio |

## Arquitectura y entrenamiento
El modelo es una version modificada de Qwen/Qwen4-35B-A3B. Segun la model card, conserva la arquitectura MoE completa del base: 40 capas decoder, expertos enrutados, un shared expert y un cabezal de prediccion multitoken (MTP) disponible como modelo borrador para decodificacion especulativa. La configuracion, tokenizer, chat template, procesador y codigo se mantienen identicos al base, por lo que requiere `--trust-remote-code` en los runners que no reconocen el formato nativo.

El ajuste de calibracion DIAL modifica los pesos `experts.down_proj` y `shared_expert.down_proj` en las 40 capas decoder, en total 80 tensores rescalados. Todos los demas tensores son identicos a los del base en la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`. No se indica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La model card tampoco detalla si DIAL se obtiene mediante optimizacion de niveles de activacion, aprendizaje supervisado o una combinacion de tecnicas; solo indica que es un archivo de 21 MB que cambia el comportamiento sin fine-tune ni adaptador.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento activado o desactivado mediante `enable_thinking`.
- Control de esfuerzo de razonamiento con `reasoning_effort`; los resultados publicados usan `xhigh`.
- Capacidades de vision, con proyecto multimodal separado en GGUF (`mmproj-Qwen4-35B-A3B-calibrated-F16.gguf`).
- Decodificacion acelerada mediante un cabezal MTP como modelo borrador en llama.cpp.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible de forma explicita en la model card.
- Modo sin razonamiento visible para aplicaciones que requieren respuestas directas.

## Casos de uso
- Atencion al cliente con contexto largo: el modelo puede mantener conversaciones de varios turnos dentro de una ventana de hasta 65.536 tokens en vLLM o 32.768 en llama.cpp, lo que permite incluir historial, politicas y documentos de referencia.
- Asistentes de conocimiento con menor riesgo de invencion: la calibracion DIAL reduce la tasa de alucinacion del 20,3% al 15,0% en el conjunto evaluado, un caso adecuado para consultas donde es preferible responder que no se sabe antes que inventar.
- Generacion de codigo asistida con razonamiento extenso: el modo `reasoning_effort: xhigh` permite tareas de programacion complejas, aunque la model card no publica benchmarks especificos de codigo.
- Analisis de imagenes y documentos escaneados: con el proyecto `mmproj` en F16 puede utilizarse en llama.cpp para tareas de vision general, sujeto a la evaluacion del usuario.
- Despliegue local con cuantizacion Q4_K_M: requiere aproximadamente 21,8 GiB de VRAM con 32K de contexto, por lo que puede ejecutarse en GPUs de consumo de gama alta y en entornos con una sola GPU profesional.
- Evaluacion y comparacion de calibracion en produccion: Abacus.AI publica el base y el calibrado en el mismo nivel de cuantizacion para comparar el comportamiento en tareas de QA y deteccion de incertidumbre.
- Servicio de API compatible con OpenAI: el ejemplo con vLLM expone un endpoint `/v1` utilizable por clientes existentes sin cambios de integracion.

## Benchmarks y rendimiento

Resultados publicados por el autor en 300 preguntas publicas de AA-Omniscience, con razonamiento `xhigh` y dos ejecuciones por pregunta:

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Indice de omnisciencia, temperatura 1,0 | 2,2 | 8,0 | +5,8 |
| Tasa de alucinacion, temperatura 1,0 | 20,3% | 15,0% | -5,3 puntos |
| Precision, temperatura 1,0 | 18,7% | 20,0% | se mantiene |
| Indice de omnisciencia, temperatura 0,6 | -0,3 | 5,0 | +5,3 |
| Tasa de alucinacion, temperatura 0,6 | 22,6% | 15,9% | -6,8 puntos |

La model card advierte que estos resultados son ejecuciones propias de Abacus.AI y no una entrada verificada en el tablero de Artificial Analysis. No se publican resultados de MMLU, HumanEval, GSM8K ni de otras pruebas en la informacion disponible.

## Requisitos de hardware
- Pesos BF16: 113,7 GB, lo que exige como minimo 128 GB de memoria agregada; se recomienda usar vLLM sobre dos o mas A100/H100 de 80 GB o un nodo H200.
- GGUF IQ4_XS: 31,02 GB de archivo y 19,5 GiB de VRAM con 32K de contexto.
- GGUF Q4_K_M: 36,01 GB de archivo y 21,8 GiB de VRAM con 32K de contexto.
- GGUF Q5_K_M: 40,84 GB de archivo y 25,0 GiB de VRAM con 32K de contexto.
- GGUF Q6_K: 51,01 GB de archivo y 28,5 GiB de VRAM con 32K de contexto.
- GGUF Q8_0: 59,40 GB de archivo y 36,2 GiB de VRAM con 32K de contexto.
- Extras: `mmproj` F16 de 0,90 GB para vision; cabezales MTP de 1,29 GB (Q4_K_M) y 2,02 GB (Q8_0); matriz de importancia `imatrix.gguf` de 0,39 GB.
- En GPU de consumo: las variantes cuantizadas caben en placas de 24 GB como la RTX 4090 o de 32 GB como la RTX 5090, sujeto al contexto y a los extras; Q4_K_M con 32K de contexto ocupa 21,8 GiB.
- Opciones de despliegue: vLLM con imagen nightly indicada por el autor, llama.cpp con `llama-server`, Ollama y LM Studio mediante GGUF. La model card no menciona TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, salvo que el cabezal MTP permite acelerar la decodificacion pasandolo con `-md`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---:|---:|---|---|---|
| Qwen4-35B-A3B-calibrated | Aproximadamente 35B / 3B segun model card; 56.823.261.843 en metadatos | 65.536 en vLLM | Apache 2.0 | Hugging Face: abacusai | AA-Omniscience 8,0; alucinacion 15,0% |
| Qwen/Qwen4-35B-A3B | Misma arquitectura y tamano | No disponible en la informacion | Apache 2.0 | Hugging Face: Qwen | AA-Omniscience 2,2; alucinacion 20,3% |
| Otros modelos abiertos de 40B o menos en el tablero de Artificial Analysis | No disponible | No disponible | No disponible | No disponible | No disponible; la model card afirma que Qwen4-35B-A3B tenia el mejor indice de omnisciencia de su categoria el 23 de diciembre de 2026 |

La comparativa mas directa es con el propio modelo base, ya que el calibrado solo altera 80 tensores y conserva todas las demas caracteristicas. No se dispone de datos suficientes para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias
- La tasa de alucinacion sigue siendo del 15,0% en el benchmark publicado; no es un modelo libre de errores.
- La evaluacion se limita a 300 preguntas de un unico benchmark y fue realizada por el autor, sin verificacion independiente ni entrada en el tablero de Artificial Analysis.
- El modo `reasoning_effort: xhigh` usado en los resultados puede aumentar latencia, consumo de tokens y coste operativo.
- No se dispone de informacion sobre idiomas soportados; no se puede asumir comportamiento multilingue sin evaluacion previa.
- La model card afirma que el modelo base tenia el mejor indice de omnisciencia en modelos abiertos de 40B o menos, pero no se proporcionan las fuentes completas de esa afirmacion.
- La licencia Apache 2.0 obliga a conservar avisos y a documentar los archivos modificados; Abacus.AI no cuenta con respaldo ni endoso de Alibaba ni del equipo Qwen.
- El tokenizer y el procesador requieren `--trust-remote-code`; en entornos con politicas estrictas de ejecucion de codigo remoto debe revisarse antes de desplegar.
- Existe una discrepancia entre los parametros indicados en la model card (35B) y los metadatos del Hub (56.823.261.843), que debe verificarse antes de dimensionar infraestructura.
- No se documentan sesgos conocidos, riesgo de alucinacion fuera del benchmark ni comportamiento en dominios especializados.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/abacusai/Qwen4-35B-A3B-calibrated
- GGUF calibrado: https://huggingface.co/abacusai/Qwen4-35B-A3B-calibrated-GGUF
- GGUF del base para comparacion: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Organizacion Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Sitio de Abacus.AI: https://abacus.ai
- Modelo base: no se proporciona URL directa en la informacion disponible; identificado como Qwen/Qwen4-35B-A3B
