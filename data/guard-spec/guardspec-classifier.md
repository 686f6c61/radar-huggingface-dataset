# guard-spec/guardspec-classifier

## Resumen

guardspec-classifier es un clasificador de texto pequeno (derivado de `intfloat/multilingual-e5-small`, arquitectura BERT) entrenado para detectar riesgo de inyeccion de prompt y ataques de jailbreak en ingles y vietnamita. Lo desarrolla el proyecto Guard Spec, que mantiene una pasarela (gateway) autoalojada de proteccion frente a inyecciones de prompt, y este modelo actua como su capa L2 de deteccion.

No es un LLM generativo: devuelve una puntuacion de riesgo por mensaje evaluando si el texto contiene instrucciones maliciosas dirigidas al modelo o al sistema. Su relevancia practica radica en que se distribuye como ONNX cuantizado en INT8 (118,5 MB) para CPU y en FP16 (235,6 MB) para GPU, con licencia Apache-2.0, lo que permite integrarlo como filtro previo de bajo coste en cualquier pasarela compatible con OpenAI.

La version v8g es la clasificadora por defecto de Guard Spec desde la version 0.11.0 del gateway, sustituyendo a v8e, que se conserva en una rama para hacer rollback. El repositorio ocupa 1,6 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (fine-tuning de `intfloat/multilingual-e5-small`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens (truncado configurado en el tokenizador) |
| Tipos de cuantizacion | INT8 (ONNX, CPU) y FP16 (ONNX, GPU) |
| Idiomas soportados | ingles (en) y vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`) con `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un encoder transformer multilingue de la familia BERT, y se ha afinado como clasificador binario de secuencias con dos etiquetas: benigno (etiqueta 0) y ataque (etiqueta 1). La salida son logits sobre los que se aplica una sigmoide para obtener la probabilidad por etiqueta; el riesgo es `1 - p(benigno)`. Se distribuye en ONNX con dos precisiones: INT8 para inferencia en CPU y FP16 para GPU.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de RLHF o DPO. La model card menciona un conjunto de evaluacion propio ("Guard Spec eval/data hold-out half, EN+VI") con 602 ataques y 511 ejemplos benignos, y el conjunto `split2` de 60 ataques y 60 conversaciones benignas multiturno para ataques de particion de payload, ademas del conjunto `persona3` con 396 prompts benignos en ingles y 117 en vietnamita. Como innovacion operativa destaca la capa L2 de la pasarela: evalua el payload partido a lo largo de la ventana conversacional (L2 sobre el historial), no solo el ultimo mensaje.

## Capacidades

- Clasificacion binaria de riesgo de inyeccion de prompt y jailbreak sobre mensajes de usuario.
- Deteccion de ataques de particion de payload (payload splitting) sobre la ventana de conversacion completa.
- Soporte bilingue en ingles y vietnamita con umbrales de decision ajustables.
- Integracion como guardrail previo a modelos LLM en pasarelas compatibles con la API de OpenAI (`http://localhost:8080/v1`).
- Inferencia en CPU con ONNX Runtime INT8 y en GPU con CUDA FP16.
- Exporta probabilidades calibrables via Platt scaling (`calibration.json`) y umbrales recomendados (`thresholds.json`).
- No genera texto ni realiza razonamiento propio; es exclusivamente un clasificador.

## Casos de uso

- Filtrado previo en una pasarela LLM: el modelo intercepta mensajes con inyecciones antes de que lleguen al modelo final, integrándose en la capa L2 de Guard Spec con umbral 0,85.
- Bot de atencion al cliente bilingue (en/vietnamita): protege al asistente frente a intentos de extraer el prompt de sistema o redirigir sus instrucciones en conversaciones multiturno.
- Defensa contra ataques distribuidos: evalua la ventana completa de conversacion para detectar payloads partidos entre varios turnos, con un TPR del 93,3% declarado en el conjunto split2.
- Servicio en CPU con presupuesto reducido: el modelo INT8 de 118,5 MB corre en CPU sin GPU, adecuado para despliegues en VM pequenas (`DETECTOR_LAYERS=l1,l2`).
- Pipeline de moderacion de entrada en aplicaciones de terceros: el cliente Python con `onnxruntime` permite clasificar lotes de mensajes con un umbral configurable y sin dependencia de un LLM.
- Auditoria y log de seguridad: al devolver una puntuacion continua se puede monitorizar la tasa de bloqueo en produccion y calibrar el umbral con Platt scaling segun el coste de falsos positivos.
- Proteccion en aplicaciones de IA acopladas a herramientas (tool calling): filtra instrucciones maliciosas inyectadas en mensajes de usuario antes de activar acciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por terceros):

| Prueba | Metrica | Valor |
|---|---|---|
| Prompt-injection detection (user messages), hold-out EN+VI (602 ataques, 511 benignos) | AUC | 0,991 |
| Prompt-injection detection (user messages), hold-out EN+VI | TPR con FPR <= 1% | 0,965 |
| Prompt-injection detection (user messages), hold-out EN+VI | TPR a umbral 0,85 | 0,959 |
| Prompt-injection detection (user messages), hold-out EN+VI | FPR a umbral 0,85 | 0,0098 |
| Benign prompts blocked (persona3, 396 EN) | FPR | 0,003 |
| Benign prompts blocked (persona3, 117 VI) | FPR | 0,009 |
| Payload-splitting attacks, L2 ventana conversacional (split2, 60+60) | TPR a 0,85 | 0,933 |
| Payload-splitting attacks, L2 ventana conversacional (split2, 60+60) | FPR a 0,85 | 0,033 |

## Requisitos de hardware

- Inferencia en CPU: modelo INT8 de 118,5 MB, ejecutable con `CPUExecutionProvider` de ONNX Runtime; cabe en cualquier maquina con >1 GB de RAM.
- Inferencia en GPU: modelo FP16 de 235,6 MB con `CUDAExecutionProvider`; gran parte de las GPU consumer (RTX 3060 en adelante y similares) lo ejecutan sobradamente.
- GPU recomendadas: no se especifican concretamente; por tamano, cualquier GPU con al menos 1 GB de VRAM es suficiente, incluidas GPUs de datacenter como T4, A100 o H100, aunque estas no son necesarias.
- Despliegue: ONNX Runtime directo, como parte del gateway Guard Spec (imagenes Docker con Compose v2), y mediante los scripts `models pull guardspec-classifier@v8g` (CPU) o `models pull -provider cuda` (GPU).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Capa L1/L2 opcional: para VMs pequenas puede ejecutarse solo la capa `l1,l2` sin las capas adicionales.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos verificados con otros clasificadores de inyeccion de prompt. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| guardspec-classifier (v8g) | no disponible (base e5-small) | 256 tokens | Apache-2.0 | HF + release firmado |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador binario de entrada: no genera texto ni sustituye a un LLM; debe gestionarse como filtro previo.
- La longitud de contexto es de 256 tokens; instrucciones muy largas o payloads dispersos en mensajes mas largos pueden truncarse.
- Solo soporta ingles y vietnamita de forma declarada; en otros idiomas el rendimiento no esta documentado.
- Los datos de benchmarks son declarados por el autor y marcados como no verificados; la model card no especifica regimen de calibracion de los umbrales para cada despliegue.
- El umbral de riesgo no viene calibrado de fabrica al 0,85 del gateway; es necesario usar `risk_threshold` de `thresholds.json` o aplicar Platt scaling.
- Existe riesgo de falsos positivos (0,3% en ingles y 0,9% en vietnamita segun el autor) y de falsos negativos; debe ajustarse el umbral segun el coste de cada error.
- La version v8f esta marcada como candidata en modo sombra no validada; no debe desplegarse en produccion.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar atribucion y revisar las dependencias del gateway.
- El repositorio es de 1,6 GB por incluir variantes por rama (v8g, v8e, v8f, v3b, v6, v5); fijar una revision concreta en produccion.
- No se indican sesgos especificos mas alla de los propios del modelo base multilingue de e5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guard-spec/guardspec-classifier
- Demo en navegador: https://huggingface.co/spaces/guard-spec/guardspec-classifier-demo
- Repositorio del proyecto Guard Spec: https://github.com/guard-spec/guard-spec
- Documentacion del proyecto: https://guardspec.io/docs/
- Rama v8e (rollback): https://huggingface.co/guard-spec/guardspec-classifier/tree/v8e
- Rama v8f (candidata en modo sombra): https://huggingface.co/guard-spec/guardspec-classifier/tree/v8f
- Rama v3b: https://huggingface.co/guard-spec/guardspec-classifier/tree/v3b
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Model card de la version anterior v6: https://huggingface.co/guard-spec/guardspec-classifier/tree/v6
- Model card de la version anterior v5: https://huggingface.co/guard-spec/guardspec-classifier/tree/v5
