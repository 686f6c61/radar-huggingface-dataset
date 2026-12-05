# felhen-ai/saracura-ptbr-4b

## Resumen

Saracura PT-BR 4B es un modelo de decisión en portugués de Brasil desarrollado por felhen-ai, construido siguiendo la receta de Kev (adaptador LoRA más cabeza de puntero) sobre el modelo base Qwen/Qwen3.5-4B-Base. A diferencia de un modelo generativo convencional, no produce texto: en una sola pasada responde preguntas tipadas sobre un texto de entrada, concretamente tres formatos de decisión: elección entre N opciones (choice), sí/no con probabilidad (noul) y puntuación ordinal (score). Está pensado para tareas de clasificación y enrutamiento donde se necesita una respuesta estructurada y rápida, no una generación libre.

El modelo se inicializa desde el checkpoint publicado jaredpalmer/kev-4b y se ajusta con decisiones en portugués, lo que según el autor no degrada su rendimiento en inglés: mantiene 37,96 en el Decision Index, prácticamente idéntico al checkpoint de partida (37,95). Es el hermano mayor de felhen-ai/saracura-ptbr-v0 (322M), con mayor precisión y mejor transferencia a tareas no vistas, a cambio de requerir una GPU.

Su relevancia actual radica en que ofrece una alternativa abierta (Apache 2.0) para clasificación y triaje en portugués con ventana de contexto de hasta 2.048 tokens, con un servidor compatible con la API System One de TypeSafe y resultados medidos en benchmarks propios y evaluaciones humanas sobre datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B-Base) con adaptador LoRA y cabeza de puntero para decisiones tipadas |
| Parametros totales | 4B (modelo base); el adaptador LoRA se distribuye como PEFT sobre el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (repo en safetensors/PEFT; el autor menciona inferencia en bf16) |
| Idiomas soportados | Portugués de Brasil (pt-BR); conserva capacidades en inglés según Decision Index |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer decoder-only de 4.000 millones de parámetros, y le añade un adaptador LoRA junto con una cabeza de puntero que transforma la representación del texto de entrada en decisiones tipadas. No genera tokens de salida: la cabeza produce directamente la distribución sobre las opciones (choice), la probabilidad de sí/no (noul) o un valor en escala ordinal (score). La receta proviene de Kev (jaredpalmer/kev), y el adaptador se inicializa desde el checkpoint jaredpalmer/kev-4b antes del ajuste con decisiones en portugués.

El entrenamiento se realizó con estado de hasta 2.048 tokens. El autor advierte que la herramienta kev.benchmark usa 384 tokens por defecto y rechaza elementos mayores, por lo que para reproducir los resultados hay que evaluar con training_context(2048) mediante el script kev_bench_long.py del repositorio del Saracura. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; los datasets citados son felhen-ai/ptbr-typed-decisions-bench y telepatia-ai/typed-decisions-pt-es.

## Capacidades

- Decisión de elección única entre N opciones (choice) sobre un texto de entrada, en una sola pasada.
- Decisión binaria sí/no con probabilidad asociada (noul).
- Puntuación en escala ordinal (score).
- Clasificación de textos largos hasta 2.048 tokens.
- Transferencia a tareas no vistas: en el FAQ del Banco Central alcanza 96,8% frente al 61,1% del modelo v0.1.
- Capacidades multilingües: entrenado en portugués de Brasil, conserva rendimiento en inglés (Decision Index 37,96).
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso; su salida es exclusivamente la decisión tipada solicitada.
- Servido mediante API compatible con System One de TypeSafe, con caché de prefijo para varias preguntas sobre el mismo estado.

## Casos de uso

- Triaje de correo electrónico: clasificar el tipo de mensaje (cliente, cobro, administrativo, notificación), determinar si exige acción y estimar urgencia. En la evaluación humana del autor, sin ajuste alcanza 62,0% en tipo, 74,5% en exigencia de acción y 68,5% en urgencia; una ronda de ajuste con datos propios eleva estas cifras a 91,0%, 93,5% y 89,5%.
- Clasificación temática de proposiciones legislativas: elegir entre 24 temas de la Cámara con 61,0% de exactitud balanceada, útil para enrutamiento documental en entornos parlamentarios.
- Verificación de hechos: determinar la veracidad de una afirmación (FACTCK.BR, 3 clases) con 48,3% de exactitud balanceada, como filtro previo en pipelines de fact-checking.
- Respuesta de preguntas sobre pasajes: decidir si un fragmento responde a una pregunta (FaQuAD, 93,8%), para seleccionar contexto en sistemas de búsqueda y RAG.
- Clasificación de jurisprudencia: asignar el área de derecho de resoluciones del TCU entre 10 categorías (76,0%), para organización de archivos judiciales.
- Moderación de comentarios: detectar comentarios ofensivos (67,9%) e identificar el objetivo de la ofensa (69,7%) en plataformas sociales.
- Categorización de resúmenes científicos: asignar la gran área de un resumen SciELO entre 8 opciones (95,1%), para indexación automática de publicaciones.
- Selección de respuestas en FAQ: elegir el inicio correcto de la respuesta entre 4 fragmentos (96,8% en el FAQ del Banco Central), para asistentes de atención al ciudadano.

## Benchmarks y rendimiento

Exactitud balanceada (media del acierto por clase) en el benchmark PT-BR v1, split de test, con orden de opciones aleatorizado por elemento:

| Tarea | Opciones | TF-IDF + regresión logística | Saracura PT-BR v0.1 (322M) | Saracura PT-BR 4B |
|---|---:|---:|---:|---:|
| Tema de proposición de la Cámara | 24 | 59,7% | 59,2% | 61,0% |
| Veracidad de alegación (FACTCK.BR) | 3 | 43,2% | 44,8% | 48,3% |
| El fragmento responde a la pregunta (FaQuAD) | sí/no | 56,5% | 89,9% | 93,8% |
| Área de jurisprudencia del TCU | 10 | 74,5% | 68,8% | 76,0% |
| Objetivo de la ofensa (OLID-BR) | 3 | 59,9% | 63,5% | 69,7% |
| Comentario ofensivo (OLID-BR) | sí/no | 60,5% | 61,9% | 67,9% |
| Gran área de resumen científico (SciELO) | 8 | 93,5% | 91,2% | 95,1% |
| Media | | 64,0% | 68,5% | 73,1% |

Otras mediciones reportadas:

| Evaluación | Resultado |
|---|---|
| FAQ del Banco Central (4 fragmentos, 373 preguntas, fuera de entrenamiento) | 96,8% (v0.1: 61,1%; baseline de solapamiento de palabras: 71,0%) |
| Anuncios de marketplace (12 segmentos, datos internos) | 87,2% (v0.1: 86,8%) |
| Decision Index 0.3 (inglés, 37 benchmarks) | 37,96 (checkpoint de partida kev-4b: 37,95) |
| Eikos-4B (modelo de decisión abierto, MIT) en el benchmark PT-BR v1 | 60,7% de media |
| Laya multilingüe en el benchmark PT-BR v1 | 39,2% |
| Qwen/Qwen3.8-27B en la versión anterior del benchmark | ~66% |

Evaluación humana sobre 200 correos reales (sin ajuste): tipo 62,0% (57,2% balanceada), exige acción 74,5% (72,0%), urgencia 68,5% (51,5%). Con ajuste privado sobre 485 correos adicionales: 91,0% (84,6%), 93,5% (93,6%) y 89,5% (89,1%). El autor advierte que Eikos no vio estas fuentes en entrenamiento, mientras que los Saracura sí vieron el split de entrenamiento de las mismas; la comparación justa de Eikos es con modelos sin ajuste.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un modelo de 4B en bf16, se sitúa en torno a 8 GB de pesos más overhead de inferencia, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: el autor reporta latencias en una RTX 5090; por tamaño, una GPU de 16 GB o superior es suficiente en bf16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 5090 y GPUs con 16 GB o más; el autor solo confirma RTX 5090.
- Opciones de despliegue: servidor propio de Kev (python -m kev.serve) con API compatible con System One; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 100-170 ms por decisión en llamadas individuales en RTX 5090 en bf16 con textos largos, sin kernels optimizados; el servidor de Kev cachea el prefijo para varias preguntas sobre el mismo estado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark PT-BR v1 (media) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Saracura PT-BR 4B | 4B | 2.048 | 73,1% | Apache 2.0 | Hugging Face (PEFT) |
| Saracura PT-BR v0.1 | 322M | no disponible | 68,5% | no disponible | Hugging Face |
| Eikos-4B | 4B | no disponible | 60,7% | MIT | Hugging Face |
| TF-IDF + regresión logística | — | — | 64,0% | — | baseline |

El autor señala que Eikos no vio las fuentes del benchmark en entrenamiento, mientras que los Saracura sí vieron el split de entrenamiento, por lo que la comparación directa favorece a estos últimos; la referencia justa para Eikos son modelos sin ajuste, como Laya multilingüe (39,2%).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso; solo devuelve decisiones tipadas.
- Contexto limitado a 2.048 tokens; la herramienta kev.benchmark por defecto usa 384 y rechaza elementos mayores, lo que puede producir resultados no comparables si no se configura training_context(2048).
- Riesgo de alucinación en el sentido de asignar una etiqueta incorrecta con alta confianza; las exactitudes en tareas difíciles son moderadas (48,3% en veracidad de FACTCK.BR, 61,0% en temas legislativos).
- El rendimiento sin ajuste en dominios específicos es limitado: en triaje de correo real, 62,0% en tipo y 51,5% balanceado en urgencia; el autor recomienda una ronda de ajuste con datos propios para alcanzar cifras de producción.
- Sesgos no documentados en la información disponible; al entrenarse con datos de portugués de Brasil, su comportamiento en otros registros o variantes del idioma no está caracterizado.
- Licencia Apache 2.0, que permite uso comercial; no obstante, el autor no publica la edición ajustada con correos privados por contener datos de terceros, lo que limita la reproducibilidad de esos resultados.
- La comparación con Eikos-4B no es equitativa por diferencia en exposición a las fuentes del benchmark; conviene interpretar las cifras con cautela.
- El número del Decision Index está autoavaluado y pendiente de revisión por los mantenedores, que ejecutan además la parte privada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felhen-ai/saracura-ptbr-4b
- Modelo hermano v0.1: https://huggingface.co/felhen-ai/saracura-ptbr-v0
- Repositorio de Kev: https://github.com/jaredpalmer/kev
- Checkpoint de partida: https://huggingface.co/jaredpalmer/kev-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Dataset del benchmark PT-BR: https://huggingface.co/datasets/felhen-ai/ptbr-typed-decisions-bench
- Dataset de decisiones tipadas PT-ES: https://huggingface.co/datasets/telepatia-ai/typed-decisions-pt-es
- Decision Index (space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Resultados del Decision Index: https://huggingface.co/datasets/felhen-ai/decision-index-results
- Pull request de sumisión al Decision Index: https://github.com/apolinario/decision-index/pull/75
- Modelo comparable Eikos-4B: https://huggingface.co/caiovicentino1/Eikos-4B
