# cmutesa2/vernacular-gemma4-26b-a4b-kin

## Resumen

Vernacular Gemma 4 26B-A4B for Kinyarwanda es un ajuste fino del modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario de Hugging Face cmutesa2 (Mutesa-Cedric) para la White Circle Halo Competition. El objetivo es convertir un modelo abierto de proposito general en un hablante nativo de kinyarwanda, un idioma de bajos recursos, evitando el patron habitual de "pensar en ingles y traducir" que provoca glosas en ingles entre parentesis, respuestas truncadas y errores gramaticales en el idioma destino.

El modelo parte de la arquitectura MoE de Gemma 4 (25.805.936.206 parametros totales, de los cuales aproximadamente 4.000 millones estan activos por token, segun la model card), con licencia Gemma y pesos en safetensors de precision BF16 (48 GiB). El entrenamiento se realizo con el framework abierto Halo en ocho GPU H100, entrenando todos los parametros, expertos incluidos, en tres etapas: lectura de 78 millones de tokens de texto publico en kinyarwanda, autodestilacion sobre 18.710 preguntas y DPO sobre 5.248 pares de respuestas propias.

Su relevancia radica en que demuestra que un modelo MoE de aproximadamente 4B parametros activos puede acercarse a modelos frontera en benchmarks especificos de kinyarwanda (KinyaBench v2: 58,4 frente a 63,0 de Kimi K3.1 Pro y 61,9 de DeepSeek V4 Pro) y superar a GPT-OSS-120B y AfriqueQwen 9B, manteniendo al mismo tiempo un rendimiento solido en ingles (96,4% en Belebele) y frances (94,9%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 |
| Parametros activos | ~4B (A4B, segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Kinyarwanda (rw), ingles (en), frances (fr) |
| Licencia | Gemma Terms of Use (heredada del modelo base) |
| Formato de pesos | safetensors (BF16, 48 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 26B-A4B, con 25,8 mil millones de parametros totales y aproximadamente 4 mil millones activos por token. El ajuste se realizo con Vernacular, un framework abierto construido sobre Halo (github.com/whitecircle/halo), disenado para especializar modelos abiertos en idiomas de bajos recursos. El entrenamiento cubre todos los parametros, incluidos los expertos, usando parallelism de expertos de Halo sobre ocho H100.

El proceso tuvo tres fases: (1) lectura de 78 millones de tokens de texto publico en kinyarwanda; (2) autodestilacion sobre 18.710 preguntas generadas por otros modelos, con respuestas escritas por humanos o aprobadas por graders; y (3) DPO sobre 5.248 pares de respuestas del propio modelo. Los graders integrados en Halo miden glosas en ingles, respuestas en idioma incorrecto, respuestas truncadas, repeticion, exactitud matematica y cumplimiento de restricciones de instruccion. Los pesos publicados promedian dos ejecuciones de esta receta con ponderacion 60/40.

## Capacidades

- Generacion de texto conversacional en kinyarwanda, ingles y frances, con plantilla de chat compatible con `apply_chat_template`.
- Redaccion en kinyarwanda con reduccion de glosas en ingles entre parentesis (de 8,65 a 1,43 por respuesta) y de respuestas truncadas (de 53% a 94% de respuestas completas).
- Razonamiento y resolucion de problemas matematicos verbales en kinyarwanda (+14 puntos en los seis conjuntos de prueba publicos).
- Seguimiento de instrucciones en kinyarwanda (+11 puntos en los conjuntos publicos).
- Traduccion en ambos sentidos entre kinyarwanda y otros idiomas (+3 a +4 puntos por direccion).
- Clasificacion de temas (SIB-200), aunque con una caida de 2 puntos respecto al modelo base.
- Capacidad de lectura en ingles y frances (96,4% y 94,9% en Belebele).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente en kinyarwanda: el modelo puede gestionar conversaciones multi-turno con respuestas completas (94% de finalizacion de frase) y sin glosas en ingles, lo que reduce la necesidad de posprocesado en centros de contacto ruandeses.
- Traduccion y localizacion de contenidos: con mejoras de 3 a 4 puntos en cada direccion de traduccion, es adecuado para localizar documentacion, interfaces y materiales educativos entre kinyarwanda, ingles y frances.
- Educacion y tutoria: el modelo resuelve problemas matematicos verbales en kinyarwanda (+14 puntos), lo que lo hace util en plataformas de refuerzo escolar en Ruanda.
- Asistentes de salud publica: la model card muestra un ejemplo de prompt sobre prevencion de la malaria; el modelo puede responder en kinyarwanda sin mezclar terminos en ingles, algo critico en comunicacion sanitaria.
- Generacion de contenido editorial: con una puntuacion de escritura de 54,7 (frente a 42,6 del base) evaluada por juez LLM, sirve para borradores de articulos, comunicados y publicaciones en kinyarwanda que luego revisa un humano.
- Clasificacion y moderacion de texto en kinyarwanda: aunque SIB-200 cae 2 puntos, el modelo sigue siendo util para etiquetado de temas y enrutado de consultas en pipelines multilingues.
- Investigacion en NLP de bajos recursos: el repositorio incluye scripts de reproduccion (`judge_repro_eval.py`) que permiten replicar la evaluacion en una H200 en unos cinco minutos sin claves de API.

## Benchmarks y rendimiento

| Metrica | Base Gemma 4 | Vernacular Gemma 4 26B-A4B (kin) |
|---|---:|---:|
| Palabras en ingles anadidas entre parentesis por respuesta | 8,65 | 1,43 |
| Respuestas que terminan en frase completa | 53% | 94% |
| Puntuacion de escritura (juez gpt-6.2-sol, 0-100) | 42,6 | 54,7 |
| KinyaBench v2 (870 items, 3 semillas) | 47,7 | 58,4 |
| Seis conjuntos publicos de kinyarwanda (3 semillas) | 56,1 | 61,6 |
| Belebele en ingles | no disponible | 96,4% |
| Belebele en frances | no disponible | 94,9% |

Comparaciones citadas en la model card: Kimi K3.1 Pro obtiene 63,0 y DeepSeek V4 Pro 61,9 en KinyaBench v2; el modelo supera a GPT-OSS-120B y AfriqueQwen 9B. En los seis conjuntos publicos, las mejoras por tarea son: +14 en problemas matematicos verbales, +11 en seguimiento de instrucciones, +3 a +4 en traduccion por direccion y -2 en clasificacion de temas (SIB-200).

## Requisitos de hardware

- VRAM para inferencia en BF16: los pesos ocupan 48 GiB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB, H200) o varias GPU en paralelo.
- GPU recomendadas: H100/H200 para entrenamiento y evaluacion (la reproduccion se ejecuta en una H200 en unos cinco minutos); A100 80GB para inferencia en produccion.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en BF16; seria necesario cuantizar a 4-8 bits, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (`AutoModelForCausalLM` con `torch_dtype="bfloat16"` y `device_map="auto"`) y vLLM, tal como indica la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KinyaBench v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vernacular Gemma 4 26B-A4B (kin) | 25,8B totales / ~4B activos | no disponible | 58,4 | Gemma | Hugging Face |
| Base google/gemma-4-26B-A4B-it | 25,8B totales / ~4B activos | no disponible | 47,7 | Gemma | Hugging Face |
| Kimi K3.1 Pro | no disponible | no disponible | 63,0 | no disponible | no disponible |
| DeepSeek V4 Pro | no disponible | no disponible | 61,9 | no disponible | no disponible |
| GPT-OSS-120B | 120B (segun nombre) | no disponible | inferior a 58,4 | no disponible | no disponible |
| AfriqueQwen 9B | 9B (segun nombre) | no disponible | inferior a 58,4 | no disponible | no disponible |

## Limitaciones y advertencias

- La calidad de escritura se evalua con un juez LLM (gpt-6.2-sol), lo que introduce dependencia del modelo evaluador y posible sesgo.
- Las banderas de seguridad segun las politicas de White Circle no mejoran respecto al modelo base.
- El modelo es solo de texto: no soporta vision, audio ni otras modalidades.
- La licencia Gemma Terms of Use impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- La clasificacion de temas (SIB-200) empeora 2 puntos respecto al modelo base.
- No se documenta la longitud de contexto soportada ni cuantizaciones oficiales, lo que complica el despliegue en hardware de consumo.
- El numero de descargas (29) y likes (0) indica un modelo muy reciente y poco validado por la comunidad; conviene realizar evaluaciones propias antes de adoptarlo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el entrenamiento con DPO sobre respuestas propias puede amplificar sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/cmutesa2/vernacular-gemma4-26b-a4b-kin
- Writeup del proyecto: https://vernacular.mcedric.dev
- Framework Halo (White Circle): https://github.com/whitecircle/halo
- Codigo de reproduccion (rama `work`, carpeta `competition/vernacular/`): https://github.com/Mutesa-Cedric/halo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
