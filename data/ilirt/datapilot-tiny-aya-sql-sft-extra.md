# Ilirt/datapilot-tiny-aya-sql-sft-extra

## Resumen

DataPilot Tiny Aya SQL (LoRA `sft-extra`) es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base CohereLabs/tiny-aya-global, un transformer de 3.350 millones de parámetros desarrollado por Cohere Labs. El adaptador, publicado por el usuario Ilirt, especializa el modelo base para ejecutar un ciclo agéntico de consulta sobre bases de datos PostgreSQL: listar tablas, describir esquemas, ejecutar SQL y finalizar. Forma parte del proyecto DataPilot, presentado al track 3 de Lexsi, cuyo código de reproducción está disponible en un repositorio de GitHub.

El problema que aborda es la traducción de preguntas en lenguaje natural (principalmente en ruso) a consultas SQL correctas sobre un esquema concreto de comercio electrónico de cinco tablas, gestionando el ciclo completo de herramientas en lugar de generar SQL de forma aislada. El adaptador se distribuye como pesos PEFT (r=16, alpha=32) que deben fusionarse o cargarse junto al modelo base, y ocupa 0,4 GB en el repositorio.

Es relevante como ejemplo reproducible de un pipeline de agentes SQL de bajo coste: el entrenamiento se realizó en una única GPU T4 de Kaggle con 120 tareas de entrenamiento y se evaluó sobre 18 tareas de tres familias no vistas. Los resultados, sin embargo, son modestos y el propio autor documenta limitaciones metodológicas importantes, incluida la inestabilidad entre ejecuciones del mismo receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base CohereLabs/tiny-aya-global) con adaptador LoRA |
| Parametros totales | 3.350 millones (modelo base); adaptador LoRA: r=16, alpha=32, dropout=0, todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó max_length 2048) |
| Tipos de cuantizacion | no disponible (entrenamiento en float16; el autor menciona fusión de pesos para vLLM) |
| Idiomas soportados | ruso (ru) e inglés (en) según los tags de la model card; preguntas de entrenamiento en ruso |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) más la Acceptable Use Policy de Cohere Labs |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargarse sobre el modelo base o fusionarse |
| Libreria | peft (entrenado con TRL + PEFT) |
| Dataset de entrenamiento | Ilirt/datapilot-ecommerce-sql (69 tareas v1 + 51 adicionales, 12 familias) |
| Tamano del repositorio | 0,4 GB |
| Hardware de entrenamiento | GPU T4 (Kaggle) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre tiny-aya-global, un transformer denso de 3.350 millones de parámetros de Cohere Labs. El ajuste es un SFT con LoRA (r=16, alpha=32, dropout=0, todas las capas lineales), usando TRL y PEFT, con pérdida calculada únicamente sobre la respuesta del asistente. La configuración de entrenamiento fue de 2 épocas, learning rate 1e-4, batch 1 con acumulación de 8, semilla 42, precisión float16 y longitud máxima de 2048 tokens, ejecutado en una GPU T4.

Los datos consisten en 69 tareas de entrenamiento de la versión 1 más 51 tareas adicionales repartidas en 12 familias, con trayectorias generadas por herramientas reales (no sintéticas) sobre un esquema de comercio electrónico de cinco tablas. El protocolo de acciones JSON (list_tables, describe_table, execute_sql, finish) está definido en el fichero `datapilot/integrations/protocol.py` del repositorio; sin ese formato de prompt el modelo no funciona correctamente. El autor documenta también un intento de refinamiento con GRPO (60 pasos, recompensa basada en SQL ejecutado, formato AgentTune) que no produjo una mejora fiable: en 171 de 240 trayectorias la recompensa fue cero y el modelo tendía a inventar resultados de herramientas.

## Capacidades

- Generación de consultas SQL sobre PostgreSQL dentro de un ciclo agéntico de cuatro pasos (listar tablas, describir tabla, ejecutar SQL, finalizar).
- Soporte de tool calling mediante un protocolo JSON propio definido en el repositorio del proyecto.
- Razonamiento multi-paso orientado a agentes: encadena llamadas a herramientas hasta producir un resultado.
- Comprensión de preguntas en ruso sobre un esquema de comercio electrónico concreto (y soporte declarado de inglés).
- Generación de texto conversacional (pipeline text-generation) con formato de acciones estructuradas.
- No se documentan capacidades de visión, audio, modo thinking ni matemáticas avanzadas.

## Casos de uso

- Asistente de consultas para analistas de negocio: el modelo traduce preguntas en ruso sobre ventas, pagos o beneficios a SQL ejecutable sobre un esquema de cinco tablas, reduciendo la necesidad de escribir consultas manualmente.
- Integración en un backend de aplicación web: el autor despliega el adaptador fusionado en un servidor compatible con OpenAI (vLLM) y lo consume desde la aplicación DataPilot con `MODEL_PROVIDER=model_api` y `MODEL_SCHEMA_STYLE=json_schema`.
- Prototipado de agentes SQL de bajo coste: sirve como base reproducible (GPU T4, 120 tareas) para equipos que quieran experimentar con SFT + LoRA en tareas de tool use antes de invertir en modelos mayores.
- Evaluación de pipelines de datos sintéticos: las trayectorias generadas con herramientas reales y el dataset público permiten estudiar cómo varía el rendimiento con el número y la diversidad de familias de tareas.
- Educación y demostraciones: el ciclo list_tables → describe_table → execute_sql → finish es un ejemplo didáctico claro de agente con herramientas para cursos de IA aplicada.
- Investigación sobre estabilidad de entrenamiento: los dos ejecuciones del mismo receta (12/18 y 10/18) y el experimento GRPO documentado ofrecen material para estudiar varianza en SFT de modelos pequeños.
- Automatización interna no crítica: consultas exploratorias sobre réplicas de bases de datos de prueba, siempre con un capa de validación de solo lectura en la aplicación.

## Benchmarks y rendimiento

Evaluación sobre 18 tareas de prueba de 3 familias no incluidas en el entrenamiento; criterio: el resultado del SQL del agente coincide con el de la consulta de referencia (valores y nombres de columnas). Una sola medición por modelo.

| Variante | Ejecucion 1 | Ejecucion 2 |
|---|---|---|
| Modelo base | 0/18 | 0/18 |
| SFT con datos v1 | 2/18 | 1/18 |
| SFT v1 + tareas adicionales (este adaptador) | 12/18 | 10/18 |
| + repetición de SQL x3 (configuración de app, no adaptador) | 13/18 | no medido |
| + GRPO 60 pasos (sobre modelo fusionado del run 2) | no medido | 11/18 |

Desglose por familia en la ejecución 1: revenue-by-country 6/6, payment-status-counts 6/6, paid-profit 0/6. El autor señala que la diferencia entre ejecuciones (dos tareas) es comparable al efecto de la repetición de SQL y de GRPO, por lo que ninguno se considera una mejora demostrada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 3.350 millones de parámetros; en float16 requiere aproximadamente 6,7 GB solo para pesos, más overhead de activaciones y caché KV. El adaptador LoRA añade una cantidad marginal (repositorio de 0,4 GB).
- GPU recomendadas: el entrenamiento se hizo en una T4 (16 GB). Para inferencia, una RTX 4090 (24 GB) o una A100/H100 son holgadas; una RTX 3060 de 12 GB podría alojar el modelo en float16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más en float16, y con más margen si se cuantiza (aunque el autor no publica receta de cuantización).
- Opciones de despliegue: el autor fusiona los pesos con `scripts/merge_adapter.py` y sirve el modelo con vLLM mediante una API compatible con OpenAI. También es posible cargarlo con transformers + PEFT directamente en Python.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El propio autor solo compara el adaptador con el modelo base y con variantes de su mismo receta (SFT v1, SFT + extra, GRPO). Como referencia de categoría, el modelo base tiny-aya-global (3.350 millones de parámetros, licencia CC BY-NC 4.0) es el punto de partida obligado, pero no hay datos de benchmarks frente a alternativas como modelos SQL especializados de otros autores.

## Limitaciones y advertencias

- Evaluación muy pequeña: 18 tareas, 3 familias, sin intervalos de confianza; el resultado no demuestra capacidad de generalización.
- El conjunto de test no es completamente limpio: las familias adicionales de entrenamiento se diseñaron después de observar errores en el test.
- Inestabilidad del entrenamiento: dos ejecuciones del mismo receta dieron 12/18 y 10/18.
- Error conocido: en la familia paid-profit el modelo calcula el beneficio con precios de catálogo en lugar de precios de línea de pedido; el "éxito" con repetición se explica por un `LIMIT 1`.
- La repetición de SQL elimina errores explícitos pero no corrige valores incorrectos.
- GRPO no aportó mejora fiable: en formato AgentTune el modelo inventa resultados de herramientas (171 de 240 trayectorias con recompensa cero).
- El texto de la respuesta final no se evaluó; la corrección se verificó solo por las filas SQL.
- La seguridad (rechazo de consultas modificadoras) la proporciona una capa de aplicación, no el modelo.
- Entrenado sobre un único esquema de comercio electrónico de cinco tablas y preguntas en ruso; no se garantiza transferencia a otros esquemas o idiomas.
- Licencia CC BY-NC 4.0: prohibido el uso comercial, sujeto además a la Acceptable Use Policy de Cohere Labs y a la aceptación de condiciones del modelo base.
- No apto para datos reales o confidenciales sin verificación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ilirt/datapilot-tiny-aya-sql-sft-extra
- Dataset: https://huggingface.co/datasets/Ilirt/datapilot-ecommerce-sql
- Repositorio del proyecto: https://github.com/prprprmk12/datapilot-ai
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
