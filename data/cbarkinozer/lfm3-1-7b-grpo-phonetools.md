# cbarkinozer/LFM3-1.7B-GRPO-PhoneTools

## Resumen

LFM3-1.7B-GRPO-PhoneTools es un ajuste fino del modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario cbarkinozer, que aplica una ronda de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) contra una recompensa basada en reglas para mejorar la llamada de herramientas (tool calling) en asistentes telefónicos. El modelo no introduce arquitectura nueva: hereda la de LFM3-1.7B y modifica únicamente el comportamiento mediante RL, sin pares de preferencia ni modelo juez, usando como señal de recompensa la coincidencia exacta entre la llamada generada y la llamada de referencia.

La relevancia del modelo es metodológica: demuestra que una sola ronda de GRPO con recompensa verificable mejora de forma sustancial y estadísticamente significativa una habilidad concreta (tool calling) sin degradar otras capacidades (matemáticas, razonamiento simbólico, tool calling estilo BFCL). El autor lo presenta explícitamente como un experimento de investigación, no como un modelo de producción.

El modelo tiene 1.728.801.536 parámetros, ventana de contexto no especificada en la información disponible, licencia lfm1.0 y está entrenado sobre el dataset LiquidAI/phone-assistant-tools (Apache-2.0). El entrenamiento se realizó en inglés y otros 15 idiomas, sin incluir turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM3-1.7B; detalles no disponibles) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos originales); GGUF (tag presente en el repo); cuantizaciones específicas no disponibles |
| Idiomas soportados | en (inglés); datos de entrenamiento en inglés y otros 15 idiomas, sin turco |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1,7 mil millones de parámetros. Sobre ese checkpoint se aplica una ronda de GRPO, un algoritmo de optimización de política que estima ventajas relativas dentro de grupos de muestras generadas para la misma petición, eliminando la necesidad de un modelo crítico separado. La recompensa es puramente basada en reglas: vale 1.0 cuando la llamada o llamadas de herramienta generadas coinciden exactamente con las llamadas de referencia, y 0.0 en caso contrario. No se usaron pares de preferencia ni modelo juez.

Los datos de entrenamiento provienen del dataset LiquidAI/phone-assistant-tools (Apache-2.0), que contiene peticiones de asistente telefónico con herramientas asociadas. El conjunto de evaluación incluye 499 peticiones retenidas para herramientas vistas en entrenamiento y 300 peticiones para 10 herramientas completamente excluidas del entrenamiento (5 de ellas similares a herramientas de entrenamiento). El ajuste se midió en decodificación greedy con el modo de razonamiento desactivado (thinking off), que es exactamente la configuración con la que se calculó la recompensa. El modo thinking no fue entrenado ni medido para esta habilidad.

## Capacidades

- Generación de texto conversacional en inglés y otros 15 idiomas (sin turco).
- Llamada de herramientas (tool calling) y function calling con argumentos estructurados, mejorada específicamente para asistentes telefónicos.
- Manejo de llamadas únicas y múltiples en una misma petición.
- Distinción entre herramientas similares (categoría lookalike) y resolución correcta sin confundirlas.
- Respuesta directa sin llamada a herramienta cuando la petición no requiere ninguna (categoría no_tool).
- Solicitud de aclaración cuando falta un dato necesario (categoría clarify).
- Ejecución parcial: realizar solo la parte posible de una petición cuando no todo es ejecutable (categoría partial).
- Razonamiento matemático y simbólico conservado del modelo base (sin mejora ni degradación significativa).
- Tool calling estilo BFCL conservado (sin mejora ni degradación significativa).
- Modo thinking (razonamiento) heredado del modelo base, aunque no entrenado ni evaluado para la habilidad de tool calling telefónico.

## Casos de uso

- Asistente telefónico automatizado: el modelo gestiona peticiones de usuario y genera llamadas a herramientas del sistema telefónico (agenda, llamadas, mensajes, ajustes) con argumentos correctos, gracias a su entrenamiento específico en el dataset phone-assistant-tools.
- Enrutamiento de intenciones con múltiples herramientas: cuando una petición requiere varias acciones encadenadas, el modelo genera la secuencia de llamadas correcta (categoría multi con 87,8% en test visto).
- Desambiguación de herramientas parecidas: en sistemas con herramientas de nombre o función similar, el modelo evita confundirlas (96,0% en test visto para la categoría lookalike), lo que reduce errores en producción.
- Gestión de peticiones incompletas: cuando el usuario no proporciona toda la información, el modelo pide aclaración en lugar de inventar argumentos (68,6% en test visto para clarify).
- Ejecución parcial controlada: cuando solo una parte de la petición es ejecutable, el modelo realiza la parte posible sin fallar el resto (48,0% en test visto para partial), útil en flujos con permisos o estados limitados.
- Filtrado de peticiones sin acción: el modelo responde directamente sin invocar herramientas cuando la petición es conversacional o informativa (95,0% en test visto para no_tool), evitando llamadas innecesarias.
- Prototipado de agentes de voz o chat para telefonía: al ser un modelo de 1,7B, puede desplegarse en entornos con recursos limitados para validar flujos de tool calling antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Coincidencia exacta de llamada de herramienta, decodificación greedy, thinking off.

| Split retenido | n | Base | Este modelo | Delta | Ítems corregidos / rotos | McNemar p |
|---|---|---|---|---|---|---|
| test (herramientas vistas) | 499 | 67,9% | 83,4% | +15,4 | 84 / 7 | 7 × 10^-18 |
| test_unseen (10 herramientas retenidas) | 300 | 61,0% | 78,3% | +17,3 | 57 / 5 | 3 × 10^-12 |

Desglose por categoría (estimaciones puntuales):

| Categoría | test base → entrenado | test_unseen base → entrenado |
|---|---|---|
| single (una llamada) | 72,4 → 82,0 | 68,5 → 84,3 |
| multi (varias llamadas) | 75,7 → 87,8 | 51,9 → 65,4 |
| lookalike (herramienta parecida) | 69,3 → 96,0 | 65,1 → 81,4 |
| no_tool (responder directamente) | 87,5 → 95,0 | 92,3 → 92,3 |
| clarify (pedir dato faltante) | 34,3 → 68,6 | 45,9 → 64,9 |
| partial (hacer la parte posible) | 12,0 → 48,0 | 0,0 → 73,3 |

Prueba de regresión eval-v2 (584 prompts, inglés y turco, ambos modos de thinking):

| Celda eval-v2 | thinking on (base → este) | thinking off (base → este) |
|---|---|---|
| math / en | 94,7 → 92,8 | 90,8 → 87,5 |
| math / tr | 69,7 → 71,1 | 42,8 → 42,1 |
| symbolic / en | 96,7 → 96,7 | 96,7 → 95,0 |
| symbolic / tr | 98,3 → 98,3 | 95,0 → 93,3 |
| tool calls / en | 95,0 → 96,3 | 93,8 → 91,2 |
| tool calls / tr | 82,5 → 78,7 | 72,5 → 73,8 |

Ninguna celda de eval-v2 muestra cambio estadísticamente significativo (McNemar p ≥ 0,25 en todas las filas y modos).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,5 GB solo para pesos (1,73B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,8 GB para pesos; en 4 bits: aproximadamente 0,9 GB para pesos.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, etc.) en fp16 o cuantizado.
- GPU recomendadas para producción: A100, H100 o L40S para mayor throughput; RTX 4090 para desarrollo y despliegue de baja latencia.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y Ollama para los pesos GGUF, vLLM y TGI para serving de alto rendimiento (compatibilidad no verificada en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling telefónico (visto / no visto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-GRPO-PhoneTools | 1,73B | no disponible | 83,4% / 78,3% | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | 67,9% / 61,0% | lfm1.0 | Hugging Face |
| Modelos comparables de otro tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con su modelo base, del que mejora entre 15 y 17 puntos en coincidencia exacta de llamada. No se dispone de datos de otros modelos de la misma categoría evaluados sobre el mismo dataset en la información proporcionada.

## Limitaciones y advertencias

- Es un experimento de investigación, no un modelo de producción; el propio autor lo declara así.
- La mejora se midió únicamente en decodificación greedy con thinking off; el modo thinking no fue entrenado ni evaluado para tool calling telefónico.
- No es un modelo turco: los datos de entrenamiento son en inglés y otros 15 idiomas, sin turco. El rendimiento en turco no debe asumirse.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- Las categorías con muestras pequeñas en test_unseen (clarify n=37, lookalike n=43) muestran intervalos que solapan con la línea base; la mejora es direccional pero no significativa individualmente.
- Riesgo de alucinación en argumentos de herramientas no cubiertas por el dataset de entrenamiento; la generalización a herramientas nuevas es del 78,3%, no del 100%.
- La licencia lfm1.0 puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- El modelo hereda los sesgos del modelo base y del dataset phone-assistant-tools, no evaluados en la información disponible.
- La ventana de contexto no está especificada, lo que impide planificar despliegues con conversaciones largas sin verificación previa.
- No se han publicado datos de latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbarkinozer/LFM3-1.7B-GRPO-PhoneTools
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/LiquidAI/phone-assistant-tools
- Suite de evaluación eval-v2: https://huggingface.co/cbarkinozer/llm-bender-lab
- Licencia: LICENSE (incluido en el repositorio del modelo)
