# ambitionmagician/drbrentallenjensen-virology

## Resumen

Virology Specialist (Demo) es un ajuste fino especializado del modelo base SmolLM3-3B de Hugging Face, orientado a consultas sobre virologia, replicacion viral y defensa del huesped. Lo publica el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research, y se distribuye como cuantizacion GGUF Q4_K_M de aproximadamente 1,9 GB, disenada para ejecutarse en hardware de consumo sin conexion a la nube ni cuentas de usuario.

El modelo se presenta como una herramienta de estudio y referencia offline: permite explicar conceptos, comparar opciones, recorrer ejemplos resueltos o generar preguntas de repaso. No es un modelo de proposito general, sino un especialista de dominio construido mediante la fusion de un adaptador especifico sobre SmolLM3-3B. Su relevancia actual es limitada: se trata de una demo con cero descargas y cero likes en el momento de la consulta, sin datos publicados de arquitectura del adaptador ni de composicion del dataset de ajuste.

La ficha refleja unicamente la informacion disponible en la model card y en los metadatos de Hugging Face; cualquier dato no documentado se indica explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; detalles del adaptador no disponibles) |
| Parametros totales | No disponible (el modelo base SmolLM3-3B tiene 3B parametros; el adaptador fusionado no reporta cifra propia) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B como base y aplica un adaptador especializado en virologia que, segun la model card, se fusiona en los pesos del modelo base antes de cuantizar a GGUF Q4_K_M. No se documenta el tipo de adaptador (LoRA, QLoRA u otro), el rango, ni el procedimiento exacto de fusion.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La unica metrica de entrenamiento publicada es un "recibo de examen sellado": un incremento de +0,7065 en F1 medio por conjunto de tokens sobre el modelo base en un examen de virologia de retencion propia, compuesto por ejercicios con plantilla dentro de la distribucion. El propio autor advierte que una puntuacion en ejercicios de entrenamiento no garantiza el rendimiento en campo.

## Capacidades

- Generacion de texto en ingles sobre temas de virologia: replicacion viral, ciclos de infeccion, vacunas y respuesta inmune.
- Explicacion de conceptos a distintos niveles de profundidad, comparacion de opciones y recorrido de ejemplos resueltos.
- Generacion de preguntas de repaso y simulacion de examenes sobre el dominio.
- Ejecucion completamente offline en hardware de consumo mediante llama.cpp u Ollama.
- Soporte de tool calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no; el modelo declara unicamente ingles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Estudio guiado de virologia: el modelo puede explicar un concepto concreto (por ejemplo, el ciclo litico frente al lisogenico) a peticion del estudiante y reformular la explicacion si se solicita un nivel mas sencillo, aprovechando su ajuste especifico de dominio.
- Generacion de preguntas de repaso: permite producir baterias de preguntas tipo examen sobre un tema dado y usarlas como autoevaluacion antes de una prueba, funcion que la model card destaca explicitamente.
- Consulta en entornos sin conectividad: al ejecutarse con Ollama o llama.cpp en local, es util en trabajo de campo, vuelos o zonas sin cobertura donde no se puede recurrir a un servicio en la nube.
- Apoyo a la redaccion de preguntas para expertos: el modelo puede ayudar a formular preguntas tecnicas bien estructuradas que el usuario llevara despues a un especialista humano, tal como sugiere el autor.
- Lectura acompanada de informes de brotes: puede servir de apoyo para seguir la terminologia y los conceptos de un informe epidemiologico, siempre con verificacion posterior contra fuentes primarias.
- Prototipado de asistentes de nicho en local: desarrolladores que quieran evaluar el flujo de trabajo de un asistente especializado offline (Ollama, llama.cpp) pueden usar esta demo como punto de partida antes de entrenar su propio adaptador.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| F1 medio por conjunto de tokens (examen de virologia propio) | +0,7065 sobre el modelo base | Ejercicios con plantilla dentro de la distribucion; no es una garantia en campo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica cifra reportada es la delta del examen interno descrita en la seccion anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantizacion GGUF Q4_K_M publicada (archivo de unos 1,9 GB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM es suficiente para la cuantizacion Q4_K_M; no se requieren aceleradores de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama media o alta (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y tambien en CPU via llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-virology`) y cualquier runner compatible con llama.cpp que cargue GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Virology Specialist (Demo) | Base de 3B (adaptador fusionado, cifra propia no disponible) | No disponible | Especialista en virologia, solo ingles | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | 3B | No disponible en esta ficha | Proposito general, multilingue | Apache-2.0 | Hugging Face |
| Alternativas especializadas de dominio de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de informacion sobre otros especialistas de virologia comparables en los datos proporcionados.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo pequeno de demostracion que "puede ser fluido y estar equivocado"; cualquier dato critico debe verificarse contra fuentes primarias.
- No sustituye el juicio de un profesional licenciado, la normativa vigente ni los procedimientos de cada sitio de trabajo.
- La metrica de rendimiento publicada proviene de ejercicios con plantilla dentro de la distribucion de entrenamiento, por lo que no garantiza el comportamiento en preguntas reales fuera de ese formato.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No se documentan sesgos conocidos, pero al ser un ajuste de dominio sobre un modelo base de 3B, es previsible que herede los sesgos y las limitaciones del modelo base, no detalladas en la informacion disponible.
- Riesgo de alucinacion relevante en un dominio cientifico: el modelo puede generar afirmaciones plausibles pero incorrectas sobre virologia.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad del modelo para aplicaciones clinicas o regulatorias.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, sin evidencia externa de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-virology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-virology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
