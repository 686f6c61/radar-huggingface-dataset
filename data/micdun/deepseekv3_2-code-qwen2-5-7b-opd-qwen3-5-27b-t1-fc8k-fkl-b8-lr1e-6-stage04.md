# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-fc8k-fkl-b8-lr1e-6-stage04

## Resumen
`micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-fc8k-fkl-b8-lr1e-6-stage04` es un checkpoint publicado por el usuario micdun como cuarta y ultima etapa de una prueba corta de destilacion on-policy (OPD) con tokenizadores distintos. El modelo estudiante parte de `micdun/deepseekv3_2-code-qwen2.5-7b`, un destilado de Qwen2.5-7B-Instruct, y el profesor es Qwen/Qwen3.5-27B congelado, que unicamente puntua el texto generado por el estudiante. La arquitectura es Qwen2 (transformer decoder-only) con 7.615.616.512 parametros y pesos en safetensors de 15,2 GB en el repositorio.

El experimento reentrena todos los parametros del estudiante durante un total de 50 actualizaciones (400 prompts, 100 por etapa) usando perdida KL directa (profesor frente a estudiante) sobre la union de distribuciones top-16. No hay recompensa de tarea ni verificador. La perdida paso de 0,5553 en la primera actualizacion de la etapa 1 a 0,2805 en la ultima de la etapa 4. El autor lo describe explicitamente como un diagnostico y no como un modelo mejorado: en 100 prompts retenidos el estudiante original cerraba su razonamiento por si mismo en 20 casos y el checkpoint final solo en 11, mientras que las respuestas que agotan el limite de longitud suben de 43 a 81 y los bloques de codigo completos caen de 63 a 20.

Por tanto, su relevancia practica no esta en el rendimiento, sino en que documenta una receta reproducible de destilacion cruzada de tokenizadores con alineacion por bytes y con curvas por etapa en la carpeta `opd/`. Es un artefacto de investigacion, no un modelo recomendable para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (etiqueta `qwen2` en el Hub) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el procedimiento de entrenamiento usaba hasta 8.192 tokens de razonamiento y 2.048 tokens de respuesta) |
| Tipos de cuantizacion | No disponible (los pesos se guardan en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16, guardado con transformers 5.5.3) |

## Arquitectura y entrenamiento
El estudiante es un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros, derivado de un destilado de Qwen2.5-7B-Instruct (`micdun/deepseekv3_2-code-qwen2.5-7b`). El entrenamiento es un bucle de destilacion on-policy en cuatro etapas: en cada una el estudiante genera una respuesta por prompt, el profesor Qwen3.5-27B congelado puntua cada posicion con su distribucion next-token top-16, ambos tokenizadores se alinean por bytes y el estudiante se entrena una epoca para imitar al profesor. La perdida es KL directa KL(profesor || estudiante) sobre la union de los top-16 de profesor y estudiante.

Los hiperparametros concretos son: AdamW con learning rate 1e-6 constante y sin warmup, DeepSpeed ZeRO-2 con precision mixta (modelo en bf16, pesos maestros en fp32), 8 secuencias por actualizacion, gradient clip de 1,0 y una epoca por etapa. Los momentos de AdamW se reinicializan al inicio de cada etapa mientras los pesos maestros fp32 se conservan. El muestreo de rollouts usa temperatura 1,0, top-p 1,0 y sin penalizacion de repeticion ni de presencia, con semilla 0. La decodificacion permite hasta 8.192 tokens de razonamiento insertando la etiqueta think de cierre si falta, y hasta 2.048 tokens de respuesta; el token final de fin de turno se conserva y se entrena, la etiqueta think de cierre del profesor se mapea sobre la primera pieza del estudiante (`</`) y los cierres insertados quedan enmascarados en la perdida. En total se vieron 400 prompts (filas 0-399 del split `train` de `nvidia/Nemotron-RL-coding-competitive_coding`, en orden) y se usaron 392 muestras para 50 actualizaciones. No hay RLHF ni DPO; la unica senal de aprendizaje es la coincidencia distribucional con el profesor.

## Capacidades
- Generacion de texto conversacional con plantilla de chat (etiqueta `conversational`).
- Razonamiento explicito en modo thinking: el estudiante espera su razonamiento abierto con la etiqueta think (`\n` detras) despues del prompt de generacion de la plantilla de chat.
- Generacion de codigo, heredada del estudiante base destilado sobre datos de programacion competitiva, aunque no se reportan cifras de acierto para este checkpoint.
- No dispone de tool calling, function calling ni ejecucion de agentes documentados en la informacion disponible.
- Capacidades multimodales (vision, audio) no disponibles.
- Soporte multilingue no documentado.

## Casos de uso
- Investigacion en destilacion on-policy: servir como checkpoint final de referencia para reproducir el bucle de 50 actualizaciones y comparar la curva de perdida con las etapas intermedias registradas en `opd/`.
- Destilacion cruzada de tokenizadores: usar la alineacion por bytes entre Qwen2.5-7B y Qwen3.5-27B como ejemplo verificable de mapeo de distribuciones top-16 entre vocabularios distintos.
- Analisis diagnostico de longitudes: estudiar por que el checkpoint produce un 81 % de respuestas que agotan el limite de 2.048 tokens frente al 43 % del estudiante inicial, como caso de estudio de colapso de la senal de parada bajo KL directa.
- Experiments sobre mapeo de etiquetas especiales: reutilizar la tecnica de mapeo de la etiqueta think de cierre del profesor a la primera pieza del estudiante y el enmascarado de cierres insertados.
- Evaluacion comparativa de checkpoints: cargar el modelo con `AutoModelForCausalLM` en transformers 4.x o 5.x (el `config.json` incluye `rope_theta` anidado y en primer nivel) para medir degradacion respecto al checkpoint original.
- Pruebas de pipeline de inferencia: validar flujos de text-generation-inference/endpoints compatibles con un modelo de 7.615 millones de parametros en bf16 de uso academico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reportan numeros de precision de tarea para este checkpoint.

La unica metrica de comportamiento publicada es la siguiente tabla sobre 100 prompts retenidos, con temperatura 0,3, penalizacion de repeticion 1,15, penalizacion de presencia 1,0, tope de razonamiento de 4.096 tokens y tope de respuesta de 2.048:

| Metrica | Estudiante inicial | Este checkpoint |
|---|---|---|
| Cerro el razonamiento por si mismo | 20 | 11 |
| Respuesta que agoto el limite de longitud | 43 | 81 |
| Respuesta con bloque de codigo completo | 63 | 20 |

## Requisitos de hardware
- VRAM estimada en bf16: alrededor de 15,2 GB solo de pesos, mas activaciones y KV cache; no se publican mediciones reales.
- Con cuantizacion a 8 bits o 4 bits (formato no publicado para este checkpoint) seria necesaria una conversion previa, ya que el repositorio solo distribuye safetensors en bf16.
- GPUs recomendadas por el procedimiento de entrenamiento: se uso DeepSpeed ZeRO-2 con precision mixta, lo que implica varios aceleradores con suficiente memoria; el numero concreto de GPUs no se indica.
- Cabida en GPU de consumo: no hay datos publicados; por tamano encaja teoricamente en tarjetas de 24 GB en bf16 con margen reducido y en tarjetas de 16 GB solo tras cuantizar.
- Opciones de despliegue: `transformers` (probado con 5.5.3 y compatible con 4.x), text-generation-inference y endpoints compatibles segun las etiquetas del Hub; vLLM, llama.cpp u Ollama no aparecen documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-fc8k-fkl-b8-lr1e-6-stage04 | 7.615.616.512 | No disponible | Checkpoint diagnostico, 50 actualizaciones | No disponible | Hub de Hugging Face, 0 descargas y 0 likes |
| micdun/deepseekv3_2-code-qwen2.5-7b (base) | 7.615.616.512 | No disponible | Estudiante inicial del experimento | No disponible | Hub de Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Modelo instructivo de referencia de la familia | No disponible en la informacion proporcionada | Hub de Hugging Face |
| Qwen/Qwen3.5-27B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Profesor congelado del experimento | No disponible en la informacion proporcionada | Hub de Hugging Face |

No se han publicado comparativas de rendimiento frente a alternativas en la informacion disponible; la comparacion anterior es estructural y de disponibilidad.

## Limitaciones y advertencias
- El propio autor lo califica de diagnostico, no de modelo mejorado: las respuestas completas caen de 63 a 20 sobre 100 prompts retenidos y las truncadas suben de 43 a 81.
- El razonamiento se cierra por si mismo solo en 11 de 100 casos, frente a 20 en el estudiante inicial, lo que indica un posible deterioro de la senal de fin de razonamiento bajo KL directa.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados; al tratarse de un entrenamiento de solo 50 actualizaciones sobre 400 prompts de programacion competitiva, el dominio y la robustez no estan caracterizados.
- Cobertura idiomatica desconocida: no hay lista de idiomas soportados en el Hub ni en la model card.
- Restricciones de licencia comercial: la licencia no esta disponible, por lo que no puede asumirse uso comercial permitido.
- Dependencia de convenciones de plantilla: el modelo espera la etiqueta think de apertura (`\n` detras) despues del prompt de generacion; un uso incorrecto de la plantilla degrada la generacion.
- Tamano del repositorio de 15,2 GB, sin versiones cuantizadas publicadas ni datos de latencia.
- El dataset y el profesor pertenecen a terceros (NVIDIA y Qwen); su uso queda sujeto a las licencias de esos artefactos, que no se detallan en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-fc8k-fkl-b8-lr1e-6-stage04
- Estudiante base: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Otros enlaces relevantes (papers, blogs, repos, demos): no disponible
