# Henil1/gpt-oss-20b-medical-hindi-english-v1

## Resumen

gpt-oss-20b-medical-hindi-english-v1 es un ajuste fino mediante LoRA del modelo openai/gpt-oss-20b, un transformer de arquitectura Mixture-of-Experts (MoE) con 20.914.757.184 parametros totales y aproximadamente 3.600 millones activos por token. Lo desarrolla el usuario Henil1 y su objetivo es responder preguntas medicas de opcion multiple en hindi e ingles, partiendo del dataset MedMCQA y de una version traducida y adaptada al hindi (MedMCQA-Indic). El modelo base gpt-oss-20b es de OpenAI y se distribuye bajo licencia Apache 2.0.

La relevancia de este ajuste es acotada pero concreta: demuestra que es posible especializar un MoE de 21B en una tarea medica bilingue con recursos muy limitados (dos Tesla T4 en la capa gratuita de Kaggle) usando Unsloth. El autor publica el adaptador LoRA (rango 8, alpha 16, 92.454.912 parametros), los pesos fusionados en float16 y un GGUF Q8_0 en un repositorio aparte, lo que facilita su evaluacion con llama.cpp.

El modelo esta explicitamente marcado como material de investigacion y educacion, no como dispositivo medico. En la propia model card el autor advierte que falla aproximadamente la mitad de las preguntas en hindi y el 40% en ingles, por lo que su uso clinico esta descartado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (gpt_oss) |
| Parametros totales | 20.914.757.184 (20,9B) |
| Parametros activos | ~3.600 millones por token |
| Longitud de contexto | no disponible (el entrenamiento uso max_seq_length=1024) |
| Tipos de cuantizacion | 4-bit (bnb-4bit via Unsloth), float16 (pesos fusionados), Q8_0 (GGUF) |
| Idiomas soportados | hindi (hi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador y pesos fusionados), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b es un transformer con capas Mixture-of-Experts: 20,9B parametros totales de los que solo unos 3,6B se activan por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Sobre esa base se aplico un ajuste fino LoRA de rango 8 y alpha 16, que anade 92.454.912 parametros entrenables. El entrenamiento se ejecuto integramente en la capa gratuita de Kaggle con dos Tesla T4 y la libreria Unsloth, con una longitud de secuencia maxima de 1024 tokens.

Los datos de entrenamiento proceden de MedMCQA (openlifescienceai/medmcqa) y de una version bilingue hindi-ingles del mismo (Henil1/medmcqa-hindi-english-train-v1), centrada en preguntas de opcion multiple con cuatro alternativas. El formato de entrenamiento incluye una linea de respuesta final ya iniciada ("सही उत्तर:" o "Correct answer:") y el modelo se evalua eligiendo la opcion A, B, C o D con mayor probabilidad en el siguiente token. No se documenta en la informacion disponible el uso de RLHF o DPO, ni el numero exacto de tokens de entrenamiento. El checkpoint del entrenador se conserva en `last-checkpoint/` (paso 500).

## Capacidades

- Generacion de texto y respuesta a preguntas medicas de opcion multiple en hindi e ingles.
- Razonamiento en modo "thinking": la model card menciona que el modelo base soporta razonamiento y que se probo con generacion extendida (512 tokens nuevos), aunque con resultados inconsistentes en hindi.
- Capacidad multilingue limitada a los dos idiomas de entrenamiento (hi, en).
- Formato conversacional con roles system/user, con instrucciones de sistema que fijan el idioma de razonamiento.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Evaluacion academica de ajustes LoRA sobre MoE: el repositorio sirve como referencia reproducible de como especializar gpt-oss-20b con Unsloth en hardware limitado, comparando base y ajustado con el mismo conjunto de preguntas.
- Investigacion en NLP medico bilingue: permite estudiar el comportamiento de un MoE de 21B en hindi frente a ingles en tareas de opcion multiple, con un conjunto de evaluacion publico (MedMCQA-Indic, 400 preguntas por idioma).
- Generacion de material de estudio medico: el modelo puede producir explicaciones y respuestas a preguntas de examenes tipo MedMCQA, siempre con revision humana y sin uso clinico.
- Prototipado de asistentes de formacion medica en hindi: util para demostrar pipelines de preguntas y respuestas en un idioma con poca cobertura en modelos abiertos.
- Benchmarking de cuantizacion: el GGUF Q8_0 permite medir la degradacion de precision entre el adaptador en 4-bit y la version fusionada en 8 bits en llama.cpp.
- Base para nuevos ajustes: al ser un adaptador LoRA pequeno (92M parametros) y con licencia Apache 2.0, se puede reutilizar como punto de partida para otras tareas medicas o idiomas.

## Benchmarks y rendimiento

Resultados de precision en respuesta directa sobre MedMCQA-Indic (test split), 400 preguntas por idioma.

LoRA adapter en Unsloth (base y ajustado en 4-bit, computo en float32, 2x T4):

| Idioma | gpt-oss-20b (base) | Este adaptador | Cambio |
|---|---|---|---|
| Hindi | 45,75% | 50,75% | +5,0 puntos |
| Ingles | 56,25% | 60,25% | +4,0 puntos |

Modelo fusionado como GGUF Q8_0 en llama.cpp (llama-server con CUDA, 2x T4):

| Idioma | gpt-oss-20b (base) GGUF | Este modelo, Q8_0 GGUF | Cambio |
|---|---|---|---|
| Hindi | 49,75% | 51,50% | +1,75 puntos (7 preguntas) |
| Ingles | 56,25% | 58,50% | +2,25 puntos (9 preguntas) |

Notas: una repeticion del adaptador en una sesion nueva de Kaggle dio 50,5% en hindi y 59,5% en ingles. Una prueba pequena con razonamiento completo (20 preguntas por idioma, 512 tokens nuevos) dio en ingles 55% a 75% y en hindi 55% a 35%, con 3 respuestas sin respuesta final parseable; el autor indica que la muestra es demasiado pequena para extraer conclusiones. Las dos tablas usan runtimes y cuantizaciones distintas del modelo base, por lo que solo deben compararse base y ajustado dentro de una misma tabla.

## Requisitos de hardware

- Adaptador LoRA en Unsloth: cabe en 2x Tesla T4 (16 GB cada una) con carga en 4-bit; Unsloth no puede cargar el checkpoint fusionado de gpt-oss en 4-bit en GPUs sin bfloat16 porque los pesos de expertos fusionados desbordarian en float16.
- Pesos fusionados en float16 (11 shards safetensors, repo de 43,7 GB): requieren una GPU con soporte de bfloat16, como A100, L4, L40S o H100. No se han ejecutado en transformers segun la model card.
- GGUF Q8_0 (22,26 GB): pensado para llama.cpp; el autor lo probo con todas las capas en GPU en 2x T4 y atencion flash desactivada.
- Despliegue: Unsloth para el adaptador, llama.cpp (llama-server) para el GGUF. No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MedMCQA-Indic | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-medical-hindi-english-v1 | 20,9B totales / ~3,6B activos | no disponible | 50,75% hi / 60,25% en (adaptador) | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9B totales / ~3,6B activos | no disponible | 45,75% hi / 56,25% en (adaptador) | Apache 2.0 | Hugging Face |
| Alternativas medicas bilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base. No se dispone de datos de otros ajustes medicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor prohibe explicitamente su uso para diagnostico, tratamiento o cualquier decision clinica.
- Precision limitada: falla aproximadamente la mitad de las preguntas en hindi y el 40% en ingles en el benchmark del autor.
- Riesgo de alucinacion alto en contenido medico, especialmente fuera del formato de opcion multiple con el que fue entrenado.
- Solo se evaluo la respuesta directa a preguntas de opcion multiple; no se probaron chat, modo razonamiento ni generaciones largas con el GGUF.
- Cobertura linguistica restringida a hindi e ingles; no se documenta comportamiento en otras lenguas.
- El modo de razonamiento mostro resultados inconsistentes en hindi (caida del 55% al 35% en una muestra de 20 preguntas, con respuestas no parseables).
- Los pesos fusionados en float16 no se han ejecutado en transformers; solo se validaron el adaptador en Unsloth y el GGUF en llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de seguridad del autor y la baja precision desaconsejan cualquier despliegue en produccion clinica.
- El repositorio tiene pocas descargas (336) y cero likes en el momento de la consulta, lo que limita la validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Henil1/gpt-oss-20b-medical-hindi-english-v1
- GGUF Q8_0: https://huggingface.co/Henil1/gpt-oss-20b-medical-hindi-english-v1-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/Henil1/medmcqa-hindi-english-train-v1
- Dataset MedMCQA original: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Dataset de evaluacion MedMCQA-Indic: https://huggingface.co/datasets/ekacare/MedMCQA-Indic
- Unsloth: https://github.com/unslothai/unsloth
