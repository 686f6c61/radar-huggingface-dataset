# Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw es una cuantización de alta fidelidad del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por Mia-AiLab. Se ha generado con ExLlamaV3 (v1.7.1, codebook `mul1`) y una calibración coherente de 4K (`cal_v3.1`), y está dimensionada específicamente para ejecutarse en 2× NVIDIA DGX Spark (256 GB de memoria unificada) con tablas Engram externas respaldadas por SSD.

El modelo base es un transformer MoE multimodal (entrada imagen-texto, salida texto) con 106.379.293.010 parámetros totales según los metadatos del Hub. Los pesos cuantizados ocupan 199 GiB en RAM (41 shards, 2,92 bpw de media), con un bitrate diferenciado por componente: 3,0 bpw para la mayoría de expertos MoE enrutados, 2,5 bpw para las 8 capas centrales, 5,0 bpw para la atención MLA densa y expertos compartidos, 6,0 bpw para indexers dispersos y `lm_head`, 4,0 bpw para el drafter DSpark MTP, y BF16 sin cuantizar para la torre de visión.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de más de 100.000 millones de parámetros en hardware de escritorio con memoria unificada, manteniendo una concordancia Top-1 del 97,13 % frente a los pesos originales FP8/MXFP4 en 123 conversaciones retenidas de 4K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención MLA densa, indexers dispersos, MTP drafter DSpark y torre de visión |
| Parametros totales | 106.379.293.010 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (la evaluación se realizó con `max_len=4096`) |
| Tipos de cuantizacion | EXL3 `mul1` con bitrate por componente: 3,0 bpw (expertos MoE enrutados, capas 0–17, 26–39, 32), 2,5 bpw (expertos MoE enrutados, capas 18–25), 5,0 bpw (atención MLA densa y expertos compartidos), 6,0 bpw (indexers dispersos y `lm_head`), 4,0 bpw (DSpark MTP drafter, 3 capas), 16,0 bpw BF16 sin cuantizar (torre de visión, 32 bloques + aligner); media 2,92 bpw |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura transformer MoE multimodal con atención MLA (multi-head latent attention) densa, indexers dispersos para atención dispersa, un drafter MTP (multi-token prediction) denominado DSpark de 3 capas y una torre de visión de 32 bloques más aligner. Los expertos MoE enrutados se distribuyen en 40 capas (0–17, 18–25 y 26–39), con 8 capas centrales (18–25) cuantizadas a un bitrate inferior (2,5 bpw) que el resto (3,0 bpw).

La cuantización se realizó con ExLlamaV3 v1.7.1 usando el codebook `mul1` y una calibración coherente de longitud variable de 4K (`cal_v3.1`): 283 filas × 4096 tokens (452.299 tokens válidos), sin empaquetado entre conversaciones y con máximo un token BOS por fila. Las tablas Engram (capas 1 y 14) se mantienen externas en FP8 sin cuantizar, referenciando los shards 47 y 48 del repositorio base (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`) mediante `EXL3_SKIP_ENGRAM_COPY=1` y apuntando el runtime a través de `EXL3_ENGRAM_DIR` / `engram_table_dir` o symlinks con `mmap` sobre SSD. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y matemáticas: la evaluación por dominio muestra KL de 0,00392 en matemáticas con 98,24 % de concordancia Top-1.
- Generación y edición de código: KL de 0,00369 en generación de código (97,89 % Top-1) y 0,01532 en edición de código (98,59 % Top-1).
- Tool calling y function calling: soporte de llamadas simples (KL 0,00820, 98,73 % Top-1), llamadas paralelas (KL 0,00774, 99,01 % Top-1), abstención de herramientas (KL 0,01363, 95,99 % Top-1) y herramientas multi-paso (KL 0,01495, 95,12 % Top-1).
- Razonamiento agéntico y multi-paso: dominio "Agentic Coding" evaluado con KL 0,01270 y 98,61 % Top-1.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`), con torre de visión en BF16 sin cuantizar.
- Decodificación especulativa mediante el drafter DSpark MTP de 3 capas incluido en la cuantización a 4,0 bpw.
- Atención dispersa con indexers dedicados, evaluada en el rango de posiciones 2.049–4.096 con KL de 0,00636 (97,23 % Top-1 en INT8).

## Casos de uso

- Atención al cliente automatizada multi-turno: el modelo mantiene conversaciones multi-turno (dominio "Multi-Turn Chat" evaluado con 95,58 % Top-1) y puede gestionar diálogos largos con contexto de hasta 4K tokens verificado en la evaluación, aunque la longitud máxima de contexto del modelo base no está disponible.
- Generación de código en producción: soporta tool calling y llamadas paralelas a herramientas (99,01 % Top-1 en llamadas paralelas), lo que permite integrarlo en pipelines de CI/CD para generación, edición y revisión de código con invocación de herramientas externas.
- Agentes de codificación autónomos: el dominio "Agentic Coding" muestra 98,61 % de concordancia Top-1, adecuado para agentes que editan repositorios y ejecutan herramientas de forma iterativa.
- Asistentes con razonamiento matemático: el dominio de matemáticas alcanza 98,24 % Top-1, útil para tutores o validadores de cálculos en entornos educativos o financieros.
- Análisis de imágenes con descripción textual: al ser un modelo imagen-texto, puede usarse para extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue en entornos con memoria unificada: dimensionado para 2× DGX Spark (256 GB), permite servir un MoE de más de 100.000 millones de parámetros en hardware de escritorio con tablas Engram en SSD externo.
- Evaluación y experimentación con cuantización de bajo bitrate: útil para investigadores que comparan fidelidad de cuantizaciones EXL3 (2,9 bpw frente a 2,5 bpw) sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card incluye una evaluación de fidelidad de cuantización (teacher-forced next-token, vocabulario completo de 129.280 tokens) frente a los pesos originales FP8/MXFP4, sobre 123 conversaciones retenidas de 4K tokens (268.575 tokens totales, 128.774 tokens de asistente puntuados, `max_len=4096`, `stride=4`, sin solapamiento con la calibración).

| Metrica | EXL3 2.9 bpw (INT8) | EXL3 2.9 bpw (FP16) |
|---|---:|---:|
| KL global vs fuente (nats) | 0,01014 | 0,00985 |
| Concordancia Top-1 global | 97,13 % | 97,14 % |
| PPL cuantizada (fuente: 2,3318) | 2,3252 (−0,28 %) | 2,3265 (−0,23 %) |
| KL contexto largo (pos 2049–4096) | 0,00636 (97,23 % Top-1) | 0,00614 (97,27 % Top-1) |
| Tamano de pesos en RAM | 199 GiB (41 shards, 2,92 bpw) | 199 GiB (41 shards, 2,92 bpw) |

Resultados por dominio (INT8 / FP16):

| Dominio | Tokens puntuados | KL INT8 | KL FP16 | Top-1 INT8 | Top-1 FP16 |
|---|---:|---:|---:|---:|---:|
| Generación de código | 22.724 | 0,00369 | 0,00354 | 97,89 % | 97,91 % |
| Matemáticas | 25.883 | 0,00392 | 0,00383 | 98,24 % | 98,23 % |
| Llamadas paralelas a herramientas | 6.797 | 0,00774 | 0,00769 | 99,01 % | 99,01 % |
| Llamadas simples a herramientas | 5.610 | 0,00820 | 0,00656 | 98,73 % | 98,77 % |
| Agentic Coding | 5.602 | 0,01270 | 0,01357 | 98,61 % | 98,61 % |
| Chat general | 10.943 | 0,01313 | 0,01282 | 96,03 % | 96,11 % |
| Abstención de herramientas | 18.475 | 0,01363 | 0,01287 | 95,99 % | 96,03 % |
| Herramientas multi-paso | 14.387 | 0,01495 | 0,01494 | 95,12 % | 95,20 % |
| Edición de código | 2.703 | 0,01532 | 0,01642 | 98,59 % | 98,63 % |
| Chat corto | 6.690 | 0,01667 | 0,01614 | 96,50 % | 96,38 % |
| Chat multi-turno | 8.960 | 0,02083 | 0,01989 | 95,58 % | 95,51 % |
| Global (11 dominios) | 128.774 | 0,01014 | 0,00985 | 97,13 % | 97,14 % |

Fidelidad por rango de posición:

| Rango de posicion | Tokens puntuados | KL INT8 | KL FP16 | Top-1 INT8 | Top-1 FP16 | Deriva PPL (INT8) |
|---|---:|---:|---:|---:|---:|---:|
| 1–512 | 17.389 | 0,01950 | 0,01900 | 96,26 % | 96,30 % | −0,32 % |
| 513–2.048 | 61.754 | 0,01052 | 0,01026 | 97,29 % | 97,28 % | −0,20 % |
| 2.049–4.096 | 49.631 | 0,00636 | 0,00614 | 97,23 % | 97,27 % | −0,38 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden fidelidad de la cuantización respecto al modelo base, no capacidades absolutas del modelo.

## Requisitos de hardware

- VRAM/memoria estimada: 199 GiB en RAM para los pesos cuantizados (41 shards), más aproximadamente 189 GiB de tablas Engram FP8 externas en SSD (shards 47 y 48 del repositorio base), mapeadas con `mmap` y no residentes en memoria.
- GPU recomendadas: 2× NVIDIA DGX Spark (256 GB de memoria unificada), configuración para la que está dimensionado el repositorio.
- Configuración alternativa de menor bitrate: la variante 2,5 bpw (172 GiB) está pensada para 2× RTX PRO 6000.
- No cabe en una GPU de consumo individual: el tamaño de pesos de 199 GiB excede la VRAM de cualquier RTX 4090 (24 GB) o similar; se requiere memoria unificada o múltiples aceleradores.
- Opciones de despliegue: ExLlamaV3 (librería declarada `exllamav3`), con soporte de kernels INT8 y CUDA graphs en la atención MLA. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito operativo: las tablas Engram deben apuntarse a los shards 47–48 originales mediante `EXL3_ENGRAM_DIR` / `engram_table_dir` o symlinks; sin ellas el modelo no funciona correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw (este) | 106.379.293.010 totales | no disponible | KL 0,01014; Top-1 97,13 % vs fuente | MIT | Hugging Face, 6.344 descargas, 174 likes |
| DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000 | no disponible | no disponible | KL 0,01529; Top-1 96,40 % vs fuente | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 106.379.293.010 totales | no disponible | Referencia FP8/MXFP4 | no disponible | Hugging Face |

La variante de 2,5 bpw (172 GiB) sacrifica fidelidad (KL 0,01529 frente a 0,01014) a cambio de menor huella de memoria y compatibilidad con 2× RTX PRO 6000. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; la fidelidad medida es respecto al modelo base, que conserva sus propios riesgos.
- Idiomas: solo inglés y chino; no hay soporte declarado de español ni de otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo base tiene licencia no especificada en la información disponible; conviene verificar los términos del repositorio `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de producción.
- Dependencia de tablas Engram externas en SSD: sin los shards 47 y 48 del repositorio base el modelo no puede ejecutarse; el acceso `mmap` a SSD introduce latencia adicional no cuantificada.
- Hardware muy específico: dimensionado para 2× DGX Spark con 256 GB de memoria unificada; no es desplegable en GPUs de consumo.
- Contexto verificado limitado a 4K tokens en la evaluación; la longitud máxima de contexto del modelo base no está disponible, por lo que no se debe asumir ventanas mayores sin validación.
- Requiere ExLlamaV3 v1.7.1 o compatible; no hay evidencia de soporte en otros runtimes.
- La cuantización a 2,5 bpw en las 8 capas centrales MoE puede degradar dominios sensibles; los dominios con mayor deriva PPL son herramientas multi-paso (−0,96 %) y abstención de herramientas (−0,79 %).
- El repositorio ocupa 212,9 GB en total, lo que exige almacenamiento significativo además de la memoria de ejecución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 2,5 bpw para 2× RTX PRO 6000: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
