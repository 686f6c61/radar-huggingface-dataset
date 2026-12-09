# Grawnch/Hy4-Flash-WV-v6.6-2.50bpw-SM120

## Resumen

Hy4-Flash-WV-v6.6-2.50bpw-SM120 es una cuantizacion de precision reducida (2,50 bits por peso) del modelo multimodal tencent/Hy4-flash, publicada por el usuario Grawnch bajo el runtime propietario Weave (WV-v6.6). El modelo base es un MoE multimodal de 283B parametros totales que combina 156B parametros no-Engram, un modulo Engram de 127B, un drafter especulativo DFly2 de 0,85B y un codificador visual SigLIP2 ViT. Esta version empaqueta el backbone en un formato SASS-only para GPUs Blackwell (SM120), con el objetivo de hacer ejecutable un modelo de este tamano en una sola GPU de 96 GB e incluso en consumer de 32 GB (RTX 5090) mediante offload de los sidecars Engram a memoria host.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion agresiva con verificacion de paridad greedy (96/96) y KLD medido contra BF16; por otro, demuestra que es posible servir un MoE multimodal de 283B con decodificacion especulativa y uniones CUDA Graph en hardware consumer, a costa de depender de un runtime cerrado y de una licencia custom (tencent-hy-license) que restringe el uso comercial.

Es importante subrayar que se trata de una cuantizacion de terceros, no de un modelo original: los pesos provienen de tencent/Hy4-flash y las capacidades reales (idiomas, tool calling, contexto) son las del modelo base, sobre el que la model card no aporta detalle. Los datos de rendimiento y calidad que se presentan a continuacion son los medidos por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer disperso) con MLA, modulo Engram, drafter especulativo DFly2 y ViT SigLIP2 |
| Parametros totales | 283B (156B no-Engram + 127B Engram + 0,85B DFly2 + ViT SigLIP2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el runtime se invoca con `--max-seq 8192` y se han verificado pruebas a 21.606 tokens y prefill a 32.768 tokens |
| Tipos de cuantizacion | WV-v6.6 a 2,50 bpw de backbone y 2,425 bpw en el MoE enrutado; formato propietario Weave, SASS-only para SM120 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | Formato propietario Weave (sidecars Engram en host-mmap); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un MoE multimodal con atencion MLA (Multi-head Latent Attention) dispersa, un modulo denominado Engram de 127B parametros que en esta cuantizacion se descarga a memoria host mediante mmap, y un codificador visual SigLIP2 ViT para entrada image-text-to-text. Sobre el modelo se acopla un drafter especulativo DFly2 de 0,85B que comparte la cache KV MLA del modelo objetivo, de modo que no anade VRAM de KV adicional para el borrador.

La cuantizacion WV-v6.6 aplica 2,50 bpw al backbone y 2,425 bpw a los expertos enrutados del MoE, con calibracion orientada a preservar la distribucion de logits del BF16 original. El autor reporta verificacion de paridad greedy exacta (96/96 tokens) frente a decodificacion M=1, rechazo estocastico sin perdida (0,0 KLD) y un tau medio de 2,714 a 512 tokens y 5,222 a 21,6K tokens. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo RLHF o DPO; esos datos corresponden a la model card de tencent/Hy4-flash, no incluida aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagen y texto combinados mediante el ViT SigLIP2, con capacidad de responder sobre contenido visual.
- Razonamiento y generacion de codigo: la model card reporta decodificacion especulativa especifica para code, math y json con velocidades diferenciadas.
- Generacion estructurada validada con FSM y esquema JSON (4/4 casos: financial_summary, k8s_autoscale, compiler_diag, db_migration).
- Recuperacion exacta en contexto largo: 3/3 en prueba multi-needle a 21.606 tokens.
- Decodificacion especulativa con paridad greedy exacta, apta para pipelines que requieran reproducibilidad.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible; debe verificarse contra la model card del modelo base.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de inferencia multimodal en una sola GPU de 96 GB: el modelo completo (backbone + DFly2 + ViT, 53,98 GB) cabe en una RTX PRO 6000 con los sidecars Engram en host, lo que permite desplegar un MoE de 283B sin cluster multi-GPU.
- Despliegue en consumer de 32 GB (RTX 5090): gracias al offload de Engram a memoria host y a un presupuesto de VRAM configurable (`--vram-budget-gb 12.0`), se puede servir el modelo en una unica tarjeta consumer con latencias de decodificacion de decenas de tokens por segundo.
- Generacion de codigo en produccion: la decodificacion especulativa alcanza 59,12 tok/s en code y el modelo valida esquemas JSON, lo que lo hace util para asistentes de codigo o generacion de parches estructurados en pipelines de CI/CD.
- Razonamiento matematico interactivo: 82,36 tok/s en modo math con decodificacion especulativa, adecuado para tutores o verificadores de pasos.
- Extraccion de datos de documentos con imagen: al ser image-text-to-text, puede procesar capturas, formularios o diagramas y devolver JSON validado por FSM para integracion en backends.
- Analisis de contexto largo: la prueba multi-needle a 21.606 tokens con recall 3/3 permite usarlo en resumen de expedientes, auditoria de logs o QA sobre documentacion extensa.
- Atencion al cliente con imagenes: conversaciones multi-turno donde el usuario adjunta capturas o fotos, con prefill de 2.388 tok/s a 2.048 tokens que mantiene la latencia de primer token contenida.

## Benchmarks y rendimiento

Calidad frente a BF16 (medida por el autor de la cuantizacion):

| Split | Tokens | PPL BF16 | PPL WV-v6.6 | KLD | Top-1 | Top-5 |
|---|---|---|---|---|---|---|
| Blind-Val 2K overall | 16.376 | 13,3976 | 10,3273 | 0,40875 | 84,593% | 95,976% |
| 2K WikiText-2 prose | 4.094 | 29,2078 | 19,4025 | 0,47994 | 81,143% | 95,896% |
| 2K held-out code | 4.094 | 42,3502 | 29,4143 | 0,87631 | 74,963% | 90,303% |
| 2K self-gen math/code | 8.188 | 5,1036 | 4,4644 | 0,13938 | 91,133% | 98,852% |
| Blind-Val 8K overall | 16.382 | 34,8908 | 22,2144 | 0,724 | 75,058% | 93,505% |

Rendimiento medido en RTX PRO 6000 (sm_120a), runtime v1.5.2:

| Metrica | Contexto / batch | Resultado |
|---|---|---|
| Paridad greedy (DFly2 + SAM) | B=1 | 96/96 (100%) + 64/64 CUDA Graph exacto |
| Decodificacion M=1 plana | B=1 | 50,05 tok/s |
| Decodificacion especulativa | B=1 | code 59,12; math 82,36; json 77,81; prose 57,29 tok/s |
| Decodificacion batched | B=4 / 8 / 16 (2K ctx) | 121,7 / 168,7 / 224,5 tok/s |
| Prefill | 512 tokens | 1.943,8 tok/s (263,41 ms) |
| Prefill | 2.048 tokens | 2.388,1 tok/s (857,58 ms) |
| Prefill | 8.192 tokens | 2.064,0 tok/s (3.969,00 ms) |
| Prefill | 32.768 tokens | 1.665,9 tok/s (19.670,32 ms) |
| Multi-needle exacto | 21.606 tokens | 3/3 (100%), prefill 34,58 s, decode 53,64 tok/s, tau 5,222, VRAM pico 60,871 GiB |
| JSON schema FSM | 4 casos | 4/4 (100%) |
| Spec decode 512 tokens | B=1/4/8/16/32 | 40,51 / 126,6 / 174,57 / 211,17 / 246,92 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 53,98 GB de pesos en GPU (50,27 GiB, incluye DFly2 y ViT) mas 64,68 GB de sidecars Engram en host-mmap (0,00 GiB de VRAM). Total en disco: 118,66 GB.
- GPU recomendadas: RTX PRO 6000 (96 GB, sm_120a) verificada; H100 y A100 no estan verificadas por el autor (el paquete es SASS-only para SM120, por lo que no arrancara en sm_80/sm_90 sin el runtime universal correspondiente).
- Consumer: cabe en RTX 5090 (32 GB) con `--vram-budget-gb` reducido y offload de Engram a memoria host; el autor cita ejecucion en consumer de 32 GB.
- Despliegue: exclusivamente mediante el runtime Weave (`wv_runtime v1.5.11+`), instalable con `pip install -r requirements.txt` desde Grawnch/wv-runtime-binaries y servido con `python -m wv_runtime.serve`; incluye servidor compatible con OpenAI y Open-WebUI. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (50,05 tok/s en M=1, hasta 246,92 tok/s en B=32 con decodificacion especulativa a 512 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Hy4-Flash-WV-v6.6-2.50bpw (esta ficha) | 283B totales | no disponible (verificado a 32K) | Weave propietario, SM120 | tencent-hy-license | 1 GPU 96 GB o consumer 32 GB con offload |
| tencent/Hy4-flash (BF16) | 283B totales | no disponible | safetensors BF16 | tencent-hy-license | Multi-GPU de alta gama |
| Alternativas de mismo tamano o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Dependencia total del runtime Weave: los pesos son SASS-only para SM120 y no funcionan en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integracion en stacks estandar.
- Licencia tencent-hy-license: es una licencia custom del modelo base; deben revisarse las restricciones de uso comercial antes de desplegar en produccion.
- Cuantizacion de terceros: no es una publicacion oficial de Tencent; la calidad y el soporte dependen del autor de la cuantizacion.
- Perdida de calidad medible: KLD de 0,40875 en 2K y 0,724 en 8K, con Top-1 del 84,593% y 75,058% respectivamente; el deterioro es mayor en codigo (KLD 0,87631).
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el del modelo base, no caracterizado aqui.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue.
- Contexto maximo no documentado: aunque se han verificado pruebas a 32.768 tokens de prefill, la ventana oficial del modelo base no se indica.
- VRAM pico de 60,871 GiB en la prueba multi-needle, por encima de los 53,98 GB de pesos; conviene dimensionar con margen.
- Sin datos de sesgos, seguridad ni evaluaciones de alineamiento en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-WV-v6.6-2.50bpw-SM120
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Runtime Weave: https://huggingface.co/Grawnch/wv-runtime-binaries
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
