# ambitionmagician/drbrentallenjensen-fungal-computing

## Resumen

Fungal computing specialist es un modelo de texto especializado en un unico dominio (computacion fungica: redes de micelio como sustrato de deteccion y computacion) distribuido en formato GGUF cuantizado Q4_K_M. Lo publica el usuario ambitionmagician y la propia model card lo atribuye a Brent Allen Jensen, investigador independiente en Radical Blueprinting Research; no procede de un laboratorio con infraestructura de entrenamiento a gran escala.

Tecnicamente es un ajuste fino del modelo base SmolLM3-3B de Hugging Face TB, sobre el que se ha fusionado un adaptador especifico de dominio y que despues se ha cuantizado a GGUF Q4_K_M, con un peso de 1.9 GB en el repositorio. El problema que aborda es acotado: separar lo demostrado experimentalmente sobre senales y redes de micelio de lo especulativo, y servir como apoyo educativo offline en un tema concreto.

Su relevancia practica deriva del formato y no del rendimiento: cabe en hardware de consumo, funciona en llama.cpp/Ollama sin conexion y ocupa una ventana de contexto heredada del modelo base. Es un caso claro de "un tema por modelo": util para estudiar un dominio muy concreto, no como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; hereda la del modelo base SmolLM3-3B (transformer decoder-only) |
| Parametros totales | 3.075.098.624 (~3,08B) |
| Parametros activos | No aplica (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no publicados en el repositorio) |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna mas alla del modelo base declarado, HuggingFaceTB/SmolLM3-3B, que actua como punto de partida en relacion "quantized". La construccion descrita en la model card es: base SmolLM3-3B, adaptador especifico de dominio fusionado (merged) en los pesos y posterior cuantizacion a GGUF Q4_K_M. No se indican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

El unico dato cuantitativo de entrenamiento disponible es una "prueba sellada": en un examen de dominio sobre computacion fungica congelado antes del entrenamiento, el modelo pasa de un F1 base de 0,1717 a un F1 ajustado de 0,2601, es decir, una mejora de +0,0884 en F1 de conjunto de tokens (umbral exigido: delta >= +0,05). El propio autor advierte que los datos son Q&A sinteticos variados (no ejercicios con plantilla) y que el delta demuestra aprendizaje sobre esa distribucion sintetica, no dominio real de la materia. No se declara decodificacion especulativa, atencion lineal ni otras innovaciones tecnicas.

## Capacidades

- Generacion de texto en ingles con estilo conversacional, etiquetado como `conversational` y `endpoints_compatible` en el Hub.
- Especializacion en un unico dominio: distinguir deteccion experimental demostrada en hongos de conjetura, explicar senales similares a spikes en micelio y disenar pruebas controladas (por ejemplo, un "logic gate" fungico).
- Ejemplos de consulta recogidos en la model card: "Can mycelium really solve a maze?", "What do fungi sense through their networks?", "How would you wire a living computer?".
- Funcionamiento completamente offline, sin nube ni cuenta de usuario, en ejecutores compatibles con llama.cpp.
- Capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento extendido: no documentadas.
- Capacidades multilingues: no, solo ingles declarado.
- Cuantizacion Q4_K_M para despliegue ligero.

## Casos de uso

- Apoyo educativo sobre computacion fungica: el modelo esta afinado para explicar conceptos de micelio, senales electricas y redes fungicas, y su ventana de contexto heredada (no publicada) permite conversaciones de estudio de varios turnos.
- Filtrado de afirmaciones especulativas: la capacidad declarada de "separar deteccion demostrada de especulacion" es util para revision de notas, bibliografia gris o material divulgativo sobre computacion biologica, siempre con verificacion posterior.
- Diseno de experimentos exploratorios: puede proponer esquemas de prueba (controles, variables, criterios de exito) para hipotesis como una compuerta logica con micelio, sirviendo como borrador inicial para un investigador.
- Uso en aula o talleres sin conectividad: al ser GGUF Q4_K_M de 1,9 GB y ejecutarse en llama.cpp u Ollama, encaja en ordenadores portatiles de estudiantes en entornos con red restringida.
- Generacion de material de estudio en ingles: preguntas y respuestas de refuerzo sobre un tema concreto, con licencia Apache-2.0 que permite reutilizacion y modificacion.
- Demostracion de tecnicas de ajuste por dominio: sirve como ejemplo reproducible de fusionar un adaptador sobre un modelo de ~3B y publicar solo el GGUF cuantizado, util en formaciones de fine-tuning.
- Bot de nicho autoalojado: integrable en herramientas compatibles con la API de OpenAI (`endpoints_compatible`) para consultas internas sobre un dominio acotado, con la advertencia de que no es un asistente generalista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni estandares equivalentes. El unico dato de evaluacion es la prueba de dominio sellada que se reproduce a continuacion:

| Evaluacion | Base SmolLM3-3B | Modelo ajustado | Delta |
|---|---|---|---|
| Examen sellado "Fungal Computing" (mean token-set F1) | 0,1717 | 0,2601 | +0,0884 |

Advertencia del autor: el delta se mide sobre una distribucion sintetica (Q&A variados), por lo que no demuestra dominio de la materia en el mundo real.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que la inferencia cabe en torno a 2-3 GB de VRAM o memoria unificada, con margen adicional para la cache KV segun longitud de contexto (no se publica el valor concreto).
- GPU recomendadas: al ser un modelo de ~3B en 4 bits, funciona en GPUs de consumo como NVIDIA RTX 3060, RTX 4060 o superiores, y tambien en Apple Silicon con memoria unificada de 8 GB o mas. Para uso en servidor con muchas peticiones concurrentes, tarjetas con mayor memoria (A100, H100) sobran en capacidad, aunque no aportan mejora de calidad.
- Cabe en GPU de consumo: si, practicamente cualquiera con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y cualquier ejecutor compatible; el comando documentado es `ollama run ambitionmagician/drbrentallenjensen-fungal-computing`. vLLM y TGI no se mencionan en la documentacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion disponible (otros especialistas del mismo publicador no aparecen en los datos). Como referencia estructural, el unico punto de comparacion es el propia modelo base:

| Modelo | Parametros | Contexto | Rendimiento en examen de dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Fungal Computing specialist (ajustado) | ~3,08B | No disponible | F1 0,2601 en el examen sellado | Apache-2.0 | GGUF Q4_K_M |
| SmolLM3-3B (base) | ~3B (segun modelo base) | No disponible | F1 0,1717 en el mismo examen | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor avisa de que el modelo "puede ser fluido y equivocado" ("can be fluent and wrong") y recomienda verificar contra fuentes primarias todo dato que sustente decisiones.
- Dominio muy reducido: no es un asistente generalista; fuera de computacion fungica el rendimiento esperable cae al del modelo base.
- Sales set sintetico: la mejora medida procede de un examen Q&A sintetico, no de conocimiento validado de la literatura cientifica.
- Alcance cientifico: buena parte del campo esta en fase de laboratorio o propuesto; la model card insiste en que el estatus de prueba importa y el modelo no sustituye a un experto.
- Idioma: solo ingles declarado; no hay garantia de calidad en castellano u otros idiomas.
- Licencia: Apache-2.0 permite uso comercial y modificacion, pero las salidas sobre un campocientifico emergente deben contrastarse; no se mencionan restricciones adicionales.
- Hardware y contexto: no se publica la longitud de contexto soportada ni datos de latencia, lo que complica dimensionar despliegues en produccion.
- Adopcion muy baja: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa por parte de la comunidad.
- Etiquetas `conversational` y `endpoints_compatible` presentes en el Hub, pero sin documentacion de plantilla de chat ni de parametros recomendados de muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-fungal-computing
- Version en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-fungal-computing
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kits del autor: https://drbrentallenjensen.gumroad.com
