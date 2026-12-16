# Georgethegreat56/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es una variante "abliterada" (sin censura) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Georgethegreat56 en Hugging Face. El objetivo declarado por el autor es eliminar los rechazos y las "lecciones de seguridad" del modelo base mediante tecnicas de proyeccion de direcciones de rechazo en el espacio de pesos, manteniendo una capacidad cercana al modelo original. La version actual es V3, que segun la model card combina tecnicas de abliteracion iterativa y "complementary abliteration blending" (mezcla de pesos de dos cirugias distintas: SVD y LEACE).

El modelo se distribuye en formatos MLX (libreria principal declarada), safetensors y GGUF, con un tamano de repositorio de 237,1 GB. El autor declara una perdida de 2,1 puntos porcentuales en MMLU respecto al modelo base (82,3 % frente a 84,5 %), y afirma que V3 elimina tanto rechazos duros como respuestas evasivas, manteniendo el modo thinking operativo.

Es relevante en el contexto de investigacion en seguridad de IA y red-teaming, ya que ofrece un punto de partida para estudiar comportamiento no filtrado de un modelo de 27B de parametros, aunque su uso en produccion exige cautela por la ausencia de garantias de seguridad y por la falta de datos verificables sobre el proceso de abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (model_type: qwen3, familia Qwen3.8) |
| Parametros totales | 27B (segun el nombre del modelo; no verificado por el recuento del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no especificadas), MLX, safetensors en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de la familia Qwen3. Sobre el se aplica un proceso de abliteracion que, segun la model card, identifica y proyecta fuera del espacio de pesos las "direcciones de rechazo". El autor describe tres iteraciones: V1 con una pasada SVD agresiva de 5 direcciones (que elimino rechazos duros pero costo 6 puntos de MMLU); V2 con mezcla complementaria de dos cirugias (SVD y LEACE, con proporciones 60/40) que recupero capacidad pero dejaba deflexiones suaves; y V3 con refinamiento iterativo y un corpus dirigido por categorias de deflexion, que segun el autor elimina tambien las respuestas evasivas.

No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el corpus concreto utilizado en la abliteracion. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal. La model card menciona que V3 es compatible con el modo thinking del modelo base y que las plantillas de chat de los GGUF incluyen un prefill que omite la cadena de razonamiento cuando el modo thinking esta desactivado.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen3.8-27B.
- Razonamiento y matematicas (capacidad inferida del modelo base; no hay benchmarks especificos publicados para esta variante salvo MMLU).
- Generacion de codigo: la model card reporta 20/20 en tareas de generacion de codigo con implementaciones funcionales.
- Modo thinking: activable mediante `enable_thinking` en la plantilla de chat; segun el autor funciona sin rechazos en ambos modos.
- Respuestas sin filtros de seguridad: el proposito declarado es responder a consultas restringidas con sustancia real en lugar de rechazos o advertencias.
- Soporte de tool calling y agentes: la model card incluye recomendaciones especificas para uso en harnesses agenticos (repetition_penalty 1,15, temperatura 0,1-0,3, gestion de contexto cada ~10 turnos), lo que sugiere compatibilidad con flujos multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo sirve como sujeto de estudio para evaluar como se comporta un modelo de 27B sin filtros de seguridad ante consultas adversarias, comparando con el modelo base para medir el efecto de la abliteracion en capacidades y sesgos.
- Evaluacion de tecnicas de abliteracion: investigadores que desarrollan metodos de proyeccion de direcciones de rechazo (SVD, LEACE, mezcla complementaria) pueden usar esta variante como referencia reproducible y comparar sus propios resultados con los datos de MMLU reportados.
- Generacion de codigo en entornos controlados: la model card reporta 20/20 en tareas de codigo; puede integrarse en pipelines internos de generacion de codigo donde no se requieran filtros de contenido, con temperatura 0 y repetition_penalty 1,15 para evitar bucles.
- Automatizacion agentica en sandbox: con las recomendaciones de la model card (repetition_penalty 1,15, temperatura 0,1-0,3, 1024-2048 tokens por turno, resumen de contexto cada ~10 turnos), el modelo puede usarse en harnesses de agentes de codigo o frameworks de pentesting dentro de entornos aislados.
- Analisis de robustez de sistemas de moderacion: equipos que construyen clasificadores de contenido pueden usar el modelo como generador de respuestas no filtradas para probar la cobertura de sus filtros.
- Docencia y formacion en etica de IA: como ejemplo practico de los riesgos de publicar variantes abliteradas de modelos abiertos y de la dificultad de eliminar comportamientos de seguridad sin degradar capacidades.

## Benchmarks y rendimiento

| Modelo | MMLU (lm-eval, 0-shot, n=5700) | Diferencia vs stock |
|---|---|---|
| Stock Qwen3.8-27B | 84,5 % | — |
| V1 | 81,4 % | -6,0 pp |
| V2 | 84,3 % | -0,3 pp |
| V3 (esta version) | 82,3 % | -2,1 pp |

Otros datos reportados por el autor en la model card: 20/20 en tareas de ciberseguridad/codigo (20 prompts), 7/8 en tareas avanzadas del mundo real (frente a 5/8 del modelo stock), y modo thinking operativo en V3 (no operativo en V1 y V2). No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repo no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el. Como referencia orientativa para un modelo de 27B en bfloat16, se requeririan del orden de 54 GB de VRAM solo para pesos, mas overhead de contexto; en cuantizacion de 4 bits, del orden de 15-18 GB. Estas cifras son estimaciones genericas y no estan confirmadas por la model card.
- GPU recomendadas: no especificadas por el autor. Para bfloat16 completo, GPUs de 80 GB (A100, H100) o configuraciones multi-GPU. Para cuantizaciones GGUF/MLX de 4-8 bits, GPUs consumer de 24 GB (RTX 4090, RTX 3090) o Apple Silicon con memoria unificada suficiente.
- Cabe en GPU consumer: probablemente en cuantizaciones bajas (4-8 bits), aunque no hay datos confirmados.
- Opciones de despliegue: llama.cpp (con `--jinja` para la plantilla de chat de los GGUF), Ollama, LM Studio, MLX (libreria principal declarada), transformers con `device_map="auto"`. No se menciona soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (stock) | 27B | no disponible | 84,5 % | apache-2.0 (segun este repo) | Hugging Face |
| Qwen3.8-27B-OBLITERATED V3 | 27B | no disponible | 82,3 % | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Otras variantes abliteradas de Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria (variantes abliteradas de otros modelos o modelos sin censura equivalentes). La comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Ausencia de filtros de seguridad: el proposito declarado es eliminar rechazos y advertencias, por lo que el modelo puede generar contenido danino, ilegal o peligroso. No debe desplegarse en aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no hay datos especificos para esta variante; se hereda el riesgo del modelo base, potencialmente agravado por la modificacion de pesos.
- Proceso de abliteracion no verificado: la model card describe la metodologia (SVD, LEACE, mezcla 60/40, refinamiento iterativo) pero no se publican scripts, datasets ni artefactos reproducibles. Los resultados de MMLU son autodeclarados por el autor.
- Reputacion y trazabilidad: el repositorio tiene 0 descargas y 0 likes, y la model card referencia una organizacion ("OBLITERATUS") distinta del autor del repo (Georgethegreat56), lo que anade incertidumbre sobre la procedencia y el mantenimiento.
- Licencia: apache-2.0, que permite uso comercial, pero el uso comercial de un modelo sin filtros de seguridad puede implicar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- Idiomas soportados: no disponibles, lo que impide garantizar un rendimiento multilingue fiable.
- Contexto: longitud de contexto no disponible; la model card recomienda resumir el historial cada ~10 turnos en uso agentico, lo que sugiere limitaciones practicas en conversaciones largas.
- Parametros no verificados: el recuento de parametros del repo no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- Configuracion de inferencia fragil: la model card insiste en temperatura 0, repetition_penalty 1,15 y ausencia de system prompt; desviarse de estos ajustes degrada la calidad o reintroduce rechazos, lo que complica la integracion en pipelines estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Georgethegreat56/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
