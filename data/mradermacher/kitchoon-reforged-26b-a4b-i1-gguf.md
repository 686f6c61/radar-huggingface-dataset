# mradermacher/Kitchoon-Reforged-26B-A4B-i1-GGUF

## Resumen

Kitchoon-Reforged-26B-A4B-i1-GGUF es la cuantizacion GGUF realizada por mradermacher del modelo SubMaroon/Kitchoon-Reforged-26B-A4B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de tipo Gemma 4. Con 25.233.142.046 parametros totales y una activacion de aproximadamente 4B parametros (segun el sufijo A4B), esta disenado para inferencia conversacional y roleplay, con especial enfasis en entornos como SillyTavern, y presenta caracteristicas de modelo "uncensored" (etiqueta heretic).

El modelo base fue afinado a partir de un modelo Gemma 4 y entrenado con datasets como OpenAssistant/oasst2, HuggingFaceH4/no_robots, openbmb/UltraData-SFT-2605 y openai/gsm8k. La cuantizacion imatrix (i1) proporciona versiones optimizadas para distintos niveles de compresion, desde Q2_K hasta Q6_K, permitiendo ejecutar el modelo en hardware consumer con VRAM limitada.

El repositorio tiene un tamano de 49.9 GB y esta publicado bajo licencia Apache 2.0. Su relevancia actual radica en que ofrece una alternativa MoE de ~26B con activacion reducida (~4B), lo que permite un equilibrio entre calidad de generacion y requisitos computacionales, con soporte para despliegue local mediante llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), basada en Gemma 4 |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4B (segun sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) |
| Tamano del repositorio | 49.9 GB |
| Modelo base | SubMaroon/Kitchoon-Reforged-26B-A4B |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) basada en Gemma 4, con 25.233.142.046 parametros totales y aproximadamente 4B parametros activos por token, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano. La etiqueta "gemma4" indica que el modelo base pertenece a la familia Gemma 4 de Google, aunque no se dispone de detalles adicionales sobre la configuracion exacta de expertos, numero de capas o mecanismo de atencion.

El entrenamiento incluye datos de OpenAssistant/oasst2, HuggingFaceH4/no_robots, openbmb/UltraData-SFT-2605 y openai/gsm8k, lo que sugiere un proceso de ajuste supervisado (SFT) orientado a conversacion, instrucciones y razonamiento matematico. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta "heretic" y "uncensored" indica que el modelo ha sido modificado para reducir filtros de contenido, lo cual es una innovacion destacable en el contexto de roleplay.

## Capacidades

- Generacion de texto conversacional y roleplay, optimizado para entornos como SillyTavern.
- Razonamiento y matematicas basicas, con datos de entrenamiento que incluyen GSM8K.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Modelo "uncensored" con filtros reducidos, orientado a generacion sin restricciones tematicas.
- Soporte de vision segun la model card ("This is a vision model"), aunque los archivos mmproj se encuentran en el repositorio estatico.
- Soporte multilingue limitado al ingles.
- No se especifica soporte de tool calling ni function calling en la informacion disponible.
- No se especifica soporte de agentes ni multi-step reasoning en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado para conversacion y roleplay, con filtros reducidos, lo que lo hace adecuado para entornos de ficcion interactiva como SillyTavern donde se requiere coherencia de personaje y menor censura.
- Asistente conversacional local: al ser un MoE con ~4B parametros activos, puede ejecutarse en hardware consumer mediante llama.cpp u Ollama, ofreciendo respuestas conversacionales sin depender de APIs externas.
- Generacion de texto creativo sin restricciones: la etiqueta "uncensored" permite generar contenido narrativo o creativo que otros modelos rechazarian por politicas de contenido.
- Prototipado de chatbots: su licencia Apache 2.0 permite uso comercial y modificacion, facilitando el desarrollo de prototipos de chatbots en ingles.
- Investigacion sobre modelos MoE: el modelo sirve como caso de estudio para evaluar el rendimiento de arquitecturas MoE de ~26B con activacion reducida en tareas conversacionales.
- Inferencia en entornos con VRAM limitada: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en GPUs consumer con 8-12 GB de VRAM, aunque con perdida de calidad.
- Evaluacion de tecnicas de cuantizacion imatrix: el repositorio incluye el archivo imatrix, util para investigadores que quieran generar sus propias cuantizaciones y comparar calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; segun el tamano de las cuantizaciones (desde IQ1_S hasta Q6_K) y los 25.2B parametros totales, las versiones Q4_K_M rondarian los 15-16 GB, mientras que IQ2/IQ3 podrian situarse en 8-12 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, GPUs con 24 GB (RTX 3090/4090) o superiores (A100, H100) serian adecuadas para cuantizaciones medias-altas.
- Cabe en GPU consumer: si, en cuantizaciones bajas (IQ2/IQ3) en GPUs de 8-12 GB; en cuantizaciones Q4/Q5 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio es compatible con endpoints (tag "endpoints_compatible").
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kitchoon-Reforged-26B-A4B-i1-GGUF | 25.2B (MoE, ~4B activos) | no disponible | Apache 2.0 | GGUF en HF |
| SubMaroon/Kitchoon-Reforged-26B-A4B | 25.2B (MoE) | no disponible | Apache 2.0 | HF (formato original) |
| mradermacher/Kitchoon-Reforged-26B-A4B-GGUF | 25.2B (MoE) | no disponible | Apache 2.0 | GGUF estatico en HF |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- La etiqueta "uncensored" y "heretic" implica filtros de contenido reducidos, lo que puede generar contenido inapropiado o sesgado; no es adecuado para aplicaciones en produccion sin moderacion adicional.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan evaluar su fiabilidad.
- La longitud de contexto no esta documentada, lo que limita su uso en tareas que requieran ventanas largas.
- El modelo es una cuantizacion GGUF; las versiones de baja precision (IQ1/IQ2) pueden degradar significativamente la calidad.
- Aunque la licencia es Apache 2.0, el modelo base y los datasets de entrenamiento pueden tener sus propias restricciones; se recomienda revisar las licencias de los datasets (oasst2, no_robots, UltraData-SFT-2605, gsm8k).
- No se especifica soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El modelo es de tipo vision segun la model card, pero los archivos mmproj no estan incluidos en este repositorio (estan en el repositorio estatico), por lo que la funcionalidad de vision requiere descargas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kitchoon-Reforged-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/SubMaroon/Kitchoon-Reforged-26B-A4B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Kitchoon-Reforged-26B-A4B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Kitchoon-Reforged-26B-A4B-i1-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
