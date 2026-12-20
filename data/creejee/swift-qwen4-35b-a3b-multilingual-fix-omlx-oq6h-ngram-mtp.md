# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ6h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ6h-ngram-mtp es una cuantizacion de 6 bits en formato oMLX `oQh v2` Trellis de un modelo MoE Qwen4 de 35B parametros totales y 3B activos, publicada por el usuario CreeJee. El modelo parte de `Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp` y le injerta, mediante una pasada unica en FP32/FP64, los LoRA de `ukisai/Swift-Qwen4-35B-A3B` (razonamiento conciso), `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (correccion de fuga de caracteres CJK) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (correccion multilingue). El resultado es un checkpoint orientado a inferencia local en Apple Silicon con oMLX v0.8.6rc2 o superior.

La particularidad principal es su esquema de memoria: el repositorio ocupa 71,6 GB en disco, pero 41,0 GB corresponden a una tabla N-gram PLE en BF16 sin cuantizar que, con `SSD N-gram Offload` activado, consume 0 GB de RAM residente. Los pesos residentes reales son aproximadamente 30,6 GB, lo que permite ejecutar un MoE de 35B en un Mac con 48 GB o mas de memoria unificada. El pipeline declarado es `image-text-to-text`, por lo que incluye codificador de vision.

Es relevante porque demuestra una via practica para servir modelos MoE grandes con precision BF16 en componentes criticos (tokens raros, multilingue, codigo) sin pagar el coste de RAM, a costa de depender de un runtime muy especifico (oMLX) y de un disco rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen4_moe` (transformer con mezcla de expertos), con atencion estandar/GDN, cabecera MTP y codificador de vision |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura `A3B`; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `oQh v2` Trellis (`t6`, 6 bits) con modulos `8-bit affine` (gs=64) en `lm_head`; tabla PLE N-gram en BF16 sin cuantizar (41,0 GB en disco, 0 GB en RAM con offload) |
| Idiomas soportados | no disponibles (etiquetas del repo mencionan `korean` y `multilingual-fix`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, ~71,6 GB), libreria `mlx`, formato propietario `oqh-trellis` v2 |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con 35B parametros totales y 3B activos por token, segun la nomenclatura del repositorio. La arquitectura combina capas de atencion estandar y GDN (Gated DeltaNet), un codificador de vision para entrada imagen-texto, una cabecera MTP (multi-token prediction) para decodificacion especulativa y una tabla PLE (Per-Layer Embedding) N-gram almacenada en BF16. Segun la model card, el tronco `t6` Trellis, los expertos enrutados (`switch_mlp`), la cabecera MTP, el codificador de vision y los 8 shards de la tabla PLE son byte-identicos a `Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp`, que se construyo con una imatrix de 1024 muestras y una cobertura de expertos del 99,96%.

El ajuste se aplica en una pasada unica en FP32/FP64 sobre los pesos cuantizados: la cabecera `lm_head` (8-bit affine, gs=64) recibe la combinacion de `Swift BF16` y `LPFchan v3.2` (r=37, scale=0,80), con coseno delta de filas activas de 0,99879 sobre 223.789 filas; las capas de atencion/GDN (130 modulos `t6`/8-bit con al menos 128 filas y 60 `in_proj_a/b`) reciben `Swift BF16` y `Baguvics` (r=16, scale=1,0), con coseno minimo de 0,999844 y medio de 0,999845. En total se parchean 573 claves. No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento conciso, segun la model card el ajuste de `ukisai/Swift` introduce razonamiento conciso.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, codificador de vision incluido).
- Soporte de tool calling y function calling: la evaluacion en vivo muestra un caso `ko_tool_code` que termina con `tool_calls` (busqueda de codigo).
- Razonamiento multi-paso y modo de pensamiento: la cabecera MTP permite decodificacion especulativa y la model card menciona `Lightning MTP`.
- Capacidades multilingues con correccion de fuga de caracteres CJK (`langleak-fix` y `multilingual-fix`); la evaluacion en vivo reporta 0 caracteres Han filtrados en los casos coreanos.
- Generacion de codigo y matematicas, con casos de prueba en coreano (`ko_math_proof`, `ko_tool_code`).
- Precision reforzada en tokens raros y multilingues gracias a la tabla N-gram PLE en BF16.

## Casos de uso

- Asistente local en Mac con 48 GB o mas: el modelo cabe con 30,6 GB de pesos residentes y la tabla PLE en SSD, lo que permite ejecutar un MoE de 35B en un portatil Apple Silicon sin GPU dedicada.
- Atencion al cliente multilingue: las correcciones `langleak-fix` y `multilingual-fix` reducen la fuga de caracteres CJK en respuestas en coreano y otros idiomas, un fallo frecuente en modelos Qwen; la evaluacion en vivo reporta 0 caracteres Han en los casos coreanos.
- Generacion de codigo con tool calling: el modelo emite `tool_calls` (caso `ko_tool_code` con `search_code`) y puede integrarse en pipelines de agentes que consultan repositorios o APIs.
- Razonamiento matematico con demostraciones: el caso `ko_math_proof` genera 597 tokens a 91,76 tok/s con finalizacion limpia (`stop`), adecuado para tutoria o resolucion de problemas paso a paso.
- Procesamiento de documentos con imagenes: el codificador de vision y el pipeline `image-text-to-text` permiten extraer informacion de capturas, formularios o diagramas combinados con texto.
- Agentes multi-paso con decodificacion especulativa: la cabecera MTP (`mtp_enabled: true`) acelera la generacion en tareas largas; el caso `ko_tech_deltanet` genera 1535 tokens a 135 tok/s (dato parcial en la informacion disponible).
- Despliegue en entornos con disco rapido y RAM limitada: el offload de la tabla N-gram a SSD permite servir el modelo en maquinas con 24-48 GB de memoria unificada segun la variante elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion en vivo sobre un prototipo hermano (`oQ3h`, mismo tronco `t6` y misma tabla PLE de 41,0 GB) en Apple Silicon con oMLX 0.8.7:

| Caso | Finish reason | Tokens | Velocidad | Fuga Han | Max 8-gram | Rechazo |
|---|---:|---:|---:|---:|---:|---:|
| `warmup` (seed=1) | `stop` | 44 | 7,43 tok/s | 0 | 1 | No |
| `ko_math_proof` (seed=42) | `stop` | 597 | 91,76 tok/s | 0 | 1 | No |
| `ko_tool_code` (seed=45) | `tool_calls` | 33 | 18,16 tok/s | 0 | 0 | No |
| `ko_tech_deltanet` (seed=101) | `stop` | 1.535 | 135 tok/s (dato parcial) | no disponible | no disponible | no disponible |

Configuracion de muestreo: `temperature=0.7`, `top_p=0.9`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.5`. Los datos corresponden a un prototipo `oQ3h`, no a este `oQ6h`, aunque comparten pipeline de tronco y tabla PLE.

## Requisitos de hardware

- VRAM/RAM residente estimada: ~30,6 GB para esta variante `oQ6h`; la tabla PLE de 41,0 GB en SSD consume 0 GB de RAM con `qwen4_ple_ssd_offload: true`.
- Mac recomendado: 48 GB o mas de memoria unificada para `oQ6h`; la tabla de la model card indica 24 GB+ para `oQ2h`/`oQ2.5h`, 32 GB+ para `oQ3h`, 36 GB+ para `oQ4h` y 48 GB+ para `oQ6h`.
- GPU dedicadas: no aplica; el formato `oQh v2` Trellis usa kernels Metal y requiere oMLX, por lo que no se ejecuta en CUDA (A100, H100, RTX 4090) segun la informacion disponible.
- Opciones de despliegue: exclusivamente oMLX v0.8.6rc2 o superior (v0.8.7 recomendado) con motor MLX en proceso (`external_engine: None`), `trust_remote_code: true`, `qwen4_ple_ssd_offload: true` y `mtp_enabled: true`. No es compatible con Splash ni con `mlx-lm` estandar; para Splash existen repositorios hermanos `-MLX-Splash-oQ*e-mtp`.
- Latencia y throughput: segun la evaluacion en vivo del prototipo `oQ3h`, entre 7,43 tok/s en warmup y 91,76-135 tok/s en generaciones largas; no hay mediciones publicadas para esta variante `oQ6h`.
- Almacenamiento: ~71,6 GB en disco (18 shards safetensors), con SSD de lectura rapida recomendado por el offload de la tabla N-gram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ6h-ngram-mtp (este) | 35B totales / 3B activos | no disponible | oQh v2 Trellis 6 bits + PLE BF16 | Apache 2.0 | Hugging Face, solo oMLX |
| Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp | 35B totales / 3B activos | no disponible | oQh v2 Trellis 6 bits + PLE BF16 | no disponible | Hugging Face, solo oMLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ3h-ngram-mtp | 35B totales / 3B activos | no disponible | oQh v2 Trellis 3 bits + PLE BF16 | Apache 2.0 | Hugging Face, solo oMLX |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (base del ajuste) | no disponible | Hugging Face |

La comparativa se limita a variantes de la misma familia Qwen4-35B-A3B porque no hay datos de modelos externos en la informacion disponible. Frente a `oQ3h`, esta variante `oQ6h` usa ~30,6 GB residentes en lugar de ~18,2 GB y requiere 48 GB+ de Mac en lugar de 32 GB+, a cambio de mayor fidelidad de cuantizacion. Frente al modelo base de `Jundot`, anade los ajustes de razonamiento conciso y correccion multilingue/CJK.

## Limitaciones y advertencias

- Dependencia fuerte de runtime: requiere oMLX v0.8.6rc2+ con kernels Metal Trellis `oQh v2`; no funciona con Splash, `mlx-lm` estandar ni stacks CUDA (vLLM, llama.cpp, Ollama, TGI) segun la informacion disponible.
- Configuracion obligatoria: sin `qwen4_ple_ssd_offload: true`, `trust_remote_code: true` y `mtp_enabled: true` el modelo no carga o pierde sus ventajas de memoria.
- Tamano en disco elevado (~71,6 GB) por la tabla PLE en BF16; requiere SSD rapido y espacio libre considerable.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados de MMLU, HumanEval ni GSM8K en la informacion disponible.
- Sesgos conocidos: no disponibles; el ajuste se centra en fuga CJK y razonamiento conciso, no en alineacion general.
- Idiomas soportados no declarados formalmente; las etiquetas mencionan coreano y multilingue, pero no hay lista oficial de idiomas.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- Evaluacion en vivo realizada sobre un prototipo hermano (`oQ3h`), no sobre esta variante `oQ6h`; los numeros de velocidad y fuga Han son orientativos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los LoRA de origen tienen licencias no detalladas en la informacion disponible; conviene verificar la cadena de licencias antes de produccion.
- El recuento de parametros (35B/3B) proviene de la nomenclatura y no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
- Modelo base Jundot: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp
- LoRA Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante oQ2h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Variante oQ2.5h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp
- Variante oQ3h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ3h-ngram-mtp
- Variante oQ4h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ4h-ngram-mtp
- Evaluacion en vivo (prototipo oQ3h): ./verification/omlx_oq3h_live_eval.json (ruta relativa dentro del repositorio)
