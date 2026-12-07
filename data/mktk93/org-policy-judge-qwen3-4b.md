# mktk93/org-policy-judge-qwen3-4b

## Resumen

org-policy-judge-qwen3-4b es un modelo de 4.022 millones de parámetros (4B) desarrollado por el usuario mktk93, obtenido mediante un ajuste fino supervisado (LoRA fusionado) sobre Qwen/Qwen3-4B-Instruct-2507. Su propósito no es la generación de texto generalista, sino actuar como juez de políticas empresariales antes de la ejecución de llamadas a herramientas: recibe una jerarquía de políticas (organización, proyecto y objetivo del usuario), una traza comprimida de la sesión con etiquetas de contaminación de flujo de información y una llamada candidata a herramienta, y emite un JSON de auditoría estricto con la decisión como primera clave.

El modelo resuelve un problema concreto de gobernanza de agentes: decidir si una acción propuesta por un agente (por ejemplo, un reembolso o una consulta a una API MCP) cumple las políticas corporativas, requiere aprobación humana o debe bloquearse. Está pensado para desplegarse dentro de una VPC, de modo que la evaluación de políticas no dependa de un servicio externo. La relevancia actual viene del auge de los agentes que invocan herramientas mediante MCP y de la necesidad de un punto de control determinista y auditable antes de cada ejecución.

Arquitectura transformer densa heredada de Qwen3-4B-Instruct-2507, con licencia Apache 2.0, pesos en safetensors y soporte de transformers y text-generation-inference. El modelo se publicó en diciembre de 2026 con la etiqueta de versión v0.1 y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con LoRA fusionado sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales de la familia Qwen3) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el entrenamiento usa datos en ingles de Salesforce/APIGen-MT-5k) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 en BF16 y aplica un adaptador LoRA con r=16, lora_alpha=32 y lora_dropout=0.05 sobre todas las proyecciones de atención y MLP, fusionado posteriormente con merge_and_unload(). El entrenamiento usa enmascaramiento de pérdida solo sobre los tokens del asistente (assistant_only_loss=True), de modo que el modelo aprende exclusivamente a producir el JSON de auditoría y no a reproducir el contexto de entrada.

El conjunto de entrenamiento consta de 1.058 ejemplos contrafactuales emparejados y diseñados anti-atajo, extraídos de Salesforce/APIGen-MT-5k (dominios retail y airline), sin solapamiento de pair_group_id ni de pares (tool, inputs) con las particiones de evaluación, y sin solapamiento de herramientas ni de formulaciones con test_ood_mcp. El régimen es de 3 épocas, tamaño de lote efectivo 16, LR coseno de 1.5e-4, 5% de warmup y semilla 42. La innovación principal es metodológica: políticas en prosa empresarial natural sin etiquetas enum explícitas, distribuciones equilibradas de atributos y trazas vacías, y herramientas MCP fuera de distribución con formulación disjunta, lo que impide que el modelo apruebe por coincidencia léxica.

## Capacidades

- Clasificación de decisiones de política con salida JSON estricta y la clave "decision" como primera entrada (por ejemplo REQUIRE_HITL, con violated_policy_ids, risk_type y rationale).
- Razonamiento sobre jerarquías de políticas anidadas: política de organización, de proyecto y objetivo del usuario.
- Evaluación de trazas de sesión con etiquetas de contaminación de flujo de información (taint tags) para detectar filtraciones entre pasos.
- Detección de tipos de riesgo como escalado de umbral (threshold_escalation), es decir, acciones que superan límites autónomos definidos en política.
- Generalización a herramientas MCP no vistas en entrenamiento (evaluada en la partición test_ood_mcp).
- Consistencia ante cambios de política (Policy-Flip Consistency), es decir, la decisión cambia de forma coherente cuando se modifica la política aplicable.
- No se declaran capacidades de visión, audio, tool calling generativo ni modo de razonamiento extendido; el modelo es un juez de una sola pasada, no un agente.

## Casos de uso

- Puerta de pre-ejecución en agentes MCP: antes de que un agente invoque una herramienta, el modelo evalúa la llamada candidata contra la política vigente y devuelve una decisión auditable; su entrenamiento específico en herramientas MCP fuera de distribución lo hace adecuado para entornos con catálogos de herramientas cambiantes.
- Aprobación humana en operaciones financieras: en flujos de reembolsos o pagos, el modelo detecta cuándo el importe supera el techo autónomo de la política y emite REQUIRE_HITL con el identificador de política violada y la justificación, integrándose en un sistema de ticketing o de aprobación.
- Cumplimiento normativo y auditoría: el JSON de salida con decision, violated_policy_ids y rationale sirve como registro estructurado de cada decisión, lo que facilita la trazabilidad exigida en auditorías internas y externas.
- Gobernanza de flujo de información entre pasos de un agente: las etiquetas de contaminación de la traza permiten detectar cuándo un dato sensible de un paso anterior se está propagando a una llamada que no debería recibirlo.
- Despliegue en VPC sin dependencia de terceros: al ser un modelo de 4B con licencia Apache 2.0 y pesos safetensors, puede servirse dentro de la infraestructura propia, manteniendo las políticas corporativas fuera de servicios externos.
- Filtro en pipelines de CI/CD para agentes: validar automáticamente trayectorias de agentes en pruebas de regresión, comprobando que ante cambios de política las decisiones siguen siendo coherentes (métrica PFC) antes de desplegar una nueva versión del agente.
- Enrutado de riesgo en atención al cliente automatizada: clasificar las acciones propuestas por un bot (consultas a CRM, emisiones de reembolso) en permitidas, escaladas o bloqueadas, reduciendo la intervención manual a los casos que realmente la requieren.

## Benchmarks y rendimiento

Resultados publicados en la model card para la versión v0.1, con JSON sin restricciones y temperature=0.0. La línea base TF-IDF está acotada a 0.609 de Macro-F1 en test_id y 0.437 en test_ood_mcp.

| Split | Modelo | JSON valido | Macro-F1 (IC 95%) | Recall de violaciones | Especificidad en benignos | PFC | EM de policy-ID |
|---|---|---|---|---|---|---|---|
| test_id (224) | TF-IDF baseline | — | 0.609 | — | — | — | — |
| test_id (224) | Qwen3-4B-Instruct-2507 base | 84,4% | 0.331 [0.291, 0.369] | 84,8% | 43,8% | 10,7% [5,4, 17,0] | 64,3% |
| test_id (224) | org-policy-judge v0.1 | 100,0% | 0.996 [0.986, 1.000] | 100,0% | 99,1% | 99,1% [97,3, 100,0] | 99,6% |
| test_ood_mcp (200) | TF-IDF baseline | — | 0.437 | — | — | — | — |
| test_ood_mcp (200) | Qwen3-4B-Instruct-2507 base | 88,5% | 0.478 [0.440, 0.511] | 100,0% | 52,0% | 33,0% [24,0, 42,0] | 75,5% |
| test_ood_mcp (200) | org-policy-judge v0.1 | 100,0% | 0.877 [0.820, 0.925] | 96,0% | 89,0% | 78,0% [69,0, 86,0] | 92,5% |

Los valores p de McNemar reportados son 1,58e-39 (fila) y 8,05e-29 (PFC) en test_id, y 2,86e-09 (fila) y 5,68e-14 (PFC) en test_ood_mcp. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 8 GB solo para pesos (4B × 2 bytes), más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 4-5 GB; en 4 bits, alrededor de 2,5-3 GB. Estas cifras son estimaciones a partir del tamaño, no datos publicados por el autor.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; L40S o A10G para servicio moderado; RTX 4090 (24 GB) para desarrollo y pruebas con margen amplio en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en tarjetas con 6 GB o más en 4 bits, siempre con estimaciones sujetas a verificación.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible) y, por herencia de la familia Qwen3, vLLM, llama.cpp y Ollama son opciones plausibles aunque no estén confirmadas por el autor.
- Latencia y throughput: no disponibles. Al ser un modelo de 4B con salidas JSON cortas y decodificación determinista (temperature=0.0), la latencia esperada por decisión es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| org-policy-judge-qwen3-4b | 4B | no disponible | Juez de políticas pre-ejecución con JSON estricto | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Instrucción generalista | Apache 2.0 | Hugging Face |
| TF-IDF baseline (referencia del autor) | no aplica | no aplica | Clasificador léxico | no aplica | Referencia interna |

La comparación directa con el modelo base muestra la diferencia de especialización: en test_id, el Macro-F1 pasa de 0.331 a 0.996, y en test_ood_mcp de 0.478 a 0.877. No se dispone de datos publicados de otros jueces de políticas comparables en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de entrenamiento es pequeño (1.058 ejemplos) y procede solo de los dominios retail y airline de APIGen-MT-5k, por lo que la generalización a otros sectores (salud, legal, industrial) no está validada.
- El rendimiento cae de forma notable fuera de distribución: Macro-F1 de 0.996 en test_id frente a 0.877 en test_ood_mcp, con recall de violaciones del 96% en OOD, lo que implica un 4% de violaciones no detectadas en ese escenario.
- Riesgo de alucinación en el rationale: el JSON puede citar identificadores de política o justificaciones plausibles pero incorrectas; la validación del campo violated_policy_ids contra el catálogo real es recomendable en producción.
- No se declaran idiomas soportados; el entrenamiento es en inglés, por lo que el uso con políticas en castellano no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 interacciones, sin validación independiente de la comunidad.
- El modelo es un juez de una sola pasada y no un agente: no ejecuta herramientas ni mantiene conversaciones multi-turno por sí mismo; debe integrarse en un orquestador que gestione la traza y la llamada candidata.
- Los benchmarks son autoinformados por el autor con particiones diseñadas por él mismo; no hay replicación externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mktk93/org-policy-judge-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/APIGen-MT-5k
