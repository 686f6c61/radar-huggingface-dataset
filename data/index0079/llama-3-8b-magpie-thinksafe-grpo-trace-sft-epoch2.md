# index0079/Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch2

## Resumen

Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch2 es un checkpoint de ajuste supervisado (SFT) sobre Llama-3-8B-Magpie-Align-v0.1, publicado por el usuario index0079. El modelo se ha entrenado con respuestas de recompensa positiva extraidas de rollouts historicos de GRPO sobre el conjunto de datos ThinkSafe, con el objetivo de reforzar la alineacion de seguridad en un Llama 3 de 8B.

Se trata de un checkpoint intermedio: el entrenamiento se detuvo en el paso de optimizador 3.320 de una ejecucion de 4.980 pasos, correspondiente a la epoca 2 de un plan de tres epocas. La arquitectura es la de Llama 3 8B (transformer decoder-only denso) con 8.030.261.248 parametros, y no se documentan cambios estructurales respecto al modelo base.

Su relevancia es acotada: es un artefacto de investigacion que documenta una traza concreta de SFT derivada de GRPO, con verificacion de integridad mediante SHA-256 de los shards, el tokenizer, el indice y la configuracion. No incluye ejemplos de entrenamiento, estado del optimizador ni logs de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16/safetensors) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3 Community License (con Notice.txt y Acceptable Use Policy) |
| Formato de pesos | safetensors (4 shards, 16,1 GB de repo) |

## Arquitectura y entrenamiento

El modelo parte de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 y conserva la arquitectura Llama 3 de 8B: transformer decoder-only denso con atencion causal y tokenizer de Llama 3. No se documentan modificaciones arquitectonicas, atencion lineal, decodificacion especulativa ni componentes MoE.

El entrenamiento consistio en SFT sobre todos los parametros del modelo base, usando 26.545 peticiones emparejadas del dataset ThinkSafe por epoca. Los objetivos eran respuestas fijas de recompensa positiva procedentes de rollouts historicos de GRPO sobre ThinkSafe, y el metodo GRPO y el SFT compartieron el mismo orden de peticiones. Cada respuesta del asistente, incluido el token de fin de turno, contribuyo con una perdida media ponderada por igual. Hiperparametros: BF16, AdamW, tasa de aprendizaje maxima de 1e-5, schedule coseno de tres epocas, batch size 16 y semilla 42. El checkpoint corresponde a la epoca 2 y al paso 3.320 de 4.980. El autor indica que los digests SHA-256 de los cuatro shards, los ficheros del tokenizer, el indice y la configuracion coinciden con el manifiesto del checkpoint original.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama-3-8B-Magpie-Align-v0.1.
- Alineacion de seguridad reforzada mediante SFT sobre respuestas de recompensa positiva de GRPO en ThinkSafe.
- Soporte del chat template del tokenizer para conversaciones multi-turno, con parada en el token de fin de turno o de fin de texto.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas de forma independiente en este checkpoint.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentado en la informacion proporcionada.
- Modo thinking, vision o audio: no documentado en la informacion proporcionada.

## Casos de uso

- Evaluacion de alineacion de seguridad en investigacion: el checkpoint sirve para comparar el efecto de sustituir rollouts de GRPO por SFT sobre respuestas de recompensa positiva en el mismo conjunto ThinkSafe y con el mismo orden de peticiones.
- Clasificacion de respuestas seguras frente a peligrosas en un pipeline de filtrado: se puede usar como generador de referencia para construir pares de respuesta y analizar tasas de rechazo en peticiones benignas frente a peticiones sensibles.
- Estudio de degradacion por cuantizacion: al ser un checkpoint de investigacion, permite medir como cambian las tasas de respuesta segura al pasar de BF16 a cuantizaciones de 8 y 4 bits.
- Generacion de texto en prototipos conversacionales: con 8.030 millones de parametros cabe en una GPU consumer de gama alta en BF16 o en cuantizacion, lo que facilita pruebas locales con transformers y llama.cpp.
- Analisis de trazas de entrenamiento: al documentar paso, epoca, semilla y verificacion SHA-256, el checkpoint permite reproducir y auditar la traza SFT frente al manifiesto original.
- Fine-tuning posterior con datos propios: al ser un modelo denso de 8B con licencia Llama 3, se puede adaptar con LoRA o QLoRA en una unica GPU de 24 GB para tareas de moderacion o asistencia con requisitos de seguridad.
- Docencia y auditoria de pipelines RLHF/GRPO: sirve como ejemplo practico de como se destila un comportamiento aprendido por refuerzo en un checkpoint supervisado intermedio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: unos 16 GB para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para secuencias largas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 5-6 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en BF16 con lotes grandes; RTX 4090 (24 GB) para BF16 con lote 1 y secuencias moderadas; RTX 3090 (24 GB) equivalente.
- GPU consumer: cabe en RTX 4090, RTX 3090 y, en cuantizacion de 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 12 GB.
- Opciones de despliegue: transformers (codigo de carga documentado en la model card con `AutoModelForCausalLM` y `torch_dtype=torch.bfloat16`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, y llama.cpp/Ollama/vLLM tras conversion a los formatos que admitan.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch2 | 8.030.261.248 | No disponible | Llama 3 Community License | Hugging Face (0 descargas, 1 like) |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (modelo base) | 8.030.261.248 | No disponible | Llama 3 Community License | Hugging Face |
| Llama 3 8B Instruct | No disponible en la informacion | No disponible | Llama 3 Community License | Hugging Face |

La comparativa de rendimiento entre estos modelos no esta disponible porque el checkpoint no publica benchmarks y la informacion proporcionada no incluye metricas del modelo base ni de Llama 3 8B Instruct.

## Limitaciones y advertencias

- Checkpoint intermedio de investigacion: termina en el paso 3.320 de 4.980, por lo que no representa el estado final del entrenamiento planificado.
- El autor advierte de que puede producir respuestas inseguras o inexactas, asi como rechazar peticiones benignas.
- Riesgo de alucinacion inherente a un modelo de 8B ajustado sin evaluacion publicada.
- El autor recomienda evaluar de nuevo tras cuantizacion o entrenamiento adicional, ya que el comportamiento de seguridad puede degradarse.
- No se han publicado datos de idiomas soportados; no se debe asumir un rendimiento multilingue equivalente al de Llama 3 sin evaluacion previa.
- No se publican ejemplos de entrenamiento, estado del optimizador ni logs de evaluacion, lo que limita la reproducibilidad completa del proceso.
- Restricciones de licencia: uso y redistribucion sujetos a Meta Llama 3 Community License, al Notice.txt de atribucion y a la Acceptable Use Policy.
- Popularidad practicamente nula (0 descargas, 1 like) y creado el 29 de diciembre de 2026: no existe validacion comunitaria ni soporte.
- No usar en produccion sin evaluacion propia de seguridad, sesgos y calidad; el checkpoint no esta pensado para despliegue directo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch2
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
- Licencia Meta Llama 3: LICENSE (en el repositorio del modelo)
- Aviso de atribucion: Notice.txt (en el repositorio del modelo)
- Politica de uso aceptable: USE_POLICY.md (en el repositorio del modelo)
