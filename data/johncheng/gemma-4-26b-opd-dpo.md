# JohnCheng/gemma-4-26b-opd-dpo

## Resumen

Gemma-4-26b-opd-dpo es un ajuste fino por DPO (Direct Preference Optimization) del modelo AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8, un derivado de la familia Gemma 4 con arquitectura Mixture-of-Experts (el sufijo "a4b" sugiere 4 mil millones de parametros activos sobre un total de aproximadamente 25,8 mil millones). Lo publica el usuario JohnCheng en Hugging Face bajo licencia Gemma y acceso restringido. El entrenamiento combina datos de preferencia orientados a "turning point" y al benchmark PinchBench, segun indican las etiquetas del repositorio.

El modelo parte de un checkpoint ya sometido a SFT (supervised fine-tuning) y aplica una segunda fase de alineacion con DPO para ajustar el comportamiento hacia respuestas preferidas. Es relevante para quienes investigan pipelines de alineacion sobre arquitecturas MoE de tamano medio, especialmente en tareas de razonamiento multi-paso y evaluacion tipo PinchBench. El repositorio tiene 51,6 GB y 25.805.936.206 parametros reales confirmados por los safetensors.

No hay informacion publica sobre composicion del dataset, numero de tokens de entrenamiento ni resultados de evaluacion en la informacion proporcionada. El modelo esta marcado como gated, por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Gemma 4; inferida por el sufijo "a4b" y las etiquetas) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | aproximadamente 4 mil millones (inferido del sufijo "a4b"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste por DPO sobre un checkpoint SFT de la familia Gemma 4 con arquitectura Mixture-of-Experts. El nombre "a4b" indica, con alta probabilidad, 4 mil millones de parametros activos por token sobre un total de 25,8 mil millones, aunque la model card no lo confirma explicitamente. El entrenamiento se realizo en dos fases: primero un SFT sobre el modelo base AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8, y despues una fase de DPO con pares de preferencia etiquetados como "turning-point" y orientados al benchmark PinchBench.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preferencias, la funcion de perdida exacta ni hiperparametros. Tampoco hay datos sobre si se aplicaron tecnicas adicionales como decodificacion especulativa, atencion lineal o destilacion. El repositorio incluye logs de TensorBoard, lo que sugiere que el autor documenta la curva de entrenamiento, pero esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del checkpoint SFT base.
- Alineacion por preferencias (DPO) orientada a mejorar la calidad de las respuestas en tareas evaluadas por PinchBench.
- Capacidad de seguir instrucciones conversacionales multi-turno (inferida de la familia Gemma 4; no confirmada en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion con DPO: el modelo sirve como referencia para estudiar como una segunda fase de DPO sobre un checkpoint SFT MoE modifica el comportamiento en tareas de razonamiento, comparando curvas de TensorBoard y evaluaciones tipo PinchBench.
- Evaluacion de tecnicas de "turning point" en preferencias: util para replicar experimentos donde los pares de preferencia se construyen en puntos de giro de la conversacion, y medir su efecto en la coherencia de respuestas largas.
- Fine-tuning posterior sobre dominio especifico: al ser un checkpoint ya alineado, se puede usar como punto de partida para ajustes con LoRA o QLoRA en dominios verticales (legal, medico, financiero) sin partir del modelo base.
- Benchmarking de arquitecturas MoE de tamano medio: con 25,8 mil millones de parametros totales y aproximadamente 4 mil millones activos, es adecuado para comparar eficiencia de inferencia frente a modelos densos equivalentes en tareas de generacion.
- Generacion de texto asistida en entornos de investigacion: util para prototipar asistentes conversacionales donde se prioriza la calidad de respuesta alineada sobre la latencia, dado el tamano del modelo.
- Estudio de sesgos y robustez tras DPO: permite analizar si la fase de preferencias introduce deriva en dominios no cubiertos por el dataset de alineacion, comparando contra el checkpoint SFT base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 26-30 GB, viable en una RTX 4090 (24 GB) solo con cuantizacion de 4 bits o descarga por capas.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 14-16 GB, cabe en RTX 4090, RTX 4080 Super y GPUs consumer de 16 GB o mas.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 para BF16; RTX 4090 o A6000 para cuantizaciones de 8 y 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles en teoria con safetensors y arquitecturas Gemma; la disponibilidad de soporte especifico para esta variante MoE no esta confirmada en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JohnCheng/gemma-4-26b-opd-dpo | 25,8 B | aprox. 4 B (inferido) | no disponible | Gemma | Gated en HF |
| AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8 (base) | 25,8 B (heredado) | aprox. 4 B (inferido) | no disponible | Gemma | no disponible |
| Gemma 4 26B A4B (familia base) | 25,8 B (aprox.) | aprox. 4 B | no disponible | Gemma | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio esta gated y requiere aceptar los terminos en Hugging Face antes de la descarga.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google Gemma, que imponen restricciones de uso aceptable y obligaciones de atribucion.
- Sesgos conocidos: no documentados en la informacion proporcionada; se recomienda evaluar antes de usar en produccion.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 25,8 B con alineacion DPO sobre un dataset especifico ("turning-point", PinchBench), puede presentar deriva fuera de la distribucion de entrenamiento.
- Idiomas soportados: no confirmados; la ausencia de metadatos de idioma en la model card impide garantizar cobertura multilingue.
- Longitud de contexto: no disponible; no se debe asumir un contexto largo sin verificacion.
- Soporte de tool calling y agentes: no confirmado en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; usar con cautela en entornos de produccion.
- Datos de entrenamiento y evaluacion no publicados: dificulta la reproducibilidad y la comparacion con otros checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/JohnCheng/gemma-4-26b-opd-dpo
- Modelo base: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- TensorBoard (logs incluidos en el repo, no accesibles como URL publica en la informacion proporcionada): no disponible
- Paper o blog del autor: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
