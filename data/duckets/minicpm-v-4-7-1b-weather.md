# Duckets/minicpm-v-4.7-1b-weather

## Resumen

MiniCPM-V-4.7-1B Weather (v2.7) es un ajuste fino del modelo vision-language OpenBMB/MiniCPM-V-4.7-1B, desarrollado por el usuario Duckets y orientado a conocimiento meteorologico y lectura de imagenes de radar. El modelo parte de una base de 1.554 millones de parametros y hereda la arquitectura multimodal de MiniCPM-V, pero el entrenamiento se ha realizado exclusivamente sobre texto, manteniendo congelado el torre de vision.

El objetivo del ajuste es mejorar la comprension de conceptos meteorologicos (frentes, masas de aire, estabilidad, criterios de tiempo severo), la decodificacion de informes METAR y observaciones de superficie, y la descripcion de imagenes de radar. Segun la model card, el modelo supera ampliamente a la base en su banco de pruebas meteorologico de 85 items (73,5 frente a 38,0), aunque no supera la puerta de calidad completa del proyecto.

Es relevante ahora porque demuestra un caso practico de ajuste fino LoRA sobre un modelo multimodal pequeno para un dominio cientifico concreto, pero tambien porque documenta de forma transparente fallos graves de fiabilidad en tareas de seguridad (invencion de poligonos de aviso meteorologico). Se publica como trabajo en progreso, no como agente meteorologico terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (MiniCPM-V-4.7), torre de vision congelada en el ajuste |
| Parametros totales | 1.554.476.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor verifico carga en LM Studio, lo que sugiere soporte de cuantizacion GGUF en el ecosistema, pero no se detalla) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, LoRA fusionado en la base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del MiniCPM-V-4.7-1B de OpenBMB, un modelo vision-language de tipo image-text-to-text. El ajuste se realizo con LoRA de rango 32 y alpha 64, fusionado posteriormente en los pesos base en BF16. Se entrenaron 2 epocas con learning rate 2e-4, scheduler coseno y semilla 3407, usando Unsloth Studio. El entrenamiento fue exclusivamente de texto: la torre de vision permanecio congelada, por lo que las capacidades visuales del modelo son las heredadas de la base sin especializacion adicional.

El dataset consta de aproximadamente 6.255 filas construidas a partir de fuentes de dominio publico: glosario de la NWS, base de datos Storm Events de NOAA/NCEI y datos publicos de entrenamiento METAR, complementados con filas de correccion escritas a mano dirigidas a clases de fallo medidas. El dataset es neutral respecto a ubicacion por diseno y no contiene datos personales ni de localizacion domestica. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre fundamentos meteorologicos: frentes, masas de aire, estabilidad atmosferica.
- Conocimiento de criterios de tiempo severo (por ejemplo, rachas de 58 mph o granizo de 1 pulgada como umbral de severo).
- Decodificacion de METAR y observaciones de superficie.
- Calculos meteorologicos: sensacion termica por viento (wind chill), indice de calor (heat index), meteorologia invernal.
- Descripcion en lenguaje natural de imagenes de radar (con fiabilidad limitada, ver limitaciones).
- Conversacion multi-turno en formato image-text-to-text.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Formacion y divulgacion meteorologica: el modelo puede explicar conceptos como frentes, inestabilidad o criterios de severidad en lenguaje llano, util para materiales educativos o chatbots de divulgacion.
- Decodificacion asistida de METAR: interpretar informes de observacion de aerodromo y traducirlos a texto comprensible para personal no experto, con revision humana obligatoria.
- Calculo y explicacion de indices termicos: wind chill, heat index y otras formulas aplicadas a partir de datos de entrada, como apoyo en boletines divulgativos.
- Asistente de estudio para meteorologia: responder preguntas de fundamentos y casos practicos en un entorno de aprendizaje, donde los errores son corregibles por el usuario.
- Prototipado de interfaces vision-language en dominio meteorologico: servir como punto de partida para experimentar con descripcion de radar, siempre con validacion contra fuentes oficiales.
- Generacion de borradores de contenido meteorologico: redactar explicaciones de fenomenos (tormentas invernales, conveccion, QLCS) que un editor revise antes de publicar.
- Investigacion sobre ajuste fino de dominios cientificos: caso de estudio reproducible de LoRA sobre un VLM pequeno con dataset de fuentes publicas.

## Benchmarks y rendimiento

Resultados del banco de pruebas meteorologico del proyecto (85 items, reservados fuera del entrenamiento):

| Modelo | Puntuacion |
|---|---|
| MiniCPM-V-4.7-1B base | 38,0 / 85 |
| MiniCPM-V-4.7-1B Weather (mejor de 9 intentos) | 73,5 / 85 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La puntuacion de 73,5 corresponde al mejor de 9 intentos, no a una media.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.554 millones de parametros, en BF16 requiere aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits puede bajar a rangos de 1,5-2,5 GB, aunque no se publican cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; GPUs consumer como RTX 3060, 4060 o superiores son suficientes. A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 8 GB o mas.
- Opciones de despliegue: el autor verifico carga y respuesta en LM Studio; por el formato safetensors y la arquitectura MiniCPM-V, es compatible con frameworks que soporten dicho modelo (transformers, vLLM si hay soporte de la arquitectura, llama.cpp/Ollama previa conversion a GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B Weather | 1,55 B | no disponible | 73,5/85 en bench propio de meteorologia | Apache-2.0 | Hugging Face |
| MiniCPM-V-4.7-1B (base) | 1,55 B | no disponible | 38,0/85 en el mismo bench | Apache-2.0 | Hugging Face, OpenBMB |
| Alternativas VLM pequenos de dominio general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos en la informacion proporcionada; la unica comparacion directa es con el modelo base.

## Limitaciones y advertencias

- El modelo no supero la puerta de calidad completa del proyecto y se publica como trabajo en progreso.
- En imagenes de radar puede inventar poligonos de aviso meteorologico inexistentes: en la verificacion final (2026-12-07) afirmo un aviso de tornado sobre Dayton/Cincinnati que no existia y exagero la intensidad de los ecos. En otra prueba invento un poligono de tormenta severa y omitio un poligono real de inundacion repentina.
- Nunca debe usarse para decisiones de aviso, seguridad o go/no-go. Los avisos provienen del National Weather Service (weather.gov), no de la lectura de un modelo.
- Errores factuales documentados por un juez independiente: respuesta de confort de punto de rocio invertida, detalle inventado en una respuesta sobre PDS, descripcion fabricada de danos EF3, descripcion confusa de QLCS, cifras confabuladas de altura del haz de radar y mecanismo erroneo de marejada ciclonica.
- El conocimiento textual, aunque muy mejorado respecto a la base, no esta libre de errores.
- La torre de vision no fue entrenada, por lo que la interpretacion visual no esta especializada.
- Riesgo de alucinacion en tareas de dominio especifico y en lectura de imagenes.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero dada la fiabilidad del modelo no se recomienda su uso en produccion sin revision humana.
- Idiomas soportados no documentados; la calidad fuera del ingles es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/minicpm-v-4.7-1b-weather
- Modelo base: https://huggingface.co/OpenBMB/MiniCPM-V-4.7-1B
- National Weather Service (fuente oficial de avisos): https://www.weather.gov
