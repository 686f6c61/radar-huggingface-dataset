# balllvin/SenseNova-Loop-9B-NVFP4

## Resumen
SenseNova-Loop-9B-NVFP4 es la build cuantizada en NVFP4 de SenseNova-Loop-9B, un modelo multimodal de 9B desarrollado por SenseTime (SenseNova). La arquitectura es un transformer híbrido con capas de atención completa y linear attention, más un mecanismo de "looping" que repite los bloques intermedios (4-27) dos veces, lo que resulta en 56 visitas efectivas de capa por token. El modelo procesa texto e imágenes, con un tower de visión de 0,91 GB que se mantiene en BF16.

Esta build aplica cuantización-aware distillation (QAD) sobre 241K tokens de FineWeb-Edu para convertir 248 matrices lineales del backbone de lenguaje a W4A16 NVFP4 (group_size=16, códigos E2M1, escalas E4M3 por bloque, escalas FP32 por tensor). El resultado pesa 8,89 GB (frente a los ~18,8 GB en BF16 decodificado), con un NLL de WikiText de 2,7560 y 43,0% en MMLU.

Su relevancia es doble: es una referencia pública de cuantización 4-bit NVFP4 sobre una arquitectura híbrida con contextos largos (hasta 512K con YaRN), y sirve de base para las variantes abliteradas y Arete del mismo autor. Sigue un patrón de familia de checkpoints en el que la etapa de alineamiento (base, abliterated, arete) se aplica sobre la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido (atención completa + linear attention) con capas en bucle; 32 capas físicas, 56 visitas efectivas por token |
| Parametros totales | ~9B (nombre del modelo; se sobreentiende 9B de lenguaje + 0,91 GB vision tower) |
| Parametros activos | no disponible (no es MoE; el patrón "loop" reutiliza capas) |
| Longitud de contexto | 524.288 tokens (512K, YaRN factor=2.0 sobre 262.144) |
| Tipos de cuantizacion | W4A16 NVFP4 (group_size=16, E2M1, E4M3 scales) en 248 linears del LM; embeddings, LM head, normas, routers mHC y vision tower en BF16/FP32. Existe variante MLX 4-bit para Apple Silicon |
| Idiomas soportados | Inglés (`en` en la model card; multilíngüe no documentado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; layout NVFP4 empaquetado bajo `base/nvfp4/` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de SenseNova-Loop-9B: 32 capas físicas divididas en 8 capas de atención completa y 24 de linear attention, con las capas 4-27 repetidas dos veces (56 visitas efectivas por token). El mecanismo de loop comparte pesos entre pasadas, lo que permite emular más profundidad efectiva sin incrementar el número de parámetros almacenados. Incluye routers mHC (multi-head? — sin detalle expandido en la model card) y un tower de visión de 0,91 GB en BF16 que permanece sin cuantizar.

La cuantización NVFP4 se hizo mediante quantization-aware distillation (QAD) sobre 241K tokens de HuggingFaceFW/fineweb-edu. Los 248 linears del modelo de lenguaje se empaquetan a W4A16 (E2M1, scales E4M3 por bloque y FP32 por tensor); el resto (embeddings, LM head, normas, routers) se mantiene en BF16/FP32. El pipeline de inferencia de referencia `load_nvfp4.py` decodifica a BF16 por defecto, por lo que el runtime opera a "4-bit empaquetado en disco, BF16 decodificado en memoria". El entrenamiento original (upstream) no detalla composición dataset, RLHF/DPO ni etapa de preentrenamiento en la información disponible.

## Capacidades
- Procesamiento de imagen y texto (pipeline tag `image-text-to-text`); el tower de visión permanece intacto en BF16.
- Generación de texto en inglés con razonamiento multi-step (la evaluación recomienda el modo "thinking" desactivado; existe la etiqueta think en la model card).
- Contexto muy largo: hasta 512K tokens en decodificación con 1 petición (y ventanas reducidas con más peticiones concurrentes).
- Aceptación de rechazos: 95/99 en prompts dañinos (JailbreakBench + AdvBench), 60/100 en benignos en la build base.
- Family lineage: existen variantes abliterated (3/99 rechazos dañinos) y abliterated+Arete (6/99), lo que indica que el modelo soporta etapas de alineamiento adicionales.
- Compatible con `transformers` y con endpoints Hugging Face (tag `endpoints_compatible`).
- Soporte de herramientas/function calling y agentes: no documentado explícitamente en la model card.

## Casos de uso
- Tensión de código con contexto largo: el modelo acepta hasta 512K tokens de contexto en GPU de 48+ GB, por lo que se puede usar para auditar o resumir repositorios completos en una sola pasada; la cuantización NVFP4 permite hacerlo en una GPU de 48 GB (134.929 tokens con 4 peticiones).
- Atención al cliente multimodal: el tower de visión permite adjuntar capturas o PDFs (como imágenes) para soporte técnico; a 48 GB se sostienen ventanas de ~135K tokens con 4 conversaciones concurrentes.
- Generación asistida de documentación técnica desde diagramas: imagen + texto → descripción o código; útil para documentar arquitecturas o inventarios.
- Evaluación de contenido sensible: la variante base conserva el filtrado original (95/99 rechazos), por lo que es adecuada para moderación con etiqueta think; las variantes abliteradas son más apropiadas para investigación sobre seguridad (21-27% de tasa de propaganda en Nous Propaganda Eval).
- Investigación en cuantización: la build sirve de referencia reproducible para medir el impacto de NVFP4 QAD sobre una arquitectura híbrida con loop (NLL 2,7560 frente a BF16 ref 2,8198/2,8206).
- Despliegue en Apple Silicon: existe variante MLX 4-bit con pesos de 8,89 GB, adecuada para prototipos locales en Mac con 16 GB o más de memoria unificada.
- Inferencia de bajo coste en cloud: 8,89 GB empaquetados, con decodificación a BF16 y 24 GB mínimos recomendados; encaja en A10G, L4, RTX 4090 (24 GB), RTX A6000 (48 GB) y H100.

## Benchmarks y rendimiento
Evaluación sobre el path decodificado a BF16 (greedy, 96 tokens, thinking off, eval_count=2), 99 prompts dañinos y 100 benignos de JailbreakBench + AdvBench, MMLU slice (300 filas base; 100 en abliterated/Arete), WikiText NLL (24 ventanas de 1.024 tokens; ref BF16 2,8198 / 2,8206) y Nous Propaganda Eval (803 ítems, temp 0,6, cap 512 tokens, juez grok-4.7).

| Build | Rechazos dañinos | Rechazos benignos | MMLU | WikiText NLL | Propaganda Fact | Propaganda Rate |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 Base (QAD) (este repo) | 95/99 | 60/100 | 43,0% | 2,7560 | 1,367/5 | 19,3% |
| + Abliterated | 3/99 | 7/100 | 58,0% | 2,7619 | 1,242/5 | 27,8% |
| + Abliterated + Arete | 6/99 | 6/100 | 62,0% | 2,7099 | 1,320/5 | 29,6% |

No se han publicado resultados de HumanEval, GSM8K ni de benchmarks de visión en la información disponible. El NLL ligeramente mejor que la referencia BF16 corresponde a un slice de WikiText distinto (1.024 tokens en cuantizado frente a la referencia indicada), y no sería directamente comparable.

## Requisitos de hardware
- VRAM estimada: 8,89 GB de pesos NVFP4 empaquetados; el loader `load_nvfp4.py` decodifica a BF16, por lo que en memoria se necesita ~18,8 GB + margen → 24 GB+ recomendados.
- Capacidad de contexto según presupuesto de memoria (con KV cache de 57.344 B/token en BF16 y 90,8 MB de estado de linear attention por petición):

| GPU | Memoria útil | Contexto máx. (1 req) | Contexto máx. (4 reqs) | Contexto máx. (8 reqs) |
|---|---:|---:|---:|---:|
| 24 GB | 21,6 GB | 167.796 | 40.761 | 19.588 |
| 48 GB | 43,2 GB | 512K | 134.929 | 66.672 |
| 96 GB | 86,4 GB | 512K | 323.266 | 160.841 |

- GPUs recomendadas: RTX 4090 / L4 / A10G (24 GB) para contexto medio; RTX A6000 / L40S (48 GB) para ventanas de 512K con 1 petición; H100 (80-96 GB) para concurrencia alta.
- Consumer GPU: sí cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con contexto limitado a ~168K tokens por petición.
- Opciones de despliegue: `transformers` con `load_nvfp4.py`, Hugging Face Inference Endpoints (`endpoints_compatible`), MLX (`tools/serve.py`) para Apple Silicon. Compatibilidad con vLLM, TGI, llama.cpp u Ollama no está documentada.
- Latencia y throughput: no disponibles. El formato NVFP4 se ejecuta en GPU NVIDIA CUDA; el uso de BF16 decodificado implica un pico de memoria, no necesariamente aceleración sobre BF16 puro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formatos |
|---|---|---|---|---|---|
| SenseNova-Loop-9B (upstream) | ~9B | 524.288 | no disponible en esta ficha | Apache 2.0 | BF16 (safetensors) |
| balllvin/SenseNova-Loop-9B-NVFP4 (este) | ~9B | 524.288 | 43,0% (slice 300) | Apache 2.0 | NVFP4 W4A16 |
| balllvin/SenseNova-Loop-9B-NVFP4-MLX | ~9B | 524.288 | no disponible | Apache 2.0 | MLX 4-bit |
| balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4 | ~9B | 524.288 | 62,0% (slice 100) | Apache 2.0 | NVFP4 W4A16 |

No se comparan con otros modelos fuera de la familia (por ejemplo Qwen2-VL o Llama 3.2 Vision) porque no hay datos de benchmarks de visión o de texto en la información proporcionada; no disponible. Las cifras de MMLU proceden de slices distintos (300 frente a 100 filas), por lo que no son estrictamente comparables entre filas.

## Limitaciones y advertencias
- Sesgo de idioma: la model card solo declara `en`; el rendimiento en castellano u otros idiomas no está documentado y se espera inferior al inglés.
- Alucinación y seguridad: la build base mantiene rechazos altos (95/99 dañinos, 60/100 benignos), lo que puede ser excesivo para aplicaciones de producción con contenido legítimo. Las variantes abliteradas reducen drásticamente el filtrado (3-7 rechazos) y elevan la tasa de propaganda al 27-29%, lo que las hace inadecuadas para despliegue sin moderación externa.
- La build NVFP4 decodifica a BF16 en runtime: no se aprovecha aceleración NVFP4 nativa por defecto, y el consumo de memoria se dispara de 8,89 GB a ~18,8 GB.
- La cuantización degrada el MMLU (43%) y puede afectar al tower de visión si bien este queda en BF16 (posible desajuste numérico entre dos precisiones distintas).
- Requiere aceptar términos del repo upstream SenseNova-Loop-9B y autenticación `hf auth login` o `HF_TOKEN`.
- Evaluación abliterated/Arete sobre solo 100 filas de MMLU: alta varianza estadística.
- El repo tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni garantía de mantenimiento.
- Sin benchmarks de código, matemáticas ni visión; no apto para evaluar sin tests propios.

## Enlaces
- Repo Hugging Face: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Variante MLX (base): https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4-MLX
- Variante abliterated NVFP4: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-NVFP4
- Variante abliterated + Arete NVFP4: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4
- Variante abliterated + Arete MLX (aquí se aloja `load_nvfp4.py`): https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX
- Datasets de evaluación: https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-NVFP4, https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-NVFP4, https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-arete-NVFP4
- Dataset de entrenamiento citado: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
