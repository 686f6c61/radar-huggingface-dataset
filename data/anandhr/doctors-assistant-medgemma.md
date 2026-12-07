# Anandhr/doctors-assistant-medgemma

## Resumen

MedGemma 2 E4B (LiteRT-LM) para Doctor's Assistant es una copia sin modificar del archivo `medgemma-2-e4b-it.litertlm` publicado originalmente en el repositorio `litert-community/medgemma-2-e4b-it-litert-lm`. El autor del repositorio (Anandhr) lo redistribuye como artefacto de soporte para una aplicacion Android denominada Doctor's Assistant, sin aportar pesos nuevos ni ajustes propios. Se trata, por tanto, de una redistribucion de un modelo medico de Google empaquetado en formato LiteRT-LM para su ejecucion en dispositivos moviles.

El modelo subyacente pertenece a la familia MedGemma 2, derivada de la linea Gemma de Google y orientada a tareas clinicas. El sufijo E4B indica una variante de eficiencia con aproximadamente 4 mil millones de parametros efectivos, pensada para inferencia local en telefonos y tablets. El archivo ocupa 4,7 GB, coherente con un empaquetado LiteRT-LM que incluye pesos y metadatos de ejecucion.

La relevancia de esta ficha es limitada: no hay model card tecnica propia, no se publican benchmarks ni detalles de arquitectura en el repositorio, y la licencia es la Health AI Developer Foundations Terms of Use de Google, con una politica de uso prohibido asociada. Cualquier evaluacion tecnica debe remitirse al repositorio original de LiteRT-LM y a la documentacion oficial de MedGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MedGemma 2; familia Gemma de Google) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la nomenclatura E4B sugiere ~4B efectivos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (empaquetado LiteRT-LM; cuantizacion interna no declarada) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (license: other) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamano del artefacto | 4.692.606.976 bytes (4,7 GB) |
| SHA-256 | `559f7104cf562b26d201019879ab3f122b5566817915bdb3b86099c3e6f4d793` |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) en la informacion disponible. El nombre del modelo base (MedGemma 2 E4B IT) sugiere una variante instruction-tuned de la familia MedGemma 2, pero el repositorio no documenta detalles tecnicos.

El unico dato estructural verificable es el formato de distribucion: LiteRT-LM, el runtime de Google para ejecutar modelos de lenguaje en dispositivos (Android, principalmente). Este empaquetado implica que los pesos han sido convertidos y posiblemente cuantizados para inferencia on-device, pero no se especifica el esquema de cuantizacion ni el grafo exacto. Para conocer la arquitectura real hay que consultar el repositorio original `litert-community/medgemma-2-e4b-it-litert-lm` y la documentacion de MedGemma.

## Capacidades

- Generacion de texto orientada a dominios medicos y sanitarios, segun la denominacion del modelo base.
- Modo instruction-tuned (sufijo IT), lo que implica soporte de instrucciones en lenguaje natural.
- Inferencia on-device mediante LiteRT-LM, disenada para ejecucion local en Android.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso

- Asistente clinico en aplicaciones Android: el empaquetado LiteRT-LM permite integrar el modelo en una app movil para responder consultas sanitarias sin conexion, ejecutando la inferencia en el propio dispositivo.
- Triage inicial de sintomas: el modelo puede generar respuestas orientativas a partir de descripciones de sintomas introducidas por el usuario, siempre con supervision profesional y avisos claros de que no sustituye una consulta medica.
- Educacion sanitaria para pacientes: generacion de explicaciones en lenguaje natural sobre terminos medicos, procedimientos o cuidados basicos, aprovechando el ajuste instruction del modelo base.
- Soporte a personal sanitario en entornos con conectividad limitada: al ejecutarse localmente, el modelo puede usarse en zonas rurales o ambulancias sin depender de la nube.
- Prototipado de asistentes medicos: el artefacto sirve como base para desarrolladores que quieran experimentar con MedGemma 2 en Android sin tener que convertir los pesos ellos mismos.
- Investigacion sobre inferencia on-device en salud: util para medir latencia, consumo de memoria y calidad de respuestas de un modelo medico de ~4B en hardware movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto pesa 4,7 GB, por lo que se requiere al menos ese espacio en almacenamiento y una cantidad de memoria comparable para cargarlo en inferencia.
- GPU recomendadas: no aplica en el sentido tradicional; LiteRT-LM esta pensado para aceleradores moviles (GPU/NPU de Android). En escritorio no se documenta soporte.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato `.litertlm` no es directamente consumible por runtimes de escritorio como llama.cpp o vLLM.
- Opciones de despliegue: LiteRT-LM (runtime oficial de Google para Android). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B (este repo, redistribucion) | no disponible (~4B efectivos segun nomenclatura) | no disponible | LiteRT-LM | Health AI Developer Foundations | Hugging Face (copia) |
| MedGemma 2 E4B IT (original) | no disponible | no disponible | LiteRT-LM | Health AI Developer Foundations | Hugging Face (litert-community) |
| Gemma 2 2B IT | 2B | no disponible en esta ficha | safetensors, GGUF | Gemma Terms of Use | Hugging Face |
| Meditron / modelos medicos abiertos | variable | variable | safetensors, GGUF | variable | Hugging Face |

La comparativa es limitada porque no se dispone de datos de rendimiento del modelo en la informacion proporcionada. La diferencia principal frente a alternativas es el formato LiteRT-LM, que restringe el despliegue a entornos compatibles con el runtime de Google.

## Limitaciones y advertencias

- No es un modelo nuevo ni ajustado: es una copia byte a byte del artefacto original, por lo que no aporta mejoras sobre el repositorio de origen.
- Ausencia total de documentacion tecnica: sin arquitectura, contexto, idiomas ni benchmarks declarados en el repositorio.
- Licencia restrictiva: la Health AI Developer Foundations Terms of Use incluye una politica de uso prohibido que debe revisarse antes de cualquier uso comercial o clinico.
- Riesgo de alucinacion: cualquier modelo de lenguaje medico puede generar informacion incorrecta; no debe usarse como sustituto del juicio clinico.
- Sesgos: no documentados en la informacion disponible, pero plausibles en cualquier modelo entrenado con datos clinicos.
- Limitaciones de despliegue: el formato `.litertlm` no es compatible con los runtimes de servidor habituales, lo que limita su uso a Android o entornos LiteRT.
- El autor declara no estar afiliado ni respaldado por Google; la responsabilidad del uso recae en el desarrollador.
- Fecha de creacion del repositorio: 2026-12-07, sin actualizaciones posteriores registradas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Anandhr/doctors-assistant-medgemma
- Repositorio original del artefacto: https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Terminos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de uso prohibido: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
