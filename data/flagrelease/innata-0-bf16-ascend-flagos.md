# FlagRelease/Innata-0-BF16-ascend-FlagOS

## Resumen
Innata-0 es un sistema de mundo encarnado (embodied world system) desarrollado por BAAI (Beijing Academy of Artificial Intelligence) y distribuido en esta ficha por la plataforma FlagRelease como adaptación para chips Ascend (Huawei). El repositorio contiene los pesos en BF16 del modelo Innata-0, orientado a tres capacidades nucleares: comprensión del entorno, predicción visual condicionada por acciones y generación de acciones robóticas. El paquete se publica como parte del ecosistema FlagOS, que ofrece adaptación multi-chip (NVIDIA, MetaX, Hygon, Ascend, Moore Threads y T-Head) con soporte de despliegue el día 0.

La arquitectura principal, denominada Innata-0-WAM, emplea un diseño Mixture-of-Transformers de tres torres que modela conjuntamente comprensión del mundo, predicción visual y generación de acción y tacto. Se complementa con Innata-0-Agent, un componente de agente responsable de planificación, validación de ejecución, recuperación de errores y acumulación de experiencia reutilizable. En el benchmark RoboCasa365, el sistema completo eleva la tasa de éxito de tareas del 60,2 % al 65,4 %, y en tareas composicionales no vistas del 32,4 % al 43,6 %.

La relevancia de esta variante concreta radica en que demuestra la portabilidad del modelo sobre hardware Ascend 910C mediante el stack FlagOS (FlagGems, FlagTree, FlagCX, FlagScale y vllm-plugin-fl), un paso relevante para la evaluación de modelos encarnados en plataformas de cómputo heterogéneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers de tres torres (Innata-0-WAM) + agente Innata-0-Agent |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en este repositorio) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Innata-0 se articula en torno a dos componentes co-diseñados. El modelo base, Innata-0-WAM, es un Mixture-of-Transformers de tres torres que procesa de forma conjunta la comprensión del mundo (entendimiento visual y semántico), la predicción visual condicionada por acción (world model propiamente dicho) y la generación de acciones y señales táctiles para control robótico. Sobre este base se apoya Innata-0-Agent, que gestiona la planificación de tareas, la validación de la ejecución, la recuperación ante errores y la acumulación de experiencia reutilizable entre episodios.

Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica destacable es el enfoque de co-diseño entre modelo y agente, que en las evaluaciones publicadas mejora tanto el éxito global como la generalización a tareas composicionales no vistas. Esta variante concreta se distribuye como adaptación para hardware Ascend 910C mediante el stack FlagOS, que incluye la librería de operadores FlagGems (implementada en Triton), el compilador unificado FlagTree, la librería de comunicación FlagCX y el framework FlagScale.

## Capacidades
- Comprensión visual y del entorno (entendimiento de escenas, evaluado en BLINK y MMSI).
- Predicción visual condicionada por acción (world modeling, con salidas de vídeo en el pipeline ACWM).
- Generación de acciones robóticas y señales táctiles para control de manipuladores.
- Planificación de tareas de varios pasos mediante el componente Innata-0-Agent.
- Validación de ejecución y recuperación de errores dentro del bucle agente.
- Acumulación de experiencia reutilizable entre episodios.
- Evaluación en entornos simulados RoboCasa365 y RoboDojo.
- Capacidades multilingües limitadas a chino (zh) e inglés (en).
- Integración con clientes LLM externos como AnythingLLM.
- No se documenta soporte de tool calling genérico ni function calling en la información disponible.

## Casos de uso
- Investigación en robótica de manipulación: usar Innata-0-WAM como política de acción en simuladores RoboCasa365 y RoboDojo para entrenar y evaluar agentes manipuladores con predicción visual condicionada por acción.
- Planificación de tareas robóticas de varios pasos: desplegar Innata-0-Agent sobre el modelo base para que genere planes, valide la ejecución de cada paso y active rutinas de recuperación cuando una acción falla.
- Evaluación comparativa de hardware acelerador: emplear esta variante Ascend con el stack FlagOS para medir el rendimiento de modelos encarnados sobre chips Huawei 910C frente a las pilas nativas de NVIDIA, MetaX, Hygon, Moore Threads y T-Head.
- World modeling para simulación: generar predicciones visuales de hasta 73 fotogramas (pipeline ACWM) para previsualizar el resultado de acciones antes de ejecutarlas en el robot real.
- Comprensión de escenas para agentes visuales: usar el pipeline de understanding (BLINK para imagen única, MMSI para secuencias de 9 fotogramas) en tareas de razonamiento visual aplicado a entornos físicos.
- Despliegue rápido en infraestructura existente: arrancar el contenedor FlagOS-Ascend con los pesos BF16 y levantar el servidor de inferencia en minutos sobre un nodo con 4 tarjetas Ascend 910C y CANN 8.5.0.
- Integración en asistentes conversacionales: conectar el modelo a AnythingLLM para consultas en chino o inglés sobre conceptos técnicos, aprovechando la interfaz compatible con clientes LLM estándar.

## Benchmarks y rendimiento

| Benchmark | Innata-0-WAM (base) | Innata-0-WAM + Agent |
|---|---|---|
| RoboCasa365 (éxito global) | 60,2 % | 65,4 % |
| RoboCasa365 (tareas composicionales no vistas) | 32,4 % | 43,6 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 113,8 GB en BF16, lo que sugiere un modelo de gran tamaño que requiere agregación de memoria entre varias tarjetas.
- Hardware de referencia documentado: 4 tarjetas Ascend 910C (Huawei), sistema openEuler 22.03 LTS-SP4, driver 25.5.0 y CANN 8.5.0.
- Compatibilidad con GPU de consumo: no disponible; el despliegue documentado se basa exclusivamente en aceleradores Ascend 910C.
- Otras plataformas soportadas por FlagOS: NVIDIA, MetaX, Hygon, Moore Threads y T-Head (adaptación multi-chip anunciada por la comunidad FlagOS).
- Opciones de despliegue: imagen Docker FlagOS-Ascend con vLLM y torch_npu 2.8.0.post2, scripts de inferencia preconfigurados para RoboCasa, RoboDojo, understanding y ACWM, e integración con AnythingLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos comparativos con modelos alternativos de la misma categoría (sistemas de mundo encarnado con planificación integrada) en la información proporcionada. Las únicas referencias comparativas son las variantes del propio Innata-0 (WAM base frente a WAM + Agent) y las plataformas de hardware sobre las que FlagOS ofrece adaptación.

## Limitaciones y advertencias
- No se documentan sesgos conocidos del modelo en la información proporcionada.
- Riesgo de alucinación no evaluado en la documentación disponible; al tratarse de un sistema encarnado con predicción visual, los errores de predicción pueden propagarse a decisiones de acción.
- El soporte de idiomas se limita a chino e inglés; no se documenta comportamiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo incluye componentes de agente y pipelines de simulación cuyo comportamiento en producción no está validado fuera de los entornos RoboCasa365 y RoboDojo.
- El despliegue documentado depende de hardware Ascend 910C y del stack CANN 8.5.0; no se garantiza funcionamiento equivalente en otras plataformas sin la adaptación correspondiente de FlagOS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una variante recién publicada y sin validación comunitaria extensa.
- No se proporcionan métricas de latencia, throughput ni consumo energético, datos críticos para planificar despliegues en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Innata-0-BF16-ascend-FlagOS
- AnythingLLM (cliente recomendado en la model card): https://anythingllm.com/
- FlagGems (librería de operadores en Triton): https://github.com/openai/triton (referencia de Triton citada en la model card)
- Imagen Docker FlagOS-Ascend: harbor.baai.ac.cn/flagrelease-public/flagrelease-innata-ascend-tree_none-gems_5.3.0-vllm_none-plugin_none-cx_0.13.0-python_3.11.14-torch_npu_2.8.0.post2-pcp_cann8.5.0-gpu_ascend001-arc_arm64-driver_25.5.0:202612091637
- Descarga de pesos vía ModelScope: `modelscope download --model FlagRelease/Innata-0-BF16-ascend-FlagOS`
