# asf0/Qwen3.6-35B-A3B-GSQ-W4A16

## Resumen

Qwen3.6-35B-A3B-GSQ-W4A16 es una cuantización mixta de precisión del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por el usuario asf0 el 25 de diciembre de 2026. El modelo base pertenece a la familia Qwen3.6 de Alibaba (equipo Qwen) y combina una arquitectura híbrida de capas Gated DeltaNet con capas de atención completa, más una capa MoE de 256 expertos enrutados y 1 experto compartido repartida en 40 capas. El resultado es un modelo de imagen-texto a texto con capacidad de razonamiento, tool calling y agentes.

La aportación de esta variante es reducir el peso en disco de 67 GB (BF16) a 25,3 GB y el consumo de VRAM en vLLM de 70,41 GiB a 21,21 GiB, suficiente para caber en una única GPU de 24 GB sin kernels personalizados. Lo consigue con un esquema `compressed-tensors` estándar (`pack-quantized`): columna vertebral densa en W8A16 y expertos enrutados en W4A16, con tres capas MoE especialmente sensibles promovidas a W8A16.

Es relevante porque demuestra que un MoE multimodal de ~35B parámetros totales con ventana de contexto de hasta 262.144 tokens puede servirse en hardware de consumo con una pérdida de calidad estadísticamente indistinguible de la FP8 oficial (GSM8K emparejado: 235/250 = 94,0%, p = 0,5078 frente a BF16) y con KLD BOS reducida un 63,1% respecto a iteraciones previas del propio cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas con Gated DeltaNet + Gated Attention (atención completa), MoE con 256 expertos enrutados + 1 experto compartido por capa |
| Parametros totales | No disponible de forma verificada (el tamaño se indica como no verificado en el recuento de parámetros; el nombre del modelo sugiere ~35B) |
| Parametros activos | No disponible de forma verificada (el nombre del modelo sugiere ~3B) |
| Longitud de contexto | 262.144 tokens (según el ejemplo de despliegue `--max-model-len 262144`) |
| Tipos de cuantizacion | W4A16-g32 (uint4b8, simétrico) para expertos enrutados; W8A16-g128 (uint8b128, simétrico) para la columna densa y 3 capas MoE (L9, L32, L37); BF16 para visión, MTP, embeddings, lm_head, routers e in_proj_a/in_proj_b de GDN |
| Idiomas soportados | No disponible (el dataset de calibración incluye español y francés, pero no se detalla la lista de idiomas soportados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, formato `pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida: capas Gated DeltaNet (atención lineal con estado recurrente) alternadas o combinadas con capas de atención completa Gated Attention, lo que reduce el coste de la atención en contextos largos. Sobre esa columna se dispone una MoE de 256 expertos enrutados más 1 experto compartido por capa, con `mlp.gate` y `shared_expert_gate` como routers. La rama de visión se conserva intacta en BF16 para permitir entrada de imagen y texto.

La cuantización se realizó en tres fases documentadas por el autor. En la primera, los 40 × 256 expertos enrutados (`gate_up_proj`/`down_proj`) se calibraron con GPTQ dinámico y suavizado SwiGLU sobre 256 secuencias de 1024 tokens de múltiples dominios (WikiText-103, código Python, GSM8K, Wikipedia en francés y español), con Hessians encogidos por Empirical Bayes y rango simétrico `[-8, 7]` en uint4b8. En la segunda, se ordenaron las capas MoE por error relativo normalizado por varianza y se promovieron las tres más sensibles (L9, L32, L37, 768 expertos) a W8A16-g128. En la tercera, se ajustaron 160 pasos de KL-QAD extremo a extremo contra logprobs top-64 del profesor BF16, incluyendo un bin residual de probabilidad de cola para evitar el sobreafilado de la iteración anterior. Todas las escalas se plegaron en tensores BF16 `weight_scale`, sin bytes adicionales en disco.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activable (parsers `qwen3` para razonamiento y `qwen3_coder` para tool calling en vLLM).
- Entrada de imagen y texto (pipeline `image-text-to-text`), con rama de visión conservada en BF16.
- Escritura y comprensión de código, con soporte documentado de tool calling / function calling mediante `--enable-auto-tool-choice`.
- Uso en agentes: el ejemplo de vLLM incluye configuración de `tool_call_parser` y `reasoning_parser`, y la cabecera MTP se mantiene en BF16 para decodificación especulativa.
- Multilingüismo indirecto: el calibrado cubrió datos en inglés, francés y español, pero no hay lista oficial de idiomas.
- Decodificación especulativa compatible mediante el método `dflash` y el modelo draft incoai/Qwen3.6-35B-A3B-DFlash2 (7 tokens especulativos, fp8_per_channel).

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imagen y texto con una ventana de 262.144 tokens, lo que permite conversaciones multi-turno extensas con historial de adjuntos. Se desplegaría con vLLM en una GPU de 24 GB y parser de tool calling para conectar con sistemas de ticketing.
- Generación de código integrada en CI/CD: gracias al soporte de tool calling y al parser `qwen3_coder`, puede orquestarse desde pipelines que invoquen herramientas de análisis estático o de consulta a repositorios.
- Agentes de navegación o automatización: la combinación de MTP en BF16 y decodificación especulativa reduce la latencia por token, lo que favorece bucles de razonamiento largos con múltiples llamadas a herramientas.
- Análisis de documentos escaneados: la rama de visión intacta en BF16 permite extraer información de facturas, formularios o capturas y devolver JSON estructurado mediante function calling.
- Despliegue en hardware de consumo: con 21,21 GiB de VRAM en vLLM cabe en GPU única de 24 GB (RTX 4090, RTX 5090, A6000) y en GPUs de memoria unificada como AMD Strix Halo (Radeon 8060S), con throughput medido de 58,8 tok/s de decodificación y 2.390 tok/s de prefill con el contenedor strix-vllm.
- Sustitución de referencia en evaluación offline: al mantener KLD BOS de 0,01761 y top-1 del 94,12% respecto a BF16, sirve para hacer análisis masivos de prompts con un consumo de VRAM inferior a la mitad del modelo original.
- Investigación reproducible sobre cuantización MoE: el esquema GSQ v4 con KL-QAD y bin de cola es un punto de partida documentado para estudiar el compromiso precisión–memoria en modelos MoE multimodales.

## Benchmarks y rendimiento

| Checkpoint | Disco | VRAM (vLLM stock) | BOS-KLD @ 2k (↓) | p95 KLD (↓) | Top-1 vs BF16 (↑) | Top-20 Mass Δ | PPL vs BF16 (3,660) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.6-35B-A3B (BF16 ref) | 67 GB | 70,41 GiB | 0,00000 | 0,0000 | 100,0% | 0,0000 | 3,660 | 238/250 (95,2%) |
| Qwen3.6-35B-A3B-FP8 | 35 GB | 34,40 GiB | 0,00939 | 0,0375 | 96,34% | -0,0001 | 3,661 (+0,05%) | 235/250 (94,0%) |
| GSQ-W4A16 (MoE v2) | 23 GB | 19,77 GiB | 0,04283 | 0,1742 | 91,31% | +0,0070 | 3,674 (+0,39%) | 238/250 (95,2%) |
| GSQ-W4A16 (MoE v4, este modelo) | 25,3 GB | 21,21 GiB | 0,01761 (0,01817 stock) | 0,0723 | 94,12% | -0,0021 | 3,681 (+0,58%) | 235/250 (94,0%) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible. El autor documenta únicamente la comparativa anterior, medida en vLLM V1 sobre WikiText-2 retenido (depth=2048, con BOS) y GSM8K emparejado con n=250 y razonamiento desactivado. La prueba de McNemar bilateral entre BF16 y GSQ v4 sobre GSM8K da p = 0,5078. Respecto a la versión v2 del propio cuantizador, v4 reduce BOS-KLD un 58,9%, reduce el error p95 de cola un 58,5%, mejora el acuerdo top-1 en 2,81 puntos y elimina el sobreafilado top-20 (+0,0070 → -0,0021).

## Requisitos de hardware

- VRAM estimada para inferencia: 21,21 GiB en vLLM con el backend stock (Marlin en NVIDIA, ROCm en AMD); 70,41 GiB para BF16 y 34,40 GiB para la FP8 oficial como referencia comparativa.
- GPU recomendadas: cualquier GPU NVIDIA de 24 GB o más (RTX 4090, RTX 5090, L4, A6000, L40S, A100, H100) o AMD con ROCm; funciona también en GPUs de memoria unificada.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 24 GB de VRAM, incluida una RTX 4090 en solitario.
- Opciones de despliegue: vLLM upstream (requisito del autor, sin kernels personalizados); llama.cpp, Ollama y TGI no están documentados en la información disponible. Existe un contenedor específico `ghcr.io/asf0/strix-vllm:latest` para Strix Halo.
- Latencia y throughput: en AMD Strix Halo (Radeon 8060S) con `moe_w4a16_decode` activado y depth=2048, 58,8 tok/s de decodificación (+74,0% frente a vLLM stock con 33,8) y 2.390 tok/s de prefill (2,01× frente a 1.191 de vLLM stock). En NVIDIA no se han publicado cifras concretas.
- Aceleración adicional: se recomienda `--kv-cache-dtype=int8_per_token_head`, `--attention-backend=TRITON_ATTN` y, en Strix Halo, `REPLAYSSM=1`, `STRIX_LM_HEAD_W8=w4rescore` y `STRIX_DRAFT_HEAD_W4=128`. La decodificación especulativa `dflash` añade 7 tokens especulativos por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Disco | VRAM vLLM | Contexto | Calidad (BOS-KLD / GSM8K) | Licencia |
|---|---|---:|---:|---:|---|---|
| Qwen3.6-35B-A3B (BF16) | Base sin cuantizar | 67 GB | 70,41 GiB | 262.144 tokens | Referencia (0,0 / 238/250) | Apache 2.0 |
| Qwen3.6-35B-A3B-FP8 | Cuantización FP8 oficial | 35 GB | 34,40 GiB | 262.144 tokens | 0,00939 / 235/250 | Apache 2.0 |
| GSQ-W4A16 MoE v2 | Cuantización W4A16 previa del mismo autor | 23 GB | 19,77 GiB | 262.144 tokens | 0,04283 / 238/250 | Apache 2.0 |
| **GSQ-W4A16 MoE v4 (este modelo)** | Cuantización mixta W4/W8A16 | 25,3 GB | 21,21 GiB | 262.144 tokens | 0,01761 / 235/250 | Apache 2.0 |

No se dispone de datos comparativos con modelos de otros fabricantes (por ejemplo, alternativas densas o MoE de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: es un modelo cuantizado con W4A16 en los expertos enrutados; aunque la KLD se ha reducido mucho, persiste una degradación medible (PPL +0,58% frente a BF16, top-1 del 94,12%). En tareas de alta precisión conviene validar de forma específica con el caso de uso.
- Sesgos conocidos: no hay documentación de evaluación de sesgos en la información disponible; el dataset de calibración cubre inglés, francés y español, lo que puede introducir sesgos de idioma no analizados.
- Contexto e idiomas: la ventana es de 262.144 tokens, pero no hay lista oficial de idiomas soportados ni evaluación de contextos muy largos más allá de depth=2048 en las pruebas publicadas.
- Licencia: Apache 2.0, con atribución a Alibaba Qwen Team por los pesos base; permite uso comercial sin restricciones adicionales documentadas, aunque conviene revisar la model card del modelo base.
- Compatibilidad: el autor exige vLLM upstream con `compressed-tensors`; no se documenta soporte en llama.cpp, Ollama, TGI ni motores de cuantización alternativa. El formato es `pack-quantized` con W4A16/W8A16 mixto, así que herramientas que esperan una única precisión pueden fallar.
- Parámetros sin verificar: el recuento de parámetros de la ficha de Hugging Face aparece como no verificado y el tamaño debe inferirse del nombre del modelo; no deben usarse esos datos para calcular VRAM.
- Rendimiento: las cifras de throughput documentadas son específicas de AMD Strix Halo con un contenedor personalizado; no hay números publicados para NVIDIA más allá del consumo de VRAM.
- El único soporte de razonamiento documentado pasa por el parser `qwen3` de vLLM; si se sirve fuera de vLLM, las etiquetas think pueden filtarse mal en el prompt o la respuesta.

## Enlaces

- Ficha del modelo: https://huggingface.co/asf0/Qwen3.6-35B-A3B-GSQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo draft para decodificación especulativa: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Repositorio con receta para Strix Halo: https://github.com/asf0/libstrix
- Contenedor vLLM para Strix Halo: ghcr.io/asf0/strix-vllm:latest
