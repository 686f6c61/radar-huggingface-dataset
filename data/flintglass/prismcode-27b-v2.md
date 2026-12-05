# flintglass/PrismCode-27B-v2

## Resumen

PrismCode-27B-v2 es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario flintglass bajo licencia Apache 2.0. El repositorio, de 27,8 GB, contiene pesos en formato safetensors y configuracion para transformers, y esta etiquetado con la arquitectura qwen3_5. La model card del autor lo presenta como "Qwen3.8-27B", un modelo denso de 27B de parametros con codificador de vision, construido sobre la base arquitectonica de la familia Qwen3.5.

El modelo se posiciona como una propuesta compacta y desplegable para tareas de codigo, trabajo profesional, investigacion y agentes de horizonte largo, con comprension nativa de imagenes y videos. Incorpora control flexible del modo de razonamiento (activado por defecto, desactivable por peticion, ajustable mediante `reasoning_effort` y con retencion de contexto de razonamiento historico via `preserve_thinking`).

La relevancia actual del modelo radica en su combinacion de ventana de contexto nativa de 262.144 tokens (extensible hasta 1.000.000), soporte de vision y video, y una arquitectura hibrida que alterna capas de atencion lineal (Gated DeltaNet) con capas de atencion con compuertas (Gated Attention), lo que reduce el coste computacional en contextos largos. No obstante, la informacion disponible es limitada: el repositorio no registra descargas ni interacciones, y no se han podido verificar de forma independiente los datos declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrida Gated DeltaNet + Gated Attention (base qwen3_5) |
| Parametros totales | 27B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 27B de parametros con un codificador de vision acoplado, disenado para entrada image-text-to-text. La dimension oculta es de 5.120, con 64 capas organizadas en un patron repetido de 16 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet (atencion lineal) seguidas de una subcapa de Gated Attention clasica. La Gated DeltaNet emplea 48 cabezas lineales para V y 16 para QK, con dimension de cabeza 128; la Gated Attention usa 24 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de embedding posicional rotatorio de 64. La red feed-forward tiene dimension intermedia de 17.408 y el embedding de tokens (con padding) es de 248.320.

El entrenamiento declara dos fases: pre-entrenamiento y post-entrenamiento. Se entreno con Multi-Token Prediction (MTP) en varios pasos, una tecnica que permite predecir varios tokens futuros simultaneamente y que suele emplearse para decodificacion especulativa en inferencia. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El control de razonamiento (`reasoning_effort`, `preserve_thinking`) sugiere un post-entrenamiento orientado a tareas agenticas y de razonamiento multi-paso, pero no se aportan detalles metodologicos.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto y desactivable por peticion.
- Ajuste de la profundidad de razonamiento mediante el parametro `reasoning_effort`.
- Retencion del contexto de razonamiento de mensajes historicos mediante `preserve_thinking`.
- Generacion y comprension de codigo, con enfasis declarado en tareas agenticas de terminal.
- Comprension nativa de imagenes y videos, incluyendo diagramas STEM, documentos y videos de hasta una hora de duracion.
- Planificacion autonoma y manejo de retroalimentacion del entorno para tareas de agente de horizonte largo.
- Compatibilidad con harnesses y herramientas de desarrollo populares (segun la model card, sin detallar cuales).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas de terminal y CI/CD: el modelo esta entrenado especificamente para codificacion agentica en terminal (Terminal Bench 2.1), por lo que puede integrarse en pipelines que requieran interpretar salida de comandos, corregir errores y ejecutar planes multi-paso.
- Analisis de documentos tecnicos con diagramas: gracias al codificador de vision, puede procesar diagramas STEM, esquemas de arquitectura y documentos escaneados junto con instrucciones textuales en una sola llamada.
- Revision de codigo asistida en produccion: con 262.144 tokens de contexto nativo puede cargar repositorios o modulos completos y razonar sobre dependencias cruzadas sin truncar.
- Analisis de videos largos: la comprension de videos de hasta una hora permite resumir sesiones, extraer acciones o auditar grabaciones sin segmentacion manual previa.
- Agentes de investigacion de horizonte largo: la planificacion autonoma y el manejo de feedback del entorno lo hacen adecuado para tareas que requieren decenas de pasos con verificacion intermedia.
- Asistentes de desarrollo integrados en IDE: el control de `reasoning_effort` permite degradar el razonamiento en autocompletado rapido y elevarlo en tareas de refactorizacion compleja, ajustando coste y latencia.
- Procesamiento de contexto masivo: la extension hasta 1.000.000 de tokens habilita casos de analisis de corpus extensos, aunque el rendimiento en esa extension no esta documentado.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con los modelos Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero el contenido extraido esta truncado y solo se identifica la primera fila (Agentic terminal coding, Terminal Bench 2.1) sin valores numericos legibles. No se han podido recuperar cifras verificables de MMLU, HumanEval, GSM8K ni de la propia Terminal Bench 2.1 en la informacion disponible, por lo que no se presentan resultados numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27B de parametros en precision completa (BF16) se requieren aproximadamente 54 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 27-30 GB; en 4 bits, alrededor de 14-16 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: para BF16, A100 80GB o H100 80GB en configuracion de una sola GPU; para cuantizaciones de 8 y 4 bits, A100 40GB, L40S o RTX 6000 Ada.
- GPU de consumo: en cuantizacion de 4 bits podria caber en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque el contexto largo de 262.144 tokens incrementa notablemente el uso de cache KV y probablemente exija offloading o contextos reducidos.
- Opciones de despliegue: la model card declara compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se menciona soporte explicito de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCode-27B-v2 | 27B (denso) | 262.144 nativo / 1.000.000 extensible | Si (imagen y video) | Apache 2.0 | Hugging Face |
| Qwen3.6-27B | 27B (denso) | no disponible | no disponible | no disponible | no disponible |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible | no disponible |

Los tres modelos comparables aparecen unicamente citados en la tabla de benchmarks de la model card, sin que se disponga de sus especificaciones tecnicas ni de sus resultados numericos en la informacion proporcionada. No se dispone de datos suficientes para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card se autodenomina "Qwen3.8-27B" mientras que el repositorio se publica como "PrismCode-27B-v2" bajo el usuario flintglass; esta discrepancia entre nombre comercial y publicacion plantea dudas sobre la procedencia y el linaje real de los pesos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion independiente por parte de la comunidad.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles (incluido el castellano) es desconocido.
- El rendimiento real en la extension de contexto hasta 1.000.000 de tokens no esta documentado y podria degradarse significativamente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de documentacion sobre el dataset de entrenamiento impide evaluar riesgos de contaminacion o de cumplimiento normativo.
- El soporte de tool calling y function calling no se confirma explicitamente en la informacion disponible, lo que afecta a su idoneidad para pipelines agenticos estandarizados.
- No se detallan los tipos de cuantizacion soportados ni los formatos GGUF, lo que limita el despliegue en entornos de consumo sin conversion manual.
- La fecha de creacion del repositorio (2026-12-05) y las referencias a modelos como "Opus4.6 Max" no son verificables de forma independiente con la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/PrismCode-27B-v2
- Pagina del servicio Qwen Cloud (mencionada en la model card): https://www.qwencloud.com/models/qwen3.8-27b
- Qwen Cloud (portal general): https://www.qwencloud.com
