# Attahir/afriguard-qwen35-4b-task-b-moe

## Resumen

AfriGuard-AfriQwen-MOE-TB es un adaptador PEFT de tipo Mixture-of-Experts (MoE) construido sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, desarrollado por el autor Attahir para la tarea Task B de la competicion AfriGuard Shared Task. Su proposito es la clasificacion multilingue de contenido danino: recibe un prompt de usuario junto con la respuesta del asistente y asigna el par a una de diez categorias de dano predefinidas.

El modelo combina un unico backbone compartido de 4.000 millones de parametros con tres adaptadores LoRA especializados por familia linguistica y sistema de escritura (afroasiatico en escritura etiopica, afroasiatico en escritura latina y nigerocongoles en escritura latina), seleccionados mediante un fichero `routing_config.json`. Cubre diez lenguas africanas (amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu) con una longitud maxima de secuencia de 256 tokens.

Es relevante porque aborda un nicho poco cubierto: la moderacion de contenido en lenguas africanas de bajos recursos, aplicando enrutamiento de expertos informado por familia linguistica sobre un modelo ya adaptado al continente. No obstante, los resultados publicados en el split de desarrollo son muy desiguales y, en varias lenguas, cercanos al azar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts sobre transformer decoder (Qwen3.5) con 3 adaptadores LoRA enrutados |
| Parametros totales | 4B en el modelo base (adaptadores LoRA adicionales, r=16; numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No disponible (el enrutamiento es por lengua, no token a token; se activa un experto por inferencia) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | 10 lenguas africanas: am, ha, ig, om, sn, sw, tw, wo, yo, zu |
| Licencia | MIT |
| Formato de pesos | PEFT / safetensors (adaptadores LoRA; requiere el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1) |

## Arquitectura y entrenamiento

El modelo no es un MoE clasico con capas de mezcla de expertos dispersas, sino un esquema de adaptadores LoRA especializados por grupo linguistico sobre un backbone compartido. Cada experto corresponde a una familia y escritura: `afroasiatic_ethiopic`, `afroasiatic_latin` y `nigercongo_latin`. El fichero `routing_config.json` determina que adaptador se aplica segun la lengua de la entrada, de modo que todas las peticiones de una misma lengua pasan por el mismo experto. La arquitectura subyacente es el transformer decoder de Qwen3.5 en su variante de 4B parametros.

El ajuste fino se realizo con LoRA (r=16, alpha=32, dropout=0.05) durante 1 epoca, con tasa de aprendizaje 2e-4, scheduler coseno, weight decay 0.01, batch efectivo de 32 (batch 4 con 8 pasos de acumulacion de gradiente) y semilla 42. El conjunto de entrenamiento es el split `train.csv` del dataset israel/AfriGuard y la evaluacion se hizo sobre todas las filas de `dev.csv` (120 ejemplos por lengua, 1.200 en total). No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion multilingue de contenido danino en diez categorias, tomando como entrada el par prompt de usuario y respuesta del asistente.
- Enrutamiento de expertos informado por familia linguistica y escritura mediante configuracion externa.
- Cobertura de diez lenguas africanas: amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu.
- Integracion con el ecosistema Hugging Face Transformers y PEFT.
- No es un asistente conversacional generalista ni genera texto libre: la tarea es de clasificacion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Moderacion de contenido en plataformas con usuarios africanos: el modelo clasifica pares de prompt y respuesta en una de diez categorias de dano, lo que permite filtrar o marcar conversaciones en suajili, yoruba, hausa o zulu sin depender de traductores intermedios.
- Evaluacion de seguridad de asistentes conversacionales multilingues: se puede usar como clasificador de referencia en pipelines de auditoria que revisan las respuestas generadas por otros LLM en las diez lenguas cubiertas.
- Investigacion en enrutamiento de expertos para lenguas de bajos recursos: el diseno de tres adaptadores por familia y escritura sirve como banco de pruebas reproducible para estudiar si la especializacion linguistica mejora frente a un unico adaptador.
- Filtrado previo en datasets de entrenamiento: aplicar el clasificador sobre corpus en lenguas africanas para retirar ejemplos daninos antes de entrenar modelos generativos.
- Sistemas de alerta temprana en foros y redes: integrado en un servicio de inferencia, marca mensajes potencialmente daninos para revision humana prioritaria en funcion de la categoria asignada.
- Analisis comparativo de taxonomias de dano: permite medir la distribucion de categorias por lengua y detectar sesgos en la definicion de las diez clases sobre el split de desarrollo.

## Benchmarks y rendimiento

Resultados publicados en el split de desarrollo de AfriGuard Task B (120 ejemplos por lengua, 1.200 en total). Las medias son medias aritmeticas no ponderadas de las diez lenguas, no metricas agrupadas sobre las 1.200 predicciones.

| Lengua | Muestras | Weighted F1 | Macro F1 |
|---|---:|---:|---:|
| Amharico (am) | 120 | 0,0212 | 0,0195 |
| Hausa (ha) | 120 | 0,0333 | 0,0250 |
| Igbo (ig) | 120 | 0,5813 | 0,5689 |
| Oromo (om) | 120 | 0,0724 | 0,0724 |
| Shona (sn) | 120 | 0,4587 | 0,4587 |
| Suajili (sw) | 120 | 0,4460 | 0,4432 |
| Twi (tw) | 120 | 0,4003 | 0,4003 |
| Wolof (wo) | 120 | 0,4419 | 0,4419 |
| Yoruba (yo) | 120 | 0,4757 | 0,4649 |
| Zulu (zu) | 120 | 0,4399 | 0,4399 |
| **Media** | **1.200** | **0,3371** | **0,3335** |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador PEFT ocupa 0,3 GB en el repositorio; requiere cargar adicionalmente el modelo base de 4B parametros.
- VRAM estimada para inferencia en precision completa (bf16/fp16): en torno a 8-9 GB solo para pesos, mas memoria para activaciones y KV cache con secuencia de 256 tokens; cifra exacta no disponible.
- En cuantizacion de 8 bits se situaria alrededor de 4-5 GB y en 4 bits alrededor de 2,5-3 GB, aunque el autor no documenta cuantizaciones soportadas.
- GPU recomendadas: cabe en GPUs de consumo como RTX 4090 (24 GB) en bf16; en GPUs de menor memoria seria necesario cuantizar. Para despliegue en servidor, A100 o H100 son adecuadas.
- Opciones de despliegue: Hugging Face Transformers con PEFT es el flujo documentado; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en el backbone McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, pero no se han encontrado metricas de terceros para contrastar.

| Modelo | Parametros | Contexto | Licencia | Rendimiento Task B | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-AfriQwen-MOE-TB | 4B (base) + LoRA | 256 tokens | MIT | Media F1 ponderada 0,3371 | Hugging Face (PEFT) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en amharico (F1 ponderada 0,0212), hausa (0,0333) y oromo (0,0724), practicamente equivalente a una clasificacion aleatoria en una tarea de diez clases.
- Gran disparidad entre lenguas: igbo alcanza 0,5813 mientras amharico queda en 0,0212, lo que sugiere que el enrutamiento por experto no compensa la escasez de datos en algunos grupos.
- La media global de 0,3371 es una media aritmetica no ponderada de diez lenguas; no debe interpretarse como rendimiento agregado sobre las 1.200 predicciones.
- Ventana de contexto limitada a 256 tokens: los pares prompt-respuesta mas largos se truncaran, con perdida de informacion relevante para la clasificacion.
- Entrenamiento de solo 1 epoca sobre el split de entrenamiento disponible; no se documenta validacion cruzada ni analisis de sobreajuste.
- No apto para sustituir revisores humanos en decisiones de seguridad de alto impacto ni para decisiones legales.
- No es un asistente conversacional generalista; usarlo fuera de la tarea de clasificacion no esta respaldado por el autor.
- No garantiza la deteccion de todas las expresiones daninas o dependientes del contexto.
- Sesgos conocidos: no documentados por el autor, aunque la desigualdad de rendimiento por lengua indica sesgo de cobertura hacia las lenguas con mas datos (igbo, yoruba, suajili).
- Licencia MIT: permite uso comercial, pero el modelo base puede tener condiciones adicionales que deben revisarse antes de produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-b-moe
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
