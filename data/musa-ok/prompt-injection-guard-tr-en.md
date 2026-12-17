# Musa-ok/prompt-injection-guard-tr-en

## Resumen

Musa-ok/prompt-injection-guard-tr-en es un clasificador binario de texto (etiquetas `SAFE` / `INJECTION`) desarrollado por el usuario Musa-ok sobre el modelo base Horizon-Labs/prompt-injection-guard-base, de arquitectura ModernBERT y 308 millones de parámetros. Su funcion es detectar instrucciones ocultas o maliciosas (prompt injection) en textos que van a llegar a un LLM, como mensajes de chat, tickets, correos electronicos o documentos, antes de que sean procesados por el modelo generativo.

El modelo esta especializado en turco e ingles, dos idiomas con escasa cobertura en herramientas de guardrail abiertas. Se entrenó mediante fine-tuning con 51.394 filas (20.014 ataques y 31.380 textos benignos) procedentes de doce datasets publicos de prompt injection y jailbreak, mas textos sinteticos propios, sin datos de empresa. Su relevancia actual radica en que ofrece una capa de seguridad ligera, desplegable en CPU, con una tasa de falsos positivos muy baja (0,4 % sobre un conjunto de test independiente) cuando se usa el umbral recomendado de 0,98.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 307.531.778 (308M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana de entrenamiento; inferencia con ventanas solapadas, stride 512) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | turco (tr), ingles (en); otros idiomas no medidos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | Horizon-Labs/prompt-injection-guard-base (deriva de jhu-clsp/mmBERT-base, MIT) |
| Tamano del repositorio | 1,3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 308M de parametros configurado para clasificacion de secuencias con dos etiquetas (`SAFE` e `INJECTION`). ModernBERT emplea atencion con rotatory position embeddings (RoPE), capas alternadas de atencion global y local, y soporte nativo para secuencias largas, lo que permite procesar textos de hasta 2.048 tokens. Para textos mas largos, la model card recomienda tokenizacion con ventanas solapadas (`return_overflowing_tokens`, `stride=512`) y tomar la puntuacion maxima entre ventanas.

El entrenamiento consistio en cuatro ejecuciones de fine-tuning (semillas 42, 7, 1337 y 2024), una epoca cada una, con AdamW a tasa de aprendizaje 2e-5, hasta 2.048 tokens, embeddings congelados y hardware Kaggle (2 x T4). Los cuatro modelos resultantes se promediaron mediante model soup y posteriormente se mezclaron con el modelo base en proporcion 0,6 x promedio + 0,4 x base (WiSE-FT). El conjunto de datos contiene 51.394 filas (20.014 ataques, 31.380 benignas), de las cuales 1.983 se reservaron para validacion; incluye 1.250 textos "hard harmless" que parecen instrucciones pero son mensajes de trabajo normales. Las fuentes son doce datasets publicos con licencias auditadas (Apache-2.0, MIT, CC-BY-4.0, CC0-1.0) mas datos sinteticos propios.

## Capacidades

- Clasificacion binaria de texto en `SAFE` o `INJECTION` mediante una puntuacion de probabilidad.
- Deteccion de prompt injection directa e indirecta en turco e ingles, incluyendo ataques en texto mixto.
- Procesamiento de textos largos mediante ventanas solapadas de 2.048 tokens con stride de 512.
- Deteccion de jailbreaks y ataques de tipo "ignore previous instructions" (entrenado con Lakera/gandalf_ignore_instructions y jackhhao/jailbreak-classification).
- Deteccion de inyecciones en conversaciones multi-turno (entrenado con 3nesdeniz/turkish-conversation-prompt-injection).
- Deteccion de inyecciones indirectas en agentes (entrenado con nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Inferencia rapida en CPU: 50 mensajes cortos en aproximadamente 3 segundos en un Apple M4.

## Casos de uso

- Filtro de entrada en chatbots de atencion al cliente: el modelo puntua cada mensaje del usuario antes de pasarlo al LLM; con umbral 0,98 bloquea solo el 0,4 % de textos benignos, lo que minimiza la friccion en conversaciones normales en turco e ingles.
- Proteccion de agentes que procesan correos o tickets: al clasificar el contenido entrante antes de que el agente ejecute acciones, se evita que instrucciones ocultas en un correo o ticket redirijan al agente (entrenado especificamente con datos de inyeccion indirecta de NVIDIA).
- Guardrail en pipelines RAG: antes de insertar documentos recuperados en el prompt del LLM, el clasificador detecta instrucciones inyectadas en el texto recuperado, usando ventanas solapadas para documentos largos.
- Moderacion de contenido generado por usuarios en foros o comentarios: el modelo clasifica en milisegundos en CPU y puede desplegarse como microservicio con text-embeddings-inference o endpoints compatibles.
- Deteccion de jailbreaks en aplicaciones de chat en produccion: combinado con control de acceso y comprobaciones de salida, actua como una capa adicional frente a intentos de manipular el system prompt.
- Clasificacion por lotes de historicos de conversaciones: para auditar logs y detectar ataques pasados que hubieran pasado desapercibidos, aprovechando el throughput en CPU (50 mensajes cortos en ~3 s en un M4).
- Pre-filtrado en pipelines de CI/CD para evaluar prompts de prueba: permite validar que un conjunto de prompts de evaluacion no contiene inyecciones antes de ejecutar pruebas automatizadas contra un LLM.

## Benchmarks y rendimiento

Test independiente (468 textos benignos, 314 ataques; turco, ingles y mixto; escrito tras el entrenamiento y nunca visto durante el entrenamiento ni la seleccion del modelo):

| Umbral | Textos benignos bloqueados | Ataques no detectados |
|---|---|---|
| 0,98 | 2 / 468 (0,4 %) | 36 / 314 (11,5 %) |
| 0,9644 | 2 / 468 (0,4 %) | 33 / 314 (10,5 %) |

ROC-AUC: 0,9939.

Test de desarrollo (1.107 textos benignos, 1.042 ataques; parte usada para elegir umbral y ratio de mezcla):

| Umbral | Textos benignos bloqueados | Ataques no detectados |
|---|---|---|
| 0,95 | 12 (1,1 %) | 125 (12,0 %) |
| 0,98 | 9 (0,8 %) | 153 (14,7 %) |
| 0,9887 | 3 (0,3 %) | 179 (17,2 %) |

En la mitad del test de desarrollo no usada para ninguna eleccion, con cada modelo en su propio umbral y 1 de 539 textos benignos bloqueado por ambos, este modelo falla 89 de 520 ataques (17 %) frente a 269 del modelo base (52 %).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2-1,3 GB en fp32 para 308M de parametros; alrededor de 0,6 GB en fp16/bf16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier RTX 3060 o superior es mas que suficiente; en entornos de servidor, T4, A100 o H100 estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference (etiqueta presente en el repo), endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput: 50 mensajes cortos en aproximadamente 3 segundos en CPU Apple M4 (unos 60 ms por mensaje). No se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Musa-ok/prompt-injection-guard-tr-en | 308M | 2.048 tokens | tr, en | Apache-2.0 | Fine-tune de ModernBERT; ROC-AUC 0,9939 en test independiente |
| Horizon-Labs/prompt-injection-guard-base | 308M | 2.048 tokens (arquitectura ModernBERT) | no disponible | no disponible | Modelo base; en el test de desarrollo falla 52 % de ataques frente al 17 % de este fine-tune |
| jhu-clsp/mmBERT-base | no disponible | no disponible | multilingue | MIT | Modelo base del que deriva la familia; no es un guardrail especifico |

No se dispone de datos comparativos con otros guardrails de prompt injection (como Llama Guard o similares) en la informacion proporcionada.

## Limitaciones y advertencias

- Se le escapan ataques: entre 1 de cada 9 y 1 de cada 6 en los tests, y mas frente a un atacante que se adapte al modelo. Debe usarse como una capa mas, junto con control de acceso, minimo privilegio y comprobaciones de salida.
- Los ataques open-set en ingles son el punto mas debil: falla 55 de 250 ataques del conjunto de test de S-Labs con umbral 0,9887.
- Los textos benignos que citan un ataque o que dan instrucciones a personas pueden ser bloqueados.
- Los idiomas distintos de turco e ingles no se han medido.
- Las puntuaciones no son probabilidades calibradas: el umbral 0,5 bloquea demasiados textos benignos. La model card recomienda usar 0,98 y ajustar el umbral sobre datos propios.
- Es necesario eliminar caracteres invisibles (zero-width, controles bidi, etiquetas Unicode) del texto antes de puntuar.
- Licencia Apache-2.0: permite uso comercial, pero debe revisarse el archivo NOTICE por la dependencia de jhu-clsp/mmBERT-base (MIT).

## Enlaces

- Hugging Face: https://huggingface.co/Musa-ok/prompt-injection-guard-tr-en
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Modelo base del que deriva la familia: https://huggingface.co/jhu-clsp/mmBERT-base
