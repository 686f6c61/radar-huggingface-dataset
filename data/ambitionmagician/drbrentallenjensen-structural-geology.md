# ambitionmagician/drbrentallenjensen-structural-geology

## Resumen

Structural Geology Specialist (Demo) es un modelo de generacion de texto especializado en geologia estructural, distribuido por el usuario ambitionmagician y atribuido en la model card a Brent Allen Jensen (Radical Blueprinting Research). Se construye a partir de HuggingFaceTB/SmolLM3-3B, un modelo base de 3.000 millones de parametros, sobre el que se aplica un adaptador especializado que se fusiona y posteriormente se cuantiza a GGUF Q4_K_M (aproximadamente 1,9 GB).

El modelo resuelve un problema de nicho: ofrecer respuestas claras y enfocadas sobre pliegues, fallas y rocas deformadas en entornos sin conexion, sin cuentas ni servicios en la nube, y ejecutable en hardware de consumo. Su relevancia practica reside en el despliegue local en campo o en contextos sin internet, no en un rendimiento de vanguardia.

La model card lo describe explicitamente como una demo gratuita y un aid de estudio y referencia, no como un sustituto de juicio profesional. Solo declara soporte para ingles y una licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B; detalles de capas y atencion no disponibles) |
| Parametros totales | 3B (heredados de HuggingFaceTB/SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,9 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer de 3.000 millones de parametros. Sobre esa base se entrena un adaptador especializado en geologia estructural que luego se fusiona con el modelo base y se cuantiza a GGUF Q4_K_M. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Como unica metrica de entrenamiento, la model card reporta un "sealed exam receipt" con una mejora de +0,6720 en F1 medio de conjunto de tokens sobre el modelo base en un examen propio de geologia estructural con ejercicios plantillados en distribucion. El propio autor advierte que una puntuacion en ejercicios de entrenamiento no garantiza rendimiento en campo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a geologia estructural: pliegues, fallas y rocas deformadas.
- Explicacion de conceptos geologicos de forma sencilla o comparativa.
- Resolucion guiada de ejemplos trabajados (worked examples).
- Apoyo al estudio: generacion de preguntas tipo examen y quizzes.
- Ayuda para leer mapas geologicos y comprobar secciones transversales (cross-sections).
- Redaccion de preguntas para consultar a un experto humano.
- Ejecucion completamente offline en hardware de consumo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Estudio de geologia estructural en campo: el modelo se ejecuta offline via Ollama o llama.cpp en un portatil, permitiendo consultar definiciones de pliegues y fallas en zonas sin cobertura.
- Preparacion de examenes: generar quizzes y preguntas de repaso sobre geologia estructural a partir de los conceptos que el estudiante indique.
- Apoyo en la lectura de mapas geologicos: pedir explicaciones sobre simbolos, contactos y estructuras representadas en un mapa.
- Revision preliminar de secciones transversales: solicitar una comprobacion de coherencia geometrica de una seccion dibujada antes de consultar a un profesional.
- Redaccion de preguntas para expertos: el modelo ayuda a formular preguntas precisas para un geologo licenciado o un profesor.
- Formacion introductoria en aula o laboratorio: usar el modelo como companero de estudio en equipos sin acceso a internet, con la advertencia de que las respuestas deben verificarse.
- Borradores de material didactico: generar explicaciones comparativas (por ejemplo, tipos de fallas) como punto de partida para apuntes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada por el autor es interna:

| Metrica | Valor | Notas |
|---|---|---|
| Delta F1 medio de conjunto de tokens vs. modelo base | +0,6720 | Examen propio de geologia estructural, ejercicios plantillados en distribucion; no es una garantia de rendimiento en campo |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantizacion GGUF Q4_K_M (archivo de unos 1,9 GB mas overhead de contexto y runtime).
- GPU recomendadas: no se especifican; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y tambien en CPU.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-structural-geology`) y cualquier runner compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Structural Geology Specialist (Demo) | 3B | No disponible | Geologia estructural (fine-tune de SmolLM3-3B) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B | 3B | No disponible en la informacion proporcionada | Modelo base generalista | No disponible en la informacion proporcionada | Hugging Face |
| Otros especialistas de nicho en GGUF | No disponible | No disponible | Variable | Variable | Variable |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de otros especialistas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo declara explicitamente como una demo pequena: "puede ser fluido y estar equivocado" (can be fluent and wrong).
- Riesgo de alucinacion: las respuestas deben verificarse contra fuentes primarias, especialmente cualquier dato critico.
- No es sustituto de juicio profesional licenciado, normativa vigente ni procedimientos de obra.
- Solo soporta ingles; no se documenta capacidad multilingue.
- La metrica de mejora (+0,6720 F1) proviene de un examen interno con ejercicios plantillados en distribucion y no garantiza generalizacion a preguntas reales de campo.
- Longitud de contexto no documentada, lo que dificulta planificar tareas con documentos largos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se presenta como demo y sin garantias de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-structural-geology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-structural-geology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
