# kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF

## Resumen
Nex-N2.5-mini-ROCmFP4-GGUF es la cuantización en formato GGUF con precisión ROCmFP4 del modelo Nex-N2.5-mini, desarrollado por nex-agi y cuantizado por el usuario kingjones777. El modelo base es un transformer MoE de arquitectura Qwen3.5 con 35.107 millones de parámetros en BF16, 40 capas (30 de atención lineal Gated DeltaNet y 10 de atención completa), 256 expertos enrutados con 8 activos y una ventana de contexto de 262.144 tokens. Es multimodal (texto e imagen) y admite razonamiento con etiquetas think.

Esta cuantización está específicamente optimizada para las GPU de AMD, en especial Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151), donde se han medido velocidades de procesamiento de prompt de 1801,9 tok/s y generación de 73,98 tok/s. Incluye el proyector de visión en un fichero separado `mmproj-Nex-N2.5-mini-BF16.gguf`.

Su relevancia actual radica en que el upstream no publica GGUF y esta versión permite ejecutar un MoE de 35 millardos con 262.144 tokens de contexto en un único equipo con memoria unificada de 128 GB, usando cuantización de 4 bits compatible con el stack ROCm/llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE Qwen3.5 (30 capas Gated DeltaNet + 10 capas de atención completa, 40 capas) |
| Parametros totales | 35.107.181.936 (BF16); 34.660.610.688 según metadatos Hub |
| Parametros activos | No disponible (256 expertos enrutados, 8 activos) |
| Longitud de contexto | 262.144 tokens (cargado 131.072 en la medición) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits), Q6_K (cabeza de salida), FP32 (routers), BF16 (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Otras especificaciones relevantes: tamaño del repositorio 58,1 GB. Tres ficheros GGUF de 4 bits: `Nex-N2.5-mini-Q4_0-ROCmFP4-FAST.gguf` (18,64 GB, 4,3 bits/peso), `Nex-N2.5-mini-Q4_0-ROCmFP4-STRIX_LEAN.gguf` (18,73 GB, 4,32 bits/peso) y `Nex-N2.5-mini-Q4_0-ROCmFP4-COHERENT.gguf` (19,84 GB, 4,58 bits/peso). Proyector de visión `mmproj-Nex-N2.5-mini-BF16.gguf` (0,9 GB, BF16).

## Arquitectura y entrenamiento
La arquitectura es un MoE de 40 capas con esquema híbrido de atención: 30 capas de atención lineal Gated DeltaNet y 10 capas de atención completa. Dispone de 256 expertos enrutados con 8 activos por token. Los routers se mantienen en FP32 mientras que el resto de pesos se almacenan en ROCmFP4 o Q6_K según el tensor. La cabeza de salida (`output.weight`) se conserva en `Q6_K` en todas las variantes del repositorio, mientras que la incrustación de entrada varía según el nivel (ROCmFP4 en FAST y STRIX_LEAN, Q6_K en COHERENT).

No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni si se utilizó RLHF o DPO. Destaca que el checkpoint, aunque declara en `config.json` `mtp_num_hidden_layers: 1`, no incluye pesos `mtp.*` (el GGUF BF16 convertido lee 0 tensores `nextn`), por lo que no hay decodificación especulativa en estos ficheros. La cuantización ROCmFP4 emplea una escala por cada 32 pesos (4,25 bits) o dos escalas por cada 32 pesos (4,5 bits), y está pensada para las GPU de AMD.

## Capacidades
- Generación de texto multimodal (image-text-to-text): entrada de texto e imágenes.
- Razonamiento activable mediante etiquetas think. En el ejemplo de arranque de Super Roc se desactiva por defecto (`--think off`) y se activa por petición con `chat_template_kwargs.enable_thinking`.
- Generación de código (medida en 73,3 tok/s sobre dos prompts de código).
- Soporte de tool calling / function calling: en las pruebas se midieron 7/8 en modo required y 7/8 en modo auto.
- Soporte de agentes y razonamiento multi-paso mediante el estándar de herramientas de llama.cpp/Super Roc.
- Capacidad visión: la prueba de visión se marcó como "pass".
- Capacidad multiidioma: no disponible.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de 131.072 tokens cargados en la configuración de ejemplo, permitiendo incluir historiales largos e incluso imágenes de tickets.
- Análisis de documentos con imágenes: al ser multimodal (texto + imagen), admite lectura de capturas, diagramas o scanned pages dentro del mismo pipeline de generación.
- Generación de código en producción: integrable en pipelines de CI/CD a través de llama-server/Super Roc exponiendo una API compatible con chat completions; la medición de 73,3 tok/s en salida de código valida su uso interactivo.
- Agentes locales basados en tool calling: con 7/8 en las pruebas de invocación de herramientas, es apto para prototipos de agentes que consultan APIs o bases de datos locales.
- Razonamiento con modo think bajo demanda: activando `enable_thinking`, se puede usar para tareas matemáticas o de análisis donde se requiera razonamiento extendido.
- Despliegue en estaciones de trabajo con GPU AMD: gracias a ROCmFP4, el modelo de 35 millardos en 4 bits cabe en una Ryzen AI Max+ 395 con 128 GB de memoria unificada, permitiendo inferencia local sin servidores externos.
- Resumen y análisis de repositorios de código: la ventana de 262.144 tokens cubre repositorios medianos completos en una sola pasada.

## Benchmarks y rendimiento

Datos medidos en la model card sobre Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 (release candidate), una petición a la vez, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 20 |
| Procesamiento de prompt p1k (tok/s) | 1801,9 |
| Procesamiento de prompt p8k (tok/s) | 1883,0 |
| Generación p1k (tok/s) | 73,98 |
| Generación p8k (tok/s) | 67,45 |
| Generación de código (tok/s) | 73,3 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cached / prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter | off |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los GGUF de 4 bits ocupan entre 18,64 GB (FAST) y 19,84 GB (COHERENT), más 0,9 GB del proyector de visión BF16.
- GPU recomendadas: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el objetivo principal y donde se han medido velocidades. Existe una build preliminar para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) en el release "AMD Preview 1", sin velocidades publicadas.
- Cabe en consumer GPU: sí, en GPU AMD de gama alta con 24 GB o más pueden caber los tres ficheros; en GPU con menos memoria, el motor puede mantener algunas capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (`superroc serve`) es el motor recomendado para Strix Halo; Lemonade con llamacpp.rocm_bin apuntando a `/opt/superroc/lemonade`; llama.cpp/llama-server (la medición compara con un build "unpatched" en el commit d3ca537); Ollama y vLLM no aparecen como validados en la información disponible. También hay una variante de estos tres niveles cuantizados con imatrix en el repositorio kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF.
- Latencia y throughput estimados: ver tabla de la sección anterior; en el equipo de referencia, generación de ~74 tok/s a p1k y ~67 tok/s a 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Nex-N2.5-mini-ROCmFP4-GGUF (este) | 35,1 B (BF16) | 262.144 | Texto + imagen | Apache 2.0 | ROCmFP4, cabeza en Q6_K, sin speculative decoding |
| nex-agi/Nex-N2.5-mini (upstream) | 35,1 B (BF16) | 262.144 | Texto + imagen | Apache 2.0 | Sin GGUF publicado; pesos BF16 |
| julianmb/Nex-N2.5-mini-ROCmFP4-GGUF | 35,1 B (BF16) | 262.144 | Texto + imagen | Apache 2.0 | `output.weight` en Q4_0_ROCMFP4_FAST, sin metadatos imatrix |
| kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF | 35,1 B (BF16) | 262.144 | Texto + imagen | Apache 2.0 | Mismos tres niveles 4-bit con imatrix |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo de base Qwen3.5, se heredan los sesgos conocidos del mismo.
- Alucinación: no hay evaluación publicada de tasas de alucinación en la información disponible; se recomienda validación humana en usos sensibles.
- Contexto e idioma: la ventana declarada es de 262.144 tokens, pero la configuración medida carga 131.072; los idiomas soportados no están indicados en la información disponible.
- Licencia: Apache 2.0, por lo que el uso comercial está permitido en principio, pero conviene verificar que la cuantización mantiene todos los requisitos de la licencia del modelo base.
- Advertencias de producción: no hay cabeza MTP en el checkpoint, por lo que no se puede usar decodificación especulativa; las velocidades publicadas corresponden únicamente a Strix Halo (gfx1151) y a una única petición simultánea; en otras GPU AMD las velocidades no están validadas. El etiquetado de precisión de Hugging Face no reconoce los tipos de tensor ROCmFP4 y puede mostrar un número distinto al real. El formato ROCmFP4 requiere kernels específicos (Super Roc, forks de llama.cpp con soporte ROCmFPX); no emplea los GGUF estándar de llama.cpp sin esas extensiones.

## Enlaces
- Página del modelo: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Repo de imatrix: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF
- Otra build pública ROCmFP4 (julianmb): https://huggingface.co/julianmb/Nex-N2.5-mini-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue para otros chips AMD: https://github.com/kingjones30/superroc/issues/4
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formato y kernels): https://github.com/charlie12345/ROCmFPX
