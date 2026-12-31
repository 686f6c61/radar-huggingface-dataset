# ambitionmagician/drbrentallenjensen-geomorphology

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-geomorphology` es un modelo especializado en geomorfologia, distribuido en formato GGUF y publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un derivado de SmolLM3-3B de HuggingFaceTB al que se ha fusionado un adaptador especializado en geomorfologia y que posteriormente se ha cuantizado a Q4_K_M. El objetivo declarado es asistir en la interpretacion y explicacion de procesos y formas del relieve: erosion, deposicion, levantamiento tectonico y meteorizacion.

El modelo se presenta como una demostracion gratuita orientada a ejecucion local en ordenadores personales sin conexion a servidores remotos. Con 3.075.098.624 parametros en el checkpoint base y un repositorio de 1,9 GB, esta pensado para su uso con Ollama o cualquier runner compatible con llama.cpp. Su relevancia radica en el nicho: modelos pequenos y offline para dominios cientificos concretos, con una licencia permisiva Apache-2.0.

El autor reporta una mejora de +0,6722 en F1 de conjuntos de tokens sobre el modelo base en un examen retenido de geomorfologia con ejercicios planteados en formato templado (in-distribution). No hay datos detallados de arquitectura ni de entrenamiento mas alla de esa cifra y de la base declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B; detalles no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se construye a partir de `HuggingFaceTB/SmolLM3-3B`, con un adaptador especializado en geomorfologia fusionado (merged) en los pesos del modelo base, tras lo cual el resultado se cuantiza a GGUF Q4_K_M. No se detalla el numero de tokens de entrenamiento del adaptador, la composicion exacta del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT.

La unica innovacion tecnica documentada es el proceso de fusion de adaptador y su cuantizacion posterior a Q4_K_M, orientada a reducir el tamano del repositorio a 1,9 GB y permitir la ejecucion en CPU y GPU de gama media. Tampoco hay informacion sobre metodos de decodificacion especulativa, atencion lineal ni tecnicas de eficiencia adicionales mas alla de las heredadas del modelo base.

## Capacidades

- Generacion de texto en ingles orientada a geomorfologia: explicacion de valles, dunas, terrazas y otros relieves.
- Razonamiento y comparacion de conceptos dentro del dominio (p. ej., contrastar procesos erosivos o alternativas de interpretacion).
- Elaboracion de ejemplos trabajados paso a paso y generacion de preguntas de repaso tipo examen.
- Uso conversacional multi-turno (etiqueta conversational en los metadatos).
- Ejecucion totalmente offline, sin dependencia de servidores remotos ni registro.
- Capacidad de redactar preguntas dirigidas a un experto real cuando el modelo no dispone de informacion suficiente.
- No hay soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Estudio academico de geomorfologia: el modelo permite explicar procesos como erosion fluvial, formacion de dunas o terrazas aluviales y comparar alternativas, gracias a su adaptador especifico sobre SmolLM3-3B.
- Preparacion de examenes: puede generar y corregir preguntas de repaso y resolver ejercicios propuestos, como un companero de estudio portatil.
- Trabajo de campo sin conexion: al ejecutarse offline con Ollama o llama.cpp, es utilizable en ubicaciones sin cobertura, aviones o zonas remotas para consultar conceptos basicos.
- Apoyo docente en asignaturas de Ciencias de la Tierra: asistencia a estudiantes en la formulacion de preguntas y repaso de conceptos en ingles.
- Generacion de borradores de material didactico: descripciones de paisajes o procesos geomorfologicos para material de aula, a revisar por un especialista.
- Prototipado de asistentes especializados locales: sirve como ejemplo de adaptador fusionado y cuantizado Q4_K_M para experimentar con modelos sectoriales de bajo coste en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es un incremento de +0,6722 en F1 de conjuntos de tokens (mean token-set F1) sobre el modelo base en un examen retenido de geomorfologia con ejercicios templados (in-distribution). El autor advierte explicitamente que esta metrica corresponde a ejercicios sinteticos y no garantiza el rendimiento en condiciones reales de campo.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB. En GPU, la carga completa a Q4_K_M requiere del orden de 2 a 2,5 GB de VRAM adicionales por la ventana de contexto; con contexto largo el consumo crece.
- GPU recomendadas: cualquier GPU consumo con 4 GB o mas de VRAM (p. ej. GTX 1650 de 4 GB, RTX 3060 de 12 GB, RTX 4090) es suficiente; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM, e incluso en modo CPU puro.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geomorphology`), llama.cpp y cualquier runner compatible con GGUF; los metadatos indican compatibilidad con endpoints (endpoints_compatible) aunque no se especifica el servicio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `HuggingFaceTB/SmolLM3-3B` (base) | 3.075.098.624 | No disponible en esta ficha | No disponible en esta ficha | No disponible | Modelo base sobre el que se construye el adaptador |
| `ambitionmagician/drbrentallenjensen-geomorphology` | 3.075.098.624 | No disponible | Apache-2.0 | GGUF | Adaptador de geomorfologia fusionado y cuantizado Q4_K_M |

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas de la misma categoria (modelos pequenos especializados en geomorfologia) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que "puede ser fluido y equivocado": riesgo de alucinacion relevante, y recomienda verificar todo dato critico contra fuentes primarias.
- No es un sustituto del juicio profesional licenciado, de la normativa vigente ni de los protocolos de campo.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La evaluacion reportada (+0,6722 F1 de conjuntos de tokens) procede de ejercicios templados in-distribution y no garantiza rendimiento en uso real.
- No se documentan sesgos conocidos por el autor, pero al derivar de SmolLM3-3B hereda las limitaciones del modelo base (no disponibles en esta ficha).
- La licencia Apache-2.0 permite uso comercial, pero la model card hace un llamamiento a donaciones y promociona un kit de pago (Pro kit en Gumroad); esto no restringe la licencia pero conviene tenerlo presente.
- Los metadatos no indican longitud de contexto, arquitectura detallada ni composicion del entrenamiento, lo que dificulta la evaluacion tecnica completa.
- El archivo Q4_K_M reduce calidad frente a pesos sin cuantizar; para tareas criticas de precision convendria evaluar el modelo base o una cuantizacion mayor.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geomorphology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geomorphology
- Pro kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/zcrrju
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
