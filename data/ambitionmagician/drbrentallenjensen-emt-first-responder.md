# ambitionmagician/drbrentallenjensen-emt-first-responder

## Resumen

`drbrentallenjensen-emt-first-responder` es un modelo especialista de generacion de texto en ingles orientado a procedimientos de primera respuesta EMT: evaluacion primaria del paciente, manejo de la via aerea, control de hemorragias y reconocimiento de shock. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo licencia Apache-2.0 y se distribuye unicamente en formato GGUF cuantizado Q4_K_M (alrededor de 1,1 GB), listo para ejecutarse con llama.cpp u Ollama en hardware convencional.

El modelo parte de SmolLM2-1.7B de HuggingFaceTB (1.711.376.384 parametros) y se obtiene fusionando un adaptador especialista sobre esa base y cuantizando el resultado. Su propuesta es deliberadamente acotada: un modelo por tema, ejecutable completamente en local sin nube ni cuenta, con el objetivo de servir como apoyo de estudio y consulta rapida en escenarios de primeros auxilios.

La relevancia de esta ficha radica en su transparencia metodologica: el autor publica una "sealed exam receipt" con una mejora de F1 medio por conjuntos de tokens de 0,2350 (base) a 0,7424 (ajustado), un delta de +0,5074 sobre un examen EMT congelado antes del entrenamiento. El propio autor advierte que el entrenamiento procede de datos sinteticos con plantillas, por lo que esa mejora demuestra aprendizaje sobre esa distribucion, no dominio clinico del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); entorno compatible con Ollama y endpoints |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-1.7B. Sobre esa base se fusiono un adaptador especialista ("EMT First Responder specialist adapter") en el proceso descrito por el autor, y el resultado se convirtio a GGUF con cuantizacion Q4_K_M. No se detallan en la informacion disponible hiperparametros de entrenamiento, numero de tokens, composicion exacta del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO.

La unica metrica de entrenamiento publicada es una evaluacion en un examen EMT congelado y sellado antes del entrenamiento: el F1 medio por conjunto de tokens pasa de 0,2350 en el modelo base a 0,7424 en el modelo ajustado (delta +0,5074; umbral de aceptacion delta >= +0,05). El autor indica explicitamente que el entrenamiento es sintetico con plantillas ("templated synthetic training") y que el delta prueba aprendizaje sobre esa distribucion sintetica, no maestria real en la materia.

## Capacidades

- Generacion de texto y respuesta a preguntas en ingles sobre primeros auxilios y procedimientos EMT.
- Evaluacion primaria del paciente con enfasis en detectar condiciones graves ("without missing the killer").
- Control de hemorragias: progresion desde presion directa hasta torniquete.
- Reconocimiento de shock, incluida la deteccion temprana antes de que caiga la presion arterial.
- Manejo de la via aerea en pacientes traumatizados.
- Conceptos de seguridad de escena y situacion.
- Ejecucion completamente offline en hardware comun, sin conexion a la nube ni registro.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multietapa, vision o audio en la informacion disponible.

## Casos de uso

- Apoyo de estudio para candidatos a EMT: el modelo responde preguntas formativas como "What does SAMPLE history actually change?" o "When is a tourniquet the right first move?", lo que permite repasar conceptos de evaluacion y tratamiento en el orden en que se aplican en el campo.
- Simulacros de evaluacion primaria: un instructor puede generar escenarios de pacientes simulados y obtener del modelo el razonamiento paso a paso sobre via aerea, respiracion y cirulacion, usando el resultado como borrador a validar contra protocolos oficiales.
- Consulta offline en entornos sin conectividad: al ejecutarse con Ollama o llama.cpp sin nube, puede desplegarse en dispositivos de campo o portatiles sin acceso a red, util para entrenamiento en escenarios remotos.
- Material de formacion para primera repuesta en ONG o brigadas voluntarias: se usa como generador de borradores de preguntas y respuestas sobre hemorragias, shock y seguridad de escena, siempre con revision de personal sanitario cualificado.
- Integracion en aplicaciones de e-learning: el GGUF Q4_K_M (1,1 GB) puede embeberse en una app duplicada para practicar preguntas tipo examen sin coste de inferencia en servidor, gracias a su licencia Apache-2.0.
- Prototipado de asistentes conversacionales de triaje educativo: el modelo sirve como base para una demo de asistente que explica decisiones de primera intervencion, con la advertencia visible de que no sustituye a servicios de emergencia ni a formacion certificada.

## Benchmarks y rendimiento

| Metrica | Base (SmolLM2-1.7B) | Ajustado | Delta |
|---|---|---|---|
| F1 medio por conjunto de tokens, examen EMT sellado | 0,2350 | 0,7424 | +0,5074 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor subraya que esta metrica corresponde a un examen sintetico congelado antes del entrenamiento y que no demuestra dominio sobre datos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,1 GB, por lo que se requiere alrededor de 1,5-2 GB de VRAM o RAM libre para el modelo y la ventana de contexto.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 4 GB o mas (por ejemplo GTX 1650, RTX 3050, RTX 4060) deberia ser suficiente.
- Cabe en GPU consumer: si; el autor afirma que funciona en "ordinary hardware".
- Opciones de despliegue: llama.cpp (cualquier runner compatible con GGUF), Ollama (`ollama run ambitionmagician/drbrentallenjensen-emt-first-responder`) y endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| drbrentallenjensen-emt-first-responder | 1,71B | No disponible | Apache-2.0 | Especialista EMT en ingle, GGUF Q4_K_M, offline |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,71B | No disponible | Apache-2.0 | Modelo generalista; F1 0,2350 en el examen EMT sellado del autor |
| Modelos medicos de proposito general de 1-3B | No disponible | No disponible | Variable | No se dispone de datos comparables en la informacion proporcionada |

No hay datos suficientes en la informacion disponible para comparar rendimiento con otros especialistas EMT o con modelos medicos de tamano similar.

## Limitaciones y advertencias

- Entrenamiento con datos sinteticos y plantillas: la mejora medida se refiere a esa distribucion sintetica y puede no generalizar a consultas clinicas reales ni a redacciones mas libres.
- Riesgo de alucinacion: el autor avisa de que el modelo "puede ser fluido y equivocado"; cualquier informacion critica debe verificarse con fuentes primarias.
- Uso educativo unicamente: no es consejo medico. En una emergencia real hay que llamar a los servicios de emergencia locales y actuar dentro de la formacion y el ambito de competencia de cada uno.
- Idioma: solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- Ambito restringido: un tema por modelo; no cubre otros dominios clinicos ni razonamiento general.
- Licencia Apache-2.0: permite uso comercial sin restricciones especificas, pero las advertencias de responsabilidad medica siguen aplicando.
- No se documentan contexto maximo, regimen de evaluacion adversaria, sesgos ni comportamiento seguro frente a consultas fuera de dominio.
- El repositorio lleva 200 descargas y 0 likes en el momento de la consulta; la model card incluye direcciones de criptomonedas para donaciones, algo ajeno al contenido tecnico del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-emt-first-responder
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-emt-first-responder
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Kit del autor: https://drbrentallenjensen.gumroad.com
