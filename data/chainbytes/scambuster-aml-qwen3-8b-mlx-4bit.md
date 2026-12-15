# Chainbytes/scambuster-aml-qwen3-8b-MLX-4bit

## Resumen

Scambuster AML Qwen3 8B MLX 4-bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo Chainbytes/scambuster-aml-qwen3-8b, un ajuste fino de Qwen3 8B orientado a la evaluación de riesgo de fraude y blanqueo de capitales (AML/KYC) en operaciones de cajeros automáticos de criptomonedas. Lo desarrolla Chainbytes y está pensado para devolver, ante una transacción descrita por el operador, un JSON estricto con nivel de riesgo, puntuación, banderas rojas y preguntas sugeridas para el cliente.

El modelo cubre tipologías concretas de fraude: estafas a personas mayores, estructuración de depósitos (structuring), "pig butchering" y mulas de dinero (money mules). Es relevante porque ofrece una capa de asesoramiento AML ejecutable en local sobre hardware de consumo Mac, sin depender de servicios en la nube, y con una licencia permisiva (Apache 2.0). El repositorio ocupa 4,6 GB y declara 4,5 bits por peso con tamaño de grupo 64.

Se trata de una versión cuantizada del modelo base, no de un modelo nuevo: hereda el ajuste fino y el prompt de sistema del original, y el autor advierte explícitamente de que es solo asesoramiento y no un programa de cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizado a 4 bits en formato MLX |
| Parametros totales | No disponible (el nombre indica 8B; el recuento no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (4,5 bits por peso, tamaño de grupo 64) |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |

## Arquitectura y entrenamiento

El modelo es una cuantización MLX 4-bit del ajuste fino Chainbytes/scambuster-aml-qwen3-8b, que a su vez parte de Qwen3 8B. La model card de esta versión no detalla la arquitectura interna ni los datos de entrenamiento; remite a la model card del modelo principal para el conjunto de datos, las limitaciones y la evaluación completa. Lo que sí se documenta es que el ajuste fino se realizó con el razonamiento (thinking) desactivado y con un prompt de sistema fijo, y que el modelo fue entrenado únicamente con casos sintéticos.

La innovación destacable de esta variante es la propia cuantización: el autor reporta una pérdida mínima de precisión frente al modelo en bf16 sobre un conjunto de evaluación held-out de 40 casos escrito de forma independiente (temperatura 0, thinking desactivado). No se mencionan técnicas como decodificación especulativa, atención lineal ni RLHF/DPO en la información disponible.

## Capacidades

- Evaluación de riesgo AML/KYC de transacciones en cajeros de criptomonedas, devolviendo JSON estricto con `risk_level` (Low, Medium, High, Critical), `risk_score`, `reasoning`, `red_flags` y `suggested_questions`.
- Detección de tipologías de fraude: estafas a mayores, estructuración de depósitos, pig butchering y mulas de dinero.
- Generación de preguntas de seguimiento para el cliente orientadas a aclarar banderas rojas.
- Soporte bilingüe inglés y español.
- Integración con una herramienta externa de cribado de sanciones (`scambuster-ofac` / `ofac_screen`), que el modelo invoca pero cuyos datos no están en los pesos.
- Modo conversacional de generación de texto; el razonamiento (thinking) debe permanecer desactivado, ya que el ajuste se hizo así.

## Casos de uso

- Revisión previa de depósitos en cajeros de criptomonedas: el operador introduce la nota de la transacción y el modelo devuelve un nivel y una puntuación de riesgo con banderas rojas, lo que permite priorizar la revisión humana en casos High o Critical.
- Detección de estructuración de depósitos: al recibir el historial reciente del cliente (por ejemplo, número de depósitos en la semana y importe), el modelo señala patrones repetitivos compatibles con structuring.
- Identificación de posibles mulas de dinero: ante descripciones de transferencias dirigidas por terceros, el modelo aplica la tipología de money mule y sugiere preguntas sobre quién controla la cartera de destino.
- Protección de clientes mayores: la política de edad eleva el nivel cuando se declara una edad de 65 o más, lo que sirve para activar protocolos de verificación adicional en sucursales con víctimas frecuentes de estafas.
- Asistente de formación para operadores: el JSON de salida con `reasoning` y `suggested_questions` puede usarse como material de entrenamiento para que el personal entienda por qué una operación es sospechosa.
- Despliegue local en Mac para prototipado: gracias al formato MLX 4-bit y a LM Studio o `mlx-lm`, se puede probar el flujo completo en un portátil Apple Silicon sin enviar datos de clientes a la nube.
- Generación de borradores de preguntas KYC: el campo `suggested_questions` sirve como punto de partida para guiones de atención al cliente, siempre con validación humana.

## Benchmarks y rendimiento

Evaluación sobre el mismo conjunto held-out de 40 casos independientes (temperatura 0, thinking desactivado):

| Pesos | Precisión held-out v3 | Macro F1 | Recuerdo de alto riesgo | JSON válido |
|---|---|---|---|---|
| bf16 completo (repo principal) | 92,5 % | 0,91 | 1,00 | 100 % |
| MLX 4-bit (este repo) | 90,0 % | 0,87 | 1,00 | 100 % |

Umbrales de publicación declarados: macro F1 ≥ 0,80, recuerdo de alto riesgo ≥ 0,95 y JSON válido 100 %. La versión 4-bit los cumple. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 4,6 GB; tamaño declarado del modelo cuantizado: 4,3 GB (4,5 bits por peso, grupo 64).
- Diseñado para Apple Silicon (Mac con chip M). No se documentan requisitos para GPU NVIDIA.
- La VRAM/unified memory necesaria no está indicada de forma explícita; por el tamaño de los pesos, cabe en Macs con 8 GB o más de memoria unificada, aunque no se confirma en la documentación.
- Opciones de despliegue: LM Studio (buscando `scambuster` o el ID del repo) y `mlx-lm` mediante `mlx_lm.server --model Chainbytes/scambuster-aml-qwen3-8b-MLX-4bit --chat-template-args '{"enable_thinking":false}' --temp 0`.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chainbytes/scambuster-aml-qwen3-8b-MLX-4bit | 8B (según nombre; no verificado) | No disponible | 90,0 % precisión, F1 0,87 en held-out propio | Apache 2.0 | Hugging Face, formato MLX |
| Chainbytes/scambuster-aml-qwen3-8b (bf16) | 8B (según nombre; no verificado) | No disponible | 92,5 % precisión, F1 0,91 en held-out propio | Apache 2.0 | Hugging Face, safetensors |
| Qwen3 8B (base) | 8B | No disponible en esta ficha | No evaluado para AML | Apache 2.0 (según el modelo base) | Hugging Face |

No se dispone de datos para comparar con otros modelos especializados en AML/KYC en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con casos sintéticos: el comportamiento real de los clientes es más variado que las plantillas.
- Las etiquetas y puntuaciones son heurísticas de asesoramiento, no probabilidades de delito.
- Puede producir valoraciones erróneas, JSON inválido o hechos inventados; la decisión final debe tomarla una persona formada.
- Es solo asesoramiento y no un programa de cumplimiento: la revisión legal de esta publicación fue eximida por el CEO de Chainbytes el 15 de diciembre de 2026 y no ha sido revisada por asesoría jurídica.
- El cribado de sanciones no está en los pesos: el modelo no conoce listas de sanciones y debe usarse la herramienta `scambuster-ofac` del repo principal, que devuelve `UNABLE_TO_SCREEN` (nunca `CLEAR`) si la lista falta o tiene más de 48 horas. Ninguna respuesta del modelo es una determinación de sanciones.
- El razonamiento (thinking) debe estar desactivado y la temperatura a 0; usar otro prompt de sistema o activar el modo thinking degrada los resultados.
- La política de edad eleva el nivel con 65 años o más, pero la edad por sí sola nunca fija High o Critical.
- El JSON de salida debe validarse antes de usarse en producción.
- Cobertura lingüística limitada a inglés y español.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/Chainbytes/scambuster-aml-qwen3-8b-MLX-4bit
- Modelo base: https://huggingface.co/Chainbytes/scambuster-aml-qwen3-8b
- Herramienta de cribado OFAC (repo principal): https://huggingface.co/Chainbytes/scambuster-aml-qwen3-8b
