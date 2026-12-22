# BakkiAI/bakki-1.0

## Resumen

Bakki 1.0 es un modelo de generacion de texto en ruso desarrollado por BakkiAI, presentado como un asistente orientado a desarrolladores. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen2.5-1.5B-Instruct, entrenado sobre un dataset propio segun indica el autor en la model card. El modelo cuenta con 1.543.714.304 parametros y se distribuye en formato GGUF, lo que facilita su ejecucion en entornos locales.

La relevancia de este lanzamiento reside en su enfoque especifico en el idioma ruso para tareas de asistencia al desarrollador, un nicho con menos oferta de modelos ajustados que el ingles. Al estar bajo licencia Apache 2.0 y derivar de Qwen2.5-1.5B-Instruct, hereda una arquitectura transformer densa de tamano compacto, adecuada para inferencia en hardware de consumo.

No obstante, la informacion publicada es muy limitada: la model card apenas describe el proceso de entrenamiento, no detalla el dataset utilizado ni ofrece resultados de benchmarks, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-1.5B-Instruct, un transformer denso de aproximadamente 1,5 mil millones de parametros. La model card indica que el entrenamiento se realizo sobre un dataset propio del autor, pero no se especifica el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO.

No se documentan innovaciones tecnicas adicionales, metodos de decodificacion especulativa ni modificaciones sobre la arquitectura base. Tampoco se detalla si el ajuste fue supervisado (SFT) o si incluyo etapas de preferencia.

## Capacidades

- Generacion de texto conversacional en ruso, segun la etiqueta `conversational` del repositorio.
- Asistencia orientada a desarrolladores, segun la descripcion de la model card.
- Hereda las capacidades base de Qwen2.5-1.5B-Instruct (razonamiento basico, codigo y matematicas), aunque no se documenta su rendimiento tras el ajuste.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ruso; no se confirma soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistencia a desarrolladores en ruso: el modelo puede responder preguntas tecnicas y explicar conceptos de programacion en ruso, aprovechando su ajuste especifico para este idioma y su origen en un modelo instruct.
- Chat conversacional local: al distribuirse en GGUF, puede ejecutarse en equipos de desarrollo sin GPU dedicada mediante Ollama, sirviendo como asistente de documentacion o consultas rapidas.
- Generacion de fragmentos de codigo con comentarios en ruso: util para equipos que trabajan con bases de codigo documentadas en ruso y necesitan completar o explicar funciones.
- Prototipado de asistentes integrados en IDE: su tamano compacto (~1,5B) permite integrarlo en extensiones locales con baja latencia, aunque sin garantias de calidad documentadas.
- Traduccion y reformulacion de textos tecnicos hacia ruso: puede emplearse para adaptar documentacion tecnica en ingles a ruso, con la cautela de que no hay evaluacion publicada de calidad.
- Educacion y aprendizaje de programacion en ruso: el modelo puede actuar como tutor basico para estudiantes rusohablantes, siempre con supervision humana dada la ausencia de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB en cuantizacion Q4 para un modelo de 1,5B; aproximadamente 3 GB en FP16 (estimacion basada en el tamano de parametros, no en datos del autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en cuantizaciones bajas; el modelo tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en equipos sin GPU mediante llama.cpp.
- Opciones de despliegue: Ollama (la model card incluye una seccion de arranque via Ollama), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bakki 1.0 | ~1,5B | No disponible | Ruso | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (segun documentacion de Qwen) | Multilingue | Apache 2.0 | Safetensors y GGUF |
| Saiga 2 / modelos rusos ajustados sobre Qwen o Llama | Variable | Variable | Ruso | Variable | Hugging Face |

Bakki 1.0 comparte base y licencia con Qwen2.5-1.5B-Instruct, del que se diferencia por el ajuste al ruso y la distribucion exclusiva en GGUF. Frente a otros ajustes rusos de la comunidad, no hay datos publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que no se recomienda su uso en produccion sin evaluacion propia.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el tamano y los posibles sesgos del dataset propio empleado.
- Riesgo de alucinacion: inherente a los modelos de 1,5B, especialmente en tareas de codigo y datos factuales.
- Contexto no especificado: se desconoce la ventana maxima efectiva tras el ajuste.
- Solo ruso declarado: no se garantiza un funcionamiento correcto en castellano ni en otros idiomas.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de soporte o mantenimiento comunitario.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad de validar el modelo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/BakkiAI/bakki-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ollama: https://ollama.com
