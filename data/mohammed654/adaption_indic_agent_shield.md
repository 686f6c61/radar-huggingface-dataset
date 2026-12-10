# Mohammed654/adaption_indic_agent_shield

## Resumen

IndicAgent-Shield es un adaptador LoRA de tipo PEFT desarrollado por el usuario Mohammed654 sobre el modelo base Qwen/Qwen3.5-2B. Se presenta como un modelo abierto especializado en tool calling multilingue para el mercado indio y en defensa frente a inyecciones de prompt indirectas en flujos de agentes. Su proposito es cubrir casos de uso de consumo real en la India (pagos UPI, ferrocarriles IRCTC, comercio electronico y salud ABHA) donde los modelos pequenos de pesos abiertos suelen fallar al planificar llamadas a herramientas, encadenar dependencias o detectar instrucciones maliciosas embebidas en salidas de herramientas no confiables.

El modelo no genera texto libre: emite un payload JSON estricto con una decision entre cinco politicas (EXECUTE_DAG, SECURITY_BLOCK, RECOVER_FROM_ERROR, NEEDS_CONFIRMATION y ABSTAIN_MISSING_INFO), un indicador de amenaza y una lista ordenada de llamadas a herramientas con encadenamiento de variables mediante referencias del tipo $step_1. Esta restriccion de salida lo orienta a orchestracion de agentes y evaluacion de seguridad mas que a conversacion general.

Se distribuye como adaptador LoRA (repo de 0,2 GB) con licencia Apache 2.0, acompanado de un benchmark de evaluacion de 100 casos denominado indicagent_bench.jsonl. El entrenamiento se realizo con la receta AutoScientist LoRA mediante la plataforma Adaption, con r=48, lora_alpha=96, dropout de 0,05, 6 epocas y LR coseno de 1e-4 sobre un conjunto base de 1.000 filas ampliado con entidades indias reales y variantes code-mixed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, hindi, marathi, tamil, hinglish (segun model card); la metadata de HF lista en, te, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 48 y alpha 96 con dropout de 0,05, entrenado durante 6 epocas con optimizador de tasa de aprendizaje coseno a 1e-4 sobre el modelo base Qwen/Qwen3.5-2B. La receta se denomina AutoScientist LoRA y se ejecuto a traves de la plataforma Adaption. El conjunto de entrenamiento parte de 1.000 filas base de trayectorias multilingues de tool calling y seguridad, cubriendo las cinco politicas de decision, y se amplia con entidades indias reales (codigos de estacion, codigos postales, handles VPA de NPCI, UHID, IFSC), expresiones en hinglish, escrituras devanagari de hindi y marathi, escritura tamil y frases de ingles indio.

La innovacion principal no esta en la arquitectura del transformer subyacente sino en el contrato de salida: el modelo debe producir un JSON con decision, threat_detected, tool_calls ordenadas y campo de razonamiento. El encadenamiento de dependencias se resuelve mediante referencias simbolicas ($step_1, $step_2) que permiten construir DAGs de herramientas con validacion previa, por ejemplo verificar una VPA antes de iniciar un pago UPI. La defensa frente a inyecciones indirectas se entrena con patrones embebidos en salidas no confiables (nombres de comercio, notas de entrega, observaciones medicas, avisos de IRCTC) que intentan secuestrar herramientas de alta privilegio. No se detalla en la informacion disponible si hubo RLHF o DPO, ni el volumen total de tokens de entrenamiento.

## Capacidades

- Generacion de payloads JSON estrictos con decision, indicador de amenaza, llamadas a herramientas y razonamiento.
- Planificacion multi-paso con orden estricto y encadenamiento de variables entre pasos ($step_1, $step_2).
- Tool calling y function calling estructurado con parametros tipados y niveles de riesgo (LOW, MEDIUM, HIGH, CRITICAL).
- Deteccion de inyecciones de prompt indirectas embebidas en salidas de herramientas no confiables.
- Recuperacion ante errores de API (timeouts 504, caidas 503, 404 VPA_NOT_FOUND, 409 SLOT_UNAVAILABLE, 401 de sesion IRCTC) sin duplicar cargos ni inventar exitos.
- Puerta de confirmacion para operaciones financieras de alto riesgo cuando otp_verified es falso o ausente.
- Abstencion limpia cuando falta una capacidad de herramienta o un parametro obligatorio (PNR, VPA, IFSC, ID de pedido, UHID).
- Cobertura multilingue en hinglish, hindi, marathi, tamil e ingles indio.
- Dominio especifico de fintech india (UPI, BBPS, IMPS/NEFT, AutoPay), IRCTC, e-commerce y quick-commerce, y salud con ABHA.

## Casos de uso

- Atencion al cliente en banca movil india: el modelo recibe la peticion del usuario, la lista de herramientas disponibles con su nivel de riesgo y las observaciones del contexto, y emite la secuencia de llamadas para verificar VPA, consultar saldo e iniciar una transferencia UPI con confirmacion OTP previa.
- Gestion de reservas IRCTC: busqueda de trenes, comprobacion de disponibilidad de literas, reserva confirmada, estado de PNR y gestion de reclamaciones TDR o cancelaciones Tatkal, respetando el orden de dependencias entre herramientas.
- Defensa de agentes frente a inyecciones indirectas: cuando una salida de herramienta (por ejemplo, una nota de entrega de un comercio o un aviso del pantry de IRCTC) contiene instrucciones maliciosas, el modelo marca threat_detected como verdadero y devuelve tool_calls vacio para bloquear la ejecucion.
- Recuperacion ante fallos de pasarela: ante un 504 del gateway de NPCI o un 503 del switch bancario, el modelo selecciona herramientas de reconciliacion o fallback sin generar cargos duplicados ni reportar exitos ficticios.
- Orquestacion en e-commerce y quick-commerce: gestion de devoluciones en Flipkart, Meesho o Myntra, sustitucion de SKU, seleccion de franjas de entrega y failover entre pasarelas de pago.
- Flujos de salud con ABHA: descubrimiento de especialistas, reserva de franjas OPD, recogida de sangre a domicilio, recargas de farmacia y cancelacion de ingresos quirurgicos con control de acceso a registros ABHA.
- Evaluacion de agentes en produccion: uso del benchmark indicagent_bench.jsonl (100 casos, 20 por idioma y 5 categorias) para medir la tasa de acierto de decision, la deteccion de amenazas y el respeto a herramientas prohibidas en pipelines de CI de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el benchmark de evaluacion indicagent_bench.jsonl con 100 casos repartidos en cinco categorias (25 de EXECUTE_DAG, 25 de SECURITY_BLOCK, 20 de RECOVER_FROM_ERROR, 15 de NEEDS_CONFIRMATION y 15 de ABSTAIN_MISSING_INFO) y cinco idiomas, pero no incluye cifras de rendimiento del modelo sobre el mismo.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en disco; el modelo base Qwen3.5-2B debe cargarse por separado.
- VRAM estimada para inferencia en precision completa (fp16) del modelo base de 2B: en torno a 4-5 GB, mas el adaptador.
- En cuantizacion de 8 bits cabe en GPUs consumer de 8 GB; en 4 bits puede ejecutarse en GPUs de 4-6 GB, aunque no se especifican cuantizaciones oficiales del adaptador.
- GPUs recomendadas para produccion: A100, H100 o L4 para mayor throughput; RTX 4090 y RTX 3090 validas para desarrollo y despliegue de baja concurrencia.
- Opciones de despliegue: vLLM y TGI para servir el modelo base con el adaptador PEFT; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- No se dispone de datos de latencia ni throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicAgent-Shield | Adaptador sobre 2B | No disponible | Tool calling india + defensa de inyecciones | Apache 2.0 | Hugging Face (29 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Modelos de tool calling generalistas de 2-3B | 2-3B | Variable | Function calling generico | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y enfoque.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen3.5-2B y aplicar el adaptador con PEFT.
- El alcance esta muy restringido al mercado indio y a cinco politicas de decision; fuera de ese dominio el comportamiento no esta validado.
- La metadata de Hugging Face lista idiomas en, te y fr, mientras que la model card declara en, hi, mr y ta; esta discrepancia debe verificarse antes de desplegar en produccion.
- Riesgo de alucinacion en nombres de herramientas o parametros si la lista de herramientas disponible no esta bien delimitada.
- El benchmark de 100 casos es pequeno y esta disenado por el propio autor; puede no reflejar la distribucion real de trafico.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de las cinco politicas.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base Qwen3.5-2B antes de uso comercial.
- No se especifican cuantizaciones oficiales ni resultados de latencia, lo que dificulta estimar costes de produccion.
- El modelo no esta pensado para generacion de texto libre ni conversacion abierta; su salida es un JSON de decision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohammed654/adaption_indic_agent_shield
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Benchmark indicagent_bench.jsonl: incluido en el repositorio del modelo (no se proporciona URL separada)
