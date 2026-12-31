# kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF es una cuantización en formato GGUF del modelo multimodal MiMo-V2.6-Distill-Qwen-9B de XiaomiMiMo, publicada por el usuario kingjones777. El repositorio ofrece dos variantes cuantizadas en 4 bits mediante el formato ROCmFP4, diseñado por el equipo ROCmFPX específicamente para GPU AMD, y está orientado a su ejecución en equipos con APU AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) mediante el motor de inferencia Super Roc. El modelo base es un destilado de Qwen con capacidad image-text-to-text, lo que lo hace apto para tareas de visión y lenguaje.

El interés de esta publicación reside en que permite ejecutar un modelo de ~8.950 millones de parámetros con contexto de 131.072 tokens en hardware consumer ARM/x86 con GPU integrada AMD, alcanzando 1.781,8 tok/s de prompt processing y 41,48 tok/s de generación medidos en una Ryzen AI Max+ 395 con 128 GB de RAM. La cuantización ROCmFP4 almacena los pesos a 4,25 bits por peso (FAST) o a una mezcla de 4 y 6 bits (STRIX_LEAN), manteniendo las normas y escalas en FP32.

Es importante señalar que el propio autor advierte de que estas builds imatrix son ligeramente peores que las builds simples del mismo repositorio en perplexidad de wikitext-2 (8,3485 frente a 8,2378 en STRIX_LEAN), por lo que su uso recomendado es la evaluación en cargas de trabajo propias más que el reemplazo directo de las versiones estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen; detalles de arquitectura interna no disponibles |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado y cargado en la prueba del autor) |
| Tipos de cuantizacion | ROCmFP4 4-bit: FAST (4,25 bits/peso, 4,76 GB) y STRIX_LEAN (mixta 4-6 bits, 4,68 bits/peso medio, 5,24 GB); normas y escalas en FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp / Super Roc) |

## Arquitectura y entrenamiento

El modelo base, XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, es un modelo multimodal de 8,95 mil millones de parámetros con pipeline image-text-to-text y capacidad conversacional, distribuido bajo licencia MIT. Según la model card, se trata de un destilado orientado a uso agéntico y tool-use, aunque no se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El autor de la cuantización indica que el modelo soporta un modo de razonamiento (thinking) activable por petición mediante chat_template_kwargs.enable_thinking, y que en la prueba realizada se dejó desactivado por defecto.

La innovación técnica de esta publicación no está en el modelo sino en la cuantización: ROCmFP4 es un formato de 4 bits diseñado para GPU AMD, con una escala por cada 32 pesos (4,25 bits) o dos escalas por cada 32 pesos (4,5 bits). Los ficheros combinan capas cuantizadas en 4 bits para feed-forward, atención, capa de salida, embedding de entrada y capas recurrentes, con la variante STRIX_LEAN añadiendo Q6_K (6,56 bits) para la cabeza de salida y Q5_K (5,5 bits) para el embedding de entrada. El repositorio incluye además un proyecto de cuantización imatrix y dos versiones de build (v1 y v2), de las cuales se publica la v2 por ser la de metodología más defendible aunque su perplexidad sea peor. Las builds se ejecutan en el motor Super Roc 0.20.0 sobre Strix Halo, con vista previa para RDNA 3, RDNA 3.5 y RDNA 4.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat.
- Comprensión de imagen y texto (pipeline image-text-to-text, multimodal).
- Razonamiento en modo thinking, activable por petición mediante chat_template_kwargs.enable_thinking.
- Soporte de tool calling y function calling: en las pruebas del autor se obtuvieron 5/8 llamadas correctas en modo requerido y 4/8 en modo automático.
- Casos orientados a uso agéntico: la model card describe el destilado como "agentic/tool-use distill".
- Contexto largo de hasta 131.072 tokens, con caché de prompt (en la prueba, turno 2 con 6.962 de 6.986 tokens en caché).
- Capacidad de generación de código: 42,8 tok/s de media en dos prompts de código.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistentes locales con contexto largo en equipos Strix Halo: el modelo cabe en 4,76-5,24 GB y carga en 2 s con Super Roc, con 131.072 tokens de contexto, permitiendo conversaciones extensas o análisis de documentos largos sin salir de la máquina.
- Flujos agénticos con tool calling: la capacidad de function calling medida (4/8 a 5/8 en las pruebas del autor) permite integrarlo en orquestadores locales de agentes que invocan herramientas, con la caveat de que la fiabilidad de las llamadas no es alta.
- Procesamiento de capturas y documentos con imagen: al ser un modelo image-text-to-text, puede emplearse para describir imágenes, extraer información de capturas o alimentar pipelines de automatización documental en local.
- Generación de código en un IDE local: los 42,8 tok/s de generación de código permiten autocompletado y generación de funciones en un entorno de desarrollo sobre GPU integrada AMD.
- Evaluación de cuantizaciones por desarrolladores: las builds imatrix y el motor Super Roc sirven para comparar rendimiento y calidad frente a las builds simples en cargas reales, dado que la model card desaconseja usarlas como reemplazo directo.
- Despliegue con Lemonade: la model card documenta su integración con el gestor de modelos Lemonade (lemonade pull y lemonade chat), útil para entornos de escritorio con Ryzen AI Max.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que puede servirse como API local (superroc serve en 127.0.0.1:8080) para aplicaciones cliente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí proporciona datos de perplexidad y de rendimiento de inferencia.

Perplexidad en wikitext-2 (medida por el autor):

| Fichero | Tamaño (bytes) | Perplexidad | vs build simple |
|---|---:|---:|---:|
| STRIX_LEAN imatrix (v2) | 5.251.552.672 | 8,3485 ±0,081 | +0,111 peor |
| FAST imatrix (v2) | 4.771.354.016 | 8,7748 ±0,086 | +0,115 peor |
| STRIX_LEAN simple (otro repo) | 5.251.552.384 | 8,2378 ±0,079 | — |
| FAST simple (otro repo) | 4.771.353.728 | 8,6603 ±0,084 | — |
| Fuente BF16 (referencia) | 17.920.693.376 | 8,4921 ±0,084 | — |

Comparativa de builds: plain 8,2378 (STRIX_LEAN) y 8,6603 (FAST); v1 8,3266 y 8,6764; v2 (publicada) 8,3485 y 8,7748.

Rendimiento medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una petición a la vez (23-11-2026):

| Métrica | Valor |
|---|---:|
| Tiempo de carga | 2 s |
| Prompt processing (p1k) | 1.781,8 tok/s |
| Prompt processing (p8k) | 1.786,0 tok/s |
| Generación (p1k) | 41,48 tok/s |
| Generación (p8k) | 39,22 tok/s |
| Generación de código | 42,8 tok/s |
| Llamadas a herramientas (requerido / auto) | 5/8 / 4/8 |
| Caché de prompt turno 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |

## Requisitos de hardware

- VRAM/RAM: 4,76 GB (FAST) o 5,24 GB (STRIX_LEAN) para los pesos cuantizados; el contexto de 131.072 tokens requiere memoria adicional para la caché KV.
- Hardware objetivo principal: APU AMD Strix Halo, Ryzen AI Max+ 395 con 128 GB de memoria unificada y Radeon 8060S (gfx1151).
- Otras GPU AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), disponibles en AMD Preview 1; no hay velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener capas en memoria de sistema a costa de velocidad.
- Motores de despliegue: Super Roc (tuned para Strix Halo), Lemonade como gestor/CLI, y llama.cpp (llama-server) para el formato GGUF. No se menciona compatibilidad con vLLM ni TGI.
- Latencia y throughput: prompt 1.781,8-1.786,0 tok/s y generación 39,22-41,48 tok/s en Ryzen AI Max+ 395 con una petición concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF (este) | ~8,95 B | 131.072 tokens | MIT | GGUF, Super Roc, Lemonade | PPL wikitext-2 8,35 (LEAN) / 8,77 (FAST); 41,48 tok/s en Strix Halo |
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF (builds simples) | ~8,95 B | 131.072 tokens | MIT | GGUF, Super Roc | PPL 8,24 (LEAN) / 8,66 (FAST); mismo hardware |
| MiMo-V2.6-Distill-Qwen-9B (base BF16) | ~8,95 B | No disponible | MIT | Safetensors/BF16 | PPL de referencia 8,49; requiere ~17,9 GB |
| Otras alternativas multimodales de ~9 B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las builds imatrix publicadas (v2) tienen peor perplexidad que las builds simples del mismo autor en wikitext-2: +0,111 en STRIX_LEAN y +0,115 en FAST. El autor recomienda usar las builds simples para uso general y emplear estas solo para evaluar en cargas propias.
- Solo se ha medido perplexidad en prosa de wikitext-2; no hay mediciones de calidad en código ni en uso de herramientas, donde el modelo podría comportarse mejor o peor. No hay datos de benchmarks estándar.
- Fiabilidad de tool calling baja en la medición del autor: 5/8 en modo requerido y 4/8 en modo automático.
- No hay velocidades publicadas en GPU AMD distintas de Strix Halo; en RDNA 3/3.5/4 las builds son de vista previa y pueden fallar.
- Los tipos de tensor ROCmFP4 no son reconocidos por Hugging Face, por lo que la etiqueta de cuantización mostrada por la plataforma puede no reflejar la precisión real de los ficheros.
- Idiomas soportados no disponibles en la información proporcionada, por lo que no se puede garantizar un rendimiento multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible; es un modelo de lenguaje y visión de ~9 B sin datos de evaluación de fiabilidad factual.
- Licencia MIT: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base en XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B.
- La model card advierte de que el contenido del repositorio está orientado a Strix Halo y que el hardware con menos memoria puede requerir offloading parcial a memoria de sistema con penalización de velocidad.
- En la prueba de rendimiento del autor se desactivó el modo thinking; no hay datos de rendimiento con thinking activado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF
- Repositorio de builds simples: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Motor Super Roc: https://github.com/kingjones30/superroc
- AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
