# Grawnch/Hy4-Flash-WV-NVFP4-Hybrid-SM120

## Resumen

Hy4-Flash-WV-NVFP4-Hybrid-SM120 es una cuantizacion hibrida del modelo multimodal `tencent/Hy4-flash`, publicada por el usuario Grawnch. Combina NVFP4 rotado en dos niveles para los expertos enrutados del MoE con un esquema propio de cuantizacion vectorial (WV-v6.7) y mantiene en BF16 exacto la torre de vision SigLIP2. El objetivo es reducir el peso del modelo hasta que quepa holgadamente en una GPU Blackwell de 96 GB (RTX PRO 6000) sin degradar de forma apreciable la calidad respecto a la referencia BF16.

El modelo base es un MoE de aproximadamente 220.250 millones de parametros con un drafter especulativo DFly2 de 850 millones de parametros recalculado en bucle cerrado, empaquetado con servidores compatibles con OpenAI y Open-WebUI para Linux x86_64 y Windows amd64. La relevancia actual reside en que demuestra que una cuantizacion de 3,9650 bpw en los expertos enrutados puede superar en error de salida a un NVFP4 estandar de 4,5000 bpw, con un error relativo MSE de 0,0329 % frente a 0,9023 % del esquema data-free.

El repositorio ocupa 147,8 GB e incluye el runtime universal `wv_universal_runtime v1.5.2`, que cubre arquitecturas desde `sm_80` hasta `sm_120a`. La licencia es `tencent-hy-license`, no estándar y heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con drafter especulativo DFly2 y torre de vision SigLIP2 |
| Parametros totales | 220,25B en el modelo activo + 0,85B en el drafter DFly2 (no se detalla el total del MoE completo) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens verificados en prefill; 8.192 tokens en el ejemplo de servicio |
| Tipos de cuantizacion | NVFP4 rotado dos niveles (4,5000 bpw) + 4D VQ-4096 (3,3125 bpw) + SWZ8_G32 (8,50 bpw) en capas densas; BF16 exacto en ViT; fp8_exact en Engram |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | runtime propietario `wv_universal_runtime` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion MLA, expertos compartidos y una torre de vision SigLIP2. La cuantizacion aplica esquemas distintos por tipo de capa: los expertos enrutados de alto Jacobiano usan NVFP4 rotado en dos niveles con escalas de bloque UE4M3/16 y escala de experto FP32 exacta en dominio FWHT-128, mientras que otras proyecciones emplean VQ-4096 de 3,3125 bpw con Hessians secuenciales Gate/Up -> Down y parches SVD de rango 8 en `down_proj`. Las capas densas MLA, expertos compartidos, `embed_tokens` y `lm_head` se mantienen en SWZ8_G32 a 8,50 bpw para evitar degradacion de activaciones en 4 bits.

El drafter DFly2 de 0,85B se ha recalculado en bucle cerrado para mantener paridad greedy con la referencia. El runtime usa TensorCore `QMMA.16832.F32.E4M3.E2M1` nativo de `sm_120a` en prefill y lotes especulativos, y `__dp4a` con LUT de nibbles en registro sin SMEM para decodificacion con M < 16. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 32.768 tokens verificados.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text) mediante torre SigLIP2 en BF16.
- Razonamiento matematico y generacion de codigo, con paridad medida frente a la referencia BF16 en dominios de math y code.
- Decodificacion especulativa con DFly2 y verificacion SAM, con paridad greedy 96/96 y 64/64 en CUDA Graph.
- Soporte de servidores compatibles con OpenAI API y Open-WebUI incluidos en el paquete.
- Recuperacion exacta multi-needle en contextos largos (3/3 en prueba de 21.606 tokens).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en una unica RTX PRO 6000 de 96 GB: el modelo cabe con unos 16 GiB de margen para KV cache y drafter, lo que permite servir un MoE de 220B en una sola GPU profesional.
- Generacion de codigo en produccion: el modo especulativo alcanza 55,26 tok/s en code y 63,79 tok/s en JSON, adecuado para asistentes de IDE o pipelines de CI/CD que requieran latencia baja.
- Razonamiento matematico interactivo: 65,44 tok/s en modo especulativo math y Top-1 del 95,09 % en Blind-Val 2K, util para tutoria o verificacion de calculos.
- Procesamiento de documentos con imagen y texto: la torre SigLIP2 en BF16 exacto permite extraer informacion de capturas, formularios o graficos junto con texto largo.
- Analisis de contexto largo: la recuperacion multi-needle 3/3 sobre 21.606 tokens habilita resumen y QA sobre contratos, informes o bases de codigo extensas.
- Servicio conversacional multi-turno: el servidor OpenAI-compatible y Open-WebUI permiten montar un chatbot interno con 8K de contexto por defecto y ampliable a 32K.
- Evaluacion de cuantizaciones: sirve como referencia practica para comparar NVFP4 hibrido frente a NVFP4 estandar en terminos de Rel-MSE y Top-1.

## Benchmarks y rendimiento

Rendimiento medido en RTX PRO 6000 (`sm_120a`) con runtime v1.5.2:

| Metrica | Contexto / lote | Resultado |
|---|---|---|
| Paridad greedy (DFly2 + SAM) | B=1 | 96/96 (100 %) + 64/64 CUDA Graph exacto |
| Decodificacion plana M=1 | B=1 | 47,93 tok/s |
| Decodificacion especulativa (code) | B=1 | 55,26 tok/s |
| Decodificacion especulativa (math) | B=1 | 65,44 tok/s |
| Decodificacion especulativa (json) | B=1 | 63,79 tok/s |
| Decodificacion especulativa (prose) | B=1 | 55,16 tok/s |
| Decodificacion por lotes | B=4 / B=8 / B=16 (2K) | 111,0 / 165,4 / 233,8 tok/s |
| Prefill S=512 | 512 tokens | 1.983,1 tok/s (258,18 ms) |
| Prefill S=2048 | 2.048 tokens | 1.915,4 tok/s (1.069,23 ms) |
| Prefill S=8192 | 8.192 tokens | 1.700,9 tok/s (4.816,28 ms) |
| Prefill S=32768 | 32.768 tokens | 1.327,5 tok/s (24.684,10 ms) |

Calidad frente a referencia BF16 `fp8_exact`:

| Split Blind-Val | Tokens | PPL BF16 | PPL WV-v6.7 | KLD | Top-1 | Top-5 |
|---|---|---|---|---|---|---|
| 2K global | 16.376 | 13,4214 | 11,9456 | 0,22712 | 90,413 % | 97,869 % |
| 2K WikiText-2 | 4.094 | 29,2581 | 24,7954 | 0,25598 | 87,396 % | 97,875 % |
| 2K codigo | 4.094 | 40,1816 | 34,3671 | 0,53013 | 83,317 % | 94,797 % |
| 2K math/code autogenerado | 8.188 | 5,1584 | 4,8883 | 0,07413 | 95,09 % | 99,402 % |
| 8K global | 16.382 | 34,8908 | 30,8164 | 0,34514 | 84,538 % | 97,168 % |

Comparativa de cuantizaciones publicada por el autor:

| Checkpoint | BPW MoE | Peso GPU | Disco total | Rel-MSE | Top-1 2K math/code |
|---|---|---|---|---|---|
| NVFP4 estandar (AngelSlim/Avifenesh/atakans) | 4,5000 | ~95-100 GB | 159,6-164,7 GB | 0,9023 % | < 94 % |
| Hy4-Flash-WV-NVFP4-Hybrid-SM120 | 3,9650 | 83,15 GB | 147,83 GB | 0,0329 % | 95,09 % |

## Requisitos de hardware

- VRAM estimada: 83,15 GB (77,44 GiB) para backbone GPU incluyendo DFly2 y ViT; el repositorio completo en disco ocupa 147,83 GB.
- GPU recomendada: NVIDIA RTX PRO 6000 (96 GB, `sm_120a`), donde cabe con unos 16 GiB de margen para KV cache. La familia `sm_120a` es requisito para el kernel SASS-only.
- El runtime universal cubre `sm_80` a `sm_120a`, pero el paquete esta empaquetado como SASS-only para `sm_120a`; en arquitecturas anteriores el rendimiento y la paridad no estan garantizados.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en A100/H100 de 80 GB sin recortes severos de contexto o sin el flag `--offload-cold`.
- Opciones de despliegue: `wv_universal_runtime` con `python -m wv_runtime.serve`, servidores OpenAI y Open-WebUI incluidos, soporte Linux x86_64 y Windows amd64. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- El ejemplo de servicio usa `--max-seq 8192 --offload-cold --vram-budget-gb 12.0`, lo que sugiere que con offload se puede operar con presupuestos de VRAM muy inferiores al peso del backbone.
- Throughput medido: 47,93 tok/s en decodificacion plana, hasta 233,8 tok/s en lote B=16 y 1.327-1.983 tok/s en prefill segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-WV-NVFP4-Hybrid-SM120 | 220,25B + 0,85B drafter | 32K verificado | NVFP4 + VQ + SWZ8 hibrido, 3,9650 bpw | tencent-hy-license | Hugging Face, runtime propio |
| NVFP4 estandar de Hy4-flash (AngelSlim/Avifenesh/atakans) | 220,25B | no disponible | NVFP4, 4,5000 bpw | tencent-hy-license | Hugging Face |
| tencent/Hy4-flash (BF16 original) | 220,25B | no disponible | BF16 | tencent-hy-license | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere GPU Blackwell `sm_120a` para el kernel SASS-only; en otras arquitecturas el comportamiento no esta verificado.
- El formato de pesos es propietario (`wv_universal_runtime`), no compatible con vLLM, llama.cpp, Ollama, TGI ni transformers estandar.
- La licencia `tencent-hy-license` es no estandar; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El autor reporta mejoras de PPL y KLD frente a la referencia BF16, lo que puede indicar un sesgo de calibracion en los datos de evaluacion; los resultados son del propio autor y no han sido replicados de forma independiente.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos de esta cuantizacion; deben evaluarse sobre el modelo base.
- El rendimiento en contextos de 32K cae a 1.327,5 tok/s en prefill y el tiempo hasta el primer token supera los 24 segundos, poco adecuado para interacciones de baja latencia con contextos muy largos.
- El repositorio tiene 361 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- El modelo base es de noviembre de 2026 segun la fecha de creacion del repositorio; verificar la vigencia del runtime y de los enlaces antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-WV-NVFP4-Hybrid-SM120
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
- Binarios del runtime universal: https://huggingface.co/Grawnch/wv-runtime-binaries
