# abliter8-ai/lfm3-2b-vl-abliter8-mlx

## Resumen

LFM3-VL-2B-Abliter8 es una edicion "abliterated" (reduccion de rechazos) del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por abliter8-ai. El modelo base, desarrollado por Liquid AI, tiene 1,92 mil millones de parametros y acepta texto e imagenes como entrada para tareas de comprension visual como OCR, grounding visual, documentos y graficos. Esta version concreta se distribuye en formato MLX para Apple Silicon, en tres cuantizaciones alternativas (4, 6 y 8 bits).

La relevancia de esta ficha radica en que combina dos tendencias: modelos de vision-lenguaje (VLM) de tamano reducido ejecutables en equipos de consumo, y ediciones que reducen la tendencia al rechazo del modelo base. El modelo original declara una ventana de contexto de 128K tokens y resultados competitivos en la categoria de VLM pequenos segun Liquid AI (por ejemplo, 96,7 en DocVQA con modo thinking activado).

Es importante distinguir entre las especificaciones del modelo original y las de esta edicion: los benchmarks publicados corresponden al modelo sin editar de Liquid AI, no a los pesos abliterated o cuantizados de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM): backbone de lenguaje de 1,73B + encoder de vision de 164M + proyector de 25M |
| Parametros totales | 1,92 mil millones (1.920M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (según modelo base; no requalificada en esta edicion) |
| Tipos de cuantizacion | MLX 4 bits (1,28 GiB), 6 bits (1,68 GiB), 8 bits (2,08 GiB) |
| Idiomas soportados | No disponible |
| Licencia | other (lfm1.0) — https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE |
| Formato de pesos | MLX safetensors (este repo); GGUF disponible en repo hermano |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B de Liquid AI combina un backbone de lenguaje de 1,73B parametros con un encoder de vision de 164M y un proyector de 25M, sumando 1,92B en total. La pipeline es image-text-to-text: el encodeador visual transforma imagenes y el proyector las alinea con el espacio del modelo de lenguaje. El modelo base soporta comprension de imagen y video, OCR, grounding visual y uso de herramientas visuales.

El proceso de abliteration aplicado por abliter8-ai reduce la tendencia aprendida al rechazo en el backbone multimodal del propio modelo (no se injertan pesos de texto de otro modelo). Segun la model card, la aliteracion "no anade conocimiento, habilidad de razonamiento ni una nueva modalidad": modifica el acceso a capacidades ya presentes. No se han rerunizado los benchmarks de Liquid AI sobre estos pesos editados y cuantizados, y la ventana de 128K no se ha requalificado a longitud completa en esta edicion. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni del proceso de RLHF/DPO.

## Capacidades

- Comprension de imagen y texto (image-text-to-text): documentos, graficos, capturas de pantalla y preguntas sobre imagenes.
- OCR y extraccion de texto en imagenes.
- Grounding visual y comprension de video segun las capacidades declaradas del modelo base.
- Modo thinking: el modelo base reporta mejoras sustanciales de rendimiento con el modo activado (por ejemplo, 96,7 en DocVQA con thinking frente a un promedio de categoria de 62,1 con thinking desactivado).
- Uso de herramientas visuales (visual tool use) segun la model card del modelo base.
- Reduccion de rechazos en texto (medida); la reduccion de rechazos en imagenes sensibles es un uso previsto, no medida.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de documentos y facturas: extraccion de campos estructurados de facturas, recibos y formularios mediante OCR y comprension de layout; la model card indica pruebas funcionales con facturas, graficos y fotografias de animales.
- Analisis de graficos y reportes: interpretacion de ChartQA/idem para responder preguntas sobre series, ejes y valores (el modelo base declara 92,7 en ChartQA).
- Atencion al cliente con capturas de pantalla: interpretar pantallas de error o interfaces enviadas por usuarios y generar respuestas multi-turno aprovechando la ventana de 128K tokens.
- Analisis de imagenes sensibles o controvertidas: el objetivo declarado de la abliteration es permitir analisis directo de contenido anatomico o textual sensible que dispararia rechazos; util en modulos de moderacion o analisis forense.
- Prototipado local en Apple Silicon: con 1,28 GiB en 4 bits cabe en Macs con memoria unificada modesta; util para demos y pruebas de concepto sin GPU dedicada.
- Procesamiento de video en pipeline: comprension de fotogramas y grounding visual para indexacion o busqueda semantica sobre video.
- Evaluacion comparativa de VLM pequenos en investigacion: alternativa abierta para estudiar el efecto de la abliteration y la cuantizacion sobre un VLM de 2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta edicion (weights abliterated/MLX). Los datos siguientes corresponden al modelo base sin editar, segun Liquid AI:

| Benchmark | LFM3-VL-2B (thinking on) | Qwen3.5-2B | Qwen3.5-4B |
|---|---:|---:|---:|
| DocVQA | 96,7 | no disponible | 97,1 |
| ChartQA | 92,7 | no disponible | 85,8 |
| Promedio de categoria | 71,4 | 64,0 | 73,4 |

Liquid AI reporta un promedio de categoria de 62,1 con thinking desactivado. Advertencia: estos valores no se han reproducido sobre los pesos abliterated ni cuantizados de este repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,28 GiB (4 bits), 1,68 GiB (6 bits) y 2,08 GiB (8 bits) de pesos, mas overhead de contexto y activaciones.
- Compatibilidad: unicamente Apple Silicon con MLX (probado en Apple M4, macOS arm64). No es compatible con GPUs NVIDIA/AMD en este formato; para eso existe el repositorio GGUF hermano.
- Cabe en cualquier Mac con memoria unificada y soporte MLX; con 8 GB se puede ejecutar la version de 4 bits con margen.
- Opciones de despliegue: MLX (frameworks mlx / mlx-vlm) en este repositorio; llama.cpp/Ollama mediante la version GGUF.
- Latencia y throughput: no disponibles (solo se registraron 3 ejecuciones en Apple M4 sin cifras publicadas en la informacion disponible).
- Hardware no listado en las pruebas se considera no probado, no no soportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (promedio categoria, thinking on) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LFM3-VL-2B (base) | 1,92B | 128K | 71,4 | lfm1.0 | Hugging Face |
| LFM3-VL-2B-Abliter8 MLX (este) | 1,92B | 128K (no requalificada) | no disponible | lfm1.0 | Hugging Face (MLX + GGUF) |
| Qwen3.5-2B | no disponible | no disponible | 64,0 | no disponible | no disponible |
| Qwen3.5-4B | 4B | no disponible | 73,4 | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration no anade conocimiento ni razonamiento: solo reduce la tendencia al rechazo. Las respuestas ante contenido sensible pueden ser incorrectas o seguir siendo rechazadas.
- No se ha ejecutado un benchmark especifico de rechazo ante imagenes sensibles; la mejora en ese ambito es un uso previsto, no medido.
- Riesgo de alucinacion inherente a VLM pequenos (2B); la model card advierte de que los resultados no equivalen a la calidad de razonamiento de modelos mayores.
- La cuantizacion (4/6/8 bits) degrada la fidelidad respecto al modelo sin cuantizar; en 4 bits la perdida puede ser notable en tareas de OCR fino.
- La ventana de 128K no se ha requalificado en esta edicion; el rendimiento a contexto largo no esta verificado.
- Licencia lfm1.0: revisar restricciones comerciales del modelo base antes de uso en produccion.
- Sesgos conocidos e idiomas soportados: no disponibles; el modelo base declara capacidades multilingues no documentadas en esta ficha.
- Probado unicamente en Apple M4 con macOS arm64; el resto de hardware esta no probado.
- Download del repositorio: contiene 3 carpetas alternativas (5,03 GiB total); descargar solo una.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/lfm3-2b-vl-abliter8-mlx
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Version GGUF: https://huggingface.co/abliter8-ai/lfm3-2b-vl-abliter8-gguf
- Coleccion LFM3 Abliter8: https://huggingface.co/collections/abliter8-ai/lfm3-abliter8
- Licencia: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE
