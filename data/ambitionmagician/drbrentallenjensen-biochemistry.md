# ambitionmagician/drbrentallenjensen-biochemistry

## Resumen

Biochemistry Specialist (Demo) es un modelo de lenguaje especializado en bioquímica, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-biochemistry`. Se construye a partir de SmolLM3-3B de Hugging Face, al que se le ha fusionado (merge) un adaptador especializado en bioquímica y después se ha cuantizado a GGUF Q4_K_M. El objetivo declarado es ofrecer un asistente de estudio offline sobre moléculas de la vida, metabolismo y enzimas, ejecutable en hardware de consumo sin depender de la nube ni de cuentas de usuario.

El modelo tiene 3.075.098.624 parámetros en los metadatos del Hub y ocupa aproximadamente 1,9 GB en el repositorio, lo que lo hace apto para portátiles y equipos de gama media. Su relevancia radica en que es un ejemplo de especialización mediante adaptadores fusionados sobre un modelo base pequeño y abierto, distribuido en un formato directamente ejecutable con Ollama y llama.cpp.

La ficha se basa exclusivamente en los datos públicos del repositorio de Hugging Face y la model card; no se dispone de información sobre arquitectura interna detallada, datos de entrenamiento del adaptador ni benchmarks externos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del modelo base SmolLM3-3B; la model card no detalla capas ni atención) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card no la especifica) |
| Tipos de cuantizacion | GGUF Q4_K_M (única variante publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Libreria | gguf |
| Pipeline | text-generation |
| Tarea / etiqueta | Specialist: biochemistry, conversational |
| Tamano del repositorio | 1,9 GB |
| Descargas / likes | 142 / 0 |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

La arquitectura concreta no está documentada en la model card. El modelo se describe como SmolLM3-3B con un adaptador especializado en bioquímica fusionado y cuantizado posteriormente a GGUF Q4_K_M. No se detallan el número de capas, el tipo de atención, la función de activación ni la longitud de contexto nativa del base. SmolLM3-3B es un modelo de la familia SmolLM3 de Hugging Face, pero los datos de arquitectura de esa familia no se han trasladado a esta ficha porque provienen de conocimiento externo y no de la información proporcionada.

Sobre el entrenamiento, la model card indica únicamente que se ha fusionado un adaptador de bioquímica sobre el base y que se ha cuantizado a Q4_K_M. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. El autor menciona una "sealed exam receipt" con una mejora de +0,7282 en F1 por conjunto de tokens (mean token-set F1) sobre el modelo base en su examen retenido de bioquímica, con ejercicios plantilla en distribución; el propio autor advierte que esta métrica es de entrenamiento/demostración y no una garantía de campo.

## Capacidades

- Generación de texto conversacional en inglés, con foco en temas de bioquímica, metabolismo y enzimas.
- Explicación de conceptos: pedir explicaciones simples, comparar opciones, recorrer ejemplos resueltos.
- Apoyo al estudio: repreguntas tipo examen, elaboración de preguntas para un experto real.
- Seguimiento de rutas metabólicas y descripción de enzimas y moléculas de la vida (según la model card).
- Uso offline: no requiere conectividad ni cuenta, pensando para entornos de campo o sin internet.
- Compatible con endpoints y con runners tipo llama.cpp/Ollama según la model card y la etiqueta `endpoints_compatible`.
- No se mencionan capacidades de tool calling, function calling, visión, audio, ni modo de razonamiento explícito.

## Casos de uso

- Estudio autónomo de bioquímica: el modelo responde preguntas conceptuales sobre metabolismo y moléculas en inglés y funciona sin conexión, apropiado para estudiantes que repasan en portátil o en movilidad.
- Repaso de rutas metabólicas: pedir recorridos paso a paso de vías metabólicas y comprender el papel de enzimas específicas, útil como material de repaso antes de un examen.
- Generación de baterías de preguntas: el modelo elabora preguntas de examen y ejercicios de práctica, aprovechando la etiqueta `conversational` para turnos de pregunta-respuesta.
- Flashcards y explicaciones simples: usar el modelo para obtener explicaciones en lenguaje llano de conceptos difíciles, comparando dos alternativas (por ejemplo, dos rutas o dos enzimas).
- Asistencia en trabajo de campo sin internet: consultas sobre conceptos de bioquímica en aviones, zonas rurales o laboratorios con redes restringidas, dado que se distribuye como GGUF ejecutable localmente.
- Punto de partida para especialización: como demo y plantilla para desarrolladores que quieran fusionar adaptadores sobre modelos pequeños de 3B y evaluar el proceso de cuantización GGUF.
- Integración en pipelines locales de texto: uso como generador de texto en aplicaciones offline mediante Ollama o llama.cpp, con la ventaja de bajo huella de memoria (Q4_K_M ~1,9 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica facilitada por el autor es un "sealed exam receipt" que reporta una mejora de +0,7282 en F1 por conjunto de tokens sobre el modelo base en un examen retenido de bioquímica con ejercicios plantilla en distribución; el autor aclara que esta cifra de entrenamiento no garantiza rendimiento en campo.

## Requisitos de hardware

- VRAM estimada: no se indica explícitamente; el archivo GGUF Q4_K_M ocupa ~1,9 GB, por lo que la memoria de inferencia rondará ese orden de magnitud más buffers de contexto.
- GPU recomendadas: no disponible. Por tamaño, cabría plantear su uso en GPU de consumo con al menos 4 GB de VRAM, pero la model card no da recomendaciones específicas.
- Cabida en consumer GPU: por el tamaño del archivo (~1,9 GB) y el patrón habitual de GGUF Q4_K_M, es compatible en principio con GPUs de consumo y con ejecución CPU; la información no especifica modelos concretos.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-biochemistry`), llama.cpp y runners compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en Hugging Face Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Biochemistry Specialist (Demo) | 3,08B | No disponible | Apache-2.0 | HF + Ollama (GGUF Q4_K_M) |
| HuggingFaceTB/SmolLM3-3B (base) | 3B aprox. | No disponible en esta ficha | Apache-2.0 (según ficha del base) | Hugging Face |
| Otros especialistas pequeños sobre modelos 3B | No disponible | No disponible | Variable | Variable |

No se dispone de información sobre modelos comparables especializados en bioquímica en la misma categoría; las cifras del base se incluyen solo como referencia y sin datos de benchmark. La comparativa con alternativas especializadas queda como "no disponible".

## Limitaciones y advertencias

- Riesgo de alucinación explícitamente reconocido por el autor: el modelo es pequeño y puede ser fluido pero incorrecto; el propio autor recomienda verificar cualquier dato crítico contra fuentes primarias.
- Sesgos: no se documentan sesgos concretos, pero al derivar de un modelo base pequeño en inglés, hereda las limitaciones del base.
- Idioma: solo inglés; no se garantiza calidad en castellano u otros idiomas aunque la etiqueta declara únicamente `en`.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar tareas de ventana larga.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene conservar atribuciones y avisos de licencia del modelo base y del autor.
- Uso responsable: el autor la describe como ayuda de estudio y referencia, no sustituto de criterio profesional, normativa vigente ni procedimientos de laboratorio o campo.
- Métrica de rendimiento: la mejora reportada (+0,7282 F1) proviene de un examen interno en distribución, no de benchmarks públicos ni de una evaluación externa independiente.
- Repositorio con 0 likes y 142 descargas: proyecto de demostración con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-biochemistry
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-biochemistry
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios ni demos en la información disponible.
