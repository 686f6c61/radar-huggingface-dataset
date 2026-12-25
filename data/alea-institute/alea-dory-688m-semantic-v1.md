# alea-institute/alea-dory-688m-semantic-v1

## Resumen

ALEA Dory 688M es un checkpoint de investigacion publicado por alea-institute, un modelo de lenguaje de 688.095.232 parametros (en FP32) disenado para estudiar el aprendizaje del lenguaje desde cero mediante prediccion del siguiente token sobre texto semantico. Se trata de la fase 1 ("adquisicion semantica") en el paso 1.000 de un total planificado de 8.739, por lo que representa un estado intermedio y no un modelo final.

La arquitectura Dory combina dos bloques de entrada, cuatro bloques recurrentes atravesados dos veces y dos bloques de salida, con una anchura oculta de 2.048 y un tokenizador propio denominado SW64K. El entrenamiento ha consumido hasta este paso 63.921.885 tokens de entrada y ha evaluado 63.661.085 objetivos de prediccion, con secuencias causales empaquetadas de longitud 1.024.

Su relevancia actual es estrictamente cientifica: el model card explicita que no ha recibido ajuste conversacional por instrucciones ("no conversational instruction tuning") y que carece de cualificacion para despliegue o seguridad. Es util como material reproducible para investigar la evolucion del aprendizaje entre checkpoints de una misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory: 2 bloques de entrada, 4 bloques recurrentes atravesados dos veces, 2 bloques de salida; anchura oculta 2.048 |
| Parametros totales | 688.095.232 (FP32) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.024 tokens (secuencias causales empaquetadas de longitud 1.024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Dory es una arquitectura propia con procesamiento recurrente: dos bloques de entrada transforman el texto, cuatro bloques recurrentes se recorren dos veces y dos bloques de salida producen la prediccion. El modelo tambien incorpora un tokenizador SW64K, cuyos detalles exactos no estan disponibles en la informacion proporcionada. El checkpoint se exporto y verifico con Transformers 5.27.1, que incluye soporte nativo para Dory.

El entrenamiento se realiza desde cero en la fase 1 ("Semantic acquisition"), con objetivo de next-token prediction sobre texto semantico. Hasta el paso 1.000 se han procesado 63.921.885 tokens de entrada y 63.661.085 objetivos de prediccion, con secuencias empaquetadas de 1.024 tokens en las que la atencion puede cruzar fronteras entre documentos. No hay informacion sobre RLHF, DPO, recetas de datos detalladas ni innovaciones adicionales como decodificacion especulativa. El dataset utilizado es el split de entrenamiento de `alea-institute/alea-semantic-core-v1` (revision fijada por commit).

## Capacidades

- Generacion de texto autoregresiva (next-token prediction) sobre texto semantico.
- Uso de plantilla de chat mediante `tokenizer.apply_chat_template` con `add_generation_prompt=True`, aunque no hay ajuste conversacional real.
- Etiquetas especiales de fin generacion documetadas: `<|eot|>` (id 7) y `<|end|>` (id 1).
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible.
- Vision, audio ni modo de razonamiento explicito: no disponibles.

## Casos de uso

- Investigacion sobre dinamica de aprendizaje: comparar este checkpoint con otros pasos y fases para estudiar como evoluciona la calidad de las predicciones a lo largo del entrenamiento.
- Reproducibilidad de experimentos: al fijar la revision `phase-1-step-001000`, se pueden repetir exactamente los pesos y validar resultados de una misma configuracion.
- Analisis de tokenizacion: el tokenizador SW64K permite estudiar estrategias de tokenizacion personalizadas frente a otros vocabularios en modelos del mismo tamano.
- Estudio de arquitecturas recurrentes: sirve como banco de pruebas para arquitecturas Dory por su estructura fija (2+4+2 bloques) y anchura de 2.048.
- Generacion de texto como ejercicio de evaluacion interna: aunque no es un modelo de produccion, permite medir degradaciones como repeticion, perdida de formato o errores factuales a partir de un prompt breve.
- Base para entrenamiento posterior: al ser un checkpoint de fase 1, puede servir de punto de partida para continuar el entrenamiento o para estudios de continuacion en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 688 millones de parametros en FP32, el peso completo ocupa aproximadamente 2,75 GB en memoria, mas estado del modelo y el overhead de generacion. No se dispone de datos de cuantizacion.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con 8-16 GB de VRAM suele ser suficiente para inferencia en precisiones habituales, aunque no hay cifras publicadas del autor.
- Cabida en GPU de consumo: es plausible, pero no se confirma con datos del autor.
- Opciones de despliegue: Transformers (>=5.27.1 con soporte nativo para Dory). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALEA Dory 688M (este modelo) | 688 M | 1.024 tokens | Sin benchmarks publicados | no disponible | Hugging Face (checkpoint de investigacion) |
| Alternativas de ~700 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.000 de 8.739 en la fase 1, por lo que el modelo no esta convergido.
- Sin ajuste conversacional: el propio autor indica que no hay instruction tuning, por lo que no debe utilizarse como asistente.
- Sin cualificacion de seguridad ni de despliegue (obligatorio citar), segun la model card.
- Datos de entrenamiento con errores factuales y repeticiones documentados en la revision fijada del dataset.
- Riesgo alto de repeticiones, ignorancia del formato solicitado y afirmaciones incorrectas.
- Atencion que puede cruzar fronteras entre documentos en secuencias empaquetadas, lo que puede inducir ctx erroneo en prompts contiguos.
- Licencia no disponible: no se puede asumir uso comercial sin consultar con el autor.
- Idiomas soportados no documentados: el comportamiento multilingue no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-dory-688m-semantic-v1
- Lista de revisiones: https://huggingface.co/alea-institute/alea-dory-688m-semantic-v1/commits/main
- Dataset Semantic Core v1: https://huggingface.co/datasets/alea-institute/alea-semantic-core-v1
- Datos de progreso de entrenamiento (contadores): https://huggingface.co/alea-institute/alea-dory-688m-semantic-v1/blob/phase-1-step-001000/training_progress.json
