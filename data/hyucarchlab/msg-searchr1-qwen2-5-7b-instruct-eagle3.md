# HYUCarchLab/MSG-SearchR1-Qwen2.5-7B-Instruct-EAGLE3

## Resumen

MSG-SearchR1-Qwen2.5-7B-Instruct-EAGLE3 es un modelo borrador (draft) de decodificación especulativa EAGLE-3 en precisión BF16, publicado por el laboratorio HYUCarchLab. No es un modelo de lenguaje generativo autónomo: es un cabezal de predicción de tokens que acelera la inferencia del modelo backbone MSG-SearchR1-Qwen2.5-7B-Instruct-FP8, una variante en FP8 de Qwen2.5-7B-Instruct adaptada a experimentos de generación aumentada por recuperación (RAG) bajo el marco MSG.

El checkpoint deriva del borrador EAGLE-3 original de ruipeterpan (Qwen2.5-7B-Instruct_EAGLE3_UltraChat) y distribuye pesos y configuración modificados para alinearse con el backbone FP8 del experimento. Con 345.622.656 parámetros y un repositorio de 0,7 GB, su función es proponer secuencias candidatas de tokens que el modelo principal verifica en paralelo, reduciendo el número de pasos de decodificación.

Su relevancia es práctica: permite desplegar el backbone de 7B con aceleración especulativa en vLLM, la librería declarada en la model card. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo está pensado exclusivamente como componente de un pipeline de inferencia y no como modelo independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (borrador de decodificación especulativa sobre transformer Qwen2.5) |
| Parametros totales | 345.622.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen2.5-7B-Instruct, 32.768 tokens según la familia Qwen2.5; no confirmado en la model card) |
| Tipos de cuantizacion | BF16 (el checkpoint se distribuye en BF16); el backbone asociado es FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | vLLM |
| Modelo base | ruipeterpan/Qwen2.5-7B-Instruct_EAGLE3_UltraChat |
| Backbone asociado | HYUCarchLab/MSG-SearchR1-Qwen2.5-7B-Instruct-FP8 |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura EAGLE-3, un esquema de decodificación especulativa en el que un borrador ligero predice varios tokens futuros a partir de las representaciones ocultas del modelo objetivo; el backbone verifica después esas propuestas en una sola pasada, aceptando el prefijo correcto y corrigiendo el resto. EAGLE-3 se caracteriza por entrenar el borrador sobre múltiples capas del modelo objetivo y por emplear datos de entrenamiento sintéticos generados por el propio backbone, lo que mejora la tasa de aceptación frente a EAGLE-2.

El checkpoint parte del borrador EAGLE-3 de ruipeterpan entrenado sobre UltraChat y ha sido ajustado para el backbone MSG-SearchR1-Qwen2.5-7B-Instruct-FP8. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF o DPO sobre el borrador. Tampoco se especifican innovaciones adicionales más allá del propio mecanismo EAGLE-3 y su integración con vLLM.

## Capacidades

- Decodificación especulativa: propone secuencias de tokens candidatas para su verificación paralela por el backbone, acelerando la generación sin alterar la distribución de salida del modelo objetivo.
- Aceleración de inferencia en vLLM: integrable como draft model en el pipeline de vLLM para el backbone FP8 asociado.
- No genera texto de forma autónoma: carece de capacidad conversacional, de razonamiento o de generación de código por sí mismo; hereda las capacidades del backbone Qwen2.5-7B-Instruct (texto, código, matemáticas, tool calling, multilingüismo), pero no las ejecuta de forma independiente.
- Sin soporte de visión, audio ni modo de razonamiento extendido propio.
- Sin soporte documentado de tool calling ni de agentes a nivel de borrador.

## Casos de uso

- Aceleración de inferencia en producción: desplegar el backbone MSG-SearchR1-Qwen2.5-7B-Instruct-FP8 en vLLM con este borrador EAGLE-3 para reducir la latencia por token en cargas de generación larga, como resúmenes o respuestas extensas.
- Servicio RAG de baja latencia: en pipelines de recuperación y generación donde el backbone FP8 ya está desplegado, el borrador reduce el coste por consulta en escenarios de atención al cliente o búsqueda documental.
- Evaluación de decodificación especulativa: usar el checkpoint como referencia para medir tasas de aceptación y speedup frente a otros borradores EAGLE-3 sobre el mismo backbone.
- Despliegue con restricciones de memoria: al ocupar 0,7 GB en BF16, el borrador añade una sobrecarga mínima de VRAM al backbone, adecuado para servidores con GPUs de 24 GB o superiores.
- Investigación en decodificación especulativa: comparar el comportamiento de EAGLE-3 con otros esquemas (Medusa, lookahead) sobre un backbone cuantizado en FP8.
- Integración en pipelines de CI/CD de modelos: validar la compatibilidad del borrador con versiones concretas de vLLM antes de promover el backbone a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,7 GB en BF16 (345,6 M de parámetros).
- VRAM total del sistema: la del backbone FP8 de 7B (en torno a 7-8 GB de pesos) más la del borrador; se recomienda al menos 24 GB para margen de caché KV y overhead de vLLM.
- GPUs recomendadas: A100, H100, L40S o RTX 4090 para el conjunto backbone + borrador; el borrador por sí solo cabe en cualquier GPU consumer con más de 2 GB libres.
- Cabe en GPU consumer: sí, el borrador; el conjunto completo requiere una GPU de 24 GB o superior.
- Opciones de despliegue: vLLM (librería declarada en la model card); no se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el speedup depende de la tasa de aceptación del borrador sobre el backbone concreto y de la carga de trabajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| MSG-SearchR1-Qwen2.5-7B-Instruct-EAGLE3 | 345,6 M | no disponible | Borrador EAGLE-3 para backbone FP8 | Apache 2.0 |
| ruipeterpan/Qwen2.5-7B-Instruct_EAGLE3_UltraChat | no disponible | no disponible | Borrador EAGLE-3 original | no disponible |
| Backbone MSG-SearchR1-Qwen2.5-7B-Instruct-FP8 | 7B (aprox.) | no disponible | Modelo generativo objetivo | no disponible |

No se dispone de datos de rendimiento comparado entre estos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el backbone MSG-SearchR1-Qwen2.5-7B-Instruct-FP8 y una versión de vLLM compatible con EAGLE-3; usarlo de forma aislada no produce texto coherente.
- Sesgos: hereda los sesgos del backbone y de los datos de entrenamiento del borrador (UltraChat), no documentados en la model card.
- Alucinación: el borrador no genera contenido final, pero una baja tasa de aceptación puede degradar el speedup esperado; no afecta a la distribución de salida del backbone.
- Idiomas: no se documenta qué idiomas cubre el borrador; la cobertura depende del backbone Qwen2.5.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones upstream del modelo base ruipeterpan y del backbone.
- Producción: la model card no incluye métricas de aceptación ni guías de integración; conviene validar el speedup real en el hardware y la carga objetivo antes de desplegar.
- Fecha de creación del repositorio: 2026-12-01, según los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/HYUCarchLab/MSG-SearchR1-Qwen2.5-7B-Instruct-EAGLE3
- Backbone FP8: https://huggingface.co/HYUCarchLab/MSG-SearchR1-Qwen2.5-7B-Instruct-FP8
- Borrador original: https://huggingface.co/ruipeterpan/Qwen2.5-7B-Instruct_EAGLE3_UltraChat
