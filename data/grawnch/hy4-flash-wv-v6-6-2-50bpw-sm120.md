# Grawnch/Hy4-Flash-WV-v6.6-2.50bpw-SM120

## Resumen

Hy4-Flash-WV-v6.6-2.50bpw-SM120 es una cuantizacion de precision mixta (2,50 bits por peso en el backbone, 2,425 bpw en el MoE enrutado) del modelo multimodal tencent/Hy4-flash, publicada por el usuario Grawnch. El modelo base es un MoE multimodal de 283B parametros totales que combina 156B parametros no-Engram con 127B de memoria Engram, un drafter especulativo DFly2 de 0,85B y un encoder visual SigLIP2 ViT. La cuantizacion esta empaquetada con un runtime propietario (qfn_sm120_unified v22.6.0) que expone un servidor compatible con OpenAI y Open-WebUI.

El interes de esta ficha es doble. Por un lado, documenta un modelo de referencia de Tencent con arquitectura MoE multimodal y decodificacion especulativa integrada. Por otro, muestra un caso extremo de cuantizacion agresiva: reduce el peso en disco a 118,66 GB, de los cuales 53,98 GB van a GPU y 64,68 GB quedan en sidecars Engram mapeados en host, lo que permite ejecucion en una sola GPU de 96 GB e incluso en una RTX 5090 de 32 GB con offload parcial.

La relevancia actual radica en que demuestra que un MoE de 283B puede servirse en hardware consumer Blackwell (SM120) con perdida de calidad medida y documentada frente a BF16, y con throughput de decodificacion especulativa de entre 57 y 82 tok/s segun dominio en una RTX PRO 6000. La licencia es la tencent-hy-license, no estandar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone transformer + memoria Engram + drafter especulativo DFly2 + encoder SigLIP2 ViT) |
| Parametros totales | 283B (156B no-Engram + 127B Engram + 0,85B DFly2 + SigLIP2 ViT) |
| Parametros activos | no disponible (el modelo base es MoE, pero la model card no detalla el numero de expertos activos) |
| Longitud de contexto | no disponible en la model card; se han medido pruebas a 2K, 8K y 21.606 tokens de multi-needle |
| Tipos de cuantizacion | WV-v6.6: 2,50 bpw en backbone y 2,425 bpw en MoE enrutado (SASS-only para sm_120) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia propia de Tencent, no estandar OSI) |
| Formato de pesos | formato propietario del runtime WV (no safetensors ni GGUF); runtime wv_universal_runtime v1.5.2 |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un MoE multimodal con atencion MLA dispersa y un componente de memoria Engram de 127B parametros que se almacena en sidecars mapeados en host (64,68 GB) y no consume VRAM. Incluye un encoder visual SigLIP2 ViT para entrada image-text-to-text y un drafter especulativo DFly2 de 0,85B que comparte la cache KV MLA dispersa del modelo objetivo, de modo que no anade VRAM de cache KV para el draft. La cuantizacion WV-v6.6 aplica precision mixta con calibracion sobre logits de referencia BF16 publicados por el autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card proporcionada solo cubre la cuantizacion. La innovacion tecnica destacable es la decodificacion especulativa calibrada con paridad greedy exacta 96/96 y muestreo estocastico con rechazo sin perdida (0,0 KLD), con un tau medio de 2,714 a 512 tokens y 5,222 a 21,6K tokens. El runtime v22.6.0 incorpora prefill con Tensor Cores para MLA y optimizaciones de streaming SSE.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, gracias al encoder SigLIP2 ViT integrado.
- Generacion de codigo, con KLD medido de 0,87631 en el dominio Code a 2K y Top-1 del 74,963%.
- Razonamiento matematico, con KLD de 0,13938 y Top-1 del 91,133% en el conjunto Self-Gen Math/Code a 2K.
- Decodificacion especulativa con DFly2: paridad greedy exacta 96/96 y muestreo estocastico sin perdida.
- Recuperacion exacta en contexto largo: 3/3 en multi-needle de 21.606 tokens.
- Generacion estructurada con JSON Schema FSM validada al 100% (4/4) en esquemas financieros, k8s, diagnostico de compilador y migracion de BD.
- Servidor compatible con OpenAI y Open-WebUI a traves del runtime qfn_sm120_unified v22.6.0.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia multimodal en una sola GPU de 96 GB: el modelo completo (backbone, DFly2 y ViT) ocupa 53,98 GB en GPU y los sidecars Engram se mapean en host, por lo que una RTX PRO 6000 puede servirlo sin paralelismo de tensor.
- Despliegue en hardware consumer Blackwell: con `--offload-cold --vram-budget-gb 12.0` el runtime permite ejecutar en una RTX 5090 de 32 GB, adecuado para prototipado y evaluacion local de un MoE de 283B.
- Generacion de codigo en produccion con validacion estructural: la validez del 100% en JSON Schema FSM permite integrar el modelo en pipelines que exigen salidas conformes a esquema (migraciones de BD, diagnosticos de compilador, configuracion k8s).
- Analisis de documentos largos: la recuperacion exacta 3/3 en 21.606 tokens y el prefill de 1.665,9 tok/s a 32.768 tokens lo hacen apto para resumen y QA sobre contratos o informes extensos.
- Servicio de chat con interfaz Open-WebUI: el runtime expone API compatible con OpenAI, lo que permite sustituir un backend propietario por este modelo sin reescribir la capa de aplicacion.
- Razonamiento matematico asistido: el KLD bajo (0,13938) y el Top-1 del 91,133% en Self-Gen Math/Code lo hacen util para tutoria o verificacion de calculos con salida estructurada.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia reproducible para investigar precision mixta extrema (2,50 bpw) con logits BF16 publicos para comparacion.

## Benchmarks y rendimiento

Calidad frente a BF16 (Gate 1, medicion directa del autor):

| Split | Tokens | PPL BF16 | PPL WV-v6.6 | KLD | Top-1 | Top-5 |
|---|---|---|---|---|---|---|
| Blind-Val 2K overall | 16.376 | 13,3976 | 10,3273 | 0,40875 | 84,593% | 95,976% |
| 2K WikiText-2 prose | 4.094 | 29,2078 | 19,4025 | 0,47994 | 81,143% | 95,896% |
| 2K held-out code | 4.094 | 42,3502 | 29,4143 | 0,87631 | 74,963% | 90,303% |
| 2K self-gen math/code | 8.188 | 5,1036 | 4,4644 | 0,13938 | 91,133% | 98,852% |
| Blind-Val 8K overall | 16.382 | 34,8908 | 22,2144 | 0,724 | 75,058% | 93,505% |

Throughput medido en RTX PRO 6000 (sm_120a, runtime v1.5.2):

| Metrica | Contexto / batch | Resultado |
|---|---|---|
| Paridad greedy | B=1, DFly2 + SAM | 96/96 (100%) + 64/64 CUDA Graph exacto |
| Decode M=1 plano | B=1 | 50,05 tok/s |
| Decode especulativo | B=1 | code 59,12; math 82,36; json 77,81; prose 57,29 tok/s |
| Decode batcheado | B=4 / 8 / 16 (2K) | 121,7 / 168,7 / 224,5 tok/s |
| Prefill S=512 | 512 tokens | 1.943,8 tok/s (263,41 ms) |
| Prefill S=2048 | 2.048 tokens | 2.388,1 tok/s (857,58 ms) |
| Prefill S=8192 | 8.192 tokens | 2.064,0 tok/s (3.969,00 ms) |
| Prefill S=32768 | 32.768 tokens | 1.665,9 tok/s (19.670,32 ms) |

Verificacion adicional (Gate 2): multi-needle de 21.606 tokens con recall 3/3 (100%), prefill de 34,5814 s, decode de 53,64 tok/s, tau medio de 5,222 y VRAM pico de 60,871 GiB. JSON Schema FSM 4/4 (100%).

## Requisitos de hardware

- VRAM estimada: 53,98 GB en GPU para pesos (backbone, DFly2 y ViT) mas 64,68 GB en host para sidecars Engram mapeados (0,00 GiB de VRAM).
- GPU recomendadas: RTX PRO 6000 (96 GB) para ejecucion completa en una sola GPU; A100 y H100 no estan verificadas en la model card (el runtime cubre sm_80 a sm_120a, pero las mediciones son solo en sm_120a).
- Consumer GPU: si, en RTX 5090 (32 GB) con `--offload-cold --vram-budget-gb 12.0`; el resto de Blackwell SM120 tambien es compatible.
- Opciones de despliegue: wv_universal_runtime v1.5.2 (wheel propio), servidor qfn_sm120_unified v22.6.0 con API OpenAI y Open-WebUI. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propietario.
- Latencia y throughput: prefill de 1.943,8 tok/s a 512 tokens y 1.665,9 tok/s a 32.768; decode de 50,05 tok/s en M=1 y hasta 224,5 tok/s en B=16 con contexto 2K; VRAM pico medida de 60,871 GiB en la prueba de 21.606 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-WV-v6.6-2.50bpw-SM120 | 283B totales (156B no-Engram + 127B Engram + 0,85B DFly2) | no disponible (probado a 21,6K) | tencent-hy-license | runtime WV propietario | Cuantizacion 2,50 bpw, SASS-only sm_120 |
| tencent/Hy4-flash (BF16) | 283B totales | no disponible | tencent-hy-license | safetensors (presumible) | Referencia de calidad; requiere mucho mas VRAM |
| WV-v6.5.1 (misma familia) | 283B totales | no disponible | tencent-hy-license | runtime WV | 52,99 GB, KLD 2K de 0,39580, Top-1 85,357% |
| WV-v6.4 (misma familia) | 283B totales | no disponible | tencent-hy-license | runtime WV | 52,51 GB, KLD 2K de 0,48475, Top-1 83,335% |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para comparar con modelos de otras familias; la model card solo reporta metricas de cuantizacion (PPL, KLD, Top-1/Top-5) y throughput.

## Limitaciones y advertencias

- La licencia tencent-hy-license no es estandar OSI; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El formato de pesos es propietario y requiere el runtime wv_universal_runtime; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La cuantizacion a 2,50 bpw degrada la calidad de forma medible: KLD de 0,87631 en codigo a 2K y Top-1 del 74,963%, frente al 84,593% global; el dominio de codigo es el mas afectado.
- Las mediciones de throughput se han realizado exclusivamente en RTX PRO 6000 (sm_120a); el rendimiento en otras GPU no esta verificado.
- El modelo base puede alucinar; no se documentan tasas de alucinacion ni sesgos conocidos en la informacion disponible.
- Los sidecars Engram requieren 64,68 GB de almacenamiento en host y un sistema de ficheros que soporte mmap eficiente; el rendimiento depende del ancho de banda de memoria del host.
- No se especifican los idiomas soportados ni el contexto maximo oficial; las pruebas llegan a 21.606 tokens pero no confirman el limite de entrenamiento.
- El autor del modelo es un tercero (Grawnch), no Tencent; la cuantizacion no esta avalada oficialmente por el desarrollador del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-WV-v6.6-2.50bpw-SM120
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Runtime universal: https://huggingface.co/Grawnch/wv-runtime-binaries
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
