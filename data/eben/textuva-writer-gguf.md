# Eben/textuva-writer-GGUF

## Resumen

Textuva writer es un ajuste fino (QLoRA) de Qwen/Qwen3.5-4B, publicado por el usuario Eben en Hugging Face bajo licencia Apache-2.0. Su proposito es muy concreto: redactar lecciones breves en ingles a partir de pasajes fuente que el modelo recibe en el prompt, citando la fuente de cada parrafo, tarea que desempena dentro de Textuva, una aplicacion de escritorio que convierte cualquier tema en un curso con lecciones, cuestionarios y tarjetas de repaso ejecutada localmente en el equipo del usuario. El modelo tiene 4.205.751.296 parametros y se distribuye en formato GGUF cuantizado Q4_K_M (2.741.249.088 bytes, unos 2,55 GiB) para su uso con llama.cpp.

El ajuste se realizo con QLoRA (rango 32, tasa de aprendizaje 2e-4, 1 epoca, 160 pasos) sobre un conjunto de 1.273 lecciones de entrenamiento y 70 de validacion generadas por un modelo abierto mayor, Qwen4-35B-A3B, a partir de pasajes de Wikipedia en ingles y de OpenStax Physics y Statistics. La relevancia practica radica en su enfoque de generacion anclada (grounded generation): el autor reporta una reduccion de afirmaciones no respaldadas por las fuentes del 14,5% al 7,9% respecto al modelo base, y un aumento del porcentaje de lecciones que superan todas las comprobaciones automaticas del 31% al 66%. Esta pensado exclusivamente para esa funcion de redaccion de lecciones y no para chat ni para responder de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B); detalles de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en el repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el ajuste se fusiono y convirtio desde el formato original del modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con QLoRA de Qwen3.5-4B, un transformer decoder-only de 4.205.751.296 parametros. El proceso de creacion incluyo el entrenamiento LoRA con rango 32, tasa de aprendizaje 2e-4, una epoca y 160 pasos, seguido de la fusion de los adaptadores con los pesos base, la conversion a GGUF y la cuantizacion a Q4_K_M. La model card no describe innovaciones arquitectonicas propias respecto al modelo base; la contribucion se centra en el ajuste al formato de lecciones citadas.

Los datos de entrenamiento consisten en 1.273 lecciones de entrenamiento y 70 de validacion redactadas por Qwen4-35B-A3B (Apache-2.0) a partir de pasajes fuente, con un paso posterior de eliminacion de las frases que ese modelo mayor consideraba no respaldadas. Cada ejemplo contiene los pasajes fuente y la leccion derivada de ellos. Las fuentes son la Wikipedia en ingles (CC BY-SA 4.0, todos los pasajes salvo 23 de las 11.466 ocurrencias de los entrenamientos) y 23 pasajes de OpenStax Physics y Statistics (CC BY 4.0) repartidos en 10 de las 1.273 lecciones. Los articulos usados en las lecciones de evaluacion se excluyeron del entrenamiento. No se menciona RLHF ni DPO.

## Capacidades

- Redaccion de lecciones breves en ingles a partir de pasajes fuente proporcionados en el prompt, con cita de fuente por parrafo.
- Generacion de cuestionarios y tarjetas de repaso asociados a cada leccion.
- Generacion anclada: el modelo trabaja sobre el texto suministrado y no desde memoria parametrica.
- Pensamiento desactivado por defecto en la evaluacion publicada (temperatura 0.2, prompt v4c6, sin modo de pensamiento).
- Solo texto: no incluye capacidades de vision ni archivos de imagen.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es el uso previsto).
- Multilingue: no; entrenado y evaluado solo en ingles.

## Casos de uso

- Redaccion de cursos en la aplicacion Textuva: el modelo recibe pasajes de Wikipedia o de libros de texto y produce lecciones estructuradas con citas, procesables en local con llama.cpp (llama-server).
- Generation de material didactico anclado a fuentes: universidades o plataformas que quieran convertir articulos concretos en lecciones sin riesgo de que el modelo invente contenido fuera de la fuente, gracias al formato de citas por parrafo.
- Creacion de tarjetas de repaso y preguntas de evaluacion: a partir de los mismos pasajes, el modelo genera cuestionarios y flashcards listos para importar en sistemas de repaso espaciado, con un coste de ~25 segundos por leccion en una RTX 3060 Ti.
- Prototipos de estudio asistido en local: desarrolladores que quieran incorporar un asistente de lectura que solo parafrasea y cita el material que aporta el usuario, sin llamadas a API externas.
- Extraccion y adaptacion de contenido de Wikipedia en ingles: adaptaciones de articulos con atribucion CC BY-SA 4.0, utiles para proyectos educativos que necesitan cumplir con la licencia de la fuente.
- Evaluacion de tecnicas de grounded generation: el propio autor publica metricas de soporte de afirmaciones, lo que convierte al modelo en una referencia practica para comparar estrategias de ajuste contra alucinacion en un modelo de 4 mil millones de parametros.
- Generacion de resumenes proposicionales con cita: en flujos donde cada afirmacion debe tener trazabilidad a un pasaje, el modelo puede emitir enunciados citados para alimentar indices o sistemas de recuperacion.

## Benchmarks y rendimiento

| Prueba (prompt v4c6, temperatura 0.2, sin modo de pensamiento) | Qwen3.5-4B base | Textuva writer |
|---|---|---|
| 600 lecciones: enunciados marcados como no respaldados por el modelo de 35B | 14,5% | 7,9% |
| 600 lecciones: superan todas las comprobaciones automaticas | 31% | 66% |
| 600 lecciones: copiadas casi literalmente | 59% | 57% |
| 12 lecciones revisadas a mano: enunciados erroneos | no revisado | 6 de 381 (1,6%) |

Nota: no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son las unicas metricas reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo QQ4_K_M ocupa 2.741.249.088 bytes (unos 2,55 GiB); con la cache KV y el grafo de computo, cabe holgadamente en GPU de 8 GB.
- GPU recomendadas: el autor reporta funcionamiento en una RTX 3060 Ti de 8 GB con llama-server (llama.cpp). Para mayor velocidad caben A100, H100 o RTX 4090; no hay datos de rendimiento en esas tarjetas.
- Compatible con GPU de consumo: si, cualquier GPU con 6-8 GB o mas de VRAM; tambien es viable en CPU con llama.cpp, aunque el autor solo publica el tiempo en GPU.
- Opciones de despliegue: llama.cpp (instruccion explicita con llama-server). No se mencionan vLLM, Ollama, TGI ni otros.
- Latencia y throughput: aproximadamente 25 segundos por leccion completa (con cuestionario y tarjetas de repaso) en una RTX 3060 Ti de 8 GB. No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Eben/textuva-writer-GGUF | 4.205.751.296 | no disponible | Apache-2.0 | GGUF Q4_K_M | Ajuste QLoRA para lecciones ancladas y citadas; solo ingles |
| Qwen/Qwen3.5-4B (base) | disponible en el Hub | no disponible en esta informacion | Apache-2.0 | pesos originales | Referencia de la comparativa: 14,5% de enunciados no respaldados vs 7,9% del ajustado |
| Qwen4-35B-A3B | modelo MoE de 35B (activos no disponibles) | no disponible | Apache-2.0 | pesos originales | Usado por el autor para redactar y filtrar datos; no apto para los mismos equipos de 8 GB |
| Otros modelos comparables de 4B orientados a grounded generation | no disponible | no disponible | no disponible | no disponible | No hay alternativas directas identificadas en la informacion proporcionada |

## Limitaciones y advertencias

- Comete errores: en la revision manual, 6 de 381 afirmaciones fueron incorrectas; todas estaban en cuestionarios, tarjetas de repaso y resumenes, ninguna en los 237 enunciados de parrafo de las lecciones. En una prueba anterior el lector paso por alto 1 de cada 5 errores, por lo que la tasa real probable es cercana al 2%.
- Las comprobaciones automaticas son ruidosas: el modelo de 35B que actua como juez tambien marca frases correctas.
- 30 de las 600 lecciones evaluadas contienen un numero que no aparece en sus fuentes.
- Copia en exceso: solo en torno al 15% del texto explica en lugar de afirmar.
- Solo ingles: entrenado y evaluado exclusivamente en esta lengua; no hay soporte multilingue declarado.
- Solo texto: no se incluye ningun archivo de imagen ni capacidad de vision.
- No esta destinado a chat, a responder de memoria ni a ofrece asesoramiento; su uso fuera del rol de redaccion de lecciones anclada no esta garantizado ni medido.
- Licencia: Apache-2.0, igual que el modelo base, con NOTICE y LICENSE incluidos. No obstante, las lecciones que genere a partir de Wikipedia son adaptaciones de texto con licencia CC BY-SA 4.0 y deben compartirse con la misma licencia y atribucion a los articulos fuente.
- Distribucion temprana: 3 descargas y ningun like en el momento de la consulta; unica cuantizacion disponible (Q4_K_M) y sin datos de contexto maximo publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Eben/textuva-writer-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Aplicacion Textuva: https://textuva.app
- Wikipedia en ingles (fuente de datos, CC BY-SA 4.0): no se proporciona enlace directo en la model card
- OpenStax Physics y Statistics (fuente de datos, CC BY 4.0): no se proporciona enlace directo en la model card
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
