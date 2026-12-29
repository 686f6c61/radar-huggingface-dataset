# LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Complete

## Resumen

Temple-Tiny-SmolSwarm-9B-Complete es un ajuste fino (finetune) del modelo base HuggingFaceSwarms/SmolSwarm-9B, publicado por el usuario LeonidasTGBU el 25 de diciembre de 2026 en Hugging Face. El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9B) en pesos completos y se distribuye en formato BF16, con una variante cuantizada adicional a NVFP4A16 de 10,29 GB. El repositorio ocupa 36,6 GB e incluye varias variantes de cuantizacion junto con los recibos de evaluacion.

El proyecto se presenta como parte de la familia "Temple Models" y de un supuesto sistema denominado "runa-os", con una pila de palancas secuenciales que incluyen un LoRA KL con mezcla FP32, calibracion KV-QAT en INT4 sobre las ocho capas de atencion completa, un "Engram Gate" de capa L2, un drafter DFlash-2, un motor WS-Loop con k=3 y matrices de cuantizacion NVFP4 y SuperTern-v3.5 (ternaria con vector quantization). Todo ello se valida mediante un "Ship Gate" propio que el autor reporta como aprobado sin fallos.

Su relevancia practica es limitada pero concreta: se trata de un modelo conversacional de ~9B con soporte declarado de tool calling y benchmarks publicados en su propia model card (ARC-Challenge 58,87%, GSM8K 88,78%, HumanEval+ 77,44% en BF16). La licencia Apache 2.0 permite uso comercial, aunque la documentacion disponible es escasa en cuanto a datos de entrenamiento, idiomas y arquitectura detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, tag `qwen3_5_text` (no se detalla si es denso o MoE; no se declara hibrida) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | No disponible (los benchmarks mencionan una prueba de "16K Long-Horizon", pero no se especifica la ventana oficial) |
| Tipos de cuantizacion | BF16 (completa, 17,91 GB), NVFP4A16 (10,29 GB), SuperTern-v3.5 Neutrino (`vq4d_256`, 5,92 GB), ademas de KV-QAT INT4 en capas de atencion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceSwarms/SmolSwarm-9B, un modelo de texto de ~9B etiquetado con `qwen3_5_text`, lo que sugiere una arquitectura de la familia Qwen 3.5, aunque la model card no detalla numero de capas, dimensiones ocultas ni tipo de atencion. Sobre esa base se aplican, segun la model card, cuatro palancas secuenciales: (1) un KL-LoRA "Riemann-8K" con mezcla FP32 de parametros (`alpha=0.55`, delta de NLL en test de -0,08887 y KL en test de 0,03704); (2) calibracion KV-QAT en INT4 sobre las ocho capas de atencion completa (`kv_int4_kl_vs_bf16=0.00755`); (3) un "Engram Gate" de capa L2, el drafter DFlash-2 y un motor de decodificacion WS-Loop con k=3; y (4) cuantizacion a NVFP4A16 (`n_drift=0`) y a SuperTern-v3.5 con vector quantization de 256 entradas (`mean_cos=0.94736`).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similar. Tampoco se documenta la innovacion de decodificacion especulativa mas alla de la mencion al drafter DFlash-2. El autor incluye un script `verify_ship_gate.py` con banderas `--require-nvfp4 --require-ternary --require-5bench` que reporta `PASS` con 0 fallos, junto con recibos JSON y hashes SHA-256 en `receipts/`.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y matematicas: GSM8K 88,78% en BF16, GPQA-Diamond 44,95%.
- Generacion de codigo: HumanEval+ 77,44% y MBPP+ 69,84% (pass@1) en BF16.
- Tool calling / function calling: BFCL 100,00% en el conjunto de 40 pruebas declarado por el autor.
- Seguimiento de instrucciones: IFEval 81,70% / 87,41% (prompt-strict / inst-strict).
- Razonamiento de horizonte largo: prueba propia "16K Long-Horizon" con 37,50%.
- Coherencia multi-turno: "Coherency v2" con 93,75% y 0 fugas ("leaks") en 64 sondas.
- Capabilities especiales declaradas en tags: cuantizacion NVFP4, "supertern" ternaria, "kv-qat", "dflash-2", "ws-loop", "engram-v2". No se indica vision ni audio.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede mantener conversaciones multi-turno con coherencia alta (93,75% en las sondas de coherencia del autor) y desplegarse en una unica GPU, dado su tamano de ~9B en BF16 o ~10 GB en NVFP4.
- Generacion de codigo asistida en IDE: HumanEval+ de 77,44% y MBPP+ de 69,84% lo hacen util para autocompletado y generacion de funciones, aunque por debajo de modelos frontier en esa tarea.
- Agentes con tool calling: BFCL 100% en el conjunto interno del autor justifica evaluar el modelo en pipelines de agentes con function calling en produccion, aunque conviene revalidar con BFCL completo.
- Automatizacion de tareas con instrucciones estrictas: IFEval de 81,70% / 87,41% lo hace adecuado para tareas donde el cumplimiento del formato es critico (extraccion estructurada, clasificacion formateada).
- Razonamiento matematico en problemas de nivel escolar y olimpiada: GSM8K de 88,78% permite resolver problemas aritmeticos encadenados en tutoria o auto-evaluacion.
- Evaluacion y comparativa de tecnicas de cuantizacion: el repo incluye variantes BF16, NVFP4 y SuperTern con recibos y hashes, lo que lo convierte en un caso de estudio para medir degradacion de calidad frente a compresion (3,03x en Neutrino).
- Experimentos con decodificacion especulativa y WS-Loop: el drafter DFlash-2 y el motor WS-Loop k=3 permiten estudiar latencia en decodificacion en entornos de investigacion.

## Benchmarks y rendimiento

Datos reportados por el propio autor en la model card (conjuntos de evaluacion propios y estandarizados):

| Benchmark | BF16 (Complete) | NVFP4 (Super) | SuperTern-v3.5 (Neutrino) |
|---|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 58,87% | 59,47% | 26,37% |
| GPQA-Diamond (198, acc) | 44,95% | 45,45% | 24,75% |
| GSM8K (1319, strict-match) | 88,78% | 87,04% | no disponible |
| IFEval (541) prompt / inst | 81,70% / 87,41% | 82,62% / 88,49% | no disponible |
| HumanEval+ (164, pass@1) | 77,44% | 73,17% | no disponible |
| MBPP+ (378, pass@1) | 69,84% | 66,67% | no disponible |
| BFCL Tool-Calling (40) | 100,00% | 100,00% | no disponible |
| Coherency v2 (64 sondas) | 93,75% (0 fugas) | 90,62% (0 fugas) | smoke=False |
| 16K Long-Horizon | 37,50% | 37,50% | no disponible |

## Requisitos de hardware

- VRAM estimada: en BF16, 17,91 GB de pesos, lo que exige al menos 24 GB de VRAM para inferencia comoda; en NVFP4A16, 10,29 GB, cabe en 12-16 GB; en SuperTern-v3.5, 5,92 GB, cabe en 8-12 GB.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para BF16 y despliegue en produccion; RTX 4090 (24 GB) para BF16 con margen justo; RTX 3090/4080 (24/16 GB) para NVFP4; RTX 4060 Ti 16 GB o similares para SuperTern.
- Consumer GPU: si, en las citadas de 16-24 GB en BF16 y NVFP4; modelos de 8 GB solo con cuantizacion ternaria.
- Opciones de despliegue: `transformers` es la libreria declarada; el repositorio incluye artefactos NVFP4 y SuperTern, lo que implica soporte via kernels especificos (no confirmado en documentacion). No se mencionan llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card menciona un motor WS-Loop k=3 y un drafter DFlash-2 para decodificacion acelerada, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-SmolSwarm-9B (este) | ~9B | no disponible | GSM8K 88,78%, HumanEval+ 77,44% (BF16) | Apache 2.0 | HF (LeonidasTGBU) |
| SmolSwarm-9B (base) | ~9B | no disponible | no disponible | no disponible | HF (HuggingFaceSwarms) |
| Qwen3.5-8B / 9B (familia) | ~8-9B | no disponible | no disponible | no disponible | HF |
| Gemma 3 9B | ~9B | no disponible | no disponible | no disponible | HF |

Advertencia: no se han podido verificar datos de los modelos alternativos con la informacion disponible; los valores de la comparativa distinta de este modelo deben considerarse "no disponible" en ausencia de fuentes en la busqueda. No se han publicado resultados de benchmarks propios de SmolSwarm-9B en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se ha evaluado contra un benchmark publico de alucinacion estandar; las cifras de coherencia provienen de sondas internas del autor (64 sondas), no replicables.
- Sesgos: no se documenta analisis de sesgos demograficos, culturales o politicos.
- Idiomas: no se especifican idiomas soportados; el tag `qwen3_5_text` sugiere multilingue, pero no hay confirmacion en la model card.
- Contexto: no se declara la ventana oficial; la prueba de 16K Long-Horizon con 37,50% sugiere debilidad significativa en tareas de contexto extendido.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base SmolSwarm-9B y los datos de entrenamiento no se documentan; conviene verificar compatibilidad de licencias de la cadena de derivacion.
- Reproducibilidad: los benchmarks y el "Ship Gate" son propios del autor y no han sido verificados por terceros; los recibos estan en `receipts/` con `SHA256SUMS.txt`.
- Variante SuperTern-v3.5: pierde calidad notablemente (ARC-Challenge 26,37%, GPQA 24,75%) y no reporta GSM8K ni HumanEval, por lo que no es adecuada para tareas de razonamiento y codigo.
- Metadatos incompletos: sin descripcion de datasets, procedimiento de entrenamiento, RLHF/DPO ni evaluacion de seguridad.
- Repo de 36,6 GB: uso de disco elevado por las multiples variantes empaquetadas.
- Adopcion baja (192 descargas, 0 likes): no hay evidencia comunitaria ni revisiones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Complete
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Recibos y verificacion: directorio `receipts/` y `SHA256SUMS.txt` dentro del repositorio de Hugging Face
- Script de verificacion: `verify_ship_gate.py` citado en la model card (sin URL publica independiente)
- Otros enlaces (papers, blogs, demos, repositorios): no disponibles en la informacion proporcionada
