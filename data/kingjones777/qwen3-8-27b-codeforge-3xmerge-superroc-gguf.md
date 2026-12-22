# kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF

## Resumen

Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo xtools-at/Qwen3.8-27B-CodeForge-3xMerge, publicada por el usuario kingjones777. Está diseñada específicamente para Super Roc, un motor de inferencia local orientado a Strix Halo (Ryzen AI Max+ 395, gfx1151), y se distribuye con un archivo de pesos cuantizado Q4_0 en ROCmFP4-FAST-imatrix y un proyector multimodal BF16 para tareas de imagen-texto a texto.

El modelo base es un Qwen3.8 de 27B de parámetros (según el nombre del repositorio), resultado de una fusión 3xMerge orientada a código. Esta build está optimizada para velocidad en hardware AMD con aceleración ROCm: en el chip Ryzen AI Max+ 395 con 128 GB de memoria, Super Roc 0.20.0 reporta 578,7 tok/s de procesamiento de prompt a 1K y 26,55 tok/s de generación a 1K, con 32,0 tok/s en generación de código. La perplejidad medida sobre un documento técnico en inglés de 11K tokens (contexto 4096) es 5,21, frente a 5,14 del Q4_K_M estándar del mismo modelo.

Su relevancia radica en que ofrece una vía lista para usar en equipos AMD Strix Halo y, en preview, en RDNA 3, RDNA 3.5 y RDNA 4, con soporte de contexto de hasta 131.072 tokens, decodificación especulativa MTP, tool calling y visión, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8; cuantización GGUF) |
| Parámetros totales | 27B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en Super Roc) |
| Tipos de cuantización | ROCm-FP4 Q4_0 FAST-imatrix (pesos); proyector mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3.8-27B-CodeForge-3xMerge-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf, 15.309.796.896 bytes; mmproj-Qwen3.8-27B-CodeForge-3xMerge-BF16.gguf, 931.145.664 bytes) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. El nombre del repositorio indica que se trata de una fusión 3xMerge del modelo Qwen3.8-27B-CodeForge, orientada a código, pero no se documentan en la model card los detalles de la fusión, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La build cuantizada incorpora un drafter MTP (multi-token prediction) para decodificación especulativa, con `--speculative mtp -d 2 --min-draft-tokens 1` y prompt lookup, lo que permite acelerar la generación. El formato ROCm-FP4 procede del trabajo del equipo ROCmFPX y de las contribuciones de Donato Capitella en sus toolboxes para Strix Halo, y el motor Super Roc se construye sobre llama.cpp/ggml. Los archivos incluyen un proyector multimodal BF16 para el pipeline image-text-to-text.

## Capacidades

- Generación de texto y código, con velocidad de generación de código medida de 32,0 tok/s en Strix Halo.
- Capacidades de visión: el pipeline es image-text-to-text y la prueba de visión figura como "pass" en las mediciones del autor.
- Tool calling / function calling: 7/8 en modo required y 7/8 en modo auto según las mediciones publicadas.
- Modo de razonamiento (thinking) activable por petición mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`.
- Contexto largo de hasta 131.072 tokens, con caché de prompt (en el turno 2 se reutilizaron 6.961 de 6.985 tokens de prompt).
- Decodificación especulativa con drafter MTP y prompt lookup.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código local en equipos Strix Halo: el modelo puede servir como backend de autocompletado y generación de código con 32,0 tok/s de media en dos prompts de código, integrándose en flujos de edición asistida sin depender de la nube.
- Atención al cliente automatizada: con 131.072 tokens de contexto y caché de prompt efectiva, puede mantener conversaciones multi-turno extensas con historial largo y documentación adjunta.
- Análisis de documentos técnicos e imágenes: el pipeline image-text-to-text y el proyector BF16 permiten extraer información de capturas, diagramas o páginas escaneadas junto con texto técnico.
- Agentes con tool calling: los resultados de 7/8 en tool calls en modos required y auto lo hacen apto para flujos de agente con llamadas a funciones, aunque con margen de mejora en fiabilidad.
- Despliegue en estaciones de trabajo AMD: mediante Super Roc o Lemonade (`lemonade pull kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF`) se puede ejecutar localmente en Ryzen AI Max+ 395 con 128 GB, y en preview en RDNA 3, RDNA 3.5 y RDNA 4.
- Razonamiento con modo thinking: activable por petición para tareas que requieran cadena de razonamiento, desactivable para reducir latencia en tareas simples.
- Procesamiento de prompts largos: 578,7 tok/s a 1K y 615,1 tok/s a 8K de prompt permiten ingerir documentos extensos con rapidez en el hardware objetivo.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tiempo de carga | 21 s |
| Prompt tok/s (p1k) | 578,7 |
| Prompt tok/s (p8k) | 615,1 |
| Generación tok/s (p1k) | 26,55 |
| Generación tok/s (p8k) | 67,18 |
| Generación de código tok/s | 32,0 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cached / prompt) | 6.961 / 6.985 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter | mtp |
| Perplejidad (documento técnico inglés de 11K tokens, contexto 4096) | 5,21 (Q4_K_M estándar del mismo modelo: 5,14) |

Mediciones realizadas en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 (release candidate), una petición a la vez, el 2026-11-23. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo de pesos ocupa 15,31 GB y el proyector mmproj 0,93 GB; el autor indica que una GPU con menos memoria que el modelo puede mantener algunas capas en memoria del sistema, a menor velocidad.
- Hardware objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB, donde se midieron los rendimientos indicados.
- Preview en otras AMD: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante AMD Preview 1; sin velocidades publicadas para estos chips.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el formato ROCm-FP4 está orientado a AMD.
- Despliegue: Super Roc (`superroc serve ... --context 131072 -t 0 --speculative mtp -d 2 --min-draft-tokens 1 --prompt-lookup --think off`) y Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`).
- Latencia y throughput: 21 s de carga; 26,55 tok/s de generación a 1K y 67,18 tok/s a 8K; 578,7–615,1 tok/s de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF (esta build) | 27B (sin verificar) | 131.072 | Perplejidad 5,21; 26,55 tok/s gen (p1k) en Strix Halo | Apache 2.0 | GGUF ROCm-FP4 para Super Roc |
| Qwen3.8-27B-CodeForge-3xMerge (modelo base) | 27B (sin verificar) | no disponible | no disponible | no disponible | Hugging Face (xtools-at) |
| Q4_K_M estándar del mismo modelo | 27B (sin verificar) | no disponible | Perplejidad 5,14 | no disponible | GGUF estándar |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros de 27B no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La build está optimizada para Super Roc y Strix Halo; en otras GPUs AMD es una preview sin velocidades publicadas, y el soporte en NVIDIA no está documentado.
- La perplejidad (5,21) es ligeramente superior a la del Q4_K_M estándar (5,14), lo que indica una pequeña pérdida de calidad por la cuantización ROCm-FP4.
- Tool calling con 7/8 de acierto: existe un margen de fallo en llamadas a funciones que debe gestionarse en producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; como modelo generativo, requiere validación en tareas críticas.
- Idiomas soportados: no disponible; las mediciones de perplejidad son sobre un documento en inglés.
- Licencia Apache 2.0: permite uso comercial con las condiciones estándar de la licencia.
- Los datos de rendimiento proceden de una única configuración (una petición a la vez, release candidate 0.20.0) y pueden variar con la carga o la versión del motor.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.8-27B-CodeForge-3xMerge
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
