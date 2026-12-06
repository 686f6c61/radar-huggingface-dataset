# bjonor/Swift-Qwen3.8-27B-GPTQ-Int4-sym-G128-MTP-BF16

## Resumen

Swift-Qwen3.8-27B-GPTQ-Int4-sym-G128-MTP-BF16 es una cuantizacion GPTQ de 4 bits no oficial del fine-tune ukisai/Swift-Qwen3.8-27b, que a su vez deriva del modelo multimodal Qwen/Qwen3.8-27B de Alibaba Cloud. La publica el usuario bjonor como artefacto comunitario orientado a inferencia con poca VRAM, manteniendo sin cuantizar tanto la torre de vision como la cabeza de prediccion multi-token (MTP) usada para decodificacion especulativa. El checkpoint ocupa unos 19 GB en cinco shards de safetensors y conserva la arquitectura original Qwen3_5ForConditionalGeneration.

La relevancia de esta ficha esta en que combina tres piezas poco habituales en un mismo artefacto: cuantizacion W4A16 con grupo 128 simetrico sobre las 64 capas del modelo de lenguaje, preservacion en BF16 de los 15 tensores mtp y de los 333 tensores de la torre visual, y una receta de servicio verificada sobre vLLM para Intel XPU (Arc Pro B70). El modelo soporta contexto nativo de 262.144 tokens, aunque el autor solo valida el servicio hasta 131.072.

Se trata de un modelo conversacional y multimodal (image-text-to-text) con soporte de tool calling, pensado para despliegues en hardware Intel Arc y para escenarios donde la ventana de contexto larga y la decodificacion especulativa aportan ventaja medible: el autor reporta 61 tok/s en decodificacion individual y una longitud media de aceptacion de 3,05 con MTP-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer hibrido: Gated-DeltaNet linear attention + full attention cada 4 capas), 64 capas, hidden 5120, 24 cabezas Q / 4 KV, head_dim 256 |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; servicio validado hasta 131.072 |
| Tipos de cuantizacion | GPTQ 4-bit W4A16, group_size=128, sym=true, desc_act=false, lm_head sin cuantizar; MTP y vision en BF16 |
| Idiomas soportados | en, multilingual |
| Licencia | swift-open-license-1.0 (otros terminos; ver enlace de licencia del modelo base) |
| Formato de pesos | safetensors (5 shards, 2399 tensores), configuracion GPTQ int32 |
| Vocabulario | 248.320 tokens |
| Modulos cuantizados | 400 proyecciones lineales de las 64 capas del LM |
| Tamano del checkpoint | ~19 GB (repo 19,6 GB) |
| Cuantizador | gptqmodel 7.3.2 (torch 2.9.1+xpu) |
| Calibracion | HuggingFaceH4/ultrachat_200k train_sft[:256], truncado a 2048 tokens |
| Revision fuente | 048328f4059015b63f860a453bf94834af0db683 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida de 64 capas en la que la atencion lineal Gated-DeltaNet se alterna con atencion completa cada cuatro capas, con 24 cabezas de consulta y 4 de clave/valor, dimension de cabeza 256 y un vocabulario de 248.320 entradas. Sobre esa base, ukisai/Swift-Qwen3.8-27b aplica un fine-tune del que esta ficha no dispone de detalles de dataset ni de proceso de alineacion; la model card solo cita HuggingFaceH4/ultrachat_200k como dataset de calibracion para la cuantizacion, no como corpus de entrenamiento del fine-tune.

La innovacion tecnica de este artefacto es la estrategia de cuantizacion selectiva: se cuantizan a INT4 las 400 proyecciones lineales del modelo de lenguaje con GPTQ true-sequential, damping 0,05 con incremento automatico de 0,01 y staging del Hessiano en FP32, dejando intactos los tensores mtp (cabeza borrador de prediccion multi-token) y model.visual (torre de vision). El proceso se ejecuto en 2,40 horas sobre una unica Intel Arc Pro B70 con host i9-13900K y 64 GB de RAM, con fallback a RTN para modulos que superasen un 0,5% de error (ninguno reportado). La verificacion incluyo contract check, smoke test de modelo diminuto y prueba de endpoint con streaming.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia (chat_template.jinja).
- Razonamiento y respuesta a instrucciones heredados del fine-tune Swift.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre visual preservada en BF16.
- Tool calling y function calling: el autor valida el parser qwen3_xml con --enable-auto-tool-choice en vLLM.
- Decodificacion especulativa mediante la cabeza MTP preservada, con hasta 3 tokens borrador por paso.
- Ventana de contexto larga de hasta 262.144 tokens nativos.
- Soporte multilingue segun la etiqueta multilingual del modelo base, con ingles como idioma principal declarado.
- Capacidad de agentes y razonamiento multi-paso a traves de tool calling y contexto extendido.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 131.072 tokens validada permite mantener historiales largos y documentos de referencia en el mismo contexto, con tool calling para consultar sistemas internos de pedidos o incidencias.
- Analisis de documentos extensos con imagenes: al conservar la torre visual en BF16, el modelo puede procesar capturas, diagramas o formularios escaneados junto a texto largo en una sola peticion.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling con parser qwen3_xml permite integrarlo como agente que invoca herramientas de build, tests o linters dentro de un flujo automatizado.
- Asistente de investigacion sobre corpus largos: con 131.072 tokens de contexto se pueden cargar articulos completos o varios papers y hacer preguntas cruzadas sin trocear el material.
- Despliegue en hardware Intel Arc: la receta verificada sobre vLLM XPU con Arc Pro B70 (30,3 GiB de VRAM) lo hace adecuado para entornos que no disponen de GPU NVIDIA, manteniendo 61 tok/s en decodificacion individual.
- Servicio de inferencia con decodificacion especulativa: con MTP-3 y aceptacion media de 3,05 tokens, es util en aplicaciones interactivas donde la latencia por token es critica, aunque el autor limita a --max-num-seqs 4 para estabilidad.
- Procesamiento batch de conversaciones: la cuantizacion a 19 GB permite ejecutar el modelo en una sola GPU de 24-32 GB, habilitando tareas de etiquetado o resumen a escala moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de servicio medidas sobre este artefacto:

| Metrica de servicio | Valor |
|---|---|
| Tiempo de arranque con MTP-3 | ~131 s |
| Longitud media de aceptacion (MTP-3) | 3,05 tokens |
| Aceptacion media de borradores | 68,4% |
| Decodificacion individual | ~61 tok/s |
| Decodificacion concurrente bajo prefill de ~10k tokens | ~14,4 tok/s |
| Ráfaga de 12 peticiones | 12/12 HTTP 200 |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa ~19 GB; con cache KV en fp8 y --gpu-memory-utilization 0.94 el autor lo ejecuta en una Arc Pro B70 de 30,3 GiB. Para contexto completo de 131.072 tokens se recomienda al menos 24-32 GB.
- GPU verificada: Intel Arc Pro B70 (30,3 GiB). El autor no reporta pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en GPUs de 24 GB o mas (RTX 3090, RTX 4090) en teoria por tamano de pesos, pero no hay validacion publicada en esas tarjetas y la receta de servicio es especifica para Intel XPU.
- Despliegue: vLLM XPU nightly (vllm/vllm-openai-xpu:nightly, 0.29.1rc1.dev422) con los parches patch_mtp_nightly.py y patch_mtp_boundary.py; tambien existe una pila anterior fijada a vllm 0.27.2rc1.dev77+gac7509e2b.xpu con vllm-xpu-kernels 0.1.12.3.
- Parametros de servicio recomendados: --quantization gptq --dtype float16 --max-model-len 131072 --kv-cache-dtype fp8 --max-num-seqs 4 --max-num-batched-tokens 8192 --enable-prefix-caching --speculative-config '{"method":"mtp","num_speculative_tokens":3}' --language-model-only.
- Latencia y throughput: 61 tok/s en decodificacion individual y 14,4 tok/s en concurrencia bajo prefill largo, segun mediciones del autor en Arc Pro B70.
- Nota: patch_mtp_boundary.py sigue siendo necesario para peticiones que terminan exactamente en --max-model-len.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| bjonor/Swift-Qwen3.8-27B-GPTQ-Int4-sym-G128-MTP-BF16 | 27,78B | 262.144 nativo / 131.072 validado | GPTQ INT4 W4A16 g128 + MTP y vision en BF16 | swift-open-license-1.0 | Fine-tune Swift cuantizado, receta Intel XPU |
| SergiioB/Qwen3.8-27B-GPTQ-Int4-sym-G128-MTP-BF16 | no disponible | no disponible | GPTQ INT4 W4A16 g128 + MTP y vision en BF16 | no disponible | Referencia comunitaria; cuantiza el base Qwen3.8-27B, no el fine-tune Swift |
| ukisai/Swift-Qwen3.8-27b | no disponible | no disponible | BF16 sin cuantizar | swift-open-license-1.0 | Modelo base del que deriva este artefacto |
| Qwen/Qwen3.8-27B | no disponible | no disponible | BF16 sin cuantizar | Apache-2.0 | Modelo original de Alibaba Cloud |

## Limitaciones y advertencias

- Cuantizacion no oficial: el autor declara explicitamente que el artefacto no esta afiliado, respaldado ni soportado por UkisAI ni por Alibaba Cloud.
- Licencia restrictiva: swift-open-license-1.0 no es Apache-2.0; es necesario revisar los terminos antes de cualquier uso comercial, ya que el fine-tune Swift impone condiciones propias sobre el modelo original.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion INT4 puede amplificar ligeramente la degradacion en tareas de razonamiento fino, aunque el autor no reporta evaluaciones de calidad tras la cuantizacion.
- Contexto validado menor que el nativo: aunque el modelo declara 262.144 tokens, el autor solo valida servicio hasta 131.072 y requiere un parche adicional para peticiones que terminan exactamente en el limite.
- Dependencia de hardware y parches: la receta de servicio esta verificada unicamente en Intel Arc Pro B70 con vLLM XPU nightly y dos parches en tiempo de ejecucion; no hay validacion publicada en NVIDIA ni en otras GPU.
- Limite de concurrencia: el autor restringe a --max-num-seqs 4 para estabilidad; el throughput concurrente cae a ~14,4 tok/s bajo prefill largo.
- Idiomas: solo se declaran en y multilingual de forma generica; no hay evaluacion publicada por idioma, por lo que el rendimiento en castellano no esta medido.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Trazabilidad de calibracion: el dataset de calibracion es solo 256 muestras de UltraChat-SFT truncadas a 2048 tokens, lo que puede no representar dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bjonor/Swift-Qwen3.8-27B-GPTQ-Int4-sym-G128-MTP-BF16
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27b/blob/main/LICENSE
- Artefacto de referencia comunitario: https://huggingface.co/SergiioB/Qwen3.8-27B-GPTQ-Int4-sym-G128-MTP-BF16
- Repositorio de cuantizacion y receta Intel XPU: https://github.com/BjornNordblom/intel-arc-b70-quant
- Receta de inferencia en Arc Pro B70: https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
