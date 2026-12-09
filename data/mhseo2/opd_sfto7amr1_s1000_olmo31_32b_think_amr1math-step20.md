# mhseo2/opd_sfto7amr1_s1000_olmo31_32b_think_amr1math-step20

## Resumen

El modelo `opd_sfto7amr1_s1000_olmo31_32b_think_amr1math-step20` es un checkpoint de destilacion on-policy (on-policy distillation, OPD) desarrollado por el usuario mhseo2. Parte del modelo base `mhseo2/sft_olmo3base7b_amr1_0528_math_n204800-step1000`, un ajuste fino supervisado (SFT) sobre OLMo 3 de 7B con datos de matematicas de AM-DeepSeek-R1-0528, y lo destila hacia el profesor `allenai/Olmo-3.1-32B-Think`. El resultado es un modelo de 7.298 millones de parametros orientado a razonamiento matematico.

La relevancia de esta ficha radica en que documenta un experimento de destilacion on-policy sobre la familia OLMo 3, una de las apuestas open source mas relevantes del ecosistema (modelos con pesos, datos y recetas publicados por AI2). El checkpoint corresponde al paso 20 de entrenamiento, por lo que debe considerarse un artefacto intermedio de investigacion mas que un modelo listo para produccion.

El modelo conserva el tokenizador y la plantilla de chat del alumno, admite respuestas de hasta 32.768 tokens y esta publicado bajo licencia Apache 2.0. Su interes practico es acotado: sirve como referencia para reproducir recetas de OPD y para estudiar la evolucion del rendimiento en matematicas a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3, derivado de OLMo 3 base 7B) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento usa prompts de 768 tokens y respuestas de hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards) + tokenizer.json, merges.txt, vocab.json, chat_template.jinja |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de OLMo 3 base de 7B, un transformer decoder-only con atencion causal estandar. El modelo no introduce cambios arquitectonicos propios: la innovacion esta en el procedimiento de entrenamiento. Se parte de un SFT sobre OLMo 3 base 7B con 204.800 filas de matematicas de AM-DeepSeek-R1-0528 (checkpoint 1000) y se aplica destilacion on-policy hacia `allenai/Olmo-3.1-32B-Think` (revision `97ade57a9cc5`) durante 20 pasos.

El entrenamiento usa las propias preguntas del conjunto SFT del alumno como prompts. En cada paso se generan 60 prompts con 4 rollouts cada uno, temperatura 1 y respuestas de hasta 32.768 tokens. La perdida es una KL inversa por token entre el alumno y el profesor sobre los rollouts del alumno (aproximacion k1, top-32 del profesor), sin recompensa de tarea. Se usa learning rate constante de 5e-6, AdamW con weight decay 0.01. El entrenamiento se ejecuto en BSC MareNostrum 5 con 2 nodos de 4 H100: alumno con FSDP + vLLM y profesor con vLLM en TP2. El codigo corresponde al arbol `mopdRL` (commit f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4, paquete bsc-olmo-base-opd-2026-10-26).

## Capacidades

- Generacion de texto y razonamiento matematico: el modelo esta especializado en resolver problemas de competicion (AIME, HMMT) mediante cadenas de razonamiento largas.
- Modo think: la plantilla de chat y el nombre del checkpoint indican soporte de razonamiento extendido con etiquetas think, heredado del profesor Olmo-3.1-32B-Think.
- Generacion de codigo y matematicas: no hay evidencia en la informacion disponible de capacidades de codigo mas alla de las heredadas del modelo base; el foco declarado es matematicas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo se entrena con rollouts de hasta 32.768 tokens, lo que permite cadenas de razonamiento largas, pero no hay soporte explicito de agentes.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales: destilacion on-policy como tecnica de entrenamiento; no se documentan vision ni audio.

## Casos de uso

- Investigacion en destilacion on-policy: sirve como checkpoint de referencia (paso 20) para estudiar la curva de aprendizaje de OPD sobre OLMo 3 y comparar con checkpoints posteriores del mismo run.
- Evaluacion de recetas de razonamiento matematico: util para medir el efecto de la KL inversa por token frente a RLHF o DPO en tareas de matematicas con verificador (math_verify).
- Prototipado de tutores de matematicas: con contexto de hasta 32.768 tokens de respuesta, puede generar soluciones paso a paso para problemas de competicion en entornos de bajo riesgo.
- Baseline para comparativas de modelos de 7B: al ser Apache 2.0 y con pesos safetensors, se puede integrar en pipelines de evaluacion junto a otros modelos de tamano similar.
- Generacion de datos sinteticos de razonamiento: sus rollouts pueden usarse como material para destilacion o filtrado en experimentos posteriores, siempre con revision humana.
- Reproduccion de experimentos en cluster: la receta documentada (FSDP + vLLM, profesor TP2) permite replicar el entrenamiento en infraestructura H100 y validar resultados en entornos academicos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (mean@8 accuracy en %, temperatura 0.6, top_p 0.95, prompt 768 / respuesta 32.768 tokens, scorer math_verify, plantilla de chat del alumno, ejecutado en Quadro RTX 6000 en float16):

| Benchmark | Resultado |
|---|---|
| AIME 2025 | 40.83 |
| AIME 2026 | 39.58 |
| HMMT Feb 2025 | 25.83 |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, los 7.298 millones de parametros ocupan aproximadamente 14,6 GB de pesos, mas overhead de cache KV; se recomienda al menos 24 GB para contexto moderado y mas si se usan respuestas de 32.768 tokens.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluacion a gran escala; para inferencia, RTX 4090 (24 GB) o Quadro RTX 6000 (24 GB) son suficientes en float16, como demuestra la evaluacion del autor.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o mas en float16; en cuantizaciones de 8 bits o 4 bits cabria en GPUs de 16 GB o menos, aunque no se publican pesos GGUF.
- Opciones de despliegue: vLLM (usado por el autor), transformers con safetensors, y potencialmente llama.cpp u Ollama si se convierten los pesos a GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_sfto7amr1_s1000_olmo31_32b_think_amr1math-step20 | 7.298 M | no disponible | AIME 2025: 40.83 | Apache 2.0 | Hugging Face |
| allenai/Olmo-3.1-32B-Think (profesor) | 32B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| mhseo2/sft_olmo3base7b_amr1_0528_math_n204800-step1000 (alumno base) | 7B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento queda incompleta.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 20 de un run de destilacion): no debe tratarse como modelo final ni como producto estable.
- Especializado en matematicas: el entrenamiento se limita a preguntas de AM-DeepSeek-R1-0528 math; el rendimiento en otros dominios no esta documentado y probablemente sea inferior al de un modelo generalista.
- Riesgo de alucinacion: como todo modelo generativo, puede producir razonamientos plausibles pero incorrectos; el uso de un verificador externo (math_verify) es recomendable en cualquier aplicacion.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de OLMo 3 base y de datos de DeepSeek-R1, puede heredar sesgos de ambos.
- Limitaciones de contexto e idioma: no se declara longitud de contexto maxima ni idiomas soportados; la evaluacion se hizo con prompts de 768 tokens y respuestas de hasta 32.768 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de OLMo 3 conviene revisar las condiciones de los modelos base y del dataset de entrenamiento.
- Caveats para produccion: ausencia de pesos cuantizados, de pipeline declarado y de documentacion multilingue; el modelo no esta pensado para despliegue directo sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhseo2/opd_sfto7amr1_s1000_olmo31_32b_think_amr1math-step20
- Modelo base (SFT): https://huggingface.co/mhseo2/sft_olmo3base7b_amr1_0528_math_n204800-step1000
- Profesor: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Repositorio de codigo mopdRL: no disponible como enlace directo en la informacion proporcionada (commit f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4)
