# ambitionmagician/drbrentallenjensen-woodwork

## Resumen
drbrentallenjensen-woodwork es un ajuste fino (fine-tune) especializado del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Dr. Brent Allen Jensen dentro de la linea "Deep Archives" de Radical Blueprinting Research. Resuelve un problema muy concreto: responder preguntas sobre carpinteria, ebanisteria y trabajo de la madera fundamentadas en la tradicion historica, empleando el lenguaje propio de los artesanos que escribieron los textos originales.

El modelo se entrenio sobre tres libros de dominio publico verificados, con un total de 168.000 palabras de literatura artesanal de epoca, procedentes de fuentes como Project Gutenberg. La propuesta es un especialista pequeno (1.543 millones de parametros en pesos completos) distribuido en formato GGUF Q4_K_M, con licencia Apache-2.0, pensado para ejecutarse en hardware modesto y consumirse desde herramientas como Ollama.

Su relevancia actual radica en el enfoque metodologico: el autor evalua el ajuste contra su modelo base con un examen sellado de 50 preguntas (ultimo 15% de cada libro excluido antes del entrenamiento), reportando una subida de precision de 0.176 a 0.271 y 39 victorias en 50 comparaciones cara a cara. Es un ejemplo de especializacion vertical sobre un modelo pequeno con trazabilidad de evaluacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); ajuste LoRA (q/v, r=8, alpha=16) fusionado y cuantizado a GGUF |
| Parametros totales | 1.543.714.304 (pesos completos, metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros, y aplica un ajuste fino LoRA sobre los modulos de proyeccion query y value, con rango 8 y alpha 16. El adaptador se fusiono con los pesos base y el resultado se cuantizo a GGUF en formato Q4_K_M (repo de 1.0 GB). El entrenamiento consistio en 263 actualizaciones sobre un corpus de 168.000 palabras procedentes de tres libros de dominio publico sobre ebanisteria, tipos de madera, herramientas manuales y metodo de taller.

La metodologia de evaluacion merece atencion: el ultimo 15% de cada libro fuente se aparto antes de iniciar el entrenamiento para construir un examen sellado de 50 preguntas, de modo que ninguna respuesta evaluada estuvo presente en los datos de entrenamiento. No se informa del uso de RLHF o DPO, ni de adaptacion al contexto largo, ni de tecnicas como decodificacion especulativa. El efecto observable del ajuste no es solo de dominio, sino tambien de estilo: segun el autor, la longitud media de respuesta cae de aproximadamente 690 a 106 caracteres frente al modelo base.

## Capacidades
- Generacion de texto en ingles orientada a consultas tecnicas de carpinteria, ebanisteria y trabajo de la madera.
- Respuestas concisas y directas, con estilo de manual de epoca (segun la documentacion del autor).
- Conocimiento especializado en juntas y ensambles de epoca, seleccion de maderas, uso de herramientas manuales y practica de taller.
- Capacidad de respuesta a preguntas cuantitativas (proporciones y cantidades), la categoria donde el autor reporta la mayor mejora (0.143 a 0.306).
- Modo conversacional (hereda `pipeline_tag: text-generation` y la naturaleza de instruct del modelo base).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de tool calling, uso de agentes, razonamiento multi-paso, vision, audio o modo de pensamiento no documentadas en la informacion disponible.
- Sin mas idiomas que el ingles documentados.

## Casos de uso
- Asistencia en taller para consultas de juntas historicas: el modelo responde directamente sobre tipos de ensamble de epoca (por ejemplo, ensambles de caja y espiga o de cola de milano) con vocabulario tecnico propio de los textos fuente, util en contextos de restauracion o artesania tradicional.
- Educacion y divulgacion de oficios: sirve como generador de explicaciones concisas de metodo tradicional de taller en articulos, fichas o materiales didacticos, aprovechando la reduccion de longitud de respuesta (~106 caracteres de media) que lo hace adecuado para formatos breves.
- Prototipado rapido de asistentes especializados en local: al ser un GGUF Q4_K_M de 1.0 GB, puede empaquetarse en aplicaciones de escritorio o entornos sin internet con Ollama, lo que permite crear un chatbot de nicho sin coste de API.
- Generacion de glosarios y fichas de referencia: el corpus de 168.000 palabras y la evaluacion con mejor rendimiento en cantidades lo hacen adecuado para extraer descripciones breves de herramientas y proporciones, siempre con revision humana.
- Investigacion sobre especializacion de modelos pequenos: su documentacion de entrenamiento y la metodologia de examen sellado lo convierten en un caso reproducible para estudiar los efectos de LoRA sobre dominio estrecho en modelos de 1.5B.
- Base para ampliacion de la linea "Deep Archives": el autor indica modelos hermanos (drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes) con la misma metodologia, por lo que woodwork puede servir como plantilla para crear especialistas equivalentes en otros dominios.
- Sugerencia de uso interno en pipelines de documentacion: como generador de notas de trabajo o resumenes de taller en ingles, integrado como modelo auxiliar en herramientas de productividad.

## Benchmarks y rendimiento
Unica evaluacion disponible: examen sellado de 50 preguntas apartadas (ultimo 15% de cada libro), segun la model card del autor.

| Metrica | Modelo base | Fine-tune | Comentario |
|---|---|---|---|
| Precision en el examen sellado (50 preguntas) | 0.176 | 0.271 | Mejora de +0.095 absolutos |
| Duels cara a cara contra el modelo base | — | 39 de 50 victorias | Comparacion directa del autor |
| Categoria de cantidades | 0.143 | 0.306 | Mayor mejora reportada por categoria |
| Longitud media de respuesta | ~690 caracteres | ~106 caracteres | Estilo mas directo tras el ajuste |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la evaluacion propia del autor y no son comparables con benchmarks publicos de terceros.

## Requisitos de hardware
- VRAM estimada para inferencia: el unico fichero publicado es GGUF Q4_K_M dentro de un repo de 1.0 GB, por lo que la inferencia requiere aproximadamente 1-1.2 GB de memoria (VRAM o RAM) considerando los pesos cuantizados y la ventana de contexto.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM es suficiente; el modelo esta claramente en el rango de consumer GPU. Tarjetas como RTX 3060, RTX 4090 o incluso integradas con acceso a memoria son adecuadas. No requiere A100 ni H100.
- Tambien cabe en CPU: el tamano de los pesos permite ejecucion en CPU con buen rendimiento mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama (el propio autor publica `ollama run ambitionmagician/drbrentallenjensen-woodwork`), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI requieren normalmente formatos safetensors, no disponibles publicamente. El tag `endpoints_compatible` sugiere soporte en endpoints del Hub.
- Latencia y throughput estimados: no disponibles; no se reportan medidas de tokens por segundo ni latencia en la documentacion.
- Longitud de contexto: no disponible, por lo que la memoria adicional por contexto no puede estimarse con precision.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-woodwork | 1.5B (LoRA sobre Qwen2.5-1.5B-Instruct) | No disponible | Precision 0.271 en examen propio de 50 preguntas; sin benchmarks publicos | Apache-2.0 | GGUF en Hugging Face y Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1.5B | No disponible en la informacion proporcionada | Precision 0.176 en el mismo examen propio | Apache-2.0 | Safetensors y GGUF en Hugging Face |
| drbrentallenjensen-chocolate / candy / old-recipes (linea Deep Archives) | Tamano no disponible | No disponible | Metodologia identica de examen sellado; resultados no disponibles en esta ficha | Apache-2.0 segun el autor | Listados por el autor como modelos hermanos |

No se dispone de datos para comparar con otros especialistas de dominio equivalente del mismo tamano, ni con modelos de referencia generalistas; no disponible.

## Limitaciones y advertencias
- Dominio muy acotado: entrenado unicamente con 168.000 palabras de tres libros en ingles; fuera de carpinteria tradicional el comportamiento esperado es el del modelo base, sin garantias.
- Idioma: solo ingles documentado; no hay soporte multilingue declarado.
- Contexto: no se ha publicado la longitud de contexto maxima; no se deben asumir ventanas largas como las del Qwen2.5 original.
- Riesgo de alucinacion: como todo modelo de 1.5B, puede inventar procedimientos o medidas, especialmente en preguntas cuantitativas, la categoria donde el propio autor evalua y obtiene la mejora mas notable pero con exactitud aun baja (0.306).
- Precaucion historica y de seguridad: el autor advierte explicitamente de que los metodos, materiales y suposiciones de epoca pueden no cumplir los estandares modernos de seguridad y que el contenido no constituye asesoramiento profesional actual.
- Precaucion de licencia: Apache-2.0 permite uso comercial y modificaciones, pero al tratarse de un derivado del modelo base conviene verificar las condiciones originales de Qwen/Qwen2.5-1.5B-Instruct.
- Metodologia de evaluacion limitada: el examen sellado consta solo de 50 preguntas generadas por el autor; no es un benchmark estandarizado y no permite comparaciones fiables con terceros.
- Aviso de contenido del repositorio: la model card incluye enlaces a una tienda (Gumroad) del autor; no afectan al uso del modelo pero deben tratarse como material promocional.
- Cuantizacion unica: solo Q4_K_M; no hay variantes de mayor precision para medir el efecto de la cuantizacion.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-woodwork
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Tienda del autor (kits Pro y biblioteca): https://drbrentallenjensen.gumroad.com
- Ejecucion con Ollama: `ollama run ambitionmagician/drbrentallenjensen-woodwork`
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
