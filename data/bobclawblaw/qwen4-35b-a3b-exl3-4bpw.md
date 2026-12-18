# BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-4bpw es una cuantizacion hibrida en formato EXL3 a 4.00 bits por peso (codebook `mul1`) del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw. El modelo base es un transformer de tipo mixture-of-experts (MoE) con arquitectura Qwen4, que combina atencion QSA, capas Gated DeltaNet, hyper-connections y una torre de vision de 27 capas, ademas de un modulo MTP (multi-token prediction) embebido para decodificacion especulativa sin perdida.

La cuantizacion reduce el checkpoint original de 105.87 GiB en BF16 a 41.91 GiB en disco y a unos 23.15-23.27 GiB de pesos en GPU, manteniendo el backbone, la vision, el MTP, las normas y los embeddings en BF16/F32 sin perdida, y comprimiendo los 30.720 matrices de expertos enrutados a EXL3 4.00 bpw. La tabla PLE N-Gram (128 shards) se almacena en FP8 E4M3 mapeada en RAM del host (0 GiB de VRAM). El objetivo es servir el modelo con contexto completo de 262.144 tokens en hardware de consumo: Apple Silicon con Metal 4 NAX (64 GB o mas de memoria unificada) y NVIDIA RTX 5090 (32 GB, `sm_120`), mediante el runtime TensorFold.

Es relevante porque demuestra que un MoE de gran tamano puede ejecutarse en una unica GPU de consumo con cuantizacion agresiva pero selectiva, con perdida de calidad medida y muy baja frente al BF16 original (perplejidad WikiText-2 de 7.4741 frente a 7.4817, una mejora del 0.10%), lo que lo convierte en una opcion practica para despliegues locales de vision-lenguaje con tool calling y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atencion QSA, Gated DeltaNet, hyper-connections, torre de vision de 27 capas y MTP embebido |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | A3B, aproximadamente 3B activos (segun nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (BF16 KV cache) |
| Tipos de cuantizacion | EXL3 4.00 bpw (`mul1` codebook) para expertos enrutados; BF16/F32 sin perdida para backbone, vision, MTP, normas y embeddings; FP8 E4M3 para la tabla PLE N-Gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 + BF16 + FP8), tokenizer.json, chat_template.jinja, tokenizer_config.json, tiktoken.model |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa (30.720 matrices de expertos en total), complementado con expertos compartidos. Incorpora atencion QSA, capas Gated DeltaNet, hyper-connections, una torre de vision de 27 capas (333 tensores) y un modulo MTP embebido (31 tensores) que permite decodificacion especulativa sin perdida. La cuantizacion EXL3 se aplica exclusivamente a los expertos enrutados; el resto de componentes se conserva en BF16/F32 bit a bit identico al original. La calibracion se realizo con 250 secuencias de 2048 tokens mediante Hessian calibration.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta publicacion es la combinacion de cuantizacion EXL3 selectiva con PLE en FP8 mapeada en RAM, que permite servir el modelo completo con contexto de 262.144 tokens en 23-24 GiB de VRAM, junto con decodificacion especulativa mediante MTP embebido y DFlash2 externo.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision de 27 capas.
- Salidas estructuradas y tool calling / function calling.
- Soporte para agentes y razonamiento multi-paso.
- Decodificacion especulativa sin perdida mediante MTP embebido y DFlash2 externo.
- Contexto largo de hasta 262.144 tokens con KV cache en BF16.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales largos y documentacion de producto sin truncar, con tool calling para consultar sistemas internos.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, formularios o graficos junto con texto para extraer informacion estructurada, usando salidas estructuradas para integrarse en pipelines de datos.
- Generacion de codigo en produccion: soporta tool calling y salidas estructuradas, por lo que puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o asistencia en editores con contexto de repositorio largo.
- Agentes autonomos multi-paso: la combinacion de razonamiento multi-paso, tool calling y decodificacion especulativa permite ejecutar agentes con latencia reducida en un unico equipo de consumo (RTX 5090 o Apple Silicon de 64 GB o mas).
- Despliegue local en estaciones de trabajo: con 23.15-23.27 GiB de pesos en GPU y PLE en RAM del host, es viable ejecutar un modelo de 35B en una RTX 5090 de 32 GB o en un Mac con memoria unificada, sin depender de la nube.
- Analisis de imagenes medicas o tecnicas en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, permite procesar imagenes y texto sensible sin enviar datos a terceros.
- Prototipado de asistentes multimodales: el contexto de 262.144 tokens y la vision integrada facilitan prototipos de asistentes que combinan capturas de pantalla, texto y llamadas a herramientas.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la fidelidad de la cuantizacion frente al BF16 original, no a benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de esos benchmarks en la informacion disponible.

| Metrica (WikiText-2, 100 x 2048 = 204.800 tokens) | BF16 original | EXL3 4bpw + FP8 PLE | Delta |
|---|---:|---:|---:|
| Perplejidad | 7.4817 | 7.4741 | -0.0076 (-0.10%) |
| Ground-truth en Top-1 | 56.50% | 56.52% | +0.02 pp |
| Ground-truth en Top-5 | 79.50% | 79.50% | 0.00 pp |
| Coincidencia greedy Top-1 | - | 92.18% | - |
| KL medio `KL(EXL3 \|\| BF16)` | - | 0.0393 (mediana 0.0128, p90 0.0849) | - |

Divergencia KL por confianza del token de referencia BF16:

| Probabilidad Top-1 BF16 | Proporcion de tokens | KL medio | KL mediano |
|---|---:|---:|---:|
| [0.95, 1.00] | 25.9% | 0.00385 | 0.00028 |
| [0.75, 0.95) | 15.2% | 0.03054 | 0.00826 |
| [0.50, 0.75) | 19.2% | 0.04906 | 0.01729 |
| [0.25, 0.50) | 25.9% | 0.05836 | 0.02606 |
| [0.00, 0.25) | 13.8% | 0.06609 | 0.03501 |

## Requisitos de hardware

- VRAM estimada para inferencia: 23.15-23.27 GiB de pesos en GPU; la tabla PLE en FP8 (19.4 GiB) se mapea en RAM del host y no consume VRAM. El KV cache en BF16 para 262.144 tokens anade memoria adicional no cuantificada en la informacion disponible.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB, `sm_120`) con receta CUDA; Apple Silicon con Metal 4 NAX y 64 GB o mas de memoria unificada (macOS arm64).
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB y en equipos Apple Silicon de 64 GB o mas. No se indica compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: runtime TensorFold (ramas Metal 4 NAX y CUDA), con soporte de `--vision`, salidas estructuradas, tool calling y decodificacion especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Metal 4 NAX, prefill de 2048 filas hasta 6.601 tok/s en regimen estable (7.17x frente a prefill de 16 filas). No se proporcionan cifras de decodificacion ni de la receta CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw (este) | 35B totales / 3B activos (no verificado) | 262.144 tokens | EXL3 4.00 bpw + BF16 + FP8 PLE | Apache 2.0 | Hugging Face, runtime TensorFold |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos (no verificado) | 262.144 tokens | BF16 (105.87 GiB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-4bpw-v2 | 35B totales / 3B activos (no verificado) | 262.144 tokens | EXL3 4.00 bpw con calibracion Empirical Bayes y Sponge Healing | Apache 2.0 | Hugging Face (orientado a Apple Silicon) |
| Qwen4-35B-A3B-EXL3-8bpw | 35B totales / 3B activos (no verificado) | 262.144 tokens | EXL3 8.00 bpw | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion EXL3 a 4 bpw introduce divergencia respecto al BF16 original: KL medio de 0.0393 y coincidencia greedy Top-1 del 92.18%, con mayor divergencia en tokens de baja confianza (KL medio 0.06609 en el rango [0.00, 0.25)).
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Los idiomas soportados no estan declarados en la model card; no hay garantia de cobertura multilingue.
- El despliegue depende del runtime TensorFold y de recetas especificas para Metal 4 NAX y CUDA `sm_120`; no se documenta compatibilidad con otros motores de inferencia.
- La tabla PLE en FP8 requiere mapeo en RAM del host (19.4 GiB), por lo que el equipo necesita memoria del sistema suficiente ademas de la VRAM.
- El contexto de 262.144 tokens con KV cache en BF16 puede consumir memoria adicional significativa no cuantificada en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas en la informacion disponible; deben asumirse los riesgos habituales de los modelos de lenguaje y vision-lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las recetas de terceros deben verificarse por separado.
- Existe un checkpoint v2 con mejor fidelidad (-11.2% de KL en held-out frente a BF16 con el mismo footprint de 19.47 GiB en GPU); esta version v1 es preferible solo por su menor huella en disco o para la receta CUDA en RTX 5090.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint v2: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Checkpoint 8bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Receta Apple Silicon Metal: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-metal
- Receta NVIDIA RTX 5090 CUDA: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-5090
- Rama TensorFold Metal 4 NAX: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Rama TensorFold CUDA: https://github.com/BobClawblaw/TensorFold/tree/qwen4-35b-5090-exl3
- Telemetria y ledger: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-m5.md
- Mirror de recetas: https://recipes.c21r.com/
