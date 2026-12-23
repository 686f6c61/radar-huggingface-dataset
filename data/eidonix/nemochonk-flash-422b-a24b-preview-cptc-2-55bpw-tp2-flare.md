# eidonix/NemoChonk-Flash-422B-A24B-Preview-CPTC-2.55bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-A24B-Preview-CPTC-2.55bpw-TP2-FLARE es un paquete de pesos cuantizados publicado por el usuario eidonix sobre el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un transformer MoE de 422.000 millones de parametros totales con 24.000 millones activos, ventana de contexto de 1M tokens, decodificacion especulativa MTP-5 y capacidad de vision (Pixtral). La publicacion es una research preview que aplica compresion fraccional post-entrenamiento CPTC-E2M1 sobre las 36 capas MoE enrutadas del backbone, reduciendo el peso enrutado a 2,5498 bits por peso (un 40,0 % menos de bytes que el MXFP4 nativo) sin modificaciones en el motor de inferencia.

El interes practico de esta revision es que demuestra que un modelo de 422B/24B activos puede servirse en configuraciones de dos aceleradores consumer/prosumer: 2x RTX PRO 6000 Blackwell (96 GB, SM120) con 86,55 GiB estaticos por rank y 1,65M tokens de pool KV util, o 2x NVIDIA DGX Spark (GB10, SM121) con 84,99 GiB por rank y 4,83M tokens de KV. La fidelidad medida frente al modelo sin cuantizar es de 0,0208-0,0250 nats de KL con Top-1 del 95,7-96,2 %, y el despliegue usa TP2 + DCP2 (tensor parallelism y decode context parallelism de grado 2).

Se trata de un artefacto experimental orientado a investigacion: los kernels de servicio CPTC-E2M1 son prototipos tempranos, la licencia es la Mistral 5 Ecosystem Open Weight License y el repo ocupa 356,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (36 capas MoE enrutadas en el backbone, mas capas densas/atencion y capa MTP), con vision Pixtral y decodificacion especulativa MTP-5 |
| Parametros totales | 422B (según el nombre del modelo base) |
| Parametros activos | 24B |
| Longitud de contexto | 1M tokens (ventana nativa del modelo base); pools KV verificados de 1,65M-1,69M tokens en gb202 y 4,83M en gb10 |
| Tipos de cuantizacion | CPTC-E2M1 fraccional a 2,5498 bpw en las 36 capas MoE enrutadas (per_row_fp16 + compensacion de salida por experto plegada, sin QAD); MXFP4 nativo en mtp_layers.0; BF16 sin perdida en densas/atencion/lm_head en gb202; BF12 en densas/atencion en gb10; cabeza draft NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Shards empaquetados CPTC MoE (72 shards, 60,24 GiB/rank), con deduplicacion Xet entre revisiones; formato de archivo concreto no disponible |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422B parametros totales y 24B activos, ventana de contexto de 1M tokens, torre de vision Pixtral y decodificacion especulativa MTP-5 (multi-token prediction con 5 tokens draft). Sobre esa base, esta revision no reentrena: aplica una compresion puramente post-entrenamiento mediante CPTC (Computed Permutation Trellis Coding), una tecnica de cuantizacion trellis que decodifica con dos multiplicaciones y una tabla de 64 bytes, descrita en arXiv:2611.22019 (M. F. Balin, 2026).

La implementacion anade decodificacion E2M1 en Tensor Cores con 8 registros en GPU, escalado per_row_fp16 con compensacion de salida por experto plegada, water-filling fraccional de 0,25 bpw y una integracion sobre el motor Stock Flare sin modificaciones. El resultado son 72 shards MoE empaquetados de 60,24 GiB por rank, identicos entre las revisiones gb202 y gb10 para permitir deduplicacion en el Hub. La capa mtp_layers.0 se mantiene en MXFP4 nativo y la cabeza draft usa NVFP4. No se dispone de datos sobre el dataset de entrenamiento del modelo base, numero de tokens, composicion ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Vision: torre Pixtral completa, sin cuantizar en ambas revisiones.
- Codigo y matematicas: validado en las pruebas en vivo (5/5 matematicas y 3/3 Python en ambas plataformas).
- Tool calling con estado: 5/5 en pruebas de herramientas con estado; KL de tool_call de 0,01385 nats con 98,62 % de coincidencia Top-1.
- Razonamiento multi-paso y agentes: soportado por la ventana de 1M tokens y el pool KV ampliado (hasta 4,83M tokens en gb10).
- Recuperacion de aguja en contexto largo: 1/1 en needle de 32K (gb202) y 28,6K (gb10).
- Decodificacion especulativa MTP-5 (aceleracion de 1,45x en C=1 a 2K) y modo MTP-0.
- Multilingue: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Servicio de agentes con contexto muy largo: el pool KV de 1,65M-4,83M tokens permite mantener sesiones de agente con historial extenso y documentos de referencia sin truncar, algo inviable en modelos de 24B activos con cuantizacion convencional.
- Analisis de documentos e imagenes en produccion: la torre Pixtral sin cuantizar y el pipeline image-text-to-text permiten extraer informacion de PDF escaneados, capturas y diagramas manteniendo la fidelidad de vision del modelo original.
- Asistente de codigo con tool calling: el 98,62 % de coincidencia en tool_call y el soporte de herramientas con estado lo hacen apto para pipelines que invocan APIs, ejecutan tests o consultan repositorios en varios pasos.
- Razonamiento matematico y verificacion: los resultados 5/5 en matematicas con KL de 0,021-0,025 nats indican que la cuantizacion fraccional no degrada tareas de razonamiento simbolico, util para tutoria o generacion de problemas resueltos.
- Despliegue en cluster de escritorio (2x DGX Spark): con 84,99 GiB por rank y 4,83M tokens de KV, es una opcion para equipos de investigacion que quieren servir un 422B/24B activo en hardware GB10 con enlace RoCE de 200 GbE.
- Evaluacion de tecnicas de cuantizacion: el paquete sirve como referencia reproducible para medir KL sobre vocabulario completo (262.144 tokens) y comparar CPTC-E2M1 frente a MXFP4 en condiciones controladas.
- Prototipado de inferencia especulativa: la comparativa MTP-5 frente a MTP-0 (80,0 tok/s vs. 1,45x de aceleracion a 2K) permite medir el beneficio de la decodificacion especulativa en cargas reales.

## Benchmarks y rendimiento

| Metrica | gb202 (2x RTX PRO 6000) | gb10 (2x DGX Spark) |
|---|---|---|
| KL offline (vocab 262.144, 435.672 filas) | 0,02314 nats [0,02117; 0,02518], mediana 0,01607 | no disponible |
| Top-1 offline | 95,74 % | no disponible |
| KL en vivo (256 parents, 4.096 pos, KL128) | 0,02083 nats, Top-1 96,17 % | 0,02503 nats, Top-1 95,80 % (64 parents, 1.024 pos) |
| Matematicas / Python | 5/5 / 3/3 | 5/5 / 3/3 |
| Needle | 1/1 (32K) | 1/1 (28,6K) |
| Tool calling con estado | 5/5 | 5/5 |
| Prefill 32K | 4.717 tok/s | 1.504 tok/s (8K: 1.558 tok/s) |
| Decodificacion C=1 | 80,0 tok/s (2K, 1,45x MTP-5); 71,5 tok/s (32K) | 17,8-20,1 tok/s |
| Throughput C=16 | 285,9 tok/s common-span (373,1 sum) | 84,9 tok/s common-span (111,7 sum) |
| KL tool_call / sampled_eos | 0,01385 / 98,62 %; 0,00386 / 98,99 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estatica por rank: 86,55 GiB en gb202 (2x RTX PRO 6000 Blackwell de 96 GB, SM120) y 84,99 GiB en gb10 (2x DGX Spark, GB10 SM121). Tamaño de core: 168,56 GiB y 163,70 GiB respectivamente.
- Memoria total del repo: 356,8 GB en disco.
- GPU recomendadas: 2x RTX PRO 6000 Blackwell (96 GB) o 2x NVIDIA DGX Spark (GB10). No cabe en una unica GPU consumer de 24-48 GB ni en RTX 4090; requiere configuracion TP2.
- Pool KV adicional: 15,2 GiB por rank en gb202 (1,65M tokens con MTP-5, 1,69M con MTP-0) y 21,0 GiB por GPU en gb10 (4,83M tokens).
- Opciones de despliegue: motor Stock Flare con configuraciones gb202-tp2 (TP2 + DCP2 + MTP-5/MTP-0) y gb10-tp2-cluster (TP2 + DCP2 + MTP-5). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 4.717 tok/s de prefill a 32K y 80,0 tok/s en C=1 a 2K en gb202; 1.504-1.558 tok/s de prefill y 17,8-20,1 tok/s en C=1 en gb10. A C=16, 285,9 tok/s common-span en gb202 y 84,9 tok/s en gb10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CPTC-2.55bpw-TP2-FLARE) | 422B totales / 24B activos | 1M | CPTC-E2M1 2,55 bpw + MXFP4 en MTP | mistral-5-ecosystem-open-weight-license | Hugging Face, research preview |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | 1M | MXFP4 nativo | mistral-5-ecosystem-open-weight-license | Modelo base en Hugging Face |
| Alternativas de la misma categoria (MoE ~400B con ~24B activos) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada. Frente al modelo base, la unica diferencia documentada es la compresion CPTC-E2M1 (2,5498 bpw, -40,0 % de bytes en pesos enrutados) con una perdida de fidelidad de 0,0208-0,0250 nats de KL.

## Limitaciones y advertencias

- Research preview: los kernels de servicio CPTC-E2M1 son prototipos tempranos; no se recomienda su uso en produccion sin validacion propia.
- Fidelidad degradada de forma medible: KL de 0,0208-0,0250 nats y Top-1 de 95,7-96,2 % implican que entre el 3,8 % y el 4,3 % de las predicciones Top-1 difieren del modelo sin cuantizar.
- Hardware muy especifico: requiere 2x RTX PRO 6000 Blackwell (SM120) o 2x DGX Spark (GB10, SM121) con TP2; no hay ruta documentada para GPUs consumer de 24-48 GB ni para A100/H100.
- Licencia: Mistral 5 Ecosystem Open Weight License (license: other); es necesario revisar LICENSE.md antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue concreta.
- Sesgos conocidos y riesgo de alucinacion: no disponible; no hay evaluacion de sesgos ni de tasas de alucinacion en la informacion proporcionada.
- El modelo base y el paquete comparten la capa mtp_layers.0 en MXFP4 nativo, por lo que la cuantizacion fraccional no cubre la totalidad de los pesos.
- El repo ocupa 356,8 GB, lo que exige almacenamiento y ancho de banda considerables para descarga y carga.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-CPTC-2.55bpw-TP2-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Paper CPTC: https://arxiv.org/abs/2611.22019
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
