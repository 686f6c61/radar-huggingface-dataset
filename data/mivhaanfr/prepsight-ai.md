# mivhaanfr/PrepSight-AI

## Resumen

PrepSight-AI es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario mivhaanfr, orientado a la previsión de demanda de ingredientes y costes para restaurantes. El adaptador transforma un modelo de lenguaje generalista de 2.000 millones de parámetros en un sistema capaz de predecir, a partir de notas y contexto operativo (eventos próximos, reservas, capacidad, demanda por día de la semana y cotizaciones recientes), el consumo neto de un ingrediente en kilogramos, su precio de proveedor en INR/kg y el coste total incluyendo desperdicio.

El proyecto combina el adaptador con una capa de aplicación denominada v3 (planificador híbrido de eventos) que usa el adaptador para clasificar eventos y sugerir acciones de preparación, mientras que la parte numérica se resuelve con regresiones robustas ajustadas sobre 12.000 ejemplos sintéticos. Los datos de entrenamiento provienen de un simulador con 25 restaurantes ficticios de Bengaluru, 10 ingredientes y 274.000 filas diarias entre 2023 y 2025.

Es relevante porque muestra un caso de uso muy específico de ajuste fino de bajo rango sobre un modelo pequeño (2B), con evaluación reproducible sobre datos sintéticos y despliegue local mediante llama.cpp con un GGUF del adaptador. No obstante, el propio autor advierte de que los resultados son sintéticos y no establecen precisión real de compra ni efectos causales de eventos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) con adaptador LoRA (rango 16, alpha 32) |
| Parametros totales | 2B (modelo base Qwen3.5-2B); parámetros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF BF16 (tuned.gguf); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF (tuned.gguf) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 entrenado durante una época sobre el modelo base Qwen3.5-2B. El entrenamiento se realizó con la herramienta AutoScientist, y el conjunto de datos consistió en 1.200 pares de instrucción/respuesta verificados mediante deduplicación y listas de comprobación con Adaption Adaptive Data. Los prompts y completions originales se conservaron porque las mejoras automáticas alteraban las etiquetas numéricas.

Los datos provienen de un simulador que modela 25 restaurantes ficticios de Bengaluru, 10 ingredientes y 274.000 filas diarias durante 2023–2025, sin identidades de clientes. El conjunto de prueba cubre de julio a diciembre de 2025, con 200 casos para cada horizonte (1, 7, 14 y 30 días), de los cuales 400 casos corresponden a cinco restaurantes no vistos. Solo 62 casos incluyen un evento programado. El adaptador se exportó originalmente como PEFT (con el modelo base identificado como togethercomputer/Qwen3.5-2B) y también como GGUF para su uso con llama.cpp b13412.

## Capacidades

- Generación de previsiones numéricas estructuradas en JSON: demanda neta en kilogramos, precio de proveedor en INR/kg y coste total de ingrediente incluyendo desperdicio.
- Clasificación de eventos (promociones, eventos programados, etc.) y sugerencia de acciones de preparación.
- Interfaz en lenguaje natural para introducir escenarios y notas operativas.
- Razonamiento numérico restringido al dominio de previsión de restaurantes.
- Decodificación restringida con esquema JSON (constrained JSON decoding) para garantizar salidas válidas.
- Capacidad multilingüe: no disponible (solo inglés).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Previsión de consumo diario de ingredientes: el adaptador recibe notas de contexto (reservas, capacidad, día de la semana, cotizaciones recientes) y devuelve la demanda neta en kilogramos para horizontes de 1, 7, 14 y 30 días, útil para planificar compras semanales.
- Planificación de menús y preparación ante eventos: el adaptador clasifica eventos (promociones, festivales) y sugiere acciones de preparación, lo que permite ajustar cantidades antes de un evento programado.
- Estimación de costes de ingredientes: el modelo predice el precio de proveedor en INR/kg y el coste total incluyendo desperdicio, lo que facilita el control de márgenes.
- Simulación de promociones: la aplicación v3 permite introducir una promoción (por ejemplo, "Half price lunch special") y comparar cantidades y costes frente al servicio regular.
- Evaluación offline en dashboard: el proyecto incluye un dashboard offline y un benchmark interactivo descargable (v3-report.html) para revisar errores por subgrupo.
- Integración en pipelines locales de hostelería: el adaptador GGUF puede ejecutarse con llama-server y un script Python (forecast.py) para enviar solicitudes sintéticas o reales con decodificación greedy y esquema JSON.
- Análisis de sensibilidad a eventos programados: en los 62 casos con evento, el coste WAPE fue del 11,55% frente al 23,06% del método histórico, lo que permite priorizar la revisión manual en escenarios con eventos.

## Benchmarks y rendimiento

Resultados del benchmark v1 directo (800 predicciones, decodificación JSON restringida, WAPE menor es mejor):

| Modelo | Demand WAPE | Price WAPE | Cost WAPE |
|---|---:|---:|---:|
| Qwen3.5-2B base | 2.146,53% | 28,88% | 1.681,97% |
| PrepSight-2B | 15,56% | 5,70% | 17,72% |
| Baseline histórico | 15,52% | 5,82% | 16,54% |

Resultados del benchmark v3 híbrido (800 previsiones sintéticas congeladas):

| Método | Demand WAPE | Supplier price WAPE | Ingredient cost WAPE |
|---|---:|---:|---:|
| V3 híbrido | 13,39% | 5,27% | 14,21% |
| PrepSight-2B v1 directo | 15,56% | 5,70% | 17,72% |
| Baseline histórico | 15,52% | 5,82% | 16,54% |

El v3 redujo el coste WAPE en 2,33 puntos porcentuales frente al histórico (intervalo de confianza al 95% emparejado: 0,76 a 3,89 puntos) y 3,51 puntos frente a v1 (1,49 a 5,85). En los 62 casos con evento programado, el coste WAPE fue del 11,55% frente al 23,06% del histórico. El adaptador v1 obtuvo, en esos 62 casos, 20,91% de demanda, 4,84% de precio y 23,07% de coste WAPE. Todos los intervalos son exploratorios porque resultados anteriores informaron el diseño. Las cifras miden error de previsión; el ahorro real aún no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4–5 GB en BF16 para el modelo base de 2B más el adaptador; en cuantizaciones GGUF de menor precisión podría reducirse, aunque no se publican cifras específicas.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs consumer con 8 GB o más de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 8 GB, RTX 4060, RTX 4090 y similares, aunque no se confirma en la documentación.
- Opciones de despliegue: llama.cpp (llama-server, versión b13412) con el GGUF del adaptador y el base BF16; PEFT para cargar el adaptador safetensors con el base Qwen/Qwen3.5-2B.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrepSight-2B (adaptador LoRA) | 2B base + LoRA | No disponible | Previsión de demanda y costes de restaurante | No disponible | Hugging Face (38 descargas) y GitHub |
| Qwen3.5-2B base | 2B | No disponible | LLM generalista | No disponible | Hugging Face |
| Baseline histórico (referencia del proyecto) | No aplica | No aplica | Media de los cuatro últimos días de la semana coincidentes | No aplica | Incluido en el benchmark |

No se dispone de comparativas con otros adaptadores LoRA de previsión de demanda en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son sintéticos (25 restaurantes ficticios de Bengaluru) y no establecen precisión real de compra ni efectos causales de eventos; deben validarse con observaciones locales antes de uso operativo.
- El adaptador añade una interfaz en lenguaje natural, pero las predicciones numéricas de v3 coinciden exactamente con las del componente de regresión; el adaptador no mejora la precisión numérica por sí solo.
- En una comprobación de redacción con 16 notas, 15 clasificaciones coincidieron con lo esperado; "Festival of lights celebration" se confundió con una promoción. Las sugerencias deben revisarse antes de usarse.
- Los escenarios con horizonte superior a 30 días reutilizan el horizonte más largo.
- Los intervalos de confianza son exploratorios porque resultados anteriores informaron el diseño.
- Solo se soporta inglés.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial.
- El adaptador PEFT original identifica el base como togethercomputer/Qwen3.5-2B; para cargarlo debe suministrarse explícitamente el base Qwen/Qwen3.5-2B compatible.
- Riesgo de alucinación en las salidas de texto libre: el benchmark usa decodificación JSON restringida, pero no se documenta el comportamiento sin restricción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mivhaanfr/PrepSight-AI
- Código, dashboard offline y adaptador GGUF en GitHub: https://github.com/vaibhavforeal/PrepSight-AI
- Space público: https://huggingface.co/spaces/mivhaanfr/PrepSight-AI
- Benchmark interactivo (v3-report.html): https://huggingface.co/mivhaanfr/PrepSight-AI/resolve/main/v3-report.html?download=true
- Código del Space: https://huggingface.co/spaces/mivhaanfr/PrepSight-AI/tree/main
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Base GGUF BF16 de Qwen3.5-2B (unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
