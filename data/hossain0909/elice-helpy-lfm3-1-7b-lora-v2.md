# hossain0909/Elice-Helpy-LFM3-1.7B-LoRA-V2

## Resumen

Elice Helpy LFM3 1.7B LoRA V2 es un adaptador LoRA (no un modelo base independiente) desarrollado por MD Najmul Hossain sobre LiquidAI/LFM3-1.7B, un modelo de 1.700 millones de parametros de Liquid AI. El adaptador esta disenado para mejorar las explicaciones educativas y las respuestas estructuradas en matematicas y ciencias, manteniendo las capacidades nativas del modelo base mediante una estrategia de replay de capacidades y regularizacion KL con la base congelada.

El adaptador se entrena sobre una mezcla filtrada de GSM8K, OpenMathInstruct-2, NuminaMath-1.5, AI2 ARC y MBPP, con 11.077 ejemplos de entrenamiento y 2.770 de validacion, todos limitados a 512 tokens. La innovacion principal es el objetivo de perdida combinado que suma la entropia cruzada de adaptacion, un termino de replay ponderado por 4 y una regularizacion KL de 0.1 frente al modelo base congelado, con el objetivo de preservar las capacidades originales.

Es relevante ahora porque documenta de forma transparente un intento de fine-tuning con preservacion de capacidades, incluyendo los fallos: el autor reconoce explicitamente que la preservacion completa de capacidades no se logro y que ambos epochs fallaron los criterios de retencion congelados. El adaptador es de investigacion y experimentacion, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer LFM3 de Liquid AI |
| Parametros totales | 292.864 parametros entrenables del adaptador; base de 1.700 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | safetensors (PEFT LoRA) |
| Targets LoRA | q_proj, v_proj |
| Rank / alpha / dropout | 4 / 8 / 0.05 |
| Precision de entrenamiento | BF16, atencion eager |
| Revision base exacta | f382538cba9c99c6706a608e91c567c7b530b751 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 4 sobre las proyecciones q_proj y v_proj del modelo base LiquidAI/LFM3-1.7B, con alpha 8 y dropout 0.05, sumando 292.864 parametros entrenables. El entrenamiento se realizo en BF16 con atencion eager, learning rate 3e-6, microbatch 1 con acumulacion 16, durante 2 epochs y 1.386 actualizaciones del optimizador, con 22.154 presentaciones reales de muestra.

La funcion de perdida combina tres terminos normalizados sobre los spans supervisados del asistente: entropia cruzada de adaptacion, entropia cruzada de replay ponderada por 4 y una regularizacion KL ponderada por 0.1 con temperatura 1.0, aplicada sobre contextos de replay usando el modelo base congelado como profesor con su adaptador desactivado en modo eval/no-grad. El softmax/KL de vocabulario completo se trocea por posiciones de secuencia para limitar la memoria temporal. Los datos provienen de GSM8K (5.842/1.479), OpenMathInstruct-2 (2.026/526), NuminaMath-1.5 (2.239/500), AI2 ARC (884/233) y MBPP (86/32), con un split 80/20 por grupos con semilla 42. De 53.712 registros adquiridos se obtuvieron 22.509 tras filtrado de calidad y 13.847 secuencias de como maximo 512 tokens tras excluir 8.662 registros demasiado largos sin truncar matematicas. No hubo datos de trayectorias de tool calling.

## Capacidades

- Generacion de texto y respuestas conversacionales en ingles.
- Explicaciones educativas estructuradas de matematicas y ciencias.
- Razonamiento matematico basico derivado de GSM8K, OpenMathInstruct-2 y NuminaMath-1.5.
- Respuestas de ciencia nativa (replay de AI2 ARC).
- Generacion de codigo basica (replay de MBPP, solo 86 ejemplos de entrenamiento).
- Cumplimiento de formato con etiquetas de respuesta requeridas (3/3 en la muestra de generacion).
- No soporta tool calling ni function calling de forma fiable: no hubo datos de trayectorias de agente en el entrenamiento.
- No soporta agentes multi-paso de forma demostrada.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision ni audio.

## Casos de uso

- Experimentacion academica en fine-tuning con preservacion de capacidades: util como referencia reproducible de una receta LoRA con replay y KL, dado que el autor publica configuracion, hashes y resultados de retencion.
- Generacion de explicaciones paso a paso de problemas aritmeticos de primaria y secundaria: el adaptador se entreno sobre GSM8K y produce respuestas estructuradas con formato controlado.
- Asistente de estudio de matematicas en ingles: puede generar explicaciones de problemas de algebra y aritmetica, aunque con validacion humana recomendada por el riesgo de errores en los pasos intermedios.
- Prototipado de tutoria cientifica: el replay de AI2 ARC permite mantener respuestas de ciencia basica, util para demos de bajo coste en una sola GPU.
- Investigacion sobre retencion de capacidades: el modelo sirve para estudiar el equilibrio entre adaptacion y olvido catastrofico con la receta publicada (adaptacion CE + 4x replay CE + 0.1x KL).
- Evaluacion de metodologias de filtrado de datos: el pipeline de 53.712 a 22.509 a 13.847 registros es reproducible y documentado, util para quien disene mezclas de SFT educativas.
- No recomendado para atencion al cliente, agentes autonomos ni generacion de codigo en produccion: carece de datos de tool calling y el autor no garantiza la preservacion de capacidades.

## Benchmarks y rendimiento

Validacion sobre el mismo split mixto de 2.770 ejemplos y 530.287 tokens supervisados:

| Metrica | Original | Epoch 1 | Epoch 2 (seleccionado) |
|---|---:|---:|---:|
| NLL de tokens del asistente | 1,188172 | 0,998799 | 0,919680 |
| Perplejidad | 3,281079 | 2,715018 | 2,508488 |

Muestra de generacion requerida de tres ejemplos: ROUGE-L medio 0,474150 (SD 0,153581), cumplimiento de etiquetas requeridas 3/3, respuestas finales correctas en 3 casos y una explicacion con error de etiquetado.

Cuarenta preguntas de desarrollo por condicion de prompting:

| Medida | Original | Epoch 1 | Epoch 2 (seleccionado) |
|---|---:|---:|---:|
| Respuestas finales nativas correctas | 34/40 | 36/40 | 35/40 |
| Explicaciones nativas correctas | 30/40 | 29/40 | 30/40 |
| Respuestas finales Helpy correctas | 37/40 | 38/40 | 37/40 |
| Explicaciones Helpy correctas | no disponible en el extracto | no disponible | no disponible |

El autor advierte que estas muestras no constituyen un benchmark independiente y que los criterios de retencion congelados no se superaron en ninguno de los dos epochs.

## Requisitos de hardware

- VRAM de entrenamiento medida: pico de 4.129.221.632 bytes asignados y 5.658.116.096 bytes reservados en una A100 MIG 3g.40gb con 39,5 GiB visibles, 8 CPUs y 96 GiB de RAM.
- Inferencia: el adaptador pesa unos pocos MB; el coste real lo determina el modelo base de 1.700 millones de parametros. En BF16 requiere aproximadamente 3,4 GB de VRAM; en cuantizacion de 8 bits unos 1,7 GB y en 4 bits alrededor de 1 GB (estimaciones, no medidas publicadas).
- GPU consumer: cabe en RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores en BF16; en 4 bits puede ejecutarse en GPUs de 6-8 GB.
- Despliegue: PEFT con Transformers para cargar el adaptador; vLLM y TGI soportan adaptadores LoRA; llama.cpp y Ollama requieren conversion previa del adaptador a GGUF, no documentada por el autor.
- Throughput y latencia: no disponibles. El tiempo de entrenamiento registrado fue de unos 4.850 segundos en los limites de epoch, sin garantia de tiempo total de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elice Helpy LFM3 1.7B LoRA V2 | 292.864 (adaptador) sobre 1.700 M | 512 tokens (entrenamiento) | LoRA educativa | lfm-open-license-v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | 1.700 M | no disponible | Transformer LFM3 | lfm-open-license-v1.0 | Hugging Face, modelo oficial |
| Modelos educativos SFT de ~1-2 B (p. ej. variantes de TinyLlama o Qwen2.5-1.5B ajustadas) | 1.000-2.000 M | 2.048-32.768 tokens | Transformer denso | Apache 2.0 o similar | Amplia disponibilidad |

La comparativa de rendimiento con alternativas no esta disponible: el autor solo compara contra el modelo base original y sus propios epochs, sin evaluar frente a otros adaptadores educativos.

## Limitaciones y advertencias

- La preservacion completa de capacidades no se logro: ambos epochs fallaron los criterios de retencion congelados, segun el propio autor.
- El adaptador solo cubre ingles; no se evaluo ni entreno para otros idiomas.
- Ventana de entrenamiento de 512 tokens: las entradas mas largas se excluyeron en lugar de truncarse, por lo que el modelo no esta adaptado a contextos largos.
- Sin datos de tool calling ni de trayectorias de agente: no se puede inferir comportamiento agentico fiable.
- Riesgo de alucinacion en pasos intermedios de matematicas: en la muestra de generacion una explicacion etiqueto mal el dia de carga de las cajas.
- El conjunto de validacion es pequeno (tres ejemplos de generacion, cuarenta preguntas de desarrollo) y no constituye un benchmark independiente.
- La licencia lfm-open-license-v1.0 impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en la comunidad ni validacion externa.
- No se redistribuyen los datasets originales; la reproducibilidad depende de las fuentes citadas y de las revisiones exactas documentadas.
- El adaptador no incluye el estado del optimizador ni checkpoints de recuperacion; solo los pesos finales seleccionados.

## Enlaces

- Hugging Face: https://huggingface.co/hossain0909/Elice-Helpy-LFM3-1.7B-LoRA-V2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Codigo y evidencia: https://github.com/hossain0707/elice-helpy-lfm3-v2
- Perfil del autor: https://github.com/hossain0707
- Revision base exacta: f382538cba9c99c6706a608e91c567c7b530b751
- Revision inmutable del artefacto: cc8eb5ec63a118e1f51b41dea9853430fcd5383d
- SHA-256 del manifiesto original: 9c8e70751e26cbc4b8b7aefed2f9879f035afce331ef9850a27c9b51c3799136
- SHA-256 de los pesos del adaptador: b4e50fbf236c366eeefa25fe40d055adf8fcb3b9257077fa281a792e1b09fdee
