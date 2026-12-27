# kingjones777/Qwen3.5-9B-ROCmFP4-GGUF

## Resumen
Qwen3.5-9B-ROCmFP4-GGUF es una colección de cuantizaciones GGUF del modelo multimodal Qwen3.5-9B (base: Qwen/Qwen3.5-9B) publicada por el usuario kingjones777, orientada específicamente a GPUs AMD con arquitectura RDNA 3.5 / Strix Halo (gfx1151). El modelo base lo desarrolla el equipo de Qwen (Alibaba) y este repositorio lo redistribuye en formatos ROCmFP4 y ROCmFPX, pensados para acelerar la inferencia en hardware AMD mediante tipos tensoriales nativos de 4 y 8 bits.

El peso completo del modelo base tiene 8.953.803.264 parámetros (unos 8,95 mil millones), con una ventana de contexto soportada de 131.072 tokens según la configuración de ejemplo del autor. Incluye ficheros de proyección visual `mmproj-BF16.gguf` (0,92 GB), lo que habilita el pipeline image-text-to-text. El repositorio acumula 1751 descargas y se distribuye bajo licencia Apache 2.0.

Su relevancia inmediata reside en cubrir un nicho poco atendido: cuantizaciones de precisión mixta optimizadas para GPUs AMD integradas, con rendimiento medido en Ryzen AI Max+ 395 (128 GB) de 1214,6 tok/s en preprocesado de prompt y 40,13 tok/s en generación con el fichero Q4_0 ROCmFP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Qwen3.5-9B); no se detalla en la información disponible |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | No disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 131.072 tokens (contexto configurado en la línea de comandos de ejemplo) |
| Tipos de cuantización | ROCmFP4 4.5 bits/peso; ROCmFPX 8 bits/peso (8.25 bits) y 6 bits/peso (6.5 bits); Q6_K (6.56 bits); Q8_0 (8.5 bits); mezclas documentadas: 4.97, 7.57, 8.31 y 8.41 bits/peso medios |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes ROCmFP4/ROCmFPX), mmproj en BF16 |

## Arquitectura y entrenamiento
El fichero deriva del modelo base Qwen/Qwen3.5-9B mediante cuantización post-entrenamiento. La model card describe una arquitectura con capas feed-forward, de atención y recurrentes (lo que sugiere componentes híbridos con estado recurrente), aunque no se detallan dimensiones de capas ni número de cabezas. En el Q4_0 ROCmFP4 las capas feed-forward, de atención y recurrentes se almacenan en ROCmFP4 (4,5 bits con dos escalas por cada 32 pesos), mientras que la cabeza de salida y el embedding de entrada quedan en Q6_K. En los ficheros Q6/Q8 la mezcla combina ROCmFPX a 8 bits y 6 bits con Q8_0. Las normas y escalas permanecen en FP32.

Un detalle relevante es `tie_word_embeddings: false`: la matriz de salida (`output.weight`) está presente de forma independiente, por lo que `--output-tensor-type` funciona y la cabeza junto con el embedding representan una fracción significativa del tamaño total (dos matrices de 248320×4096 explican que el Q4_0 llegue a 4,97 bits/peso en lugar de ~4,7). No se especifican estadísticas de entrenamiento (tokens, composición del dataset, RLHF/DPO) ni existe cabeza de drafter/MTP en el modelo origen, por lo que no se aportan cifras de decodificación especulativa.

## Capacidades
- Generación de texto conversacional, con plantilla de chat y soporte de modo de razonamiento (etiquetas think, activable por petición mediante `chat_template_kwargs.enable_thinking`).
- Capacidad de imagen a texto (pipeline image-text-to-text) mediante `mmproj-BF16.gguf`; la visión fue verificada 4/4 en una imagen de cuatro cuadrantes de color.
- Tool calling / function calling: la tarjeta reporta 7/8 y 7/8 llamadas correctas en modo required y auto, respectivamente.
- Generación de código: 40,4 tok/s de media en dos prompts de código.
- Caché de prompt: 6962 de 6986 tokens reutilizados en el segundo turno.
- Contexto configurado de 131.072 tokens, apto para conversaciones multicuerpo largas.
- Soporte de servidor compatible con API OpenAI mediante `superroc serve` y `--served-model-name`.

## Casos de uso
- Asistente de desarrollo local con GPU AMD: el Q4_0 ROCmFP4 permite servir un modelo de casi 9B con 131k de contexto en un Ryzen AI Max+ 395 a ~40 tok/s de generación, ofreciendo un copiloto de código sin salida a la red.
- Análisis de documentos largos con imágenes: el contexto de 131.072 tokens y el módulo `mmproj-BF16.gguf` habilitan el procesamiento de informes escaneados o capturas junto a texto extenso en una sola pasada.
- Agentes con function calling: las 7/8 llamadas correctas en modo required/auto permiten construir agentes de múltiples pasos con herramientas locales; el caché de prompt (6986/6986 tokens en turno 2) reduce coste en interacciones encadenadas.
- Integración con Lemonade: el flujo `lemonade pull Qwen3.5-9B-ROCmFP4` y `lemonade chat` simplifica la distribución a usuarios de Strix Halo sin configurar motor de inferencia.
- Evaluación rápida de precisión frente a memoria: el repositorio ofrece cuatro variantes (Q4_0 a 5,19 GiB hasta Q8_0 a 9,41 GiB) para elegir compromiso calidad/velocidad; por ejemplo, el Q8_0 ROCmFPX baja a ~24 tok/s pero con 8,31 bits/peso.
- Servicio OpenAI-compatible en el borde: con `--context 131072` y `--served-model-name`, se puede desplegar en el equipo del desarrollador y consumirlo desde IDEs o scripts existentes sin reescribir el cliente.
- Investigación sobre cuantización ROCmFP4/ROCmFPX: sirve como referencia reproducible al comparar bits/peso (1.0036, 1.0004 y 1.0013 de dispersión) y detectar degradación en modelos multimodales AMD.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1214,6 |
| Prompt tok/s (p8k) | 1244,4 |
| Generación tok/s (p1k) | 40,13 |
| Generación tok/s (p8k) | 37,18 |
| Generación de código tok/s | 40,4 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt en turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter (decodificación especulativa) | off |

Variantes (Ryzen AI Max+ 395, ROCm 7.2.4, `-ngl 999 -c 4096 -fa on -fit off -np 1`, 300 tokens, 12 muestras):

| Fichero | Tamaño | Decode tok/s | Dispersión (slowest/fastest) |
|---|---:|---:|---:|
| Q4_0 ROCmFP4 COHERENT | 5,19 GiB | 39,34 | 1,0036 |
| Q6_0 ROCmFPX AGENT | 7,90 GiB | 26,23 | 1,0004 |
| Q8_0 ROCmFPX | 8,67 GiB | 23,92 | 1,0013 |
| Q8_0 ROCmFPX AGENT | 8,77 GiB | 23,78 | 1,0004 |

Las mediciones se tomaron el 23-11-2026 sobre una máquina inactiva; el autor advierte que una pasada previa con otros trabajos residentes leyó 20% por debajo con dispersión superior al 20%.

## Requisitos de hardware
- VRAM/RAM estimada: desde ~5,19 GiB (Q4_0 ROCmFP4) hasta ~9,41 GiB (Q8_0 ROCmFPX AGENT), más 0,92 GB del `mmproj-BF16.gguf` si se usa visión.
- GPUs objetivo: RDNA 3.5 / Strix Halo (gfx1151, Ryzen AI Max+ 395). Build preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otros RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, se pueden mantener capas en memoria del sistema a menor velocidad.
- Motor de despliegue: Super Roc (0.20.0) para Strix Halo; también llama.cpp/ggml como base técnica y Lemonade como capa de usuario. No se mencionan vLLM ni TGI.
- Latencia/throughput medidos: ~2 s de carga, hasta 1244,4 tok/s en preprocesado de prompt (p8k) y 37–40 tok/s de generación según longitud; la generación de los variantes Q6/Q8 cae a ~24–26 tok/s.
- Restricción de visión: es necesario `-fa off` (la atención flash debe desactivarse).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen3.5-9B-ROCmFP4-GGUF (este) | ~8,95B | 131.072 | Apache 2.0 | 40,13 tok/s gen (Q4_0 en Ryzen AI Max+ 395) | Hugging Face, GGUF ROCm |
| Qwen/Qwen3.5-9B (base) | ~8,95B | No disponible | Apache 2.0 | No disponible | Hugging Face |
| Qwen3.5 familia pequeña (0.8B/2B/4B citada en la card) | Hasta 4B | No disponible | Apache 2.0 | No disponible | Hugging Face |
| Otros GGUF de 9B (LLaMA/Qwen) con cuantización estándar | ~7–9B | Variable | Apache/MIT | No disponible en esta información | Hugging Face |

## Limitaciones y advertencias
- Sesgos: no se han documentado sesgos específicos en la información disponible; cabe asumir los del modelo base Qwen3.5-9B.
- Riesgo de alucinación: no se reportan tasas; el modelo es de 9B y su conocimiento depende del checkpoint base, sensible a cuantización.
- Contexto e idioma: el contexto soportado se muestra como 131.072, pero los idiomas no están especificados en el repositorio; solo se puede suponer cobertura de Qwen.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (Qwen/Qwen3.5-9B) y de las piezas ROCmFPX.
- Hardware: los tipos ROCmFP4 no son reconocidos por Hugging Face y pueden mostrarse con metadatos incorrectos; la tabla del autor procede de las cabeceras reales.
- Visión: exige `-fa off`; con atención flash activada no se garantiza funcionamiento multimodal.
- Rendimiento sensible a interferencia: la card advierte que qualquer trabajo concurrente en la GPU puede degradar las mediciones un 20% o más.
- No se distribuye cabeza drafter/MTP, por lo que la decodificación especulativa no está soportada.
- El soporte para RDNA 3, RDNA 3.5 y RDNA 4 está en preview sin cifras publicadas; conviene validar en hardware propio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de hardware: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (proyecto original de formatos ROCm FP4): https://github.com/charlie12345/ROCmFPX
- llama.cpp / ggml: https://github.com/ggml-org/llama.cpp
