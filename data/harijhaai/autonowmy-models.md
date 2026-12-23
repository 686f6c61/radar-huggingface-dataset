# harijhaai/autonowmy-models

## Resumen

Autonowmy models es un repositorio de builds compilados para el Apple Neural Engine de dos modelos derivados de la familia Gemma, pensados para ejecutarse en local en la app de iPhone Allison (iOS 27.3 o posterior). El autor, harijhaai, no modifica los pesos originales: exporta y compila los modelos de Google con la herramienta Core AI de Apple para que funcionen en el chip Neural Engine de los SoC A18 y A18 Pro.

El repositorio incluye dos variantes: AllisonE4B, basada en google/gemma-4-E4B-it-qat-mobile-transformers (modelo generalista con cuantización QAT), y MedllisonE4B, basada en google/medgemma-2-E4B-it (modelo orientado a dominio sanitario, solo texto). Ambas usan una ventana de contexto de 8K tokens y están compiladas para la arquitectura `h17p`.

Su relevancia radica en que demuestra un flujo de despliegue on-device real sobre hardware de consumo (iPhone), con compilación ahead-of-time para Neural Engine y distribución gestionada por la propia aplicación, en lugar de descarga manual desde Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E4B); compilado para Apple Neural Engine |
| Parametros totales | no disponible (el sufijo E4B sugiere ~4B efectivos, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | QAT (quantization-aware training) en el modelo base; cuantizacion final del build no detallada |
| Idiomas soportados | no disponible |
| Licencia | other: Gemma Terms of Use (AllisonE4B) y Health AI Developer Foundations (MedllisonE4B) |
| Formato de pesos | Builds compilados Core AI para Neural Engine (archivos listados en `<model>-<arch>.json`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Los modelos subyacentes pertenecen a la familia Gemma 4 E4B de Google. AllisonE4B parte de google/gemma-4-E4B-it-qat-mobile-transformers, una variante instruction-tuned con cuantizacion aware training (QAT) disenada para despliegue movil. MedllisonE4B parte de google/medgemma-2-E4B-it, un modelo de dominio medico derivado de Gemma y ajustado para tareas sanitarias de texto.

El trabajo de este repositorio no es de entrenamiento sino de exportacion y compilacion: los pesos se exportan con `coreai-models` (`models/gemma4/export.py --max-context-length 8192`) y se compilan ahead-of-time con `xcrun coreai-build compile --platform iOS --architecture h17p --preferred-compute neural-engine` usando Xcode 27.3. No se han modificado los pesos originales. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto en local sobre iPhone, con contexto de hasta 8192 tokens.
- AllisonE4B: modelo generalista instruction-tuned, adecuado para conversacion y asistencia general.
- MedllisonE4B: modelo de dominio sanitario, solo texto, orientado a consultas y contenido medico (no es dispositivo medico ni de grado clinico).
- Ejecucion on-device en Apple Neural Engine (SoC A18 y A18 Pro), sin dependencia de red.
- Integracion en app iOS mediante Core AI (iOS 27.3 o posterior); la app descarga los modelos desde Ajustes.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente general embebido en la app Allison: AllisonE4B puede gestionar conversaciones multi-turno con hasta 8K tokens de contexto directamente en el Neural Engine del iPhone, sin enviar datos a la nube.
- Consultas de dominio sanitario en local: MedllisonE4B permite responder preguntas de caracter medico dentro de la app con procesamiento on-device, util para escenarios de privacidad donde no se quiere transmitir informacion sensible.
- Funcionamiento sin conectividad: al estar compilados para ejecucion local, ambos modelos sirven en modo avion o en entornos sin red, manteniendo la funcionalidad de la app.
- Prototipado de despliegue movil con Core AI: el repositorio sirve como referencia reproducible de exportacion (`export.py`) y compilacion (`coreai-build compile`) para llevar modelos Gemma a iOS.
- Evaluacion de modelos QAT en hardware Apple: util para medir comportamiento real de Gemma 4 E4B cuantizado en A18/A18 Pro antes de integrarlo en productos propios.
- Base para aplicaciones de salud con requisitos de privacidad: MedllisonE4B puede emplearse como componente de asistencia textual en apps sanitarias, siempre con revision profesional y cumpliendo los terminos de Health AI Developer Foundations.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: iPhone con SoC Apple A18 o A18 Pro (arquitectura `h17p`), ejecutando iOS 27.3 o posterior.
- Aceleracion: Apple Neural Engine (compilacion con `--preferred-compute neural-engine`).
- VRAM/RAM estimada: no disponible en la informacion proporcionada (el tamano del repo es de 9.4 GB, que incluye todos los builds).
- Cabe en GPU consumer: no aplica; los builds estan orientados exclusivamente a Neural Engine de Apple, no a GPU de escritorio.
- Opciones de despliegue: Core AI de Apple (libreria `coreai`), integrado en la app Allison; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AllisonE4B (este repo) | no disponible (~4B segun nombre) | 8192 | Core AI / Neural Engine iOS | Gemma Terms of Use | Hugging Face (builds compilados) |
| google/gemma-4-E4B-it-qat-mobile-transformers | no disponible | no disponible | Transformers (original) | Gemma Terms of Use | Hugging Face |
| MedllisonE4B (este repo) | no disponible | 8192 | Core AI / Neural Engine iOS | Health AI Developer Foundations | Hugging Face (builds compilados) |
| google/medgemma-2-E4B-it | no disponible | no disponible | Transformers (original) | Health AI Developer Foundations | Hugging Face |

Los modelos de este repositorio son builds compilados de los dos modelos base listados; la diferencia principal es el formato de despliegue (Core AI para iOS) y no los pesos ni el rendimiento del modelo en si.

## Limitaciones y advertencias

- No son modelos nuevos: son compilados de pesos de Google sin modificaciones; cualquier limitacion de Gemma 4 E4B o MedGemma 2 E4B aplica igualmente.
- MedllisonE4B no es un dispositivo medico ni tiene grado clinico; su salida no debe usarse para diagnosticar o tratar sin revision de un profesional cualificado.
- Restricciones de licencia: AllisonE4B se rige por Gemma Terms of Use y la Gemma Prohibited Use Policy; MedllisonE4B por Health AI Developer Foundations. El uso comercial esta condicionado a esos terminos.
- Dependencia de plataforma: los builds solo funcionan en iOS 27.3+ sobre A18/A18 Pro; no son portables a otros entornos sin reexportar.
- Contexto limitado a 8192 tokens.
- Idiomas soportados no especificados en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero heredados de los modelos base.
- Repositorio con muy baja adopcion (9 descargas, 0 likes) y creado recientemente; sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harijhaai/autonowmy-models
- Modelo base AllisonE4B: https://huggingface.co/google/gemma-4-E4B-it-qat-mobile-transformers
- Modelo base MedllisonE4B: https://huggingface.co/google/medgemma-2-E4B-it
- Core AI de Apple: https://github.com/apple/coreai-models
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Health AI Developer Foundations terms: https://developers.google.com/health-ai-developer-foundations/terms
