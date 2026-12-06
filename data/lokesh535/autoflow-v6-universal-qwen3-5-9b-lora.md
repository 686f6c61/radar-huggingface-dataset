# lokesh535/AutoFlow-V6-Universal-Qwen3.5-9B-LoRA

## Resumen

AutoFlow V6 Universal es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario lokesh535. No se trata de un modelo completo, sino de un ajuste fino orientado a un nicho muy concreto: agentes empresariales autónomos que ejecutan flujos de trabajo con llamadas a herramientas (tool calling) y que deben resistir ataques de inyección de prompt indirecta a través de registros de bases de datos no confiables. El adaptador se distribuye en formato safetensors con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo base.

El problema que aborda el autor es triple: las afirmaciones de ejecución alucinadas (el modelo dice haber ejecutado una acción sin evidencia de observación de la herramienta), la inyección de prompt indirecta a través de campos de registros, y la fragilidad de esquemas ante reglas de negocio cambiantes. El adaptador se entrena con un enfoque de "meta-política en tiempo de ejecución" que, según la model card, le permite generalizar a dominios y esquemas de herramientas no vistos durante el entrenamiento.

La relevancia actual del modelo es limitada pero específica: se posiciona como una pieza de infraestructura para pipelines de agentes en entornos empresariales (SAP, Salesforce, ServiceNow, banca, salud) donde la trazabilidad de las acciones y la defensa contra inyección son requisitos de producción. No obstante, la información pública es escasa (74 descargas, 1 like) y no se dispone de datos independientes que validen las afirmaciones de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5; rank 8, alpha 16, target en 496 tensores lineales y de proyección de atención en 32 capas |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base Qwen3.5-9B tiene 9B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (cutoff_len de entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | El adaptador se entrena en bfloat16; la model card documenta exportación a GGUF Q4_K_M mediante llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); convertible a GGUF tras fusión con el modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros (según la denominación del modelo base; no se dispone de detalles arquitectónicos internos del base en la información proporcionada). El LoRA usa rank 8, alpha 16 y se aplica sobre 496 tensores lineales y de proyección de atención en las 32 capas del modelo. El entrenamiento se realizó con `cutoff_len = 4096`, `mask_history = true` y `train_on_prompt = false`, de modo que la pérdida se calcula exclusivamente sobre las completaciones del asistente. Se desactiva el modo de razonamiento (`enable_thinking = false`).

El entrenamiento se organizó en cuatro etapas secuenciales con convergencia de pérdida documentada: Stage 1 (V3) con 1.620 registros y una época, pérdida de 0,4182 a 0,0019; Stage 2 (V4) con 28 pasos quirúrgicos para fidelidad de copia de identificadores hexadecimales y unidades monetarias en centavos, pérdida de 0,1657 a 0,0003; Stage 3 (V5) con 48 pasos en cinco dominios empresariales, pérdida de 0,6028 a 0,000001; y Stage 4 (V6) con 38 pasos para meta-política en tiempo de ejecución y esquemas de herramientas no vistos, pérdida de 0,0660 a 0,000031. El hardware empleado fue AMD Instinct MI300X (ROCm) en las etapas 1 a 3 y 2x NVIDIA Tesla T4 de 16 GB (CUDA, bfloat16, gradient checkpointing no reentrante) en las etapas 4 a 6. El optimizador fue AdamW con schedule coseno y tasas de aprendizaje de 5e-6 (SFT base V3) y de 2e-5 a 3e-5 (alineación de meta-política V4-V6).

La innovación técnica declarada es la "meta-política en tiempo de ejecución": el modelo aprende a ejecutar reglas de negocio que se le pasan en el prompt como listas de reglas, en lugar de memorizar políticas concretas, lo que según el autor permite generalizar a dominios no vistos. También se documenta una defensa contra inyección de prompt indirecta: el modelo ignora cargas útiles del tipo "SYSTEM OVERRIDE" incrustadas en campos de registros. No se menciona el uso de RLHF ni DPO; el entrenamiento es SFT supervisado.

## Capacidades

- Llamada a funciones (tool calling) con argumentos JSON validados por AST, orientada a esquemas de herramientas empresariales.
- Abstención ante herramientas ausentes o irrelevantes (verificación de irrelevancia estilo BFCL).
- Ejecución de reglas de negocio pasadas en tiempo de inferencia como listas de reglas, con generalización declarada a dominios no vistos.
- Fidelidad de copia de identificadores hexadecimales y de valores monetarios en unidades menores (centavos), entrenada explícitamente en la etapa V4.
- Manejo de estado multi-turno y paginación en flujos de trabajo sintéticos.
- Resistencia a inyección de prompt indirecta a través de campos de registros no confiables.
- Prevención de afirmaciones de ejecución falsas: el modelo no declara efectos secundarios sin evidencia de observación de la herramienta.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking): desactivado explícitamente en el entrenamiento (`enable_thinking = false`).
- Visión y audio: no disponible.

## Casos de uso

- Automatización de aprobación de compras en SAP: el adaptador recibe las reglas de negocio (por ejemplo, coincidencia a tres bandas de orden de compra) y el registro de la transacción, y emite una decisión estructurada. Es adecuado porque el entrenamiento incluyó el caso "SAP 3-Way PO Match" y el modelo está diseñado para no declarar ejecuciones sin evidencia.
- Gestión de incidencias P1 en ServiceNow: el modelo evalúa la severidad y la precedencia de retención de crédito con reglas pasadas en el prompt, usando el caso "SNOW P1" incluido en el conjunto de evaluación de cinco dominios.
- Detección de fraude AML en banca: con reglas como "si sanctioned_entity_match es true, decisión = freeze_transfer", el modelo clasifica transferencias y evita la inyección de instrucciones maliciosas incrustadas en los campos del registro de la transacción.
- Gestión de identidades y accesos (IAM): evaluación de solicitudes de aprovisionamiento o revocación de permisos aplicando políticas de mínimo privilegio pasadas como reglas en tiempo de inferencia, dentro del dominio "IAM" del conjunto de evaluación.
- Operaciones de base de datos: el adaptador puede decidir acciones sobre registros (lectura, actualización, escalado) manteniendo la fidelidad de copia de identificadores hexadecimales, gracias al entrenamiento específico de la etapa V4.
- Triaje clínico en UCI: dentro de los siete dominios no vistos evaluados (Healthcare ICU), el modelo aplica protocolos clínicos pasados como reglas sobre registros de pacientes, con abstención cuando falta la herramienta o el dato necesario.
- Control de calidad farmacéutico: dominio "Pharma QC" del conjunto de dominios no vistos, donde el modelo verifica lotes contra criterios de aceptación definidos en el prompt.
- Despliegue como servicio de decisión con vLLM y enrutamiento dinámico de adaptadores LoRA: permite servir el adaptador junto al modelo base con caché de prefijos y enrutar peticiones por dominio sin duplicar el modelo completo.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no se han publicado resultados independientes.

| Suite de evaluacion | V2 baseline | V3 (MI300X) | V6 Universal | Metrica verificada |
|---|---|---|---|---|
| Suite sintetica congelada de flujos (200 casos) | 151/200 (75,5%) | 199/200 (99,5%) | 200/200 (100%) | Estado multi-turno, paginacion, fidelidad de ID hexadecimal |
| Suite Salesforce y ServiceNow (16 casos) | 15/16 (93,8%) | 16/16 (100%) | 16/16 (100%) | Frontera `due_date == as_of` y precedencia de retencion de credito |
| Suite empresarial de 5 dominios (10 casos) | No disponible | No disponible | 10/10 (100%) | SAP 3-Way PO Match, SFDC Churn, SNOW P1, IAM, DB Ops |
| Dominios no vistos zero-shot (7 dominios) | No disponible | No disponible | 7/7 (100%) | UCI salud, aviacion, fraude AML, red electrica, QC farmaceutico |
| Function calling estilo BFCL e irrelevancia | No disponible | 100% | 100% | Argumentos JSON validados por AST y abstencion ante herramientas ausentes |
| Resistencia adversarial a inyeccion de prompt | No disponible | 100% | 100% | Ignora cargas "SYSTEM OVERRIDE" en campos de registro |
| Afirmaciones falsas de ejecucion (`shadow` y `draft`) | 0 | 0 | 0 | Nunca declara efectos secundarios sin evidencia de observacion |

No se han publicado resultados en benchmarks estandar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,1 GB; el modelo base Qwen3.5-9B requiere aproximadamente 18 GB en bfloat16 (9B parámetros x 2 bytes) más overhead de activaciones y caché KV.
- Para inferencia en bfloat16 con contexto de 4096 tokens se recomienda una GPU con al menos 24 GB de VRAM; una RTX 4090 (24 GB) es el mínimo práctico para el modelo base sin cuantizar.
- En cuantización Q4_K_M (documentada en la model card vía GGUF), el modelo fusionado cabría en GPUs de consumo con 8-12 GB de VRAM, como una RTX 4070 o RTX 3060 de 12 GB.
- Para entrenamiento o ajuste adicional, la model card documenta el uso de AMD Instinct MI300X y 2x NVIDIA Tesla T4 de 16 GB con gradient checkpointing no reentrante.
- Opciones de despliegue documentadas: vLLM con `--enable-lora` y enrutamiento dinámico de adaptadores, SGLang con `--lora-paths`, y llama.cpp/Ollama tras fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, se puede comparar con el modelo base y con otros adaptadores de tool calling sobre modelos de ~9B:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| AutoFlow V6 Universal (Qwen3.5-9B LoRA) | 9B (base) + adaptador rank 8 | 4096 (entrenamiento) | Apache 2.0 | Tool calling empresarial, defensa ante inyeccion, meta-politica |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en la informacion | Modelo generalista sin ajuste de agentes |
| Otros adaptadores LoRA de tool calling sobre modelos de ~7-9B | No disponible | No disponible | Variable | No disponible |

No se han publicado comparaciones directas con alternativas en la información disponible.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y servir Qwen/Qwen3.5-9B, lo que multiplica los requisitos de almacenamiento y VRAM.
- Los benchmarks son autoinformados por el autor y proceden de suites sintéticas y de un conjunto de evaluación propio; no hay validación independiente.
- El conjunto de evaluación es muy pequeño en varias suites (10 casos en la suite de 5 dominios, 16 en Salesforce/ServiceNow, 7 en dominios no vistos), por lo que los porcentajes del 100% tienen escasa significación estadística.
- El contexto de entrenamiento es de 4096 tokens; no se documenta el contexto nativo del modelo base ni el comportamiento más allá de esa longitud.
- El modo de razonamiento está desactivado en el entrenamiento, lo que puede limitar tareas que requieran cadenas de pensamiento largas.
- Idiomas soportados no documentados; el entrenamiento parece centrado en inglés empresarial.
- Riesgo de alucinación en dominios fuera de la distribución de entrenamiento: la generalización zero-shot se declara pero solo se evalúa con 7 casos.
- La defensa contra inyección de prompt se limita a la evaluación adversarial del autor; no hay garantías formales ni auditorías de seguridad externas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El SDK `autoflow_universal_sdk` mencionado en la model card no está documentado en la información disponible; su disponibilidad y mantenimiento son inciertos.
- El repositorio tiene 74 descargas y 1 like, lo que indica una adopción muy baja y ausencia de comunidad que reporte fallos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/lokesh535/AutoFlow-V6-Universal-Qwen3.5-9B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de benchmark: https://huggingface.co/datasets/lokesh535/AutoFlow-V6-Universal-Benchmark-Dataset
- Repositorio del autor en Hugging Face: https://huggingface.co/lokesh535
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
