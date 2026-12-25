# ambitionmagician/drbrentallenjensen-seismology

## Resumen

drbrentallenjensen-seismology es un modelo especializado en sismologia distribuido en formato GGUF y derivado de SmolLM3-3B-Base de HuggingFaceTB mediante la fusion de un adaptador de especializacion y su posterior cuantizacion a Q4_K_M. Lo publica el usuario ambitionmagician bajo la identidad de Dr. Brent Allen Jensen (Radical Blueprinting Research) y esta orientado a preguntas y explicaciones sobre terremotos, magnitudes, mecanica de fallas, sismogramas y estructura interna de la Tierra.

El modelo resuelve el problema de disponer de un asistente tematico compacto que funcione completamente en local, sin nube ni cuenta, en hardware convencional. El repositorio ocupa 1,9 GB y contiene 3.075.098.624 parametros en pesos completos antes de la cuantizacion. Su relevancia es limitada pero clara para docencia y estudio autonomo: demuestra un flujo de especializacion por adaptador sobre un modelo base de 3B, con una evaluacion sellada que reporta una mejora de F1 media sobre conjuntos de tokens de 0,2264 en el modelo base a 0,3272 en el modelo ajustado (delta +0,1008).

No hay informacion publicada sobre la longitud de contexto efectiva tras el ajuste, los datos de entrenamiento ni los hiperparametros de cuantizacion mas alla de Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base); detalles de atencion y capas no disponibles |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base SmolLM3-3B-Base, un transformer decoder-only de 3B parametros; la model card no detalla numero de capas, dimensiones de atencion ni si el base emplea atencion completa o hibrida. Sobre ese base se fusiono un adaptador especializado en sismologia ("Seismology specialist adapter merged in") y el resultado se convirtio a GGUF con cuantizacion Q4_K_M, lo que explica el tamano de repositorio de 1,9 GB frente a los 3,075B parametros originales.

No se especifican el numero de tokens de entrenamiento del adaptador, la composicion del dataset ni si se aplico RLHF o DPO en el ajuste. La model card si indica que los datos fueron preguntas y respuestas sinteticas variadas, no ejercicios con plantilla, y que la evaluacion se realizo sobre un examen de sismologia sellado y congelado antes del entrenamiento: F1 base 0,2264 frente a F1 ajustado 0,3272, con un umbral de aceptacion de delta >= +0,05. El propio autor advierte que esa delta prueba aprendizaje sobre la distribucion sintetica, no dominio real de la materia.

## Capacidades

- Generacion de texto en ingles con enfoque sismologico.
- Localizacion de epicentros a partir de llegadas de ondas P y S.
- Explicacion de escalas de magnitud logaritmicas y de la relacion entre magnitud e intensidad.
- Interpretacion de sismogramas y orden de fases.
- Temas asociados: mecanica de fallas, licuefaccion, profundidad maxima de terremotos, generacion de tsunamis y estructura interna terrestre inferida de vibraciones.
- Ejecucion completamente offline con llama.cpp u Ollama, sin dependencias de nube.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- No disponible: soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo de razonamiento con etiquetas think.
- Multilingue: solo ingles.

## Casos de uso

- Apoyo a estudiantes de geologia y geofisica: el modelo responde preguntas conceptuales sobre magnitudes, fases sismicas y fallas en modo conversacional offline, util en aulas o laboratorios sin acceso a internet.
- Ejercicios de localizacion de epicentros: dado un enunciado con tiempos de llegada P y S, el modelo explica el procedimiento y los pasos de calculo, sirviendo como tutor de practica.
- Interpretacion guiada de sismogramas: el modelo describe el orden esperado de fases (P, S, superficiales) y ayuda a razonar que significa cada paquete de ondas en un registro.
- Material de divulgacion y notas de clase: redaccion de explicaciones sobre por que la magnitud es logaritmica o por que algunos terremotos generan tsunamis, con el autor recomendando verificacion contra fuentes primarias.
- Prototipado de asistentes tematicos embebidos: al ser un GGUF Q4_K_M de 1,9 GB, puede integrarse en una aplicacion de escritorio o en un portatil como chatbot de consulta rapida sobre sismologia.
- Evaluacion de pipelines de especializacion: sirve como caso de estudio reproducible de adaptador fusionado sobre SmolLM3-3B-Base con una metrica sellada (F1 0,2264 a 0,3272), util para equipos que disenan especializaciones por tema.
- Recordatorio de seguridad: no debe usarse para decisiones de seguridad sismica ni para alertas; el autor remite a organismos geologicos y de emergencias oficiales.

## Benchmarks y rendimiento

La unica metrica publicada es la del examen sellado de sismologia del propio autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Evaluacion | Base | Ajustado | Delta |
|---|---|---|---|
| Examen sellado de sismologia, F1 media sobre conjuntos de tokens | 0,2264 | 0,3272 | +0,1008 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en Q4_K_M (repositorio de 1,9 GB) mas la memoria del contexto; con contexto largo la cifra crece, pero no se publica la ventana soportada.
- GPU recomendadas: no hay requisitos especificados por el autor; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente, y tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en tarjetas de gama baja y media con 4 GB o mas (por ejemplo, series RTX 3050, 4060 o superiores), asi como en equipos solo CPU.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run ambitionmagician/drbrentallenjensen-seismology`) y cualquier runner compatible con GGUF. No se mencionan vLLM, TGI ni despliegues de servidor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-seismology | 3,075B (Q4_K_M, 1,9 GB) | no disponible | Sismologia, en ingles | Apache-2.0 | Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B-Base | 3B | no disponible en la informacion | Generalista, multilingue | no disponible en la informacion | Hugging Face |
| Otros GGUF especializados de 3B | no disponible | no disponible | Variable | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo "puede ser fluido y estar equivocado": riesgo de alucinacion relevante en un dominio tecnico con cifras y procedimientos.
- La mejora medida procede de datos sinteticos y de un examen sellado propio; no demuestra dominio real de la sismologia.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No hay informacion sobre la longitud de contexto efectiva tras el ajuste, lo que limita el diseno de conversaciones largas o documentos extensos.
- Licencia Apache-2.0: permite uso comercial con atribucion y avisos, pero el autor restringe explicitamente el uso a fines educativos y de estudio.
- No apto para seguridad sismica, alertas tempranas ni decisiones de emergencia; para ello deben usarse guias oficiales de organismos geologicos y de emergencias.
- Sin soporte conocido de tool calling, agentes, vision ni modo de razonamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-seismology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-seismology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Kits del autor: https://drbrentallenjensen.gumroad.com
