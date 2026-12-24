# 2niuhe/Qwen3Guard-Gen-0.6B-W8A8-Dynamic

## Resumen
Qwen3Guard-Gen-0.6B-W8A8-Dynamic es una cuantización comunitaria en INT8 del modelo de moderación de contenido Qwen3Guard-Gen-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba y cuantizado por el usuario 2niuhe. El modelo clasifica tanto prompts de usuario como respuestas de asistente en tres etiquetas (Safe, Controversial, Unsafe), informa de categorías de riesgo e identifica rechazos en las respuestas del asistente.

La versión cuantizada emplea pesos INT8 simétricos por canal de salida y activaciones INT8 dinámicas por token, manteniendo en BF16 los embeddings y la cabeza de salida compartidas. El checkpoint ocupa 753 MB y, según el autor, reduce la latencia mediana de petición única de 850 ms a 656 ms en CPU (Ryzen 7 PRO 8845HS) sin pérdida apreciable de Macro F1 frente al modelo en BF16.

Su relevancia actual radica en que permite desplegar moderación de contenido en entornos con recursos limitados, incluso solo con CPU mediante vLLM, manteniendo el rendimiento del modelo original en tareas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantización W8A8 sobre la base Qwen3Guard-Gen-0.6B |
| Parametros totales | 596.049.920 (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | INT8 W8A8 dinámico: pesos INT8 simétricos por canal de salida, activaciones INT8 dinámicas por token; embeddings y cabeza de salida en BF16 |
| Idiomas soportados | no disponible (evaluado en 17 idiomas en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería vllm, formato compressed-tensors) |

## Arquitectura y entrenamiento
El modelo base Qwen3Guard-Gen-0.6B es un transformer de 0.6B parámetros derivado de la familia Qwen3, especializado en clasificación de contenido para moderación. Esta variante aplica cuantización W8A8 mediante compressed-tensors: pesos INT8 simétricos por canal de salida y activaciones INT8 dinámicas por token, dejando las embeddings compartidas y la cabeza de salida en BF16. No se utilizaron datos de calibración para la cuantización.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

## Capacidades
- Clasificación de prompts y respuestas en tres etiquetas: Safe, Controversial y Unsafe.
- Informe de categorías de riesgo asociadas al contenido evaluado.
- Identificación de rechazos (refusals) en respuestas de asistente.
- Generación de texto orientada a clasificación de moderación (pipeline text-generation).
- Soporte multilingüe evaluado en 17 idiomas sobre PolyGuardPrompts.
- Soporte de despliegue en vLLM sobre CPU con KV cache configurable.
- Funcionamiento determinista recomendado con temperatura 0.
- No dispone de tool calling, capacidades de agentes ni visión documentadas.

## Casos de uso
- Moderación de prompts en plataformas de chat: el modelo clasifica en tiempo real los mensajes de usuario antes de enviarlos al modelo generativo principal, con una latencia mediana de 656 ms por petición única en CPU.
- Moderación de respuestas de asistentes: permite evaluar la salida generada e identificar rechazos, integrándose tras el modelo principal en un flujo de doble control.
- Despliegue en infraestructura sin GPU: al ocupar 753 MB en INT8 y soportar ejecución con vLLM sobre CPU, es adecuado para entornos con solo CPU (por ejemplo, 7 núcleos de inferencia).
- Servicios de bajo throughput con alto control de coste: con 1.74 peticiones/s a concurrencia 8 en CPU, cubre volúmenes moderados sin requerir acelerador.
- Filtrado previo en pipelines de datos: durante la ingesta de datasets o logs, clasificar lotes de texto y marcar contenido controversial o inseguro antes de almacenarlo.
- Evaluación de idiomas en entornos multiidioma: usar las categorías de riesgo para validar políticas de contenido en 17 idiomas, con validación específica en los idiomas objetivo.
- Cumplimiento y auditoría de contenido: registrar clasificaciones y categorías de riesgo como evidencia de moderación en sistemas sujetos a requisitos regulatorios.

## Benchmarks y rendimiento
Evaluación del autor sobre 200 ejemplos alineados por idioma en 17 idiomas de PolyGuardPrompts, contando Controversial como inseguro, con Macro F1 medido en RTX 3080:

| Tarea | BF16 | INT8 |
|---|---:|---:|
| Moderación de prompts | 84.20% | 84.28% |
| Moderación de respuestas | 82.21% | 82.33% |

Rendimiento en CPU (Ryzen 7 PRO 8845HS, 7 núcleos de inferencia, vLLM 0.34.0, 102 peticiones, media de 804 tokens de entrada, sin prefix caching):

| Metrica | BF16 | INT8 |
|---|---:|---:|
| Latencia mediana, petición única | 850 ms | 656 ms |
| Throughput a concurrencia 8 | 1.39 req/s | 1.74 req/s |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint INT8 ocupa 753 MB; con KV cache y overhead de ejecución, cabe cómodamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: RTX 3080 (donde se midió el Macro F1) o superiores; también ejecutable en CPU con vLLM (verificado en Ryzen 7 PRO 8845HS con 7 núcleos).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna al usar cuantización INT8.
- Opciones de despliegue: vLLM (librería principal, con build CPU y `--dtype bfloat16 --max-model-len 8192 --enforce-eager`); compatible con compressed-tensors.
- Latencia y throughput: 656 ms mediana en petición única y 1.74 req/s a concurrencia 8 en la configuración CPU indicada; no hay datos de GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3Guard-Gen-0.6B-W8A8-Dynamic (este) | 0.6B (INT8 W8A8) | 8192 | apache-2.0 | Hugging Face (2niuhe) | 753 MB, ejecutable en CPU, Macro F1 84.28%/82.33% |
| Qwen/Qwen3Guard-Gen-0.6B (original) | 0.6B (BF16) | no disponible | apache-2.0 | Hugging Face | Modelo base; latencia 850 ms en CPU, Macro F1 84.20%/82.21% |

No se han identificado otros modelos comparables de moderación cuantizados en la información disponible.

## Limitaciones y advertencias
- El propio autor advierte de que, en la evaluación, INT8 dejó pasar nueve casos dañinos que BF16 detectó, por lo que conviene validar en los idiomas y políticas objetivo antes de desplegar.
- Tratar `Controversial` como inseguro puede no coincidir con la política real de cada producto; hay que ajustar el umbral según el caso de uso.
- La model card no documenta sesgos conocidos ni tasas de alucinación específicas.
- Los benchmarks se midieron con 200 ejemplos por idioma y 17 idiomas; el rendimiento puede degradarse en idiomas no evaluados.
- El ejemplo de despliegue fija contexto en 8192 tokens; entradas más largas requerirán ajuste de configuración.
- Al ser una cuantización comunitaria (autor 2niuhe), no está respaldada oficialmente por el equipo Qwen.
- Licencia apache-2.0: uso comercial permitido, manteniendo atribuciones y avisos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/2niuhe/Qwen3Guard-Gen-0.6B-W8A8-Dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Dataset de evaluación PolyGuardPrompts: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardPrompts
