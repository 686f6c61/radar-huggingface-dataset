# BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg es una cuantización EXL3 de precisión mixta del modelo MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored ("Abyss 1"), publicada por el usuario BobClawblaw. Se trata de un artefacto derivado, no de un modelo entrenado desde cero: su propósito es reducir el peso en disco y la memoria activa de un modelo de arquitectura DeepSeek V4.1 (MoE con expertos enrutados y componentes densos, más torre de visión y capas borrador MTP) para que pueda ejecutarse en Apple Silicon de 256 GB con ventana de contexto de 1.048.576 tokens.

La cuantización emplea un esquema diferenciado por tipo de tensor: 2,5 bits por peso (bpw) para los expertos MoE enrutados, 6,0 bpw para las proyecciones densas y 8,0 bpw para la cabeza LM, con calibración mediante Hessian completo sobre 256 muestras mixtas. El resultado ocupa 166 GiB en disco y unos 196,5 GiB activos en ejecución, lo que permite caber en un Mac de 256 GB con margen.

Su relevancia radica en que demuestra una ruta práctica para servir modelos de contexto extremadamente largo (1M tokens) en hardware de consumo profesional con memoria unificada, manteniendo una degradación de perplejidad medida del +1,719 % frente al modelo nativo en FP8+FP4, y con soporte de visión, tool calling y modo de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia DeepSeek V4.1), con expertos enrutados, expertos compartidos densos, torre de visión nativa y capas borrador MTP (DSpark) |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de los pesos) |
| Parámetros activos | No disponible (se indica top-6 sobre 384 expertos enrutados, sin cifra de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | EXL3 con códec `mcg` y precisión mixta: 2,5 bpw (`halves=5`, `mcg_5`) en expertos MoE enrutados; 6,0 bpw (`halves=12`, `mcg_12`) en proyecciones densas; 8,0 bpw (`halves=16`, `mul1_16`) en `lm_head`; componentes nativos preservados en FP8/FP4 (capas borrador `mtp.0..2`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), con tablas Engram externas empaquetadas (`engram-l1-r0of1.bin`, `engram-l14-r0of1.bin`) y `engram-token-map.bin` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia DeepSeek V4.1 y presenta una arquitectura de mezcla de expertos (MoE) con 384 expertos enrutados y selección top-6, junto con expertos compartidos de tipo denso. Además de las capas de atención y FFN, incorpora una torre de visión nativa, capas borrador MTP (`mtp.0..2`) para decodificación especulativa con el drafter DSpark, y tablas Engram externas que se referencian mediante la variable de entorno `TF_DSV41_ENGRAM_DIR`. La cuantización preserva estos componentes nativos sin cuantizar en EXL3, de modo que la visión y el borrador especulativo mantienen su precisión original.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí está documentado es el proceso de cuantización: calibración con Hessian completo en cascada sobre 256 muestras mixtas de prosa, código, matemáticas y razonamiento, y un repack denso NAX de 5,4 GiB para los kernels Metal 4 NAX. El códec `mcg` habilita kernels MoE enrutados de Metal 4 NAX con cero sobrecoste ALU (`mcg_5`), lo que según el autor hace que 2,5 bpw `mcg` sea más rápido que 3,0 bpw en latencia de decodificación, en `c=1` de prosa y código, en agregado `c=8` y en prefill, además de mejorar ligeramente el ΔPPL frente a 2,5 bpw `mul1` (+1,719 % frente a +1,804 %).

## Capacidades

- Generación de texto en prosa abierta, ensayo técnico y narrativa, con modo de razonamiento (thinking) activable.
- Generación de código, incluido código con razonamiento intermedio (`code-thinking`).
- Razonamiento lógico y matemático (pruebas `logic-off` y `logic-thinking` superadas 10/10).
- Visión: torre de visión nativa preservada, con pruebas de visión superadas 6/6.
- Tool calling / function calling (prueba `tools` superada).
- Comportamiento agéntico multi-paso: prueba `agentic-hermes` superada con 4/4 módulos, 0 relecturas repetidas y 90,1 % de acierto de caché de prefijo en caliente.
- Contexto largo de hasta 1.048.576 tokens, con caché de prefijo (99,8 % de acierto en pruebas de turnos).
- Decodificación especulativa mediante drafter DSpark (capas MTP nativas).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos y refactorización asistida: con 1M tokens de contexto, el modelo puede cargar un árbol de código extenso y razonar sobre dependencias entre ficheros; las pruebas de código reportan 134,6 tok/s en `c=1` y 91,9 tok/s en modo code-thinking.
- Agentes autónomos de larga duración: el comportamiento agéntico verificado (4/4 módulos, 0 relecturas, 90,1 % de caché de prefijo) lo hace adecuado para bucles multi-paso con herramientas donde la reutilización de prefijo reduce la latencia de TTFT en caliente a 62 ms.
- Asistencia sobre documentación técnica extensa: la ventana de 1M tokens permite ingerir manuales, especificaciones o normativas completas y hacer preguntas con citas; el prefill medido alcanza 2.790 tok/s a 32K de contexto.
- Procesamiento de imágenes con extracción estructurada: la torre de visión nativa permite pasar capturas, diagramas o documentos escaneados y obtener salida en JSON (156,5 tok/s en `c=1` JSON).
- Servicio concurrente en Mac de 512 GB: con `--parallel 4` y `c=8` se obtienen 288,3 tok/s agregados (36,0 tok/s por stream), un +66,9 % frente a FP8 nativo, útil para equipos pequeños que comparten un único servidor.
- Generación de narrativa y contenido largo en local: en `c=1` la prosa abierta rinde 71,9–81,8 tok/s y la narrativa con thinking 126,5 tok/s, suficiente para generación interactiva sin depender de la nube.
- Evaluación de modelos y experimentación con cuantización: al estar publicados el recetario, los scripts y las mediciones, sirve como referencia reproducible para estudiar el impacto de EXL3 en calidad (ΔPPL +1,719 %, KL 0,0956).

## Benchmarks y rendimiento

Evaluación de logits en FP64 sobre vocabulario completo (129.280 tokens de vocabulario, 65.472 tokens evaluados) frente al modelo nativo FP8+FP4:

| Métrica | Valor |
|---|---|
| ΔPPL | +1,719 % (7,406 frente a 7,281) |
| KL | 0,0956 (código 0,0567) |
| Top-1 | 88,66 % (código 94,97 %) |
| Top-5 | 99,08 % |

Rendimiento medido en Apple M5 Ultra de 512 GB con NAX v6, DSpark activado y contexto de 1M:

| Escenario | Resultado |
|---|---|
| TTFT saludo / caliente / thinking | 50 ms / 4 ms (6/6 en caché) / 128 ms |
| Lógica sin thinking / con thinking | 10/10 (42–73 tok/s) / 10/10 (46–73 tok/s, 0 fugas) |
| Agéntico (agentic-hermes) | 4/4 módulos, 90,1 % caché de prefijo, 14,5 s |
| Visión | 6/6, 57,0 tok/s |
| Ensamblador (asm) | 4/4, 113,7 tok/s |
| Cadena (chain) | 4/4 |
| Historia con thinking | 126,5 tok/s |
| Herramientas (tools) | 1/1 |
| Muestreo | 9/9 |
| Turnos (turns) | 99,8 % de acierto de caché de prefijo, 62 ms TTFT en caliente |
| Prefill 4K / 8K / 16K / 32K | 2.040 / 2.495 / 2.764 / 2.790 tok/s |
| `c=1` prosa / ensayo / código / JSON / code-thinking | 71,9–81,8 / 82,4 / 134,6 / 156,5 / 91,9 tok/s |
| `c=4` agregado | 242,9 tok/s (60,7 por stream, 2,05× FP8 nativo) |
| `c=8` agregado | 288,3 tok/s (36,0 por stream, +66,9 % frente a FP8) |
| Prefill en frío 13,7K / 54,7K | 2.577 / 2.689 tok/s (162,2 tok/s de decodificación a 54,7K de contexto) |
| Latencia de verificación rows=1/4/16/32 | 19,2 / 24,5 / 40,3 / 53,1 ms |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Memoria en disco: 166 GiB para los pesos cuantizados.
- Memoria activa estimada: 167,3 GiB de pesos cableados + 5,4 GiB de repack denso NAX + 15,8 GiB de búferes objetivo (4 × 1M de ranuras KV CSA2) + 8,0 GiB del drafter DSpark = 196,5 GiB totales activos.
- Hardware objetivo: Apple Silicon de 256 GB (M3 Ultra / M5 Ultra), donde encaja con unos 60 GiB de margen; los Mac de 512 GB permiten además concurrencia de alto rendimiento.
- GPU de consumo (NVIDIA): no disponible; el artefacto está orientado a Metal y Apple Silicon, no se documenta soporte en CUDA.
- Despliegue: servidor `tensorfold-dsv41 serve` (TensorFold `dsv41-metal-serve`) con las variables `TF_EXPERIMENTAL=deepseek`, `TF_DSV41_ENGRAM_DIR`, `TF_DSV41_ASSETS`, `TF_EXL3_FAST=1`, `TF_DSV41_CSA2_SGMM=1`, `TF_DSV41_DRAFT_PLAIN_STREAMS=9` y `TF_DSV41_CALIB=measure`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; en resumen, 71,9–81,8 tok/s en `c=1` de prosa, 134,6 tok/s en código, 288,3 tok/s agregados en `c=8`, y prefill de hasta 2.790 tok/s a 32K de contexto.

## Comparativa con modelos similares

| Modelo | Cuantización | Precisión (ΔPPL) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg (este) | EXL3 mixta 2,5/6,0/8,0 bpw | +1,719 % | 1M | MIT | Hugging Face, 79 descargas |
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mcg | EXL3 mixta 3,0/6,0/8,0 bpw | +0,537 % | 1M | MIT | Hugging Face (mismo autor) |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored (base) | FP8/FP4 nativo | referencia (0 %) | 1M | no disponible en la información | Hugging Face |

La variante de 3,0 bpw ofrece prácticamente pérdida nula (+0,537 % de ΔPPL) a cambio de mayor huella, pensada para Mac de 512 GB; la de 2,5 bpw prioriza caber en 256 GB y velocidad de decodificación con kernels `mcg_5`. El modelo base en FP8/FP4 es la referencia de calidad, pero requiere más memoria. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored" (Abyss 1); cabe esperar una menor alineación de seguridad y mayor probabilidad de generar contenido sensible o inapropiado sin filtros, lo que exige controles externos en producción.
- La cuantización introduce una degradación medible: ΔPPL de +1,719 % y Top-1 del 88,66 % (94,97 % en código), con un KL de 0,0956; en tareas de razonamiento o código de alta precisión conviene validar frente al modelo nativo.
- El artefacto está orientado exclusivamente a Apple Silicon con Metal 4 NAX; no se documenta soporte en CUDA, ROCm ni CPU, lo que limita su portabilidad a infraestructura NVIDIA.
- Requiere componentes externos (tablas Engram empaquetadas y variables de entorno específicas de TensorFold); una configuración incorrecta de `TF_DSV41_ENGRAM_DIR` o `TF_DSV41_ASSETS` impide el arranque.
- La ventana de 1M tokens consume 15,8 GiB solo en búferes KV CSA2, de modo que el contexto máximo práctico depende de la memoria libre y de la concurrencia configurada.
- No se documentan idiomas soportados ni evaluación multilingüe; no debe asumirse un rendimiento uniforme fuera del inglés.
- La licencia MIT se aplica al artefacto de cuantización; la licencia y condiciones del modelo base no están disponibles en la información proporcionada y deben verificarse antes de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio; cualquier estimación de VRAM basada en parámetros sería especulativa.
- Riesgo de alucinación inherente a los modelos de lenguaje; las pruebas de razonamiento y agénticas reportadas son cualitativas (PASS) y no sustituyen una evaluación de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Variante 3,0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mcg
- Recetario y scripts: https://github.com/BobClawblaw/dsv41-abliterated-exl3-m5-ultra
- Mirror del recetario: https://recipes.c21r.com/recipe/dsv41-abliterated-exl3-m5-ultra/
- Mirror general: https://recipes.c21r.com/
- TensorFold PR #7717 (NAX v6): https://github.com/ashhart/TensorFold/pull/7717
