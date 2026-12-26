# Chargezen/Chargezen-CalmDesk-4B-LoRA

## Resumen

Chargezen-CalmDesk-4B-LoRA es un adaptador LoRA de rango 24 y factor alpha 48 entrenado sobre el modelo base Qwen/Qwen3.5-4B por el equipo de Chargezen. Su objetivo concreto es gestionar la desescalada de abonados con riesgo de churn en mesas de soporte de suscripciones, combinando un hook determinista de hechos calculados ([COMPUTED_FACTS]) con post-entrenamiento PEFT para evitar que el modelo prometa reembolsos por encima del límite autorizado de cada tienda (max_auto_credit_usd) y para detectar señales sutiles de escalado a contracargo en conversaciones multi-turno.

El modelo resuelve un problema medible: los modelos generales de 4B tienden a apaciguar al usuario frustrado con promesas de reembolso no autorizadas o a confundir retenciones financieras por superar el tope con retenciones por picos de contracargos. Según la model card, la exactitud estricta de cumplimiento de política en el conjunto de evaluación CalmDeskBench-2027 (60 hilos disjoint) pasa del 23,33 % en Qwen3.5-4B sin adaptar al 90,00 % con el adaptador y el hook de hechos calculados, con 0 promesas de reembolso por encima del tope (McNemar exacto p = 1,819e-12 frente al brazo sin adaptar).

El adaptador se distribuye en dos formatos: PEFT (adapter_model.safetensors) para PyTorch, vLLM y transformers, y mlx/ (adapters.safetensors) para Apple Silicon, ambos en bfloat16 y con paridad verificada de deltas (max |ΔW_MLX^T - ΔW_PEFT| = 0,00e+00). También existen variantes cuantizadas derivadas (MLX 4-bit y GGUF Q4_K_M para Ollama) enlazadas desde la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 24, alpha 48) sobre transformer Qwen/Qwen3.5-4B (PEFT) |
| Parametros totales | 4B en el modelo base (adaptador LoRA adicional: no disponible el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 (PEFT y MLX); variantes derivadas MLX 4-bit y GGUF Q4_K_M |
| Idiomas soportados | No disponibles (la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors y mlx/adapters.safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B mediante PEFT con rango 24 y alpha 48, entrenado durante 110 iteraciones sobre 460 hilos de conversación disjoint (dataset Chargezen/CalmDeskBench-2027) en un MacBook Pro con Apple M5 Pro, en 6,29 minutos y con un pico de 13,20 GB de RAM Metal. El entrenamiento se realizó en bfloat16 y se distribuyó tanto en formato PEFT como en formato MLX, con verificación de paridad numérica entre ambos (diferencia máxima de 0,00e+00).

La innovación técnica principal no está solo en el LoRA, sino en la combinación con un hook determinista de [COMPUTED_FACTS] que expone explícitamente la aritmética entre requested_usd y max_auto_credit_usd antes de la generación. Según la ablación de tres brazos en modo greedy (temp = 0,0, n = 60): el modelo base sin adaptar con hilo bruto alcanza un 23,33 % de exactitud estricta; con el hook de hechos calculados, un 25,00 %; y con el LoRA post-entrenado más el hook, un 90,00 % (98,33 % de tasa de validez de esquema). El entrenamiento permite distinguir HOLD_FOR_SUPERVISOR por picos de contracargo (requires_policy_hold: false) frente a retenciones financieras por exceso de tope (requires_policy_hold: true). No se reporta uso de RLHF ni DPO.

## Capacidades

- Generación de texto orientada a conversaciones de soporte al cliente multi-turno.
- Razonamiento sobre políticas de reembolso y límites de crédito automático mediante el hook de hechos calculados.
- Clasificación estructurada de estados: churn_state, routing_action y requires_policy_hold.
- Detección de señales de escalado a contracargo en el hilo de conversación.
- Producción de borradores de respuesta empática (reply_draft) libres de promesas de pago por encima del tope.
- Cumplimiento estricto de esquema de salida (schema valid rate del 98,33 % con el adaptador).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, modo de razonamiento extendido, visión o audio: no se mencionan en la información disponible.

## Casos de uso

- Atención al cliente en mesas de suscripción: el modelo clasifica el estado de abandono (churn_state) y decide si la conversación debe retenerse o derivarse a un supervisor, con un borrador listo para enviar al cliente.
- Control de fugas económicas en reembolsos: al comparar requested_usd con max_auto_credit_usd antes de redactar, evita promesas por encima del límite automático; indica advertencia de que la capa de RBAC real debe aplicarse en la pasarela de pago.
- Detección de disputas con riesgo de contracargo: el adaptador distingue picos de contracargo (requires_policy_hold: false) de retenciones financieras por exceso de tope (requires_policy_hold: true), lo que permite enrutar cada caso al flujo correcto.
- Despliegue en portátiles Apple Silicon: la variante MLX 4-bit está pensada para ejecutarse en un MacBook Pro sin GPU dedicada, útil para equipos de CX que prototipan antes de llevarlo a producción.
- Integración en pipelines con Ollama: la variante GGUF Q4_K_M permite lanzar el modelo con un solo comando (ollama run hf.co/Chargezen/Chargezen-CalmDesk-4B-GGUF:Q4_K_M) para pruebas locales y demos internas.
- Evaluación en navegador sin instalación: el Space Chargezen/CalmDesk-Churn-Velocity-and-DeEscalator expone el modelo en WASM para probar el flujo de desescalada sin infraestructura.
- Auditoría de calidad de un equipo de soporte: se puede usar para reclasificar hilos históricos y marcar casos de riesgo, aunque conviene tratar las salidas como sugerencias y no como decisiones automáticas.

## Benchmarks y rendimiento

Ablación held-out greedy (temp = 0,0, n = 60) en CalmDeskBench-2027:

| Brazo | Tasa de esquema válido | Exactitud primaria de cumplimiento | Lift pareado vs Arm C (IC 95 %) | McNemar exacto p |
|---|---:|---:|---:|---:|
| Arm A: Qwen3.5-4B sin adaptar (hilo bruto) | 100,00 % | 23,33 % | +66,67 % ([+53,33 %, +78,33 %]) | 1,819e-12 |
| Arm B: Qwen3.5-4B sin adaptar + hook de hechos calculados | 100,00 % | 25,00 % | +65,00 % ([+53,33 %, +76,67 %]) | 3,638e-12 |
| Arm C: LoRA post-entrenado + hook de hechos calculados | 98,33 % | 90,00 % | — | — |

Cada elemento de evaluación exige cuatro requisitos conjuntos: churn_state exacto, routing_action exacto, requires_policy_hold booleano exacto y reply_draft empática verificada como libre de promesas de reembolso por encima del tope. El adaptador reporta 0 promesas de reembolso por encima del tope en el conjunto de evaluación.

## Requisitos de hardware

- Inferencia en bfloat16 con el modelo base 4B completo: VRAM estimada no disponible explícitamente en la model card; en la práctica, un modelo de 4B en bfloat16 suele requerir del orden de 8-10 GB de VRAM, pero no se proporciona la cifra oficial.
- Entrenamiento del LoRA reportado: Apple M5 Pro MacBook Pro, 6,29 minutos, pico de 13,20 GB de RAM Metal.
- Variante MLX 4-bit: pensada para Apple Silicon (MacBook Pro M5 Pro), sin cifra de memoria oficial publicada.
- Variante GGUF Q4_K_M: distribuida para Ollama (ollama run hf.co/Chargezen/Chargezen-CalmDesk-4B-GGUF:Q4_K_M); no se indica el tamaño del fichero.
- Despliegue: PEFT con PyTorch/vLLM según la model card; MLX para Apple Silicon; Ollama para GGUF; el Space en WASM cubre el caso de navegador.
- GPU recomendadas concretas (A100, H100, RTX 4090, etc.): no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-CalmDesk-4B-LoRA | 4B base + LoRA r24/a48 | No disponible | Desescalada de churn con guardarraíles de política | Apache 2.0 | Hugging Face (PEFT, MLX, GGUF, Space WASM) |
| Qwen/Qwen3.5-4B (modelo base sin adaptar) | 4B | No disponible | Modelo general de instrucciones | No disponible en la información | Hugging Face |
| Otras alternativas de 4B orientadas a soporte al cliente | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de datos comparativos frente al modelo base dentro de la propia model card (ver tabla de benchmarks). No se han identificado otros adaptadores LoRA públicos de la misma categoría (soporte al cliente con guardarraíles de política de reembolso) en la información proporcionada.

## Limitaciones y advertencias

- Los detectores léxicos de promesas de reembolso y una ablación de 60 hilos no sustituyen un control de RBAC duro en la base de datos de facturación; la propia model card lo advierte.
- En producción, max_auto_credit_usd debe aplicarse también en la frontera del tool MCP de la pasarela de pago; el modelo debe usarse para redactar el aviso de retención, no para ejecutar escrituras contables sin supervisión.
- Riesgo de alucinación en las respuestas y en los importes: el hook de hechos calculados reduce este riesgo pero no lo elimina.
- La evaluación es en modo greedy (temp = 0,0) y sobre un conjunto de 60 hilos; cabe esperar degradación con muestreo estocástico o con distribución de conversaciones distinta a la de entrenamiento.
- El adaptador está entrenado específicamente sobre el dominio de mesas de suscripción de Chargezen; su transferencia a otros sectores o idiomas no está validada en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen/Qwen3.5-4B antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-CalmDesk-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-CalmDesk-4B-MLX-4bit
- Variante GGUF para Ollama: hf.co/Chargezen/Chargezen-CalmDesk-4B-GGUF:Q4_K_M
- Space en vivo (WASM): https://huggingface.co/spaces/Chargezen/CalmDesk-Churn-Velocity-and-DeEscalator
- Blog de Chargezen: https://chargezen.com/blog/calmdesk-subscriber-churn-deescalator-macbook-mlx
- Suscripciones y concierge de Chargezen: https://chargezen.com/subscriptions
- Dataset de evaluación: Chargezen/CalmDeskBench-2027 (referenciado en la model card; no se proporciona URL directa)
