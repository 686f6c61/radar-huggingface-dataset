# Delta-OPD/Delta-OPD-polaris-7b-to-qwen3-4b-adaptive-kl

## Resumen

Delta-OPD-polaris-7b-to-qwen3-4b-adaptive-kl es un modelo de lenguaje de 4.411.424.256 parametros derivado de Qwen/Qwen3-4B mediante destilacion on-policy con regularizacion KL adaptativa (metodo Delta-OPD). El experimento destila desde un profesor Polaris-7B, usando DeepSeek-R1-Distill-Qwen-7B como modelo de referencia congelado. El objetivo es transferir capacidades de razonamiento matematico de un modelo de 7B a un estudiante de 4B manteniendo la arquitectura y el tokenizador originales de Qwen3-4B.

El checkpoint publicado corresponde al paso global 120 de un entrenamiento de 300 pasos ejecutado en 8 GPUs, con 128 prompts x 4 respuestas por paso, longitud maxima de respuesta de 2.048 tokens y AdamW con learning rate 1e-6. Se selecciono por su rendimiento en validacion durante el entrenamiento (media ponderada de AIME24 y AIME25 con mean@32), donde obtuvo 0,7583 en AIME24 y 0,6927 en AIME25, por encima del paso 300.

Es relevante porque documenta una receta concreta de destilacion de razonamiento (KL adaptativa con coeficiente que oscila entre 0,5 y 2,5 segun la recompensa media ponderada por tokens) y publica los pesos en BF16 en formato Hugging Face bajo licencia Apache 2.0, lo que permite reproducir y evaluar el enfoque. El modelo se distribuye unicamente como pesos del estudiante, sin checkpoints de entrenamiento ni estados del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de 4.411.424.256 parametros, y no modifica su arquitectura: el resultado es un ajuste fino del estudiante original. El entrenamiento emplea destilacion on-policy Delta-OPD con regularizacion KL adaptativa contra el estudiante inicial congelado. El coeficiente KL arranca en 2,5 y se actualiza una vez por paso global: se multiplica por 0,99 cuando la recompensa media ponderada por tokens (`delta_opd/weighted_reward_token_mean`) es negativa y por 1,01 cuando es positiva, con recorte al intervalo [0,5, 2,5].

El profesor es Polaris-7B y el modelo de referencia es DeepSeek-R1-Distill-Qwen-7B. El entrenamiento se ejecuto durante 300 pasos en 8 GPUs, con 128 prompts x 4 respuestas por paso, longitud maxima de respuesta de 2.048 tokens y AdamW con learning rate 1e-6. El checkpoint exportado es `global_step_120`, convertido desde FSDP a BF16 en formato Hugging Face mediante `scripts/convert_fsdp_to_hf.sh`. La seleccion del checkpoint se hizo con validacion durante el entrenamiento en los pasos 30, 60, ..., 300, usando como puntuacion la media a partes iguales de la precision en AIME24 y AIME25 (mean@32, 30 preguntas por dataset, 32 muestras por pregunta); los conjuntos de test retenidos no se usaron para seleccionar.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento matematico orientado a problemas de competicion (AIME24 y AIME25 como referencia de evaluacion).
- Destilacion de razonamiento desde un profesor de 7B hacia un estudiante de 4B, con regularizacion KL adaptativa.
- Soporte multilingue limitado a ingles y chino.
- Compatible con `text-generation-inference` y con endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Evaluacion de recetas de destilacion: el modelo sirve como referencia reproducible para comparar Delta-OPD con KL adaptativa frente a otras variantes de destilacion on-policy sobre Qwen3-4B, gracias a que se publican los pesos del paso 120 y la curva de seleccion.
- Razonamiento matematico en entornos con presupuesto de 4B: puede desplegarse donde un modelo de 7B no cabe, con la precision reportada en AIME24 (0,7583 mean@32) y AIME25 (0,6927 mean@32) como referencia de calidad.
- Generacion de soluciones paso a paso en tutoria matematica: la plantilla de chat y la longitud de respuesta de hasta 2.048 tokens permiten generar desarrollos completos para problemas de competicion.
- Investigacion sobre regularizacion KL adaptativa: el coeficiente que oscila entre 0,5 y 2,5 segun la recompensa permite estudiar el equilibrio entre fidelidad al estudiante inicial y aprendizaje de la senal del profesor.
- Base para ajuste fino posterior en dominios concretos: al conservar la arquitectura y el tokenizador de Qwen3-4B, es compatible con el ecosistema transformers y con pipelines existentes para ese modelo base.
- Comparacion de checkpoints intermedios: el paso 120 supera al paso 300 en la validacion reportada (0,7255 frente a 0,7099 de media), lo que lo convierte en un punto de partida para analizar el sobreajuste o la degradacion tardia en destilacion on-policy.

## Benchmarks y rendimiento

Datos de validacion durante el entrenamiento (mean@32, 30 preguntas por dataset, 32 muestras por pregunta):

| Paso | AIME24 acc mean@32 | AIME25 acc mean@32 | Media |
|---|---|---|---|
| 120 (seleccionado) | 0,7583 | 0,6927 | 0,7255 |
| 300 | 0,7406 | 0,6792 | 0,7099 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,8 GB solo para pesos (4.411.424.256 parametros x 2 bytes), mas overhead de activaciones y cache KV; el tamano del repositorio es de 8,8 GB.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabria en GPUs con al menos 12-16 GB de VRAM en BF16, y en GPUs consumer de 8-12 GB con cuantizacion, aunque no se documentan cuantizaciones publicadas.
- Cabe en GPU consumer: si, en principio, en tarjetas con suficiente VRAM para BF16 (por encima de 12 GB) o mediante cuantizacion no documentada.
- Opciones de despliegue: transformers con `dtype="auto"` y `device_map="auto"`; compatible con text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta-OPD-polaris-7b-to-qwen3-4b-adaptive-kl | 4.411.424.256 | no disponible | AIME24 0,7583 / AIME25 0,6927 (mean@32) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (modelo base) | 4.411.424.256 | no disponible | no disponible en esta informacion | apache-2.0 | Hugging Face |
| Polaris-7B (profesor) | no disponible | no disponible | no disponible en esta informacion | no disponible | no disponible |
| DeepSeek-R1-Distill-Qwen-7B (referencia) | no disponible | no disponible | no disponible en esta informacion | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3-4B, hereda los del modelo base.
- Riesgo de alucinacion: no se reporta evaluacion de alucinacion; el entrenamiento se centra en razonamiento matematico, por lo que la calidad en otras tareas no esta verificada.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial; los profesores (Polaris-7B y DeepSeek-R1-Distill-Qwen-7B) se usaron solo para entrenamiento y no se redistribuyen, por lo que sus terminos deben consultarse en sus model cards.
- Caveats para produccion: el modelo se selecciono con validacion durante el entrenamiento (AIME24/AIME25) y no con conjuntos de test retenidos; no hay resultados fuera de matematicas; no se documentan cuantizaciones, latencias ni throughput; el checkpoint publicado es el paso 120 de 300, no el final del entrenamiento; el repositorio contiene unicamente pesos del estudiante, configuracion, tokenizador, configuracion de generacion, model card y licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion o validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Delta-OPD/Delta-OPD-polaris-7b-to-qwen3-4b-adaptive-kl
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado en la busqueda web enlaces adicionales relevantes sobre el modelo, su paper, blog o repositorio; los resultados de busqueda devueltos corresponden a entidades no relacionadas (Delta Air Lines, Delta FM, Delta Plus, articulo de Wikipedia sobre delta matematico).
