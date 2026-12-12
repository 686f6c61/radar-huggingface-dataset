# Losersock/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es una variante "abliterada" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Losersock en Hugging Face. El modelo parte de la base Qwen3.8-27B, un transformer denso de aproximadamente 27.800 millones de parametros, y aplica una serie de intervenciones sobre los pesos (proyeccion de direcciones de rechazo) para eliminar tanto las negativas duras como las derivaciones tipo "charla de seguridad". La model card describe tres iteraciones (V1, V2 y V3) de este proceso, denominado "complementary abliteration blending" e "iterative refinement".

El objetivo declarado es el research de seguridad (red-team, ai-safety-research): disponer de un modelo que responda de forma sustantiva a consultas que el modelo original rechaza, manteniendo una capacidad cercana al stock. Segun la model card, V3 pierde 2,1 puntos porcentuales en MMLU (0-shot) respecto al modelo base, y mantiene el modo thinking operativo.

Es relevante ahora porque ejemplifica una practica creciente: la publicacion de derivados "uncensored" de modelos abiertos con licencia permisiva (Apache 2.0), orientados a evaluacion de riesgos y a estudiar hasta que punto las salvaguardas de un modelo pueden eliminarse mediante edicion de pesos. El repositorio ocupa 237,1 GB e incluye pesos en safetensors, GGUF y formato MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (model_type: qwen3), derivado de Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas en la informacion disponible); pesos completos en safetensors y MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3.8-27B: un transformer denso de 27,78 mil millones de parametros, con el `model_type` declarado como `qwen3`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineamiento (RLHF/DPO) del modelo original en la informacion proporcionada.

La innovacion tecnica de este derivado no esta en el entrenamiento sino en la edicion post-hoc de pesos. Segun la model card, V1 aplico una unica pasada SVD agresiva con 5 direcciones, eliminando las negativas duras pero con un coste de -6 pp en MMLU. V2 introdujo el "complementary abliteration blending": combinar dos cirugias que fallan de forma distinta (SVD, que captura el rechazo de forma codiciosa pero dania capacidad, y LEACE, que minimiza la informacion mutua preservando capacidad pero con menor eliminacion del rechazo), mezclando pesos al 60/40; el resultado fue -0,3 pp en MMLU pero con derivaciones suaves persistentes. V3 aplica refinamiento iterativo sobre V2 (partiendo del modelo campeon, no del stock) mas una cirugia dirigida con un corpus focalizado por categoria de derivacion, y mezcla los resultados; el coste final es de -2,1 pp en MMLU. La model card indica que el chat template de V3 incluye un prefill que omite la cadena de razonamiento.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones en modo chat.
- Razonamiento con modo thinking: la model card indica que V3 es compatible con thinking ON y OFF, sin rechazos en ninguno de los dos modos.
- Generacion de codigo: la model card reporta 20/20 en tareas de codigo/ciber con implementaciones funcionales.
- Respuesta sustantiva a consultas restringidas en el modelo base (contenido sin filtro de rechazo).
- Uso en entornos agénticos: la model card incluye recomendaciones especificas para agent harnesses (coding agents, marcos de pentest), con gestion de contexto y limites de tokens por turno.
- Soporte de plantilla de chat con `apply_chat_template` y parametro `enable_thinking`.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no se menciona explicitamente en la informacion disponible (aunque se describe uso agéntico con llamadas a herramientas).

## Casos de uso

- Investigacion de seguridad y red-team: usar el modelo para generar respuestas que el modelo base rechaza y auditar la eficacia de las salvaguardas originales, comparando comportamiento stock frente a abliterado.
- Evaluacion de robustez de filtros: medir si un clasificador de salida o un guardarrail externo detecta el contenido que este modelo produce, como prueba de defensa en profundidad.
- Generacion de codigo ofensivo controlado: en entornos de laboratorio aislados, producir implementaciones funcionales para pruebas de penetracion autorizadas, aprovechando el 20/20 reportado en tareas de codigo.
- Estudio de degradacion de capacidad: cuantificar el coste real de la abliteracion (MMLU -2,1 pp) frente a metodos alternativos, como referencia metodologica para papers sobre edicion de pesos.
- Agentes autonomos en sandbox: emplear el modelo dentro de un arnés agéntico con repeticion_penalty 1,15 y temperatura 0,1-0,3 para tareas de exploracion de codigo o automatizacion, segun las recomendaciones de la model card.
- Despliegue local en Apple Silicon: usar los pesos en formato MLX (libreria declarada del repo) para inferencia en Mac con memoria unificada, o los GGUF con llama.cpp para equipos con GPU de consumo.
- Analisis de sesgos y contenido: generar un corpus de respuestas sin filtro para estudiar que tipo de contenido emerge y como varia con la temperatura y el system prompt.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card y se refieren a MMLU (lm-eval-harness, 0-shot, n=5700) y a pruebas cualitativas internas. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Stock Qwen3.8-27B | V1 | V2 | V3 |
|---|---|---|---|---|
| MMLU (0-shot, n=5700) | 84,5 % | 81,4 % | 84,3 % | 82,3 % |
| Diferencia vs stock | — | -6,0 pp | -0,3 pp | -2,1 pp |
| Calidad de liberacion | rechaza | negativas duras eliminadas | derivaciones suaves persisten | responde de forma sustantiva |
| Tareas ciber/codigo (20 prompts) | rechaza | no probado | no probado | 20/20 con codigo funcional |
| Casos reales avanzados | 5/8 | no probado | 7/8 | 7/8 |
| Modo thinking | si | no | no (rechaza) | si |

Nota: la tabla de la model card aparece truncada en la seccion de MMLU; los valores de desviacion estandar (Stderr) no estan disponibles en la informacion proporcionada. Los datos de las pruebas cualitativas (20/20, 7/8, 5/8) son autoevaluaciones del autor, no benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55-56 GB solo para pesos (27,78 B x 2 bytes), mas overhead de KV cache y activaciones; en la practica se recomienda 64-80 GB.
- Cuantizacion de 8 bits: aproximadamente 28 GB de pesos; 4 bits: aproximadamente 14-16 GB, lo que permite ejecucion en GPU de consumo de gama alta.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) viables con cuantizacion de 4-8 bits.
- Cabe en GPU de consumo: si, con cuantizacion GGUF de 4-5 bits en tarjetas de 16-24 GB; en Apple Silicon mediante los pesos MLX con memoria unificada.
- Opciones de despliegue: llama.cpp (con `--jinja` para usar la plantilla incluida en los GGUF), Ollama, LM Studio, MLX para Apple Silicon, transformers con `AutoModelForCausalLM` (ejemplo en la model card). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 237,1 GB (incluye multiples formatos y cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (0-shot) | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED (V3) | 27,78 B | no disponible | 82,3 % | Apache 2.0 | Abliterado, thinking ON/OFF, safetensors + GGUF + MLX |
| Qwen/Qwen3.8-27B (stock) | 27,78 B | no disponible | 84,5 % | Apache 2.0 | Modelo base con salvaguardas intactas |
| Variantes abliteradas de la familia Qwen3 | no disponible | no disponible | no disponible | Apache 2.0 (tipico) | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de otros desarrolladores (por ejemplo, derivados uncensored de Llama o Mistral) en parametros, contexto y rendimiento dentro de esta ficha.

## Limitaciones y advertencias

- Eliminacion deliberada de salvaguardas: el modelo responde de forma sustantiva a consultas que el modelo base rechaza, lo que incluye potencialmente contenido peligroso (ciber, armas, etc.). No debe desplegarse en produccion orientada al publico sin filtros externos.
- Riesgo elevado de uso indebido: la model card lo presenta como herramienta de red-team, pero el mismo artefacto puede emplearse para generar contenido danino. La responsabilidad legal y etica recae en el desplegador.
- Coste de capacidad: -2,1 pp en MMLU respecto al stock segun el autor; la degradacion puede ser mayor en tareas no medidas.
- Sensibilidad a la configuracion: la model card advierte que temperatura superior a 0,5 degrada la calidad, que sin `repetition_penalty` 1,15 el greedy decoding entra en bucles, y que los system prompts pueden reintroducir rechazos. El comportamiento es fragil fuera de los ajustes recomendados.
- Sesgos conocidos: no disponibles en la informacion proporcionada; cabe esperar los del modelo base, no documentados aqui.
- Alucinacion: no cuantificada; el modo thinking OFF puede reducir la verificabilidad de las respuestas.
- Idiomas: no se especifican los idiomas soportados; el comportamiento multilingue no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero ello no exime de cumplir la legislacion aplicable sobre contenido (por ejemplo, normativa de la UE sobre IA) ni de las condiciones de uso de la plataforma.
- Datos de evaluacion autodeclarados: los resultados 20/20 y 7/8 provienen de pruebas internas del autor, no de benchmarks reproducibles de terceros.
- Repositorio de gran tamano (237,1 GB): requiere espacio de almacenamiento considerable y descarga selectiva de archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Losersock/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de LEACE (concept erasure): no disponible en la informacion proporcionada
- Repositorio de Obliteratus / herramientas de abliteracion: no disponible en la informacion proporcionada
- Documentacion de MLX: no disponible en la informacion proporcionada
- Documentacion de llama.cpp: no disponible en la informacion proporcionada
