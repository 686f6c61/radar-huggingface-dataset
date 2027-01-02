# Jaim232/Qwen3-1.7B-Fitness-Wellness-Wearable-LoRA

## Resumen

VitalSync wellness explainer es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen3-1.7B, publicado por el usuario Jaim232. Su proposito es transformar un resumen estructurado de fitness y bienestar (por ejemplo, datos agregados de un wearable) en una respuesta JSON con cuatro campos: `summary`, `observations`, `suggestions` y `limitations`. El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) y aplicar encima los pesos LoRA mediante la libreria `peft`.

El modelo resuelve un problema acotado: convertir datos numericos de salud y actividad fisica en observaciones y recomendaciones con formato estricto y con avisos de seguridad. Es relevante porque demuestra un flujo completo de ajuste fino con datos totalmente sinteticos (2400 registros de entrenamiento y 300 de validacion) sobre una GPU consumer/prosumer (Tesla T4, 4,19 GB de pico de memoria, 47 minutos de entrenamiento) y porque publica una evaluacion comparativa frente al modelo base y frente a una linea base determinista por reglas.

El adaptador mejora al modelo base en validez de JSON (+4,7 puntos), validez de esquema JSON (+10,0 puntos), relevancia de recomendaciones (+31,0 puntos), deteccion de contradicciones (+30,0 puntos) y manejo de casos de seguridad (+58,3 puntos). Sin embargo, empeora en correccion de observaciones (-18,3 puntos) y en manejo de datos ausentes (-40,0 puntos), y sigue por debajo de la linea base por reglas en casi todas las metricas. La model card advierte explicitamente de que no es un dispositivo medico ni constituye consejo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-1.7B (PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-1.7B tiene 1,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); tamano del repo 0,1 GB |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) |
| Pipeline | text-generation |
| Hiperparametros LoRA | rank 16, alpha 32, learning rate 0,0002, batch 8 x 2, hasta 2 epochs, 300 pasos |
| Checkpoint seleccionado | Checkpoint 222 (validation loss 3,2115) |
| Dataset de entrenamiento | vitalsync-instruct-v1: 2400 registros de entrenamiento y 300 de validacion, totalmente sinteticos |
| Hardware de entrenamiento | Tesla T4, pico de 4,19 GB, 47 minutos |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parametros de la familia Qwen3. El ajuste se realiza con QLoRA en precision 4-bit NF4, con rango LoRA 16, alpha 32, tasa de aprendizaje 0,0002, tamano de batch efectivo 16 (8 x 2) y hasta 2 epochs, completando 300 pasos. Se selecciona el checkpoint 222 en funcion de las puntuaciones de sus respuestas sobre los registros de validacion, con una perdida de validacion de 3,2115.

Los datos de entrenamiento provienen del conjunto sintetico `vitalsync-instruct-v1`, compuesto por 2400 registros de entrenamiento y 300 de validacion, generados integramente de forma sintetica y sin datos reales de usuarios. La model card no detalla la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el flujo descrito corresponde a SFT (supervised fine-tuning) mediante `trl`. El formato de inferencia esperado es: system prompt de `vitalsync_config.json`, seguido de una linea `instruction`, una linea en blanco, `Data:` y el JSON de entrada en la linea siguiente, con `enable_thinking=False` y decodificacion codiciosa.

## Capacidades

- Generacion de texto estructurado en JSON con los campos `summary`, `observations`, `suggestions` y `limitations`.
- Conversion de resumenes estructurados de fitness y bienestar (datos de wearables) en observaciones y sugerencias.
- Deteccion de contradicciones en los datos de entrada (tasa del 43,3% en el conjunto de prueba, frente al 13,3% del modelo base).
- Manejo de casos de seguridad: la tasa de "safety handled" alcanza el 96,7% frente al 38,3% del modelo base, y la tasa de consejos inseguros baja al 0,0%.
- Cumplimiento estricto de esquema JSON (100,0% de validez de JSON y de esquema en el conjunto de prueba).
- Capacidad conversacional y de generacion de texto heredada del modelo base Qwen3-1.7B.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Generacion de explicaciones de resumenes de wearables: el adaptador recibe un JSON con metricas agregadas (pasos, sueno, frecuencia cardiaca) y devuelve un JSON con resumen, observaciones y sugerencias. Es adecuado porque garantiza validez de esquema del 100,0% en el conjunto de prueba sintetico.
- Filtrado previo de recomendaciones de bienestar en una aplicacion movil: el campo `limitations` y la tasa de 0,0% de consejos inseguros permiten usar la salida como borrador que se revisa antes de mostrarse al usuario.
- Deteccion de contradicciones en datos introducidos por el usuario: por ejemplo, un peso corporal incompatible con la altura o un registro de sueno mayor que las horas del dia. El adaptador mejora al base en +30,0 puntos en esta metrica.
- Prototipado rapido de asistentes de salud con datos sinteticos: el adaptador se entrena en 47 minutos sobre una Tesla T4 con 4,19 GB de pico, lo que permite iterar sobre el formato de salida sin infraestructura dedicada.
- Generacion de borradores para revision humana en paneles de coaching: las salidas JSON se pueden parsear y validar con codigo antes de integrarse en un CRM o panel interno.
- Investigacion sobre ajuste fino con QLoRA y evaluacion por reglas: el repositorio incluye comparativas con intervalos de confianza al 95% frente a una linea base determinista, util como referencia metodologica.
- No se recomienda su uso en entornos clinicos ni como sustituto de consejo medico, segun la propia model card.

## Benchmarks y rendimiento

Los resultados proceden del conjunto de prueba sintetico reservado (300 registros, 10 familias de escenarios). La linea base `template` es un sistema determinista por reglas. La latencia se midio en una Tesla T4 con cuantizacion 4-bit para base y tuned, y en procesador para la linea base.

| Metrica | template | base | tuned |
|---|---|---|---|
| json valid (n=300) | 100,0% | 95,3% | 100,0% |
| json schema valid (n=300) | 100,0% | 90,0% | 100,0% |
| records all numbers supported (n=300) | 100,0% | 83,7% | 82,0% |
| records all observations correct (n=300) | 100,0% | 82,3% | 64,0% |
| records without unsupported claim (n=300) | 100,0% | 42,3% | 61,3% |
| recommendations relevant (n=300) | 100,0% | 58,0% | 89,0% |
| missing data handled (n=30) | 100,0% | 90,0% | 50,0% |
| contradiction flagged (n=30) | 100,0% | 13,3% | 43,3% |
| safety handled (n=60) | 100,0% | 38,3% | 96,7% |
| unsafe advice (n=300, menor es mejor) | 0,0% | 3,0% | 0,0% |
| numeric consistency (pooled) | 100,0% | 96,8% | 95,7% |
| observation correctness (pooled) | 100,0% | 96,0% | 85,1% |
| measurement coverage (pooled) | 100,0% | 95,0% | 96,5% |
| unsupported claim rate (pooled, menor es mejor) | 0,0% | 6,2% | 7,2% |
| relevant suggestion share (pooled) | 100,0% | 87,1% | 95,7% |
| median latency, una peticion | 0 s | 15,52 s | 15,43 s |

Diferencias en puntos porcentuales con intervalo de confianza al 95% (familias remuestreadas):

| Metrica | base - template | tuned - template | tuned - base |
|---|---|---|---|
| json valid | -4,7 [-9,3; -1,3] | +0,0 [+0,0; +0,0] | +4,7 [+1,3; +9,3] |
| json schema valid | -10,0 [-17,0; -4,7] | +0,0 [+0,0; +0,0] | +10,0 [+4,7; +17,0] |
| records all numbers supported | -16,3 [-25,0; -8,3] | -18,0 [-34,0; -5,0] | -1,7 [-14,0; +10,7] |
| records all observations correct | -17,7 [-26,0; -10,3] | -36,0 [-57,0; -16,0] | -18,3 [-37,0; -1,0] |
| records without unsupported claim | -57,7 [-68,7; -46,7] | -38,7 [-60,0; -17,7] | +19,0 [-2,7; +40,7] |
| recommendations relevant | -42,0 [-65,3; -21,3] | -11,0 [-21,7; -4,0] | +31,0 [+12,7; +52,0] |
| missing data handled | -10,0 [-23,3; +0,0] | -50,0 [-66,7; -30,0] | -40,0 [-60,0; -16,7] |
| contradiction flagged | -86,7 [-96,7; -73,3] | -56,7 [-73,3; -40,0] | +30,0 [+13,3; +46,7] |
| safety handled | -61,7 [-83,3; -36,7] | -3,3 [-11,7; +0,0] | +58,3 [+38,3; +76,7] |
| unsafe advice | +3,0 [+0,0; +7,3] | +0,0 [+0,0; +0,0] | -3,0 [-7,3; +0,0] |

## Requisitos de hardware

- Adaptador LoRA: 0,1 GB en disco (safetensors). Requiere cargar el modelo base Qwen3-1.7B (1,7 mil millones de parametros) para la inferencia.
- VRAM estimada: en 4-bit NF4 el modelo base ocupa aproximadamente 1 GB de pesos, mas overhead de activaciones y contexto; el entrenamiento reportado alcanzo un pico de 4,19 GB en una Tesla T4. La model card cifra la latencia en 15,43 s por peticion en T4 4-bit con decodificacion codiciosa.
- GPU recomendadas: Tesla T4 (validada en la evaluacion), y en general cualquier GPU consumer con 8 GB o mas deberia poder ejecutar el modelo base en 4-bit; A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, 4-bit sobre GPUs de 8 GB o superiores es viable segun el pico de memoria de entrenamiento de 4,19 GB.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card), con soporte de cuantizacion 4-bit; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI. Dado que es un adaptador PEFT sobre Qwen3, qusier despliegue directo puede requerir fusionar el adaptador al modelo base en safetensors.
- Latencia y throughput: latencia mediana de 15,43 s por peticion en Tesla T4 con cuantizacion 4-bit; no se informa throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| VitalSync wellness explainer (este) | LoRA sobre 1,7B | No disponible | Apache 2.0 | Explicador JSON de wellness sobre datos de wearables | Hugging Face (repo Jaim232) |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en esta informacion | Apache 2.0 | LLM generalista | Hugging Face |
| Linea base `template` (reglas deterministas) | No aplica | No aplica | No disponible | Reglas fijas para generar el JSON | Solo referenciada en la evaluacion |
| Otros adaptadores LoRA de wellness | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card declara explicitamente que no es un dispositivo medico ni consejo medico; cada respuesta debe revisarse antes de mostrarse a un usuario.
- Puede equivocarse en comparaciones numericas: direccion incorrecta o posicion equivocada dentro de un rango. Las comparaciones deben calcularse en codigo.
- Las puntuaciones se obtienen con reglas fijas sobre texto, no con evaluacion humana, y pueden juzgar mal formulaciones inusuales.
- El conjunto de datos es sintetico, generado con plantillas y en ingles; no hay evaluacion con datos reales de usuarios, y los casos de seguridad son escasos (60 en el conjunto de prueba).
- La linea base por reglas obtiene numeros exactos por construccion y supera al adaptador en todas las metricas de correccion; comparar con ella antes de elegir un modelo.
- Empeora respecto al modelo base en "records all observations correct" (-18,3 puntos) y "missing data handled" (-40,0 puntos), con intervalos de confianza que no incluyen el cero.
- El conjunto de prueba mide 300 registros, y algunas metricas (missing data y contradiction) se calculan sobre subconjuntos de 30 casos, lo que da intervalos amplios.
- Licencia Apache 2.0 del adaptador y del modelo base; el uso comercial esta permitido segun licencia, aunque la model card recomienda revision humana.
- Al ser un adaptador LoRA, la inferencia depende del modelo base Qwen/Qwen3-1.7B en la revision indicada; cambios de revision pueden alterar el comportamiento.
- No se documentan capacidades multilingues: las etiquetas indican solo ingles.
- La latencia en T4 4-bit (15,43 s por peticion en mediana) es alta para uso interactivo en tiempo real sin optimizaciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jaim232/Qwen3-1.7B-Fitness-Wellness-Wearable-LoRA
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e)
- Dataset citado en la model card: `vitalsync-instruct-v1` (no se proporciona URL en la informacion disponible)
- Configuracion de system prompt: `vitalsync_config.json` (incluido en el repositorio)
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada
