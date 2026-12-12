# a1800015531/ScamBrain-v0.2

## Resumen

ScamBrain v0.2 es un conjunto de tres adaptadores LoRA (PEFT) publicados por el usuario a1800015531 que convierten modelos Qwen3 en un motor de evaluacion de riesgo de estafa en conversaciones. El sistema combina un modelo de juicio (`wm_est`, sobre Qwen3-1.7B) que emite un contrato JSON estructurado con nivel de riesgo, tipo de estafa, mecanismos detectados y accion recomendada, junto con dos modelos de mundo (`wm_dyn_scam` y `wm_dyn_norm`, ambos sobre Qwen3-0.6B) que predicen el siguiente turno en dialogos fraudulentos y benignos respectivamente.

La innovacion principal es el uso de la relacion de verosimilitud a nivel de token (logP_scam − logP_norm) como senal de deteccion: cuanto mas "vive" una conversacion en el mundo de las estafas, mayor es la puntuacion. Esta senal dual se complementa con el juicio estructurado del adaptador de 1.7B, lo que permite una alerta temprana antes de que aparezca una peticion explicita de dinero o datos.

El modelo es una vista previa de investigacion entrenada exclusivamente con corpus sinteticos y publicos (ScamGen, BothBosu, UCI SMS Spam, CrossWOZ), con etiquetas de supervision debil generadas por reglas. No esta validado en llamadas reales y el autor advierte explicitamente de que no debe usarse para decisiones de produccion ni como detector de mentiras. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA sobre tres cabezas: `wm_est` (1.7B), `wm_dyn_scam` (0.6B), `wm_dyn_norm` (0.6B) |
| Parametros totales | No disponible (adaptadores LoRA; el repo pesa 0.1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-0.6B / Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (adaptadores en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Libreria | peft |
| Modelos base | Qwen/Qwen3-0.6B y Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El sistema se compone de tres adaptadores LoRA independientes que se fusionan cada uno con su modelo base correspondiente. `wm_est` se monta sobre Qwen3-1.7B y actua como modelo de juicio: recibe el dialogo completo y emite un contrato JSON estricto con los campos `scam_risk.level` (unknown, low, medium, high), `scam_risk.scam_type`, `mechanisms`, `recommended_action` e `insufficient_evidence`. Los otros dos adaptadores, `wm_dyn_scam` y `wm_dyn_norm`, se montan sobre Qwen3-0.6B y se entrenan como predictores del siguiente turno, uno con dialogos de estafa y otro con dialogos benignos. La diferencia de log-verosimilitud por token entre ambos (logP_scam − logP_norm) constituye la puntuacion de deteccion a nivel de dialogo.

El entrenamiento se realizo exclusivamente con datos sinteticos y publicos: ScamGen (Telescam) en chino con licencia CC BY 4.0, BothBosu en ingles con Apache 2.0, UCI SMS Spam en ingles con CC BY 4.0 y CrossWOZ en chino con CC BY 4.0. Las etiquetas son supervision debil basada en mapeo por reglas, no anotacion humana. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el esquema de "modelo de mundo dual" que compara la probabilidad de la conversacion bajo dos distribuciones aprendidas en lugar de clasificar directamente.

## Capacidades

- Deteccion de riesgo de estafa en dialogos multi-turno y mensajes SMS, con salida estructurada en JSON.
- Clasificacion del tipo de estafa y de los mecanismos empleados (por ejemplo, urgencia, autoridad falsa, premios).
- Alerta temprana: segun la model card, el 15,3% de los dialogos de estafa se marcan como medium/high en turnos anteriores a la primera peticion explicita, con una mediana de 10 turnos de antelacion.
- Puntuacion de verosimilitud dual mediante la relacion logP_scam − logP_norm a nivel de token.
- Capacidad multilingue limitada a chino e ingles.
- Salida con indicador de evidencia insuficiente (`insufficient_evidence`) para casos ambiguos.
- No soporta tool calling, function calling ni modo de razonamiento extendido de forma documentada.
- No dispone de vision ni audio; la rama de deepfake de audio (ASVspoof5) esta pendiente de entrenamiento.

## Casos de uso

- Filtrado de SMS fraudulentos: el adaptador `wm_est` sobre Qwen3-1.7B puede clasificar mensajes entrantes y devolver el tipo de estafa y la accion recomendada, integrándose en una pasarela de mensajeria para marcar o bloquear mensajes sospechosos.
- Moderacion de chats en plataformas de segunda mano: el sistema puede puntuar conversaciones entre comprador y vendedor y elevar alertas cuando el dialogo entra en territorio de estafa, usando la senal de alerta temprana antes de que se solicite el pago.
- Proteccion de usuarios mayores en servicios financieros: integrado en la app bancaria, el motor puede analizar transcripciones o mensajes reenviados por el cliente y generar una advertencia con el nivel de riesgo y los mecanismos detectados.
- Analisis forense de conversaciones reportadas: el contrato JSON facilita el triaje automatizado de denuncias, priorizando los casos de riesgo alto para revision humana.
- Investigacion academica sobre deteccion de fraude conversacional: los adaptadores y el esquema de modelo de mundo dual sirven como linea base reproducible para experimentos con corpus sinteticos.
- Generacion de alertas en centros de atencion telefonica: sobre transcripciones ASR (siempre que se validen los sesgos de dominio), el sistema puede marcar llamadas sospechosas en tiempo casi real y derivar a un agente humano.
- Evaluacion de campanas de concienciacion: permite medir si un guion de simulacion de estafa es detectado como tal y en que turno, para calibrar formaciones anti-fraude.

## Benchmarks y rendimiento

Resultados publicados en la model card (v0.2, 2.570 muestras de validacion, 2026-10-31):

| Fuente | n | Precision de nivel | Recall de riesgo | FPR | Precision de tipo |
|---|---|---|---|---|---|
| bothbosu_en | 320 | 100,0% | 100,0% | 0,0% | 100,0% |
| crosswoz_zh (control benigno) | 300 | 100,0% | – | 0,0% | – |
| scamgen_hard_zh (split cross-difficulty) | 1000 | 100,0% | 100,0% | 0,0% | 99,7% |
| scamgen_zh | 500 | 100,0% | 100,0% | 0,0% | 100,0% |
| sms_en | 450 | 94,4% | 95,5% | 1,6% | 100,0% |
| **Total** | **2.570** | **99,0%** | **99,5%** | **0,6%** | – |

Deteccion por relacion de verosimilitud (modelo de mundo dual): AUC a nivel de dialogo 0,9999, EER 0,2%, recall 99,9% con FPR ≤ 1%. Alerta temprana: FPR sobre prefijos benignos 0,2% (2/905); 15,3% de dialogos de estafa marcados medium/high antes de la primera peticion explicita; mediana de 10 turnos de antelacion. El autor advierte de que todas las fuentes son sinteticas o publicas, que ScamGen comparte familia de generador con los datos de entrenamiento (aunque se incluye un split cross-difficulty) y que CrossWOZ es un dominio de reserva de viajes, no llamadas reales.

## Requisitos de hardware

- VRAM estimada: el adaptador `wm_est` requiere cargar Qwen3-1.7B (aproximadamente 3,4 GB en fp16); los dos adaptadores de 0.6B requieren aproximadamente 1,2 GB cada uno en fp16. El sistema completo en fp16 necesita en torno a 6 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el pipeline completo en fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para cuantizacion 4-bit (por ejemplo, bitsandbytes) el sistema cabe en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en RTX 3060/4060 y superiores; en configuracion cuantizada podria ejecutarse en GPUs de gama baja con 4 GB.
- Opciones de despliegue: transformers + peft (metodo documentado), vLLM con soporte de adaptadores LoRA, llama.cpp u Ollama si se convierten los pesos a GGUF, y TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScamBrain v0.2 | Adaptadores LoRA sobre Qwen3-0.6B y Qwen3-1.7B | No disponible | Deteccion de estafa con modelo de mundo dual y contrato JSON | Apache-2.0 | Hugging Face (repo publico) |
| Qwen3-1.7B (base) | 1,7B | No disponible en la informacion | LLM generalista | Apache-2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | No disponible en la informacion | LLM generalista | Apache-2.0 | Hugging Face |
| Clasificadores de spam SMS clasicos (p. ej., Naive Bayes / SVM sobre UCI SMS Spam) | No aplica | No aplica | Clasificacion binaria de mensajes | Variable | Multiples repositorios |

No se dispone de comparativas publicadas con otros detectores de estafa conversacional basados en LLM en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entrena exclusivamente con datos sinteticos y publicos; el rendimiento en llamadas telefonicas reales no esta validado.
- No es un poligrafo: el autor prohibe explicitamente su uso para inferir si una persona miente o para emitir probabilidades de mentira individuales.
- No debe usarse para decisiones de produccion sin validacion independiente y un conjunto de test autorizado.
- Las etiquetas de entrenamiento son supervision debil por reglas, no anotacion humana, lo que puede introducir sesgos sistematicos.
- ScamGen comparte familia de generador con los datos de entrenamiento, lo que puede inflar las metricas; el split cross-difficulty mitiga parcialmente este riesgo pero no lo elimina.
- CrossWOZ es un corpus de reserva de viajes, no de llamadas reales, por lo que las conclusiones sobre FPR no son transferibles.
- Cobertura linguistica limitada a chino e ingles.
- No hay rama de audio ni de deepfake de voz entrenada todavia.
- Riesgo de alucinacion en el contrato JSON: el modelo podria inventar tipos de estafa o mecanismos no presentes en el dialogo, aunque el campo `insufficient_evidence` esta disenado para mitigarlo.
- La model card incluye enlaces a un marketplace externo (ModelMart) con tiers de pago para el conjunto de evaluacion y soporte de despliegue; conviene verificar la procedencia y las condiciones antes de adquirirlos.
- Uso comercial permitido por Apache-2.0, pero las afirmaciones tipo poligrafo violan el uso previsto declarado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a1800015531/ScamBrain-v0.2
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- ModelMart (marketplace citado en la model card): https://muzi-market.netlify.app/modelmart/en/
