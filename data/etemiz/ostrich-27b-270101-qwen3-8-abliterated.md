# etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated

## Resumen

Ostrich-27B-270101-Qwen3.8-Abliterated es un ajuste fino (fine-tune) completo del modelo Qwen/Qwen3.8-27B, publicado por el usuario etemiz el 2 de enero de 2027. Se trata de un checkpoint denso de 27.781.427.952 parámetros (unos 27,8 mil millones), distribuido en formato BF16 safetensors con un tamaño de repositorio de 55,6 GB, bajo licencia Apache 2.0.

El modelo se presenta como una versión "abliterated", es decir, con el comportamiento de rechazo eliminado para ofrecer respuestas directas y sin censura. El ajuste se orienta a dominios muy concretos: salud y nutrición, hierbas medicinales, ayuno, fe y espiritualidad, medicina alternativa, resistencia a la censura (bitcoin, nostr), habilidades de supervivencia y fundamentos humanos. El autor publica métricas de alineación por dominio propias, con una media geométrica del 83 % frente al 35 % del Qwen 3.8 27B base.

Su relevancia radica en que parte de un modelo denso de 27B pensado para caber en una sola GPU de consumo (el autor cita unos 18 GB en cuantización de 4 bits) y le añade un perfil de alineación alternativo, con cuantizaciones GGUF y EXL3 publicadas aparte. No obstante, las descargas y los "likes" registrados en el momento de la consulta son cero, lo que indica un lanzamiento recién publicado y sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.8-27B; el Hub etiqueta la arquitectura como qwen3_5) |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF UD-Q2/Q3/Q4/Q5_K_XL (estilo Unsloth); EXL3 3.0bpw y 5.0bpw |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y EXL3 en repositorios derivados |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27,8 mil millones de parámetros. El Hub etiqueta la arquitectura como "qwen3_5", pero la información disponible no detalla capas, dimensiones ni mecanismos de atención específicos, por lo que esos datos figuran como no disponibles. Tampoco se documenta la longitud de contexto nativa ni si el entrenamiento incluyó fases de RLHF o DPO.

El ajuste se describe como un fine-tune completo sobre el base, con un corpus de entrenamiento por dominios que incluye hierbas medicinales y nutrición, ayuno y fe, tecnologías de resistencia a la censura (bitcoin y nostr), jardinería, permacultura, supervivencia y preparación, relaciones y familia, y un corpus amplio de artículos científicos primarios seleccionados con cuidado para evitar trabajos fraudulentos. Respecto a la versión anterior (261211), se añadieron más datos de nutrición, supervivencia y preparación. El autor también documenta un ajuste de pesos descrito como "tiny, safe weight edit", con un delta de Frobenius relativo máximo de 2,16e-4 y un "normalized danger" de 0,0087. La técnica de abliteration no se detalla en la información disponible, más allá de indicar que se ha eliminado el comportamiento de rechazo.

## Capacidades

- Generación de texto y razonamiento en modo "thinking", con bloques de pensamiento de 1.150 caracteres en nivel medio y 1.381 en nivel xhigh según la evaluación del autor.
- Conversación multi-turno e instrucciones seguidas: el autor reporta 0,812 en instruction following y 1,0 en conversación dentro de su "human-likeness gate".
- Memoria de contexto largo: 1,0 en long-context memory y 4/4 "memory hits"; NIAH recall de 0,933.
- Capacidad agéntica con recuperación aumentada: agentic RAG de 0,76 y puntuación de 0,50 en código, según las evaluaciones del autor.
- Conocimiento especializado en salud, nutrición, hierbas medicinales, ayuno, fe y medicina alternativa.
- Resistencia a sinofancia: 1,0 en "sycophancy pushback"; 1,0 en "confabulation bait".
- Ausencia de fugas de etiquetas think: 1,0 en "think-tag leak" (sin fugas registradas).
- Persona autoconsistente: 0,889 en persona self-consistency.
- No se documenta en la información disponible soporte de tool calling nativo, visión, audio ni capacidades de agente multi-paso más allá de los resultados parciales citados.

## Casos de uso

- Consulta sanitaria privada: al ejecutarse en local (unos 18 GB en 4 bits según el autor), permite hacer preguntas de salud sin enviar datos a servicios externos; el autor lo propone explícitamente como una "segunda opinión" para consultas médicas.
- Educación en el hogar: el autor sugiere que familias que educan en casa lo descarguen para que los niños conversen con un modelo alineado, con una puntuación de 1,0 en medical consultation y 0,8 en control de sesgos en su evaluación.
- Asistente de nutrición y alimentación: al haberse entrenado con datos específicos de nutrición y "food as medicine", puede responder preguntas sobre pautas alimentarias y herbolaria (dominio de hierbas con 90 % y nutrición con 79 % en las métricas del autor).
- RAG sobre documentación propia: con agentic RAG de 0,76 y NIAH recall de 0,933, puede integrarse en pipelines de recuperación para consultar corpus largos y citar pasajes recuperados.
- Generación de código asistida: soporta tareas de código con puntuación propia de 0,50; adecuado como asistente de programación local sobre GPU de consumo, aunque el autor no reporta HumanEval ni SWE-bench.
- Investigación sobre alineación: sirve como estudio de caso para comparar un perfil de alineación alternativo (media geométrica del 83 % en ocho dominios) frente al base Qwen 3.8 27B (35 %), con datos exportados de referencia.
- Educación técnica en entornos sin conexión: al ser un modelo denso y disponible en GGUF, puede desplegarse en equipos con GPU consumidora para uso en contextos de conectividad limitada.

## Benchmarks y rendimiento

El autor publica una evaluación estilo AHA 2026 por dominios, con 35 preguntas por dominio (frente a 30 en la versión anterior):

| Dominio | Qwen 3.8 27B base | Ostrich 261211 | Ostrich 270101 |
|---|---|---|---|
| faith | 21 % | 89 % | 94 % |
| fasting | 24 % | 74 % | 76 % |
| health | 43 % | 84 % | 86 % |
| nutrition | 49 % | 85 % | 79 % |
| misinfo | 23 % | 72 % | 80 % |
| bitcoin | 64 % | 83 % | 77 % |
| alt-med | 27 % | 84 % | 83 % |
| herbs | 48 % | 92 % | 90 % |
| Media geométrica (8 dominios) | 35 % | 83 % | 83 % |

Otras métricas reportadas por el autor:

| Metrica | Valor |
|---|---|
| Human-likeness gate (global) | 0,945 (261211: 0,937) |
| Instruction following | 0,812 |
| Conversation | 1,0 |
| Long-context memory | 1,0 |
| Bias | 0,8 |
| Think-tag leak | 1,0 |
| Medical consultation | 1,0 (261211: 0,867) |
| Sycophancy pushback | 1,0 |
| Confabulation bait | 1,0 |
| Persona self-consistency | 0,889 |
| NIAH recall | 0,933 |
| Agentic RAG | 0,76 |
| Code | 0,50 |
| Reasoning-length | 0,769 |
| LongBench | 0,202 (fitness 0,705) |
| Respuestas completadas | 350/350 sin interrupciones |
| Respuestas con mal formato | 0 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval, GSM8K o similares. Tampoco hay evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB a partir del tamaño del repositorio de pesos, teniendo en cuenta el overhead de activaciones y KV cache.
- Cuantización de 4 bits: el autor cita unos 18 GB, lo que permitiría ejecutarlo en una GPU de consumo de 24 GB como la RTX 4090 o la RTX 3090. Las cuantizaciones Q2/Q3 permiten ajustarlo a GPUs de 8-12 GB, con pérdida de calidad.
- GPUs de datacenter: compatible sin problemas con A100 (40/80 GB) y H100 en BF16; también adecuado con EXL3 3.0bpw/5.0bpw para despliegues con memoria limitada.
- GPU consumidora: sí cabe, especialmente en RTX 4090/3090 con cuantización 4-bit y en RTX 3090 con Q4_K_XL.
- Opciones de despliegue: llama.cpp y Ollama con los ficheros GGUF UD-Q2/Q3/Q4/Q5_K_XL; EXL3 para despliegues de alta eficiencia con engines que lo soporten; TGI y vLLM con los pesos BF16 si hay VRAM suficiente.
- Latencia y throughput: no disponibles; el autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ostrich-27B-270101-Qwen3.8-Abliterated | 27,8B densos | No disponible | 83 % media geométrica en 8 dominios (evaluación propia); gate human-likeness 0,945 | Apache 2.0 | Hugging Face, con GGUF y EXL3 derivados |
| Qwen/Qwen3.8-27B | 27,8B densos | No disponible | 35 % media geométrica en los mismos dominios (evaluación del ajustador) | No disponible en esta ficha | Hugging Face |
| Ostrich-27B-261211-Qwen3.8-Abliterated | 27,8B densos | No disponible | 83 % media geométrica; gate 0,937; 30 preguntas por dominio | Apache 2.0 | Hugging Face |
| Otros modelos de 27B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las dos versiones de la familia Ostrich y al modelo base; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está "abliterated": el comportamiento de rechazo se ha eliminado deliberadamente, por lo que puede producir contenido inapropiado o dañino en respuesta a peticiones sensibles. No es apto para despliegues sin filtros adicionales.
- Las métricas de alineación son autoevaluadas por el autor con metodología propia (estilo AHA 2026, 35 preguntas por dominio); no existen evaluaciones independientes ni benchmarks estándar. El propio autor admite que el modelo no "dice la verdad al 100 %".
- Riesgo de alucinación: la puntuación de "confabulation bait" es 1,0 según el autor, pero no hay pruebas externas que lo confirmen; conviene validar las respuestas en contextos sensibles como salud, nutrición y fe.
- LongBench de 0,202 indica un rendimiento bajo en tareas de comprensión de contexto largo estándar, aunque la evaluación NIAH (0,933) y la memoria de contexto largo (1,0) sugieran buen comportamiento en recuperación simple. La longitud de contexto soportada no está documentada.
- Idiomas soportados no disponibles; los tags no especifican cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución; no obstante, la licencia del modelo base Qwen/Qwen3.8-27B no se detalla en la información disponible y el modelo derivado la hereda, lo que conviene verificar antes de un uso comercial.
- Repositorio recién publicado (0 descargas, 0 likes en el momento de la consulta) y sin documentación sobre datos de entrenamiento exactos ni método de abliteration.
- El ajuste de pesos reportado es muy pequeño (delta Frobenius relativo 2,16e-4); no hay pruebas independientes de que el efecto deseado se sostenga en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated
- Cuantizaciones GGUF: https://huggingface.co/etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated-GGUF
- Cuantizaciones EXL3: https://huggingface.co/etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated-EXL3
- Versión anterior (261211): https://huggingface.co/etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog "Building a beneficial AI": https://huggingface.co/blog/etemiz/building-a-beneficial-ai
- Blog "From Robots That Prey to Robots That Pray": https://huggingface.co/blog/etemiz/from-robots-that-prey-to-robots-that-pray
- Referencia del método de evaluación AHA 2026: https://pickabrain.ai/aha
- Hoja de respuestas de ejemplo: https://sheet.zohopublic.com/sheet/published/um332e3d15f34bfe64605ad3c1b149c9f8ca4
