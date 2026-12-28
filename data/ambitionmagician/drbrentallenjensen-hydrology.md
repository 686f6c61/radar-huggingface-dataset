# ambitionmagician/drbrentallenjensen-hydrology

## Resumen

Hydrology Specialist (Demo) es un modelo de generacion de texto especializado en hidrologia, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-hydrology`. Se trata de un ajuste fino del modelo base HuggingFaceTB/SmolLM3-3B, con un adaptador de especialidad fusionado en los pesos y distribuido en formato GGUF cuantizado Q4_K_M (aproximadamente 1,9 GB).

El modelo esta disenado para explicar conceptos de hidrologia de superficie y subterranea: escorrentia superficial, infiltracion, dinamica de acuiferos, flujo de agua subterranea, conductividad hidraulica y calculos de balance hidrico. Su propuesta principal es la ejecucion completamente offline en equipos de consumo, sin dependencia de servicios en la nube, lo que permite usarlo en campo o en entornos sin conectividad.

Es relevante como ejemplo de especializacion de un modelo pequeno (3.075 millones de parametros) mediante adaptadores y cuantizacion agresiva para un dominio tecnico concreto, con una licencia permisiva (Apache-2.0) y despliegue sencillo via Ollama o llama.cpp. El autor lo presenta explicitamente como una version de demostracion gratuita, no como un sustituto de juicio profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: HuggingFaceTB/SmolLM3-3B) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base SmolLM3-3B en la documentacion proporcionada. El modelo se construye a partir de HuggingFaceTB/SmolLM3-3B, al que se le fusiona un adaptador especializado en hidrologia entrenado por el autor, y el resultado se cuantiza a GGUF Q4_K_M.

El unico dato de entrenamiento o evaluacion aportado por el autor es un "sealed exam receipt" que reporta una mejora de +0,6597 en F1 de conjunto de tokens (mean token-set F1) sobre el modelo base en un examen de hidrologia retenido, compuesto por ejercicios plantillados en distribucion. El propio autor advierte que una puntuacion en ejercicios no constituye una garantia de rendimiento en campo. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con explicaciones concisas de conceptos hidrologicos: escorrentia superficial, infiltracion, dinamica de acuiferos, flujo de agua subterranea, conductividad hidraulica y balance hidrico.
- Resolucion de ejemplos trabajados y calculos de balance hidrico (segun la model card).
- Comparacion de opciones tecnicas y explicaciones simplificadas de conceptos.
- Generacion de preguntas tipo examen y modo de repaso ("quiz") para estudio.
- Borradores de preguntas para consultar a un experto humano.
- Ejecucion completamente offline en equipos de consumo mediante Ollama o cualquier runner compatible con llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio y repaso de hidrologia: el modelo puede explicar conceptos como infiltracion o conductividad hidraulica, generar preguntas de examen y corregir respuestas, funcionando como companero de estudio offline para estudiantes de ingenieria civil o ciencias ambientales.
- Estimacion preliminar de escorrentia y balances hidricos: util como apoyo para plantear calculos y comprobar ordenes de magnitud en ejercicios academicos o de campo, siempre con verificacion posterior contra fuentes primarias.
- Trabajo de campo sin conectividad: al ejecutarse en local con Ollama o llama.cpp, permite consultar definiciones y procedimientos en ubicaciones sin cobertura de red, por ejemplo en cuencas o instalaciones remotas.
- Formacion interna en empresas de aguas o consultoras: sirve como material de apoyo para explicar terminologia hidrologica a personal no especializado antes de una formacion con expertos.
- Generacion de borradores de preguntas para expertos: el modelo puede ayudar a estructurar dudas tecnicas sobre un pozo, un acuifero o un plan de drenaje antes de consultar a un profesional licenciado.
- Prototipado de asistentes conversacionales de dominio: desarrolladores que quieran integrar un asistente hidrologico ligero en una aplicacion local pueden usar el GGUF con llama.cpp u Ollama como punto de partida, dado su tamano reducido y licencia Apache-2.0.
- Apoyo educativo en aula: con 1,9 GB de peso y ejecucion CPU/GPU de gama baja, es desplegable en ordenadores de laboratorio sin GPU dedicada para sesiones de repaso guiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el reportado por el autor en su model card:

| Evaluacion | Resultado |
|---|---|
| Examen de hidrologia retenido (ejercicios plantillados en distribucion) | +0,6597 de F1 medio de conjunto de tokens sobre el modelo base SmolLM3-3B |

El autor aclara que esta metrica mide ejercicios en distribucion y no garantiza el rendimiento en aplicaciones reales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantizacion GGUF Q4_K_M publicada (1,9 GB de archivo), mas el overhead de contexto y del runtime.
- GPU recomendadas: no se especifican en la documentacion; por tamano, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, y probablemente en GPUs con 4 GB o mas de VRAM.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-hydrology`), llama.cpp y cualquier runner compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo frente a alternativas, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Hydrology Specialist (Demo) | 3.075 M | no disponible | Hidrologia (ingles) | Apache-2.0 | GGUF Q4_K_M |
| SmolLM3-3B (modelo base) | 3.075 M | no disponible en la informacion | Generalista | Apache-2.0 (segun el modelo base) | safetensors / GGUF |
| Alternativas generalistas de ~3B | no disponible | no disponible | Generalista | variable | variable |

El modelo se diferencia de su base por el adaptador de dominio fusionado y la cuantizacion Q4_K_M lista para usar; frente a modelos generalistas del mismo tamano, su ventaja declarada es la especializacion en terminologia y ejercicios de hidrologia, a costa de un alcance tematico mucho mas estrecho y de un unico idioma.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeno de demostracion que "puede ser fluido y estar equivocado": el riesgo de alucinacion es relevante y recomienda verificar cualquier dato critico contra fuentes primarias.
- No es un sustituto de juicio profesional licenciado, normativa vigente ni procedimientos de obra; no debe usarse para decisiones de ingenieria reales sin revision experta.
- Solo soporta ingles; no hay soporte multilingue documentado.
- La evaluacion reportada (+0,6597 de F1 sobre el base) proviene de ejercicios plantillados en distribucion, no de escenarios de campo; no es una garantia de rendimiento real.
- Longitud de contexto no documentada: no se puede asumir capacidad para documentos largos o conversaciones extensas.
- Unica cuantizacion publicada (Q4_K_M); no hay versiones de mayor precision para comparar calidad.
- Licencia Apache-2.0: permisiva para uso comercial, pero el modelo se distribuye como "free demo" y el autor comercializa un "Pro kit" separado con biblioteca de referencia offline y ejemplos resueltos.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento, lo que limita su integracion en pipelines automatizados complejos.
- El modelo esta etiquetado como especialista en hidrologia, pero no se detalla el corpus de entrenamiento ni su procedencia, lo que dificulta evaluar sesgos o cobertura tematica.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hydrology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-hydrology
- Pro kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/yeecne
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
