# mradermacher/LFM3-Omni-Reasoning-Uncensored-GGUF

## Resumen

LFM3-Omni-Reasoning-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo multimodal mrzenin/LFM3-Omni-Reasoning-Uncensored, un derivado de la familia Liquid Foundation Models (LFM3) de Liquid AI orientado a tareas de razonamiento y procesamiento omnicanal (audio, vision y texto, incluyendo speech-to-speech). El autor de esta conversion es mradermacher, que publica cuantizaciones estaticas listas para usar con llama.cpp y otros runtimes compatibles con GGUF.

El modelo cuenta con 1.728.801.600 parametros en sus pesos completos, lo que lo situa en la categoria de modelos de ~1.7B aptos para despliegue en hardware de consumo y en el borde (edge). Su propuesta de valor es combinar capacidades multimodales (audio y vision ademas de texto), soporte para 23 idiomas y un modo de razonamiento, todo en un tamano reducido y con cuantizaciones que van desde 0,9 GB (Q2_K) hasta 3,6 GB (f16).

La relevancia actual radica en que las cuantizaciones GGUF permiten ejecutar un modelo omnimodal conversacional en GPUs consumer y en dispositivos edge, algo poco comun en modelos de esta categoria. La variante "Uncensored" del modelo base indica que se ha reducido el filtrado de contenido en el ajuste, lo que condiciona su uso en produccion por motivos de seguridad y cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Liquid LFM3 (tag `liquid`, `lfm3`, `lfm3-omni`); detalles concretos de la arquitectura no disponibles |
| Parametros totales | 1.728.801.600 (~1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | 23: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelos base en safetensors segun library_name transformers |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM3 de Liquid AI, etiquetada con tags que apuntan a un diseño multimodal ("omni") con soporte de audio, vision y speech-to-speech, y con un componente de razonamiento. Los metadatos del Hub no aportan detalles sobre la arquitectura interna concreta (tipo de capas, mecanismo de atencion, uso de SSM o atencion lineal), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO. No se dispone de informacion verificada al respecto.

La variante cuantizada es una conversion estatica de los pesos de mrzenin/LFM3-Omni-Reasoning-Uncensored realizada con el flujo de conversion a GGUF de mradermacher (convert_type: hf). El sufijo "Uncensored" indica que el modelo base proviene de un ajuste que reduce las capas de moderacion del modelo original, pero no se detalla en la informacion disponible que tecnica de ajuste se empleo. El repo incluye ficheros mmproj (multi-modal supplement) en f16 y Q8_0 para habilitar las entradas de audio y vision en runtimes GGUF.

## Capacidades

- Generacion de texto y razonamiento (marcado con el termino "Reasoning" en el nombre).
- Capacidades multimodales "omni": audio, vision y speech-to-speech segun los tags del modelo.
- Soporte de conversacion multi-turno (tag `conversational`).
- Capacidades multilingues sobre 23 idiomas, incluyendo castellano (es), ingles, arabe, chino, aleman, frances, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso, polaco, danes, griego, fines, hebreo, neerlandes, sueco y turco.
- Orientado a despliegue en el borde (`edge`), por su tamano reducido (~1.7B parametros).
- Compatible con endpoints (`endpoints_compatible`) y con la libreria transformers (modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita en la informacion proporcionada.
- Modo "thinking": no se menciona de forma explicita en la informacion disponible.

## Casos de uso

- Asistente de voz conversacional en el borde: el modelo soporta speech-to-speech y audio, lo que permite desplegar un asistente hablado en local sin depender de un servicio en la nube, usando las cuantizaciones Q4_K_M (~1.2 GB) en una GPU consumer o incluso en un dispositivo con acelerador de inferencia.
- Transcripcion y analisis de audio en local: con el fichero mmproj y las cuantizaciones Q8_0/Q4, se puede procesar audio para extraer informacion, resumir reuniones o generar respuestas, manteniendo los datos en el dispositivo.
- Procesamiento de documentos con imagenes: la capacidad de vision permite extraer texto e informacion de capturas, facturas o formularios en un flujo confidencial sin salida a la nube.
- Chatbot multilingue para atencion al cliente: con soporte de 23 idiomas (incluido castellano) y modo conversacional, puede gestionar interacciones en varios idiomas desde un unico despliegue compacto.
- Generacion de codigo asistida en entornos sin conexion: al ser un modelo de ~1.7B, puede usarse como asistente de autocompletado o generacion de fragmentos de codigo en IDE locales con llama.cpp, siempre que el caso no exija un modelo mayor.
- Experimentacion con modelos "uncensored" en investigacion: util para estudiar comportamiento de modelos con menor filtrado de contenido en entornos controlados de investigacion y para benchmarking de alineacion.
- Prototipado rapido de aplicaciones omnimodales: la disponibilidad de quants de 0,9 a 3,6 GB permite iterar en portatiles y estaciones de trabajo sin grandes inversiones en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): desde ~0,9 GB con Q2_K hasta ~3,6 GB con f16; Q4_K_M (~1,2 GB) y Q8_0 (~1,9 GB) son las opciones equilibradas recomendadas por el cuantizador. Hay que sumar el mmproj (~0,6-1,0 GB) si se usan entradas multimodales.
- GPU recomendadas: por el tamano (~1.7B) y el rango de pesos, cabe holgadamente en cualquier GPU consumer moderna (RTX 3060/4060 en adelante) e incluso en GPUs integradas o dispositivos edge con al menos 2-4 GB de memoria disponible; no requiere A100 ni H100.
- Cabe en consumer GPU: si, en practicamente todas las GPU consumer con >=4 GB de VRAM usando cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF (Ollama, lmstudio, kobold.cpp, entre otros); el modelo base tambien es compatible con transformers. La cuantizacion i1 (imatrix) esta en un repo aparte.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-Reasoning-Uncensored-GGUF | ~1.7B | no disponible | texto, audio, vision | lfm1.0 | GGUF en el Hub |
| Modelo base mrzenin/LFM3-Omni-Reasoning-Uncensored | ~1.7B (presumible) | no disponible | texto, audio, vision | no disponible en la ficha | Hugging Face |
| Otras alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para establecer comparativas cuantitativas con modelos similares.

## Limitaciones y advertencias

- Variante "Uncensored": el ajuste reduce los filtros de contenido del modelo original, lo que implica riesgo de generar contenido sensible o inapropiado. No es recomendable para produccion orientada a usuarios finales sin moderacion adicional.
- Riesgo de alucinacion: como cualquier modelo generativo de ~1.7B, puede producir respuestas incorrectas o inventadas, especialmente en tareas de razonamiento complejo o matematicas.
- Tamano reducido: con ~1.7B parametros, su capacidad de razonamiento y conocimiento factual es limitada frente a modelos mucho mayores; puede fallar en tareas que exijan contexto amplio o precision alta.
- Longitud de contexto no disponible: no se puede garantizar el soporte para conversaciones largas o documentos extensos.
- Licencia lfm1.0 marcada como "other": hay que revisar los terminos exactos (enlace LICENSE del repo) para uso comercial; no se confirma si permite uso comercial sin restricciones.
- Metadatos incompletos: faltan datos de arquitectura interna, entrenamiento y benchmarks, lo que dificulta evaluar su rendimiento frente a alternativas.
- Dependencia de ficheros mmproj: para usar audio y vision en GGUF hay que cargar tambien los ficheros mmproj, lo que anade complejidad al despliegue y mas memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-Omni-Reasoning-Uncensored-GGUF
- Modelo base: https://huggingface.co/mrzenin/LFM3-Omni-Reasoning-Uncensored
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/LFM3-Omni-Reasoning-Uncensored-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#LFM3-Omni-Reasoning-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ / solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
