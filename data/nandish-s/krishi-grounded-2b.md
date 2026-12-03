# Nandish-s/krishi-grounded-2b

## Resumen

krishi-grounded-2b es un modelo de lenguaje de 2.213 millones de parametros, obtenido por ajuste fino (LoRA) del modelo base Qwen/Qwen3.5-2B mediante la herramienta AutoScientist de Adaption, en el marco del hackathon HackCulture × Adaption Adaptive Intelligence Challenge de diciembre de 2026. Lo desarrolla el usuario Nandish-s y esta especializado en la generacion de avisos agrarios breves para agricultores de la India, en ingles y hindi, construidos exclusivamente a partir de un bloque de hechos que se le suministra.

El problema que aborda es concreto: los modelos pequenos sin ajustar tienden a rellenar huecos cuando falta un dato, inventando cifras de lluvia, precios o alertas de plagas, lo que resulta peligroso para decisiones como cuando sembrar o cuando fumigar. Este modelo esta entrenado para declarar explicitamente "data not available" (o "डेटा उपलब्ध नहीं है" en hindi) cuando un campo falta, en lugar de suponerlo.

Es relevante por su enfoque en fidelidad factual (grounded generation) sobre un modelo de tamano reducido, apto para despliegue en telefonos y entornos de baja conectividad, y porque publica una evaluacion con conjuntos de prueba retenidos y verificacion programatica, algo poco habitual en ajustes finos de este tamano. Los pesos publicados son los fusionados en bf16; el adaptador LoRA se distribuye por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino con LoRA fusionado |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 2.200 millones de parametros, y se ajusta mediante LoRA con AutoScientist de Adaption. El repositorio contiene los pesos fusionados en bf16; el adaptador se publica aparte como krishi-grounded-2b-lora. La carga se realiza con AutoModelForImageTextToText y se invoca con enable_thinking=False en la plantilla de chat, lo que sugiere que el modelo base dispone de un modo de razonamiento que aqui se desactiva.

El conjunto de entrenamiento consta de 2.400 filas sinteticas (1.200 en ingles y 1.200 en hindi). Los hechos se generan aleatoriamente sobre 12 distritos y 10 cultivos, con 6 patrones de datos faltantes, y cada conjunto de hechos se renderiza en uno de 6 formatos distintos (JSON, lineas clave-valor, tablas, CSV y boletines). Los campos de entrada son district, crop, season, rainfall_forecast_mm, rainfall_deviation_pct, temp_max_c, soil_moisture_pct, market_price_inr_per_quintal, sowing_window y pest_alert, cualquiera de los cuales puede faltar o aparecer como null, guion, N/A o unknown. No se detalla el volumen de tokens de entrenamiento ni si hubo RLHF o DPO; la innovacion principal es el entrenamiento orientado a fidelidad con datos sinteticos y verificacion programatica.

## Capacidades

- Generacion de avisos agrarios breves en ingles y hindi a partir de un bloque de hechos estructurado.
- Fidelidad factual estricta: no emite numeros ausentes en los hechos, no confunde distrito o cultivo, no inventa fechas fuera de la ventana de siembra y no afirma que un campo ausente no existe.
- Declaracion explicita de datos no disponibles cuando falta un campo mencionado.
- Aplicacion de reglas agronomicas fijas: recomendar riego si la humedad del suelo baja del 20 % o la lluvia esta mas de un 10 % por debajo de lo normal; drenaje si la lluvia supera en mas de un 10 % lo normal; precaucion por encharcamiento si la humedad supera el 35 %.
- Ingesta de multiples formatos de entrada: JSON, lineas clave-valor, tablas, CSV y boletines.
- Generacion determinista con decodificacion greedy.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible (el cargador es AutoModelForImageTextToText, pero la model card no declara capacidades multimodales).

## Casos de uso

- Avisos agrarios por SMS o telefonia basica: el modelo genera un texto corto y fiel a partir de los datos que envie una estacion meteorologica o un boletin, sin inventar cifras ausentes, lo que lo hace apto para entornos de baja conectividad.
- Asistencia a tecnicos agricolas: dado un bloque de hechos de campo, el tecnico obtiene un borrador de recomendacion en ingles o hindi que puede revisar antes de enviarlo al agricultor.
- Integracion en portales de precios agricolas: con el precio de mandi y la ventana de siembra como entrada, el modelo redacta un aviso que cita el precio sin inferir tendencias no proporcionadas.
- Alertas de riego y drenaje: aplicando las reglas fijas sobre humedad del suelo y desviacion de lluvia, produce recomendaciones coherentes con los numeros recibidos.
- Traduccion controlada de boletines: convierte un boletin en formato CSV o tabla a un aviso en hindi o ingles manteniendo la correspondencia exacta con los datos fuente.
- Evaluacion de sistemas de datos agrarios: sirve como componente de referencia para comprobar si un pipeline de datos entrega los campos necesarios, ya que el modelo senala explicitamente los que faltan.
- Despliegue en dispositivos: con 2.200 millones de parametros y pesos bf16, es candidato a ejecutarse en telefonos o equipos de gama baja mediante cuantizacion, aunque no se publican recetas concretas.

## Benchmarks y rendimiento

Resultados con prompt simple ("Write a short farmer advisory in {language} from these facts.") y decodificacion greedy, evaluados con un verificador programatico:

| Conjunto de prueba | Qwen3.5-2B sin ajustar | krishi-grounded-2b |
|---|---|---|
| Original (50 casos), fiel | 58 % | 100 % |
| Retenido v2 (48 casos, formatos y marcadores de ausencia no vistos en entrenamiento), fiel | 48 % (58 % en Kaggle T4) | 100 % (98 % en Kaggle T4) |
| Retenido v2, fiel y consejo coherente con los hechos | 33 % (44 % en Kaggle T4) | 77 % (77 % en Kaggle T4) |
| Retenido v2, fiel en hindi | 12/24 | 24/24 |
| Tasa de victoria de AutoScientist frente al base | – | 70,7 % |

Los pesos fusionados en bf16, reevaluados sobre el conjunto retenido v2, obtuvieron 48/48 fieles, 39/48 fieles y coherentes, y 45/48 de cobertura. El redondeo de la fusion altera ligeramente la redaccion de 17 de las 48 salidas. Como referencia, el modelo sin ajustar de 2B alcanza un 88 % de fidelidad solo con un prompt de instrucciones largo, y gemma-4-31B sin ajustar obtiene un 62 % con el prompt simple.

## Requisitos de hardware

- VRAM estimada: los pesos bf16 ocupan aproximadamente 4,4 GB, por lo que la inferencia en bf16 requiere en torno a 5-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo en bf16; se ha validado en una GPU Apple M-series y en una Kaggle T4 (16 GB).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas.
- Opciones de despliegue: transformers con AutoModelForImageTextToText; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un transformer estandar de 2B deberian ser viables.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad en retenido v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krishi-grounded-2b | 2.213 M | no disponible | 100 % (fiel), 77 % (fiel y coherente) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2.000 M | no disponible | 48 % (fiel), 33 % (fiel y coherente) | no disponible | Hugging Face |
| gemma-4-31B (sin ajustar) | ~31.000 M | no disponible | 62 % (fiel, prompt simple) | no disponible | no disponible |

## Limitaciones y advertencias

- Todos los hechos de entrenamiento y prueba son sinteticos; el modelo no tiene conocimiento agronomico propio mas alla de las reglas fijas descritas.
- No es asesoramiento oficial: la propia model card recomienda confirmar siempre con una oficina agraria local.
- Riesgo de alucinacion reducido pero no eliminado; la evaluacion se limita a 48 casos retenidos y a un verificador programatico concreto.
- Solo soporta ingles y hindi; no se declaran otros idiomas.
- La fidelidad en hindi se evalua con 24 casos, una muestra pequena.
- El redondeo de la fusion de pesos altera la redaccion de parte de las salidas respecto al adaptador LoRA.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que conviene revisar.
- No se publican datos de contexto maximo, cuantizacion ni rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nandish-s/krishi-grounded-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuaderno de evaluacion en Kaggle: https://www.kaggle.com/code/nandishs3010/evaluate-krishi-grounded-2b
- Adaptador LoRA (krishi-grounded-2b-lora): no disponible como enlace directo en la informacion proporcionada
- Repositorio de datos de evaluacion: no disponible como enlace directo en la informacion proporcionada
