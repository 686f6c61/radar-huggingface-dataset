# abacusai/Smaug-Qwen4-35B-A3B-Faithful

## Resumen

Smaug-Qwen4-35B-A3B-Faithful es una variante modificada de `Qwen/Qwen4-35B-A3B` desarrollada por Abacus.AI, orientada a la generacion de resumenes fieles al documento fuente. La modificacion consiste en la aplicacion de un DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion de 21 MB que se ha fusionado directamente en los pesos, por lo que no requiere cargar adaptadores ni cambiar el prompt de sistema. El efecto perseguido es reducir la tasa de alucinacion en tareas de resumen sin degradar capacidades generales.

El modelo mantiene la arquitectura MoE de Qwen4: 56.823.261.843 parametros totales segun los metadatos del Hub, con 35B en el nombre comercial y 3B activos por token, en bf16 (113,7 GB de pesos). La relevancia actual radica en que la tasa de alucinacion medida con HHEM-2.1-Open sobre el conjunto publico de Vectara baja del 5,49% al 0,60%, y la tasa de resumenes con errores reales segun dos jueces independientes cae del 29,8% al 5,3% y del 19,0% al 4,9%, sin cambios medibles en MMLU-Pro, TriviaQA ni IFEval.

Se distribuye bajo licencia Apache 2.0, la misma del modelo base, e incluye builds GGUF en un repositorio separado, con cuantizaciones desde IQ4_XS (31,02 GB) hasta Q8_0 (59,40 GB), proyector multimodal y cabezas de prediccion multi-token como draft para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`), 40 capas decodificadoras |
| Parametros totales | 56.823.261.843 (metadatos Hub; 35B en denominacion del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible (en los ejemplos de despliegue se usa `-c 32768` y se citan datos de memoria a 32K de contexto) |
| Tipos de cuantizacion | bf16 (repositorio principal); GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MTP draft en Q4_K_M y Q8_0; proyector en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo es un Qwen4 MoE de 40 capas con mezcla de expertos y una cabeza de prediccion multi-token (MTP) disponible como draft para decodificacion especulativa. No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni etapas de RLHF o DPO del modelo base en la informacion proporcionada.

La modificacion respecto al base es determinista y trazable: en las 40 capas decodificadoras se han reescalado los pesos `experts.down_proj` y `shared_expert.down_proj` (80 tensores en total), correspondientes a los niveles de activacion del DIAL. El resto de tensores son identicos al base en la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`, y el tokenizer, chat template, processor, configuracion y ficheros de codigo no se han modificado. El modelo base piensa por defecto; el DIAL se ha medido unicamente con el modo thinking desactivado (`enable_thinking: False`), que es la configuracion que produjo las cifras publicadas.

## Capacidades

- Generacion de resumenes de documentos con restriccion de fidelidad: sin hechos externos ni numeros, nombres o causas inventados.
- Razonamiento general y respuesta a preguntas, sin cambios medibles en MMLU-Pro y TriviaQA segun el autor.
- Seguimiento de instrucciones evaluado con IFEval, sin cambios medibles.
- Modo thinking herencia del base, que aqui debe desactivarse mediante `chat_template_kwargs` con `enable_thinking: False`; las metricas publicadas corresponden a esa configuracion.
- Capacidad multimodal heredada del base: el repositorio GGUF incluye un proyector `mmproj` en F16 que se activa con `--mmproj`.
- Decodificacion especulativa mediante ficheros `mtp-` (cabeza de prediccion multi-token) que se pasan con `-md`.
- Integracion con servidor OpenAI-compatible (vLLM con `--reasoning-parser qwen4`) y con llama.cpp, Ollama y LM Studio mediante GGUF.
- Capacidades de tool calling y agentes: no documentadas en la informacion disponible.

## Casos de uso

- Resumen de informes financieros o legales con exigencia de no inventar cifras: el modelo esta ajustado por diseno para mantener el resumen anclado al documento, con tasa HHEM de 0,60% frente al 5,49% del base, lo que reduce la revision humana necesaria en documentos de compliance.
- Generacion de actas y sintesis de reuniones a partir de transcripciones largas: el DIAL penaliza la introduccion de causas y nombres no presentes en la fuente, y el despliegue admite contextos de 32K en los ejemplos del autor.
- RAG productivo con post-procesado: el uso recomendado es pasar al modelo solo el pasaje recuperado y pedir un resumen del mismo; la reduction de alucinacion evita que el sistema de QA cite datos que no estaban en los fragmentos recuperados.
- Kloscos de atencion automatizada sobre documentacion de producto: al no requerir prompt de sistema ni adaptador extra, se despliega exactamente igual que el base, con el mismo chat template y tokenizer.
- Pipeline de resumen por lotes en CPU/GPU mixto: las cuantizaciones GGUF (IQ4_XS de 31,02 GB, Q4_K_M de 36,01 GB) permiten servir el modelo con llama-server u Ollama donde no cabe un bf16 de 113,7 GB.
- Evaluacion comparativa de fidelidad en investigacion: el autor publica el base sin modificar al mismo nivel de cuantizacion (`abacusai/Qwen4-35B-A3B-GGUF`), lo que permite un A/B controlado sobre exactamente los mismos prompts y cuantizacion.
- Resumen multimodal de documentos con imagenes: mediante el proyector `mmproj-...-F16.gguf` y `--mmproj`, siempre que se verifique empiricamente la fidelidad en ese modo, ya que las metricas publicadas son de texto.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre los 1.006 documentos publicos de Vectara, prompt actual de Vectara, decodificacion greedy y thinking desactivado.

| Metrica | Base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Tasa de alucinacion HHEM-2.1-Open (menor es mejor) | 5,49% | 0,60% | -4,90 puntos |
| Resumenes con error real, juez 1 (menor es mejor) | 29,8% | 5,3% | -24,6 puntos |
| Resumenes con error real, juez 2 (menor es mejor) | 19,0% | 4,9% | -14,1 puntos |
| Tasa HHEM en 500 articulos largos propios (menor es mejor) | 4,24% | 0,22% | -4,02 puntos |
| Tasa de respuesta (answer rate) | 99,5% | 100% | +0,5 puntos |

Resumenes marcados: 55 en el base frente a 6 en esta variante. El autor declara que no hay cambios medibles en MMLU-Pro, TriviaQA ni IFEval, pero no publica cifras concretas de esas evaluaciones en la informacion disponible. Todos los resultados son ejecuciones propias del autor, no entradas de leaderboard, y la tasa HHEM se calcula con umbral 0,5.

## Requisitos de hardware

- Pesos bf16: 113,7 GB de repositorio; el despliegue requiere GPUs con memoria suficiente para el conjunto completo de expertos o sharding multi-GPU.
- Memoria GPU estimada segun el autor, a 32K de contexto, para las cuantizaciones GGUF: IQ4_XS 19,5 GiB; Q4_K_M 21,8 GiB; Q5_K_M 25,0 GiB; Q6_K 28,5 GiB; Q8_0 36,2 GiB.
- GPUs recomendadas: no disponibles como recomendacion explicita del autor. Para bf16 se necesitan accelerators tipo A100 80 GB o H100 en configuracion multi-GPU; las cuantizaciones Q4_K_M y superiores caben en GPUs consumer de 24 GB solo en el caso de Q4_K_M (21,8 GiB a 32K), con margen ajustado.
- Opciones de despliegue documentadas: vLLM (`vllm/vllm-openai:qwen4`, `--dtype bfloat16`, `--trust-remote-code`, `--reasoning-parser qwen4`), llama.cpp (`llama-server -hf ...:Q4_K_M --jinja -c 32768`), Ollama (`ollama run hf.co/...:Q4_K_M`) y LM Studio mediante GGUF.
- Decodificacion especulativa: usar `mtp-...-Q4_K_M.gguf` (1,29 GB) o `mtp-...-Q8_0.gguf` (2,02 GB) como draft con `-md`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia de despliegue: el tokenizer es codigo personalizado, por lo que se requiere `--trust-remote-code`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Fidelidad de resumen | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| Smaug-Qwen4-35B-A3B-Faithful | 56,8B (35B nominal) | 3B | No disponible | HHEM 0,60%; errores reales 5,3% / 4,9% | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 56,8B (35B nominal) | 3B | No disponible | HHEM 5,49%; errores reales 29,8% / 19,0% | Apache 2.0 | Hugging Face |
| abacusai/Qwen4-35B-A3B-GGUF (base cuantizado) | 56,8B (35B nominal) | 3B | No disponible | No documentada en la informacion disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de fidelidad para otras familias de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion residual: la tasa HHEM es 0,60%, no cero; 6 de los 1.006 resumenes quedaron marcados en la evaluacion del autor, y los jueces independientes detectaron errores reales en el 4,9-5,3% de los casos.
- El DIAL solo se ha medido con el modo thinking desactivado; no hay datos publicados de comportamiento con thinking activado ni en modo multimodal con el proyector.
- Descripciones de resultados: el autor declara no haber medido cambios en MMLU-Pro, TriviaQA ni IFEval, pero no publica las cifras, de modo que las afirmaciones de "sin degradacion medible" no son verificables con numeros en la informacion disponible.
- El modelo base piensa por defecto, por lo que en produccion es obligatorio forzar `enable_thinking: False` para reproducir las metricas publicadas.
- Licencia Apache 2.0 con aviso de modificacion (seccion 4b): el modelo es una version modificada de `Qwen/Qwen4-35B-A3B` y no esta avalado por Alibaba ni por el equipo de Qwen; los avisos estan en los ficheros `LICENSE` y `NOTICE`.
- Requiere `--trust-remote-code` por el tokenizer de codigo personalizado; conviene auditar los ficheros de codigo antes de desplegar en entornos sensibles.
- Idiomas soportados: no disponibles, por lo que la calidad multilingue no esta verificada en la informacion proporcionada.
- Longitud de contexto maxima: no disponible como especificacion; los ejemplos de despliegue usan 32K y los datos de memoria se dan a 32K.
- Todos los benchmarks son ejecuciones propias del autor, no verificaciones independientes ni entradas de leaderboard.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful
- GGUF de esta variante: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-GGUF
- GGUF del modelo base sin modificar: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion del autor: https://huggingface.co/abacusai
- Web del autor: https://abacus.ai
