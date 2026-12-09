# DICPlay/RusMind-Malysh-4.7

## Resumen

RusMind-Malysh-4.7 (tambien conocido como "Malysh", que en ruso significa "pequeno") es un modelo de lenguaje de 752 millones de parametros desarrollado por DICPlay, un laboratorio ruso centrado en modelos de IA para el idioma ruso. Forma parte de la familia RusMind 4.7, una linea de modelos que va desde 0,75 mil millones hasta 8,9 mil millones de parametros, y se posiciona como la variante mas compacta orientada a ejecucion en dispositivo (on-device) y completamente offline.

El modelo se construye sobre Qwen/Qwen3.5-0.8B como base, lo que le proporciona una arquitectura transformer densa con aproximadamente 0,75 mil millones de parametros totales. Su propuesta de valor es ofrecer capacidades conversacionales, conocimiento cultural e historico de Rusia, correccion ortografica y generacion de codigo simple en un paquete que cabe en telefonos de gama baja, portatiles sin GPU y dispositivos embebidos.

Es relevante ahora porque demuestra que modelos muy pequenos pueden competir en tareas especificas de dominio (cultura rusa, ortografia, instrucciones complejas) con modelos varias veces mayores, segun los resultados publicados en el benchmark MERA v2. Su licencia propietaria (rusmind-license) y su enfoque en el mercado ruso lo diferencian de las alternativas genericas de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 (0,75 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (formatos disponibles; niveles no especificados) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | rusmind-license (propietaria, con opcion de licencia para organizaciones) |
| Formato de pesos | safetensors, GGUF |
| Tamano del repositorio | 2,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso heredado de Qwen3.5-0.8B, con 752 millones de parametros totales. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni si se emplearon tecnicas como decodificacion especulativa o atencion lineal. El modelo se distribuye en formato safetensors para transformers y en GGUF para su uso con llama.cpp, Ollama y LM Studio.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. La model card menciona que el modelo "sabe de Rusia" (historia, cultura, regiones, pueblos y tradiciones) y que es gramaticalmente competente en ruso, lo que sugiere un ajuste especifico sobre datos rusos, pero no se detallan los metodos ni los volumenes de datos empleados.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Conocimiento cultural e historico de Rusia: historia, regiones, pueblos y tradiciones.
- Correccion ortografica y de puntuacion en ruso (mencionada en la model card).
- Generacion de codigo simple en HTML, Python y JavaScript.
- Seguimiento de instrucciones complejas y llamada a herramientas (tool calling), segun la model card.
- Ejecucion completamente offline, sin necesidad de conexion a internet.
- Capacidades de razonamiento basico y tareas agenticas (puntuacion de 0,030 en MERA v2 en tareas agenticas).
- No se menciona soporte de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente personal offline en telefonos de gama baja: el modelo cabe en dispositivos con recursos limitados y funciona sin conexion, lo que permite usarlo como asistente conversacional en entornos sin cobertura o con preocupaciones de privacidad.
- Correccion ortografica y de puntuacion en ruso: adecuado para integrarse en editores de texto o herramientas de escritura que necesiten revisar gramatica y ortografia en ruso sin depender de servicios en la nube.
- Generacion de codigo simple en entornos educativos: puede ayudar a estudiantes a escribir fragmentos de HTML, Python o JavaScript en dispositivos sin GPU, con fines de aprendizaje o prototipado rapido.
- Chatbot de atencion al cliente en ruso para pymes: al ejecutarse localmente, permite desplegar un asistente conversacional en infraestructura propia sin costes de API ni envio de datos a terceros.
- Asistente cultural y educativo: puede responder preguntas sobre historia, geografia y tradiciones de Rusia, util en aplicaciones educativas o de turismo.
- Integracion en dispositivos embebidos y sistemas de automatizacion del hogar: su tamano reducido y su capacidad offline lo hacen apto para tareas de procesamiento de lenguaje natural en hardware limitado.
- Prototipado rapido de aplicaciones de NLP en ruso: sirve como modelo de referencia para validar ideas antes de escalar a modelos mayores de la familia RusMind.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark MERA v2 (Multimodal Evaluation for Russian-language Architectures), un ranking independiente gestionado por la Alianza en el ambito de la IA en Rusia. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Benchmark (MERA v2) | RusMind-Malysh (0,75B) | Referencia citada |
|---|---|---|
| Cultura y regiones de Rusia | 0,192 | Superior a Qwen3.5-9B, Gemma 4 E4B/E2B, A-Vibe, RuadaptQwen3-8B, meno-lite y LFM2.5 |
| Puntuacion global | 0,087 | Superior a GFusion-10B y SmolLM-3B; cercano a Gemma 4 E4B (8B) |
| Razonamiento | 0,158 | Superior a GFusion-10B y SmolLM-3B |
| Tareas agenticas | 0,030 | Superior a Gemma 4 E4B, Zero-Mistral-Small (24B), GFusion-10B y meno-lite |

No se dispone de los valores numericos exactos de los modelos de referencia en la informacion proporcionada, solo de las comparaciones cualitativas indicadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,75 mil millones de parametros, en cuantizacion de 4 bits (GGUF Q4) ocuparia aproximadamente 0,5-0,7 GB; en FP16, alrededor de 1,5 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos oficiales.
- GPU recomendadas: no se especifican. Por su tamano, puede ejecutarse en CPU y en GPUs de gama baja. Una RTX 3060 o superior permitiria inferencia rapida, pero no es necesaria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPUs convencionales.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio (GGUF). La model card menciona explicitamente compatibilidad con LM Studio, Ollama y llama.cpp.
- Latencia y throughput estimados: no disponibles. Al ser un modelo pequeno, se espera una latencia baja en hardware modesto, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind-Malysh 4.7 | 0,75B | No disponible | 0,087 | rusmind-license (propietaria) | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | No disponible | Hugging Face |
| Gemma 4 E2B | 5B | No disponible | No disponible (inferior en cultura y agentes segun la model card) | No disponible | No disponible |
| SmolLM-3B | 3B | No disponible | Inferior en global y razonamiento segun la model card | No disponible | No disponible |

No se dispone de datos numericos completos de los modelos comparables en la informacion proporcionada. Las comparaciones cualitativas indican que Malysh supera en cultura rusa y tareas agenticas a modelos de hasta 9 mil millones de parametros, aunque su puntuacion global (0,087) es modesta en terminos absolutos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado con datos centrados en Rusia, puede presentar sesgos culturales y geograficos.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion incorrecta o inventada, especialmente en tareas de conocimiento factual fuera de su dominio de entrenamiento.
- Limitaciones de contexto: no se ha publicado la longitud de contexto soportada, lo que impide evaluar su idoneidad para tareas que requieran ventanas largas.
- Limitaciones de idioma: solo soporta ruso e ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- Restricciones de licencia: la licencia rusmind-license es propietaria y no es de codigo abierto. El uso comercial puede requerir una licencia especifica para organizaciones, que debe solicitarse al autor.
- Caveats para produccion: el modelo es muy pequeno (0,75B), por lo que su capacidad de razonamiento complejo y su fiabilidad en tareas de alta precision son limitadas. No se recomienda para aplicaciones criticas sin validacion humana.
- La model card incluye afirmaciones promocionales sobre el rendimiento de otros modelos de la familia (Sokol, Vspyshka) que no han sido verificadas de forma independiente en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Sitio web oficial: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo hermano (Sokol 4.7): https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo hermano (Vspyshka 4.7): https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Modelo hermano (Zernyshko 2.0.1): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo hermano (Momentum): https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo hermano (Znanie): https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
