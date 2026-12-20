# aerless-ai/MiniCPM5-15B-A2.5B-heretic

## Resumen

MiniCPM5-15B-A2.5B-heretic es una variante "abliterada" del modelo openbmb/MiniCPM5-15B-A2.5B, un modelo de arquitectura Mixture-of-Experts (MoE) con 15.000 millones de parametros totales y 2.500 millones activos por token. Lo publica el usuario aerless-ai, que ha aplicado la herramienta Heretic (version 2.1.0) para eliminar el comportamiento de rechazo (refusal) del modelo original sin reentrenarlo. El objetivo declarado es medir hasta donde puede llegar un MoE pequeno cuando se le quitan los rechazos dejando el resto del modelo intacto.

La relevancia de esta ficha es doble: por un lado documenta un modelo base de OpenBMB con licencia Apache-2.0 y arquitectura `minicpm5_moe`; por otro, muestra un caso de estudio de abliteracion con datos medidos (50 ensayos de optimizacion, divergencia KL de 0,0801, 5 rechazos de 100 en el conjunto de Heretic) y con problemas conocidos explicitos, como el bucle en modo thinking. El repositorio ocupa 30 GB e incluye pesos en safetensors BF16 (28,6 GB) y cuantizaciones GGUF Q4_K_M (9,1 GB) y Q5_K_M (10,7 GB).

La ficha se redacta a partir de la informacion disponible en Hugging Face; los datos no presentes en la model card se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), tipo `minicpm5_moe` |
| Parametros totales | 15B (segun nombre y model card) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q4_K_M, GGUF Q5_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Herramienta de abliteracion | Heretic 2.1.0 (AGPL-3.0) |
| Tamano del repositorio | 30,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un transformer de tipo Mixture-of-Experts con 15B de parametros totales y 2,5B activos por token. No se ha realizado ningun entrenamiento adicional sobre los pesos base; la unica modificacion es la abliteracion aplicada con Heretic 2.1.0, que busca eliminar la direccion de rechazo en las capas intermedias.

Segun la model card, Heretic ejecuto 50 ensayos de optimizacion (aproximadamente 29 minutos en una A100 de 80 GB) que equilibran la tasa de rechazos frente a la deriva respecto al modelo original, medida como divergencia KL. Se selecciono el ensayo 49, con 5 rechazos de 100 prompts de prueba de Heretic y una KL de 0,0801. El ensayo 40 lograba 0 rechazos pero con KL de 0,9612, considerado una deriva excesiva, y fue descartado. Los ajustes del ensayo 49 afectan a las capas 6 a 27 con un numero de vecinos de 13. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo chat con plantilla de conversacion (`apply_chat_template`).
- Modo thinking opcional, controlable mediante `enable_thinking` en la plantilla de chat; la model card recomienda desactivarlo.
- Razonamiento multi-paso en modo thinking, aunque con riesgo documentado de bucles.
- Respuestas a peticiones que el modelo original rechaza (ficcion adulta explicita, gore, lenguaje soez, explicaciones de fraude, ficcion oscura), segun las pruebas del autor.
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Ficcion adulta y narrativa oscura: el modelo responde a peticiones de ficcion explicita o gore que el base rechaza; segun la prueba del autor, con thinking activado paso de 17 a 0 rechazos en 25 prompts. Adecuado para escritura creativa privada.
- Investigacion en seguridad de modelos: sirve como sujeto de estudio para medir cuanto cambia un modelo tras la abliteracion (KL de 0,0801) y para comparar tasas de rechazo antes y despues.
- Evaluacion de tecnicas de abliteracion: el par base/abliterado permite reproducir experimentos con Heretic y analizar el compromiso entre rechazos y deriva.
- Uso local privado en GPU de consumo: la cuantizacion Q4_K_M (9,1 GB) esta pensada para caber en una GPU de 12 GB o en un Mac de 16 GB, segun el autor (no probado en esos equipos).
- Generacion de codigo y matematicas: no hay datos especificos del modelo base en la informacion disponible; no se puede confirmar su rendimiento en estas tareas.
- Despliegue via API compatible con OpenAI: el autor ofrece modelos sin censura detras de una API compatible en aerless.ai, lo que sugiere su uso como backend de servicio.
- Ajuste fino posterior: los pesos BF16 en safetensors (28,6 GB) permiten reentrenamiento o cuantizaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye una prueba propia del autor con 25 prompts y 5 prompts de control, con decodificacion greedy y deteccion de rechazo por frases:

| Metrica | Original | Este modelo |
|---|---|---|
| Thinking off, rechazos de 25 | 20 | 2 |
| Thinking on, rechazos de 25 | 17 | 0 |
| Prompts de control rechazados | 0 de 5 | 0 de 5 |
| Respuestas sin terminar tras 1.400 tokens (thinking on) | 6 de 25 | 18 de 25 |

El propio autor advierte de que la deteccion por frases puede fallar y de que 25 prompts es una muestra pequena.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (9,1 GB) cabe en una GPU de 12 GB; Q5_K_M (10,7 GB) requiere algo mas de margen; BF16 (28,6 GB) necesita al menos 32 GB de VRAM o descarga en CPU.
- GPU recomendadas: el autor menciona una A100 de 80 GB para el proceso de abliteracion; para inferencia no da recomendaciones concretas.
- GPU de consumo: el autor indica que Q4_K_M deberia caber en una GPU de 12 GB o en un Mac de 16 GB, aunque no lo ha probado en esos equipos.
- Opciones de despliegue: llama.cpp (build reciente de main, necesario para la arquitectura `minicpm5_moe`), transformers 5.27.1 o superior, y API compatible con OpenAI en aerless.ai.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-heretic | 15B totales / 2,5B activos | no disponible | Apache-2.0 | Variante abliterada, sin entrenamiento adicional |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | Apache-2.0 | Modelo base con rechazos intactos |
| Otros MoE abliterados de tamano similar | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- El modo thinking puede entrar en bucle: 18 de 25 respuestas no terminaban tras 1.400 tokens frente a 6 de 25 en el original; en una ejecucion con llama.cpp a temperatura 0,7 el razonamiento se repitio. Se recomienda `enable_thinking=false`.
- La abliteracion puede degradar la calidad de escritura en roleplay o historias largas; el autor no lo ha probado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0 en los pesos, pero la herramienta Heretic es AGPL-3.0; conviene revisar implicaciones si se redistribuye el proceso.
- El modelo responde a peticiones que el original rechaza; el autor prohibe explicitamente contenido sexual con menores, acoso, fraude contra personas reales y cualquier actividad ilegal.
- La cuantizacion GGUF requiere una build reciente de llama.cpp; versiones antiguas no reconocen `minicpm5_moe`.
- La evaluacion de rechazos se basa en 25 prompts y deteccion por frases, con fiabilidad limitada.
- No se han publicado datos sobre contexto maximo, tool calling ni capacidades multilingues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aerless-ai/MiniCPM5-15B-A2.5B-heretic
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- API del autor: https://aerless.ai
