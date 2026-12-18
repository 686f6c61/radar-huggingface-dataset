# alfredplpl/Meguru-2-6B-A0.1B

## Resumen

Meguru 2 6B A0.1B es un modelo de lenguaje experimental desarrollado por el usuario alfredplpl, orientado a generacion de texto en japones. Combina dos tecnicas poco habituales en modelos de este tamano: un Transformer con bucles internos (looped transformer) y una capa de Mixture-of-Experts (MoE) con 1.280 expertos por bloque y seleccion top-2, ademas de expertos compartidos. El resultado es un modelo de 6.081.488.640 parametros totales con solo unos 0,1B de parametros activos por token (de ahi el sufijo A0.1B), lo que en teoria reduce el coste computacional por token.

El modelo se ha entrenado sobre corpus japoneses (FineWiki y ClimbMix-Ja, unos 6.255 millones de tokens en la segunda epoca) y posteriormente se ha sometido a un SFT mixto con 362.091 ejemplos y 92,6 millones de tokens de entrenamiento. El contexto maximo es de 4.096 tokens y el vocabulario de 16.384 tokens. Su relevancia actual es principalmente como pieza de investigacion abierta sobre arquitecturas hibridas looped-MoE en modelos pequenos, con licencia MIT y pesos en BF16 safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles internos (looped transformer) y Mixture-of-Experts |
| Parametros totales | 6.081.488.640 (aproximadamente 6,08B) |
| Parametros activos | 0,1B (top-2 sobre 1.280 expertos por bloque, mas expertos compartidos) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (el repo solo distribuye BF16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | BF16 safetensors, archivo unico `model.safetensors` de aproximadamente 12,16 GB |

Datos adicionales de arquitectura: dimension oculta 768, atencion con 12 cabezas Q y 4 cabezas KV (GQA), 2 bloques nucleo compartidos, 4 iteraciones del nucleo en inferencia, vocabulario de 16.384 tokens.

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles: dos bloques nucleo compartidos que se aplican de forma iterativa (4 iteraciones en inferencia) antes de producir la salida, combinados con una capa MoE de gran granularidad (1.280 expertos por bloque con seleccion top-2 y expertos compartidos). La dimension oculta es de 768 y la atencion usa GQA con 12 cabezas Q y 4 KV. Esta combinacion busca aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros, y reducir el coste por token mediante la activacion dispersa del MoE.

El preentrenamiento se realizo en una segunda epoca sobre FineWiki y ClimbMix-Ja, con aproximadamente 3.128 millones de tokens de cada fuente y un total de 6.255.428.860 tokens; la loss de validacion al final fue 2,1271. Despues se aplico un SFT mixto sobre 362.091 ejemplos y 92.638.997 tokens de entrenamiento, combinando `llm-jp/magpie-sft-v1.0`, `llm-jp/AnswerCarefully` v3.0 y v2.2, `kanhatakeyama/AutoMultiTurnByCalm3-22B` y `alfredplpl/japanese-magpie-sft-100k`. En los ejemplos multiturno se aporta el historial previo y la loss se calcula solo sobre la respuesta del asistente. El checkpoint distribuido corresponde al step 18.304 del SFT, con loss de validacion 1,6923. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en japones, con plantilla de chat (`apply_chat_template`).
- Dialogo multiturno: el SFT incluye ejemplos con historial previo y entrenamiento centrado en la respuesta del asistente.
- Razonamiento basico y respuesta a preguntas de opcion multiple (evaluado en JCommonsenseQA y JamC-QA).
- Capacidad de seguir instrucciones moderada, derivada del SFT mixto con datasets de instrucciones y seguridad.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documenta modo thinking, vision, audio ni otras modalidades.
- Capacidades multilingues limitadas al japones: no hay evidencia de rendimiento en otros idiomas.

## Casos de uso

- Prototipado de investigacion en arquitecturas looped-MoE: el modelo sirve como referencia reproducible (pesos, manifest de datos y receta de SFT publicados) para estudiar el efecto de los bucles y la dispersion MoE en modelos de ~6B con ~0,1B activos.
- Experimentos academicos de eficiencia: al tener solo 0,1B de parametros activos por token, es adecuado para medir latencia y throughput de arquitecturas dispersas frente a transformers densos de tamano equivalente.
- Generacion de texto en japones en entornos de baja concurrencia: puede emplearse para completar o redactar texto breve en japones en entornos de desarrollo, siempre con revision humana por sus tasas de acierto bajas.
- Evaluacion comparativa de tokenizadores japoneses: su vocabulario de 16.384 tokens permite analizar el impacto de un vocabulario pequeno en la calidad y la longitud de las secuencias en japones.
- Base para fine-tuning posterior en dominios japoneses concretos: la licencia MIT y el formato safetensors estandar facilitan adaptar el modelo con LoRA o SFT completo a tareas especificas, partiendo de un checkpoint ya ajustado a dialogos.
- Banco de pruebas de seguridad y robustez: los datasets de seguridad incluidos en el SFT (AnswerCarefully) permiten estudiar el comportamiento del modelo ante preguntas sensibles, aunque el propio autor advierte de que no garantiza seguridad.
- Demostraciones docentes de despliegue en CPU: el ejemplo oficial carga el modelo en FP32 y lo ejecuta en CPU, util para ensenar el flujo completo de transformers con codigo personalizado (`trust_remote_code=True`).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| JGLUE JCommonsenseQA (validacion) | 315/1.119 (28,15%) | Evaluacion 0-shot propia por verosimilitud de opciones + EOS; no comparable con el leaderboard oficial |
| JamC-QA v1.0 (test) | 402/2.309 (25,13%) | Evaluacion parcial: solo 1.600 de 2.309 preguntas respondidas, no es la puntuacion oficial completa |
| Loss de validacion (preentrenamiento, epoca 2) | 2,1271 | Sobre FineWiki + ClimbMix-Ja |
| Loss de validacion (SFT, step 18.304) | 1,6923 | Sobre el conjunto mixto de SFT |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni MT-Bench en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 12,2 GB solo para pesos, mas overhead de activaciones y del MoE (los 1.280 expertos por bloque pueden requerir memoria adicional segun la implementacion).
- En FP32 (como en el ejemplo oficial): aproximadamente 24 GB de memoria, ejecutable en CPU.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano de pesos, encaja en GPUs con 16-24 GB (RTX 4090, A10, L4) en BF16, y en A100/H100 con holgura.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB en BF16 (por ejemplo RTX 4080/4090); en GPUs de 8-12 GB requeriria cuantizacion, que no esta publicada.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la unica via documentada. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, y la implementacion no usa KV cache, lo que complica su integracion en servidores de inferencia estandar.
- Latencia y throughput: no disponibles. El autor advierte de que la generacion en CPU puede ser lenta por el numero de iteraciones del nucleo y el tamano de los expertos MoE; la velocidad depende de la CPU y de las versiones de PyTorch/Transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Meguru 2 6B A0.1B | 6,08B totales / 0,1B activos | 4.096 | Japones | MIT | Looped transformer + MoE, SFT mixto, sin benchmarks estandar |
| Modelos densos japoneses de ~6-7B (categoria generica) | ~6-7B | variable | Japones/ingles | variable | No se dispone de datos concretos en la informacion proporcionada para una comparacion numerica |
| MoE abiertos de ~6-7B con ~1B activos (categoria generica) | ~6-7B / ~1B activos | variable | multilingue | variable | No se dispone de datos concretos en la informacion proporcionada |

No hay comparativas detalladas con modelos concretos en la informacion disponible. La comparacion cuantitativa queda pendiente de evaluaciones estandar (JGLUE completo, MT-Bench, etc.) que el autor no ha publicado.

## Limitaciones y advertencias

- Rendimiento bajo en tareas de conocimiento: 28,15% en JCommonsenseQA y 25,13% en JamC-QA (parcial), lejos de modelos japoneses consolidados.
- Riesgo alto de alucinacion y de errores factuales; el autor lo advierte explicitamente.
- Tendencia a respuestas repetitivas y a respuestas inadecuadas a instrucciones.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo japones: no hay garantia de calidad en castellano ni en otros idiomas.
- Sin evaluaciones de seguridad completas; el propio autor recomienda validacion adicional antes de usos sensibles.
- La implementacion requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- No usa KV cache en la implementacion de transformers, lo que penaliza la latencia en generaciones largas y complica el despliegue en servidores de inferencia.
- Los pesos distribuidos estan redondeados a BF16; convertir a FP32 no recupera los bits perdidos respecto al checkpoint original.
- La licencia MIT cubre pesos y codigo, pero los datasets de entrenamiento tienen sus propias licencias y condiciones de uso.
- El modelo es experimental y no esta pensado para produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/alfredplpl/Meguru-2-6B-A0.1B
- Repositorio de pesos y codigo (mismo enlace de Hugging Face): https://huggingface.co/alfredplpl/Meguru-2-6B-A0.1B/tree/main
- Dataset SFT propio citado en la model card: https://huggingface.co/datasets/alfredplpl/japanese-magpie-sft-100k
- Dataset SFT citado: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset de seguridad citado: https://huggingface.co/datasets/llm-jp/AnswerCarefully
- Dataset multiturno citado: https://huggingface.co/datasets/kanhatakeyama/AutoMultiTurnByCalm3-22B
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
