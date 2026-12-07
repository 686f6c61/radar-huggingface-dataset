# natalie5/SANA-Video_2.5

## Resumen

SANA-Video 2.5 es un modelo generativo de vídeo con audio sincronizado desarrollado por NVIDIA Labs (NVlabs), presentado como una evolución de la familia SANA-Video. Genera clips de 5 a 15 segundos a resolución 768p (1344 × 768) y 24 FPS, con pista de audio estéreo a 32 kHz que incluye voz, efectos de sonido, ambiente y música, todo en una sola pasada. El modelo resuelve el problema de la generación conjunta de audio y vídeo coherentes, incluyendo diálogos hablados en inglés y chino, sin necesidad de pipelines separados de síntesis de voz y Foley.

Técnicamente, SANA-Video 2.5 escala el backbone de atención lineal híbrida de SANA-Video 2.0 hasta 16B parámetros totales, distribuidos en un flujo de vídeo de 14B y un flujo de audio de 2B entrenados de forma conjunta. La arquitectura combina capas de atención lineal y softmax en proporción 3:1, lo que reduce el coste computacional frente a la atención cuadrática completa. El modelo se distribuye en dos variantes: el modelo base (30 pasos) y un modelo destilado de pocos pasos (8 o 4 pasos, sin CFG), que según el autor genera más rápido que en tiempo real en una GPU GB200.

La relevancia actual del modelo radica en su eficiencia: un clip de 5 segundos con audio tarda 2,6 segundos en una GB200 y uno de 15 segundos, 9,0 segundos, con 8 pasos. Además, soporta clips multi-plano (varios planos descritos en un solo prompt con cortes consistentes) y licencia Apache 2.0 para los pesos propios, lo que facilita su adopción en investigación y productos comerciales. El repositorio ocupa 76,6 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SanaVideo25: backbone híbrido de atención lineal/softmax (proporción 3:1) para vídeo + flujo de audio de 40 capas con cross-attention alineada en tiempo físico |
| Parametros totales | 16B (16.917.427.648): 14B flujo de vídeo + 2B flujo de audio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto se codifica hasta 1024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y chino (habla); prompts en en/zh |
| Licencia | Apache 2.0 (pesos SANA-Video 2.5); componentes de terceros conservan sus propias licencias |
| Formato de pesos | safetensors |
| Resolución de salida | 1344 × 768, 24 FPS, 5/10/15 s, audio estéreo 32 kHz |
| Encoder de texto | Qwen3-VL-4B (seis capas ocultas, hasta 1024 tokens) |
| VAE de vídeo | LTX-2.5 VAE (compresión 8 × 32 × 32, 128 canales) |
| VAE de audio | MiniMax-H3 waveform VAE (32 kHz estéreo, 40 latentes por segundo) |
| Muestreo base | 30 pasos, sampler estocástico (η = 0,6), flow shift 12 (vídeo) / 3 (audio), CFG vídeo 3→6, CFG audio 7 |
| Muestreo few-step | 8 o 4 pasos, sin CFG |
| Pipeline | text-to-video (con audio) |
| Tamaño del repo | 76,6 GB |

## Arquitectura y entrenamiento

SANA-Video 2.5 emplea un transformer de difusión con un backbone híbrido de atención: tres capas de atención lineal por cada capa de atención softmax completa, siguiendo el diseño de SANA-Video 2.0. Esta proporción reduce el coste cuadrático de la atención en secuencias largas de vídeo, permitiendo procesar clips de hasta 15 segundos a 768p. El flujo de vídeo (14B) y el flujo de audio (2B, 40 capas) se entrenan conjuntamente; cada capa de audio intercambia información con cada capa de vídeo mediante cross-attention alineada en el tiempo físico, lo que garantiza la sincronización entre habla, efectos y fotogramas.

El texto se codifica con Qwen3-VL-4B extrayendo características de seis capas ocultas (hasta 1024 tokens), lo que aporta comprensión multimodal del prompt. El vídeo se comprime con el VAE de LTX-2.5 (8 × 32 × 32, 128 canales) y el audio con el VAE de MiniMax-H3 (32 kHz estéreo, 40 latentes por segundo). El modelo se distribuye en versión base (30 pasos con sampler estocástico y CFG) y una versión destilada de pocos pasos (8 o 4 pasos sin CFG) que acelera la inferencia. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación conjunta de vídeo y audio en una sola pasada: voz, efectos de sonido, ambiente y música sincronizados con los fotogramas.
- Diálogo hablado en inglés y chino, con personajes que pronuncian las líneas escritas en el prompt, en acción real, anime 2D y animación 3D.
- Clips multi-plano de hasta 15 segundos: un solo prompt puede describir varios planos y el modelo corta entre ellos manteniendo la consistencia de personajes y escena.
- Estructura de prompt avanzada: soporta descripción multimodal integrada, estructura de planos, líneas de diálogo etiquetadas, descripción de paisaje sonoro y música no diegética.
- Generación de audio estéreo a 32 kHz con sincronización temporal alineada al vídeo.
- Inferencia rápida: modelo few-step de 8 o 4 pasos sin CFG, más rápido que tiempo real en hardware GB200.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni visión de entrada más allá del encoder de texto Qwen3-VL.

## Casos de uso

- Producción de vídeo publicitario de formato corto: el modelo genera clips de 5 a 15 segundos con audio integrado (voz, ambiente y música) a partir de un prompt estructurado, lo que permite iterar creatividades sin pipelines separados de TTS y Foley.
- Doblaje y localización de contenido: al soportar diálogo en inglés y chino con líneas escritas en el prompt, se puede generar una versión localizada de una escena manteniendo la coherencia visual y la sincronización labial aproximada.
- Creación de escenas multi-plano para animática: un único prompt con varios planos y cortes temporales permite generar secuencias narrativas con personajes consistentes, útil en previsualización de cine y series.
- Generación de contenido para redes sociales: clips de 5 segundos con sonido listos para publicar, generados en 2,6 segundos en una GB200, lo que habilita flujos de generación masiva y cuasi interactivos.
- Prototipado de videojuegos y experiencias interactivas: generación de cinemáticas cortas con audio sincronizado para maquetas jugables o demos de concepto.
- Investigación en generación audiovisual conjunta: la arquitectura híbrida de atención lineal y el flujo de audio con cross-attention alineada en tiempo físico sirven como base para estudiar eficiencia y sincronización en modelos generativos multimodales.
- Educación y formación: creación de escenas explicativas con diálogo en inglés o chino y sonido ambiente para materiales didácticos, con control mediante prompts estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de latencia: en una GB200 a 1344 × 768 con audio, un clip de 5 segundos tarda 2,6 segundos y uno de 15 segundos, 9,0 segundos (8 pasos, con Sol-Engine).

| Métrica | Valor reportado |
|---|---|
| Latencia clip 5 s (GB200, 8 pasos, con audio) | 2,6 s |
| Latencia clip 15 s (GB200, 8 pasos, con audio) | 9,0 s |
| Resolución / FPS | 1344 × 768 / 24 FPS |
| Audio | 32 kHz estéreo |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 76,6 GB en safetensors, por lo que la inferencia en precisión completa requiere un acelerador con memoria muy superior a la de una GPU de consumo.
- GPU recomendadas: el autor cita una NVIDIA GB200 para las latencias reportadas; no se documentan otras GPU compatibles.
- ¿Cabe en GPU de consumo? No disponible; con 16B parámetros y un repo de 76,6 GB, no es esperable que quepa en GPUs de consumo sin cuantización, y no se documentan tipos de cuantización.
- Opciones de despliegue: la librería indicada es `sana`; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 2,6 s para 5 s de vídeo y 9,0 s para 15 s en GB200 con 8 pasos y Sol-Engine (más rápido que tiempo real).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría (generación conjunta de vídeo y audio). Los modelos de la familia SANA-Video 2.0 se citan como base arquitectónica, pero no se aportan sus especificaciones completas.

| Modelo | Parámetros | Contexto / duración | Audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA-Video 2.5 | 16B (14B vídeo + 2B audio) | 5–15 s, 768p | Sí, estéreo 32 kHz | Apache 2.0 | Hugging Face |
| SANA-Video 2.0 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como modelo generativo entrenado con datos audiovisuales, es previsible que herede sesgos de representación, pero no hay datos concretos.
- Riesgo de alucinación: no se cuantifica; en generación de vídeo y audio, puede producir contenido visual o sonoro incoherente con el prompt, especialmente en escenas complejas o multi-plano.
- Limitaciones de idioma: el habla solo está soportada en inglés y chino; no se documentan otros idiomas para diálogo.
- Limitaciones de duración y resolución: clips limitados a 5, 10 o 15 segundos y a 1344 × 768; no se documenta generación de mayor duración o resolución.
- Restricciones de licencia: los pesos propios son Apache 2.0, pero los componentes de terceros (Qwen3-VL-4B, LTX-2.5 VAE, MiniMax-H3 VAE) conservan sus propias licencias, que deben revisarse para uso comercial.
- Requisitos de hardware: no se documentan opciones de cuantización ni despliegue en GPU de consumo; el tamaño del repo (76,6 GB) y la latencia reportada en GB200 sugieren un despliegue en hardware de centro de datos.
- Caveat de producción: el modelo se distribuye en versión base y few-step; la calidad y estabilidad pueden variar entre ambas y no se aportan métricas de fidelidad o consistencia temporal.

## Enlaces

- Hugging Face: https://huggingface.co/natalie5/SANA-Video_2.5
- Página del proyecto: https://nvlabs.github.io/Sana/Video25/
- Paper: https://arxiv.org/abs/2611.37711
- GitHub: https://github.com/NVlabs/Sana
