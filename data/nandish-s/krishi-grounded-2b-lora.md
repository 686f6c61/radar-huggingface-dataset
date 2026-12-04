# Nandish-s/krishi-grounded-2b-lora

## Resumen

krishi-grounded-2b-lora es un adaptador LoRA de 2 mil millones de parámetros desarrollado por Nandish-s y afinado sobre Qwen/Qwen3.5-2B. Su propósito es generar avisos agrarios breves en inglés o hindi basándose exclusivamente en los hechos proporcionados en la entrada, evitando inventar datos como previsiones de lluvia, precios de mercado o alertas de plagas. Cuando un dato falta, el modelo lo indica explícitamente ("data not available" / "डेटा उपलब्ध नहीं है") en lugar de suponerlo o negar su existencia.

El modelo aborda un problema crítico en contextos de bajos recursos: los modelos pequeños sin ajuste tienden a rellenar huecos informativos con inferencias plausibles pero peligrosas para decisiones agrícolas reales. Este adaptador, entrenado con la herramienta AutoScientist de Adaption para el hackathon HackCulture × Adaption Adaptive Intelligence Challenge (diciembre de 2026), demuestra que un ajuste específico puede elevar la fidelidad a los hechos del 58% al 100% en el conjunto de prueba original.

El repositorio contiene solo el adaptador LoRA (~84 MB); los pesos completos fusionados se publican por separado como `krishi-grounded-2b`. Está diseñado para escenarios de despliegue en teléfonos y entornos de bajo ancho de banda, donde el tamaño reducido y la fiabilidad factual son prioritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | ~2 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 2 mil millones de parámetros. Sobre esta base se aplica un adaptador LoRA entrenado con la herramienta AutoScientist de Adaption, que ajusta los módulos de atención y proyección del modelo base. El adaptador tiene un tamaño de aproximadamente 84 MB en formato safetensors y debe cargarse con la clase `AutoModelForImageTextToText` (no `AutoModelForCausalLM`) para que PEFT adjunte correctamente los módulos, ya que los nombres de módulo siguen la clase completa de Qwen3.5.

El conjunto de entrenamiento consta de 2.400 filas sintéticas (1.200 en inglés, 1.200 en hindi). Los hechos se generan aleatoriamente sobre 12 distritos y 10 cultivos, con 6 patrones de datos faltantes distintos. Los campos de entrada incluyen `district`, `crop`, `season`, `rainfall_forecast_mm`, `rainfall_deviation_pct`, `temp_max_c`, `soil_moisture_pct`, `market_price_inr_per_quintal`, `sowing_window` y `pest_alert`. Cualquiera de ellos puede faltar, ser nulo, `-`, `N/A`, `unknown` o estar ausente. El modelo acepta formatos JSON, líneas clave-valor, tablas, CSV y boletines. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de avisos agrarios breves y fundamentados en hechos proporcionados, en inglés y hindi.
- Detección y declaración explícita de datos faltantes mediante la frase "data not available" (o su equivalente en hindi), sin inventar valores ni afirmar ausencia de un campo no proporcionado.
- Aplicación de reglas agronómicas fijas: recomendar riego cuando la humedad del suelo es inferior al 20% o la lluvia está más de un 10% por debajo de lo normal; drenaje cuando la lluvia supera en más del 10% lo normal; precaución por encharcamiento cuando la humedad del suelo supera el 35%.
- Procesamiento de múltiples formatos de entrada: JSON, líneas clave-valor, tablas, CSV y boletines.
- Generación de texto conversacional con plantilla de chat (soporta `enable_thinking=False` para desactivar el modo de razonamiento).
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Asesoramiento agrario en zonas de baja conectividad: el modelo puede ejecutarse en dispositivos móviles o entornos con recursos limitados gracias a sus 2 mil millones de parámetros, generando avisos breves y fiables a partir de datos locales de campo sin necesidad de conexión constante.
- Generación de boletines agrícolas automatizados: a partir de datos estructurados (CSV, JSON o tablas) proporcionados por estaciones meteorológicas o cooperativas, el modelo redacta avisos en hindi o inglés que indican explícitamente qué datos faltan, evitando afirmaciones no fundamentadas sobre lluvia o precios.
- Sistemas de alerta temprana para siembra y fumigación: el modelo aplica reglas fijas de riego y drenaje basadas en humedad del suelo y desviación de lluvia, lo que permite generar recomendaciones operativas consistentes con los datos de entrada para decisiones de cuándo sembrar o aplicar tratamientos.
- Integración en asistentes de voz o SMS para agricultores: dado su tamaño reducido y su capacidad de generar respuestas cortas y directas, puede integrarse en canales de comunicación de bajo ancho de banda (SMS, IVR) donde la brevedad y la fiabilidad factual son críticas.
- Validación de pipelines de datos agrarios: el modelo puede utilizarse como componente de verificación para detectar cuándo un sistema de información agrícola está intentando generar recomendaciones con campos incompletos, forzando la declaración de datos no disponibles en lugar de alucinar.
- Investigación sobre fidelidad factual en modelos pequeños: sirve como caso de estudio reproducible para evaluar técnicas de ajuste (LoRA + AutoScientist) orientadas a reducir alucinaciones en dominios de alto riesgo con modelos de 2B parámetros.
- Generación de material divulgativo multilingüe para ONGs y organismos locales: el modelo produce avisos en inglés y hindi a partir de datos brutos, facilitando la comunicación con agricultores en regiones de India sin requerir conocimiento agronómico avanzado por parte del operador.

## Benchmarks y rendimiento

| Conjunto de prueba | Qwen3.5-2B sin ajustar | krishi-grounded-2b |
|---|---|---|
| Original (50 casos) - fiel a los hechos | 58% | 100% |
| Held-out v2 (48 casos, formatos y marcadores de valor faltante no vistos en entrenamiento) - fiel | 48% (Kaggle T4: 58%) | 100% (Kaggle T4: 98%) |
| Held-out v2 - fiel y consejo consistente con los hechos | 33% (Kaggle T4: 44%) | 77% (Kaggle T4: 77%) |
| Held-out v2 - hindi fiel | 12/24 | 24/24 |
| Tasa de victoria de Adaption AutoScientist frente a la base | – | 70,7% |

El conjunto held-out v2 se ejecutó dos veces: en una GPU Apple M-series y de forma independiente en una GPU Kaggle T4 con el cuaderno de evaluación público. La decodificación greedy difiere ligeramente entre hardware, pero la brecha se mantiene: aproximadamente +40 puntos en fidelidad y +33–44 puntos en fidelidad y consistencia. Para comparación, el modelo de 2B sin ajustar alcanza un 88% de fidelidad solo con un prompt de instrucciones largo, y gemma-4-31B sin ajustar obtiene un 62% con el prompt simple. "Fiel" significa que no hay números ausentes en los hechos, ni distrito o cultivo incorrecto, ni fecha fuera de la ventana de siembra, ni número para un campo faltante, ni afirmación de que un campo faltante está ausente, y que se incluye un aviso de "data not available" siempre que se menciona un campo faltante.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~2B parámetros, en precisión bfloat16 requiere aproximadamente 4–5 GB de VRAM; en cuantización de 8 bits, unos 2–3 GB; en 4 bits, aproximadamente 1,5–2 GB. Estas cifras son estimaciones generales para modelos de este tamaño, no datos publicados en la información disponible.
- GPU recomendadas: el modelo se ha evaluado en una GPU Apple M-series y en una Kaggle T4 (16 GB de VRAM). Cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060) debería poder ejecutarlo en cuantización de 4 u 8 bits.
- Cabe en GPU consumer: sí, en la mayoría de GPU consumer modernas con al menos 4 GB de VRAM en cuantización adecuada.
- Opciones de despliegue: el ejemplo de uso proporcionado emplea `transformers` con `peft` y `merge_and_unload()`. No se mencionan explícitamente vLLM, llama.cpp, Ollama o TGI en la información disponible, aunque al ser un modelo de arquitectura transformer estándar y con pesos safetensors, es compatible con las herramientas habituales del ecosistema Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad factual (held-out v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krishi-grounded-2b-lora | ~2B | No disponible | 100% fiel / 77% fiel y consistente | Apache 2.0 | Hugging Face (adaptador LoRA) |
| Qwen/Qwen3.5-2B (sin ajustar) | ~2B | No disponible | 48% fiel / 33% fiel y consistente | No disponible | Hugging Face |
| gemma-4-31B (sin ajustar) | ~31B | No disponible | 62% fiel (prompt simple) | No disponible | No disponible |

La comparación se limita a los datos proporcionados en la model card. El modelo ajustado supera ampliamente a su base sin ajustar en fidelidad factual y consistencia de consejos, y supera a un modelo mucho mayor (gemma-4-31B) en fidelidad con prompt simple, aunque este último dato proviene de una evaluación con condiciones potencialmente distintas.

## Limitaciones y advertencias

- Todos los hechos de entrenamiento y prueba son sintéticos; el modelo no posee conocimiento agronómico propio más allá de las reglas fijas descritas (riego, drenaje, encharcamiento). No debe considerarse asesoramiento oficial.
- El modelo reescribe hechos proporcionados; no genera recomendaciones basadas en conocimiento agronómico general. Siempre debe confirmarse con una oficina agrícola local.
- Riesgo de alucinación residual: aunque el ajuste reduce drásticamente la invención de datos, la evaluación muestra un 77% de consistencia fiel y de consejo en el conjunto held-out v2, lo que implica que en aproximadamente un 23% de los casos el consejo puede no ser plenamente consistente con los hechos, incluso siendo fiel.
- Limitaciones de idioma: solo se ha entrenado y evaluado en inglés y hindi. No se garantiza un comportamiento adecuado en otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible; el modelo está diseñado para entradas de hechos relativamente cortas (bloques de campos estructurados).
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que deben verificarse por separado.
- El adaptador debe cargarse con `AutoModelForImageTextToText` y no con `AutoModelForCausalLM`; de lo contrario, PEFT falla silenciosamente al adjuntar los módulos.
- La decodificación greedy puede producir variaciones menores entre hardware, lo que puede afectar ligeramente a la fidelidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nandish-s/krishi-grounded-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuaderno de evaluación en Kaggle: https://www.kaggle.com/code/nandishs3010/evaluate-krishi-grounded-2b
- Pesos completos fusionados: `krishi-grounded-2b` (referenciado en la model card, sin URL directa disponible)
- Repositorio del conjunto de datos de evaluación: referenciado en la model card como "dataset repo", sin URL directa disponible
