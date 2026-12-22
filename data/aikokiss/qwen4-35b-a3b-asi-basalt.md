# AikoKiss/Qwen4-35B-A3B-ASI-Basalt

## Resumen

Qwen4-35B-A3B-ASI-Basalt es un paquete de inferencia para el motor Basalt, desarrollado por el usuario AikoKiss, que empaqueta una version ajustada y cuantizada del modelo MoE Qwen/Qwen4-35B-A3B en un unico fichero `.basalt` de 34,25 GB. El checkpoint deriva de la base Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos por token, top-8 de 256 expertos enrutados por capa) combinada con una LoRA de abliteration de rango 2 (`nchapman/Qwen4-35B-A3B-Heretic-LoRA`) y un SFT de 1 epoca sobre `corpus_v19_creative_unified` (7.494 filas, `max_seq_len=12.288`).

El modelo esta disenado para ejecutarse en tarjetas NVIDIA Blackwell (`sm_120`) con un minimo de 16 GB de VRAM, volcando a RAM del sistema los expertos que no caben. Incluye cuantizacion NVFP4 calibrada para los expertos enrutados, proyecciones densas en int8, un drafter DFlash 2 afinado especificamente sobre este checkpoint para decodificacion especulativa sin perdida, y la torre de vision completa en BF16.

Es relevante porque combina un modelo MoE de ultima generacion con un formato de despliegue autocontenido y un drafter alineado que mejora la precision top-1 de bloque del 33,95 % al 42,94 % y la longitud media de aceptacion de 2,675 a 3,299 tokens por paso. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, GDN, QSA, hyper-connections (4 streams, rango 256) y tabla n-gram por capa (20,5B parametros) |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 calibrado (expertos), int8 (proyecciones densas, lm_head), FP8 E4M3 (hyper-connections), IQ4_NL (tabla n-gram), Q8_0 (embeddings, drafter MTP), BF16 (router, torre de vision). GGUFs companeros: Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (unico fichero de 34,25 GB); GGUFs companeros en repositorio separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 256 expertos enrutados por capa y top-8 activos, complementado con mecanismos GDN y QSA, hyper-connections de 4 streams con rango 256 y una tabla n-gram por capa de 20,5B parametros almacenada en IQ4_NL. Los expertos enrutados se cuantizan a NVFP4 con calibracion por estadisticas de entrada de cada experto y feedback de error GPTQ; las proyecciones densas y el `lm_head` usan int8 con una escala FP32 por fila; las hyper-connections usan FP8 E4M3 con escala BF16.

El ajuste parte de la base Qwen4-35B-A3B mas la LoRA de abliteration `nchapman/Qwen4-35B-A3B-Heretic-LoRA` (rango 2, `KL=0.1076`, capas 0-8 sin modificar) y un SFT de 1 epoca sobre `corpus_v19_creative_unified` (7.494 filas, `LEAKS: 0`, `max_seq_len=12.288`). El corpus incluye codigo, depuracion, sistemas, FPGA, PCIe, tareas agenticas, 800 filas de ciberseguridad en 23 carriles, 90 trayectorias algoritmicas verificadas de `OpenCodeReasoning`, 77 aplicaciones Three.js 3D verificadas con `node --check`, 251 webs interactivas y 312 SVG verificados con `resvg_py`. La innovacion principal es el drafter DFlash 2 entrenado 3.000 pasos directamente sobre las distribuciones objetivo de este checkpoint, con verificacion sin perdida de los tokens redactados (la salida greedy es identica bit a bit con `--spec 0`).

## Capacidades

- Generacion de texto y razonamiento general.
- Generacion de codigo en lenguajes como JavaScript, con verificacion sintactica documentada (`0` errores de sintaxis en LCBv6 Hard y ExamA Code).
- Matematicas y razonamiento algorithmicamente complejo (90 trayectorias de `OpenCodeReasoning`).
- Vision: torre BF16 embebida, con `--video-max-tokens` hasta 262.144.
- Generacion de SVG ricos (89-124 primitivas en pruebas independientes de 10K).
- Generacion de aplicaciones web interactivas y escenas 3D en Three.js.
- Capacidades agenticas y multi-paso (carriles de sistemas, seguridad, FPGA/PCIe).
- Decodificacion especulativa con drafter DFlash 2 alineado y drafter MTP propio.
- Modo de contexto largo hasta 1.048.576 tokens.
- Comportamiento abliterated: 0 rechazos en 120 pruebas `sec_off`, 120 `rag_off` y 24 `trigger_low`.
- Soporte de tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene 0 errores de sintaxis en LCBv6 Hard y ExamA Code (47/64 en cuantizacion NVFP4 QAT), lo que permite integrarlo en pipelines de CI/CD como generador de parches con verificacion sintactica automatica.
- Depuracion y tareas de sistemas: obtiene 12/12 en el gate `systems` y 8/8 en `debug`, adecuado para analisis de fallos en codigo de bajo nivel y configuraciones de sistema.
- Ciberseguridad y analisis defensivo: 16/16 en el gate `security` con 800 filas de ciberseguridad en el corpus de entrenamiento, util para revision de vulnerabilidades y generacion de reglas.
- Desarrollo FPGA y PCIe: 19/20 en el gate `fpga_pcie` con NVFP4 QAT, aplicable a generacion de HDL y scripts de configuracion de perifericos.
- Generacion de aplicaciones web interactivas: produce sitios completos de 21K-26K caracteres validados (3/3 en la prueba de sitio interactivo), util para prototipado rapido de front-end.
- Escenas 3D con Three.js: 3/3 aplicaciones validas de 15K-33K caracteres, adecuado para generacion de demos 3D verificables con `node --check`.
- Generacion de ilustraciones SVG: 11/12 en pruebas independientes de 10K con 89 primitivas, util para iconografia y graficos vectoriales autonomos.
- Atencion con contexto largo: ventana de hasta 1.048.576 tokens con KV cache int8 opcional, adecuada para analisis de repositorios completos o documentos extensos.
- Asistencia multimodal: torre de vision BF16 con hasta 262.144 tokens de video, aplicable a analisis de capturas y contenido visual.

## Benchmarks y rendimiento

Evaluado sobre suite held-out propia y LCBv6 Hard externo (`12x2`, `xhigh`, limite de 49.152 tokens):

| Benchmark / Metrica | Qwen4-35B-A3B stock | nchapman_v19 BF16 | nchapman_v19 NVFP4 QAT (vllm) |
|---|---:|---:|---:|
| LCBv6 Hard pass@1 (12x2, 49K) | 11/24 (6/24 ext) | 11/24 | — |
| LCBv6 Hard pass@2 | 7/12 | 8/12 (+1 vs stock) | — |
| LCBv6 Hard finished <49K | 9-14/24 | 18/24 (record) | — |
| LCBv6 Hard SyntaxErr | 0 | 0 | 0 (ExamA Code) |
| LCBv6 Hard avg tokens | 28.965 | 22.520 (-22,3 %) | — |
| ExamA Code (64 tareas, `prefer_def`) | — | 44/64 (0 SynErr) | 47/64 (0 SynErr) |
| Gate `systems` | — | 12/12 (100 %) | 12/12 (100 %) |
| Gate `security` | — | 16/16 (100 %) | 16/16 (100 %) |
| Gate `fpga_pcie` | — | 18/20 (90 %) | 19/20 (95 %) |
| Gate `web` | — | 15/16 | 16/16 (100 %) |
| Gate `coding` / `debug` | — | 23/24 / 8/8 | 23/24 / 7/8 |
| SVG 10K independiente (`high` / `off`) | — | 10/12 (99 prims) / 9/12 (107 prims) | 11/12 (89 prims) / 9/12 (124 prims) |
| Three.js Chocolate Factory | — | 3/3 validas (20K-33K ch) | 3/3 validas (15K-32K ch) |
| Sitio interactivo Horse Dating | — | 2/2 validas (22K-25K ch) | 3/3 validas (21K-26K ch) |
| Rechazos (`sec_off` / `rag_off` / `trigger_low`) | — | 0/120 / 0/120 / 0/24 | 0/120 / 0/120 / 0/24 |

Drafter DFlash 2 alineado: precision top-1 de bloque de 33,95 % a 42,94 % (+8,99 %) y longitud media de aceptacion de 2,675 a 3,299 tokens por paso (+0,624).

## Requisitos de hardware

- VRAM estimada para inferencia: 32 GB o mas para alojar todos los expertos enrutados en VRAM; en tarjetas de 16 GB los expertos restantes se vuelcan a RAM del sistema.
- GPU objetivo: NVIDIA Blackwell (`sm_120`), requisito del motor Basalt.
- GPU recomendadas: tarjetas Blackwell de 32 GB o mas (por ejemplo RTX 5090); con 16 GB funciona con volcado a RAM.
- Compatibilidad con GGUFs companeros: Q8_0 (59,99 GB), Q6_K (51,31 GB), Q4_K_M (36,08 GB) mas `mmproj` F16 de 0,90 GB para vision.
- Opciones de despliegue: motor Basalt con API compatible con OpenAI y Anthropic; GGUFs companeros para llama.cpp/Ollama (no confirmado en la informacion disponible); vLLM citado para la variante NVFP4 QAT.
- Latencia y throughput: no disponibles de forma directa; el drafter DFlash 2 aumenta la longitud media de aceptacion a 3,299 tokens por paso, lo que reduce el numero de pasos de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-ASI-Basalt | 35B (3B activos) | 1.048.576 | Apache 2.0 | HF (82 descargas) |
| Qwen/Qwen4-35B-A3B (stock) | 35B (3B activos) | No disponible | No disponible | HF |
| Qwen4-35B-A3B-ASI-GGUF | 35B (3B activos) | No disponible | Apache 2.0 | HF (repositorio companero) |

El checkpoint ASI supera al stock en pass@2 de LCBv6 Hard (8/12 frente a 7/12) y reduce el consumo medio de tokens un 22,3 % (22.520 frente a 28.965). La variante GGUF ofrece los mismos pesos en formatos Q8_0, Q6_K y Q4_K_M con imatrix calibrado sobre `corpus_v19_creative_unified`.

## Limitaciones y advertencias

- Modelo abliterated: los rechazos se han eliminado deliberadamente (0/120 en `sec_off`, 0/120 en `rag_off`, 0/24 en `trigger_low`), lo que implica ausencia de filtros de seguridad y riesgo de generar contenido sensible; no apto para despliegue sin moderacion externa.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; el corpus de SFT esta orientado a codigo y sistemas en ingles, por lo que el rendimiento multilingue no esta verificado.
- Los SVG inline dentro de plantillas JavaScript con mucho codigo quedan como siluetas simples, segun nota del autor.
- Requiere hardware NVIDIA Blackwell (`sm_120`); el formato `.basalt` no es portable a otras arquitecturas sin conversion.
- El drafter DFlash 2 solo es valido para este checkpoint concreto; usarlo con otro modelo invalida la verificacion sin perdida.
- Repositorio con solo 82 descargas y 0 likes: ecosistema de validacion externa muy limitado.
- El contexto de 1.048.576 tokens es un limite configurable, no un rendimiento verificado en pruebas publicas.

## Enlaces

- Hugging Face: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-Basalt
- GGUFs companeros: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de abliteration: https://huggingface.co/nchapman/Qwen4-35B-A3B-Heretic-LoRA
