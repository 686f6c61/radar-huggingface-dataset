# DICPlay/RusMind-Vspyshka

## Resumen

RusMind · Вспышка 4.7 es un modelo de lenguaje afinado a partir de google/gemma-4-E4B-it por el desarrollador DICPlay, orientado a inferencia local (on-device) sin conexión a internet y con foco en ruso e inglés. Se distribuye principalmente en formato GGUF para llama.cpp, LM Studio y Ollama, y forma parte de una familia de modelos denominada RusMind que abarca desde variantes pequeñas (Зёрнышко, Малыш) hasta otras mayores (Сокол, Знание). Según la model card, ocupa la segunda posición entre todos los modelos de menos de 10.000 millones de parámetros en el benchmark ruso MERA v2, con un 0,191 de puntuación global.

El modelo cuenta con 7.518.069.290 parámetros totales según los pesos safetensors, y está disponible en cuantizaciones desde 3,8 GB. Su propuesta central es ofrecer calidad en tareas en ruso (razonamiento, cultura y regiones de Rusia, comprensión de personas) en hardware de consumo, compitiendo con modelos de 24.000 a 33.000 millones de parámetros en algunos apartados del citado benchmark. La licencia es propietaria (rusmind-license) y requiere contacto con el autor para uso organizacional.

La relevancia actual del modelo radica en su posicionamiento dentro del ecosistema ruso de IA open weight: un fine-tune de un modelo base de Google, empaquetado para despliegue offline, con resultados publicados en MERA v2 frente a alternativas como Qwen3.5-9B, Gemma 4 E4B, T-lite y A-Vibe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E4B-it) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples cuantizaciones; tamano minimo citado de 3,8 GB) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | rusmind-license (propietaria, license: other) |
| Formato de pesos | GGUF (libreria gguf); repo de 145,3 GB con versiones guardadas |
| Modelo base | google/gemma-4-E4B-it |
| Pipeline | text-generation |
| Descargas | 10.371 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Se trata de un fine-tune (base_model_relation: finetune) de google/gemma-4-E4B-it, por lo que hereda la arquitectura del modelo base de Google, pero la model card no especifica si es un transformer denso, un MoE u otra variante, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO.

La informacion disponible se centra en el empaquetado y la evaluacion: el modelo se distribuye en formato GGUF para ejecucion local con llama.cpp, LM Studio y Ollama, y se ofrecen multiples versiones guardadas dentro del repositorio. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) mas alla de las heredadas del modelo base.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento y resolucion de tareas logicas (puntuacion MERA v2 en razonamiento: 0,385).
- Correccion de ortografia y puntuacion en ruso (SAGE: 0,719; signos de puntuacion: 0,760).
- Respuestas adoptando la voz de personajes (Characters: 0,537).
- Comprension lexica y semantica: relacion de palabras con el texto (LIMUR: 0,465) y palabras con significados opuestos (Enantiosemy: 0,373).
- Conocimiento de cultura y regiones de Rusia (0,228 en MERA v2).
- Comprension de personas y tareas humanocentricas (0,257 en MERA v2).
- Soporte de tool calling / function calling (GorillaHard: 0,302; herramienta elegida correctamente en el 86 % de los casos y robustez del 100 % frente a inyeccion de instrucciones, segun la model card).
- Seguimiento de instrucciones complejas (IFHard: 0,300).
- Comprension de humor (Humor: 0,196).
- Ejecucion on-device y offline, sin conexion a internet.
- Ayuda con estudio y codigo, segun la descripcion del autor.

## Casos de uso

- Asistente de escritura en ruso: correccion de ortografia y puntuacion en textos, aprovechando su puntuacion de 0,719 en SAGE y 0,760 en signos de puntuacion, adecuado para herramientas de edicion integradas en procesadores de texto.
- Atencion al cliente en ruso sobre dispositivo: despliegue offline en equipos locales para responder consultas conversacionales multitudinarias sin depender de la nube, con la ventaja de privacidad que aporta la inferencia local.
- Generacion de codigo asistida: el modelo puede integrarse en editores o pipelines de desarrollo para sugerencias de codigo y explicaciones, apoyandose en su capacidad de seguir instrucciones complejas (IFHard: 0,300).
- Automatizacion con herramientas y funciones: gracias al soporte de tool calling (GorillaHard: 0,302, con eleccion correcta de herramienta en el 86 % de los casos), puede emplearse en agentes que invocan APIs o funciones locales en flujos de trabajo automatizados.
- Educacion y tutoria en ruso: explicaciones paso a paso y ayuda con tareas escolares o universitarias, aprovechando su rendimiento en razonamiento (0,385) y en tareas humanocentricas (0,257).
- Aplicaciones de contenido cultural ruso: generacion de textos y respuestas con conocimiento de cultura y regiones de Rusia (0,228), util para medios, turismo o divulgacion.
- Asistentes de rol y entretenimiento: creacion de personajes conversacionales (Characters: 0,537) para videojuegos o experiencias interactivas ejecutadas localmente.

## Benchmarks y rendimiento

Resultados publicados en la model card para MERA v2 (octubre de 2026):

| Seccion MERA v2 | RusMind Vspyshka (7,5 mil M) | Qwen3.5-9B (9 mil M) | Gemma 4 E4B (8 mil M) | T-lite (8 mil M) | A-Vibe (8 mil M) |
|---|---|---|---|---|---|
| Puntuacion global | 0,191 | 0,186 | 0,170 | 0,130 | 0,113 |
| Razonamiento | 0,385 | 0,339 | 0,367 | 0,218 | 0,187 |
| Comprension de personas | 0,257 | 0,218 | 0,172 | 0,169 | 0,132 |
| Cultura y regiones de Rusia | 0,228 | 0,118 | 0,199 | 0,196 | 0,171 |

| Comparacion con modelos mayores | RusMind Vspyshka (7,5 mil M) | RuadaptQwen3-32B (32 mil M) | Zero-Mistral (24 mil M) |
|---|---|---|---|
| Puntuacion global | 0,191 | 0,163 | 0,160 |
| Razonamiento | 0,385 | 0,342 | 0,213 |
| Comprension de personas | 0,257 | 0,177 | 0,235 |

| Tarea especifica | Puntuacion |
|---|---|
| Correccion ortografica y de puntuacion (SAGE) | 0,719 |
| Signos de puntuacion | 0,760 |
| Respuestas como personajes (Characters) | 0,537 |
| Relacion palabra-texto (LIMUR) | 0,465 |
| Palabras con significados opuestos (Enantiosemy) | 0,373 |
| Logica (NewReasoning) | 0,330 |
| Preguntas de opcion multiple (RUBIN) | 0,328 |
| Tool calling (GorillaHard) | 0,302 |
| Instrucciones complejas (IFHard) | 0,300 |
| Humor | 0,196 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros benchmarks estandar fuera de MERA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el autor indica un tamano minimo de cuantizacion de 3,8 GB, lo que sugiere que las variantes mas pequenas pueden ejecutarse en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, segun la model card el modelo funciona en "PC potentes y telefonos insignia"; las cuantizaciones desde 3,8 GB son compatibles con GPUs consumer de gama media-alta.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (mencionados en la model card); formato GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Vspyshka 4.7 | 7,5 mil M | no disponible | 0,191 | rusmind-license (propietaria) | GGUF en Hugging Face |
| Qwen3.5-9B | 9 mil M | no disponible | 0,186 | no disponible | no disponible |
| Gemma 4 E4B | 8 mil M | no disponible | 0,170 | no disponible | no disponible |
| T-lite (T-Bank) | 8 mil M | no disponible | 0,130 | no disponible | no disponible |
| A-Vibe (Avito) | 8 mil M | no disponible | 0,113 | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia propietaria (rusmind-license): el uso comercial u organizacional requiere contactar con el autor; no es una licencia open source estandar.
- Idiomas limitados a ruso e ingles; el rendimiento en otros idiomas no esta documentado.
- Longitud de contexto no especificada, lo que dificulta planificar casos de uso con documentos largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo es un fine-tune de Gemma 4 E4B, por lo que puede heredar limitaciones y sesgos del modelo base de Google.
- La puntuacion global en MERA v2 (0,191) es modesta en terminos absolutos, aunque competitiva en su categoria; conviene validar en tareas concretas antes de produccion.
- El repositorio es grande (145,3 GB) por acumular multiples versiones guardadas; descargar solo los archivos necesarios.
- No se dispone de informacion sobre el proceso de entrenamiento, datos utilizados ni evaluaciones independientes fuera de MERA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Demo / prueba en linea: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo hermano RusMind Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo hermano RusMind Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo hermano RusMind Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo hermano RusMind Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo hermano RusMind Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
