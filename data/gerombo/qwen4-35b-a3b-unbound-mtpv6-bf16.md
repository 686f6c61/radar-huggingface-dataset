# Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-BF16

## Resumen
Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-BF16 es un checkpoint maestro en BF16 de un modelo multimodal de tipo image-text-to-text derivado de nokeepai/Qwen4-35B-A3B-Unbound, que a su vez parte de Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario Gerombo y su aportacion principal es un drafter de decodificacion especulativa Multi-Token Prediction reentrenado (MTP v6 con K=4), mientras que el tronco del modelo, la torre de vision y la tabla PLE se mantienen bit a bit identicos al modelo base.

El modelo combina una arquitectura MoE de 35B parametros totales y 3B activos, con 40 capas que alternan 30 capas GatedDeltaNet y 10 de QSA Sparse Attention, mas una tabla PLE de 20,5B parametros y una torre de vision Qwen3-VL. Declara una ventana de contexto nativa de hasta 1M tokens, con 256K-512K verificados en produccion segun la model card.

Su relevancia practica es doble: por un lado sirve como fuente maestra sin perdida para generar cuantizaciones posteriores (FITQ 4.0 bpw para RTX 3090/4090 y GGUF UD-Q5_K_XL para AMD Strix Halo); por otro, el MTP v6 mejora la aceptacion del drafter especulativo, lo que se traduce en mas tokens generados por paso de verificacion en inferencia con vLLM o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas GatedDeltaNet + 10 capas QSA Sparse Attention (hc=4), 40 capas en total; torre de vision Qwen3-VL; tabla PLE de 20,5B |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M nativo; 256K-512K verificados en produccion (vLLM v0.35.0 y Project Maya) |
| Tipos de cuantizacion | BF16 (este repo); builds derivados FITQ 4.0 bpw y GGUF UD-Q5_K_XL; despliegue online FP8/MXFP4 mencionado |
| Idiomas soportados | Ruso, ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 34 shards, 107,44 GiB, 1.466 tensores); drafter MTP en model-mtp-bf16.safetensors (1,72 GB) |

## Arquitectura y entrenamiento
El tronco es un transformer MoE de 40 capas que combina capas GatedDeltaNet (modelo de estado con atencion lineal) y capas QSA Sparse Attention, con 35B parametros totales y 3B activos por token. Se anade una tabla PLE (n-gram) de 20,5B parametros en BF16 y una torre de vision Qwen3-VL, lo que habilita la pipeline image-text-to-text. El vocabulario del drafter cubre las 248.320 entradas completas.

La innovacion de este repositorio es el drafter MTP v6 con K=4, entrenado on-policy sobre aproximadamente 3.240 trayectorias generadas a temperatura 0,6 (ruso, codigo C++20/Python/Rust, etiquetas think, etiquetas tool_call, matematicas y prompts tecnicos), manteniendo el tronco de 40 capas congelado al 100% y usando pesos maestros en FP32 para el drafter. El resultado declarado es una aceptacion del 80,0% en posicion 1 y 3,1520 tokens esperados por verificacion con K=4, frente a 3,0085 del MTP oficial 1207. No se detalla la composicion completa del dataset de preentrenamiento original ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text con torre Qwen3-VL).
- Generacion de codigo en C++20, Python y Rust segun los datos de entrenamiento del drafter.
- Razonamiento matematico.
- Tool calling y function calling, con parser qwen4 en vLLM y flag enable-auto-tool-choice.
- Modos de razonamiento configurables via reasoning_effort: off, low, high y xhigh (no se admite medium).
- Decodificacion especulativa integrada mediante MTP v6 con K=4.
- Contexto largo de hasta 1M tokens, con 256K-512K verificados.
- Capacidades multilingues en ruso, ingles y chino, con soporte multilingue adicional.
- Modelo "uncensored": sigue instrucciones que el Qwen4-35B-A3B original rechaza, sin capas de rechazo anadidas.

## Casos de uso
- Atencion al cliente automatizada: con 256K-512K tokens de contexto verificado se pueden mantener historiales largos y documentos de producto en la misma ventana, reduciendo la perdida de informacion entre turnos.
- Generacion de codigo en produccion: el soporte de tool calling con parser qwen4 y el entrenamiento del drafter en C++20, Python y Rust lo hacen adecuado para pipelines de CI/CD con llamadas a herramientas externas.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre diagramas, capturas o PDFs escaneados junto al texto asociado.
- Agentes multi-paso: el modo de razonamiento configurable (high, xhigh) y el tool calling permiten encadenar pasos de planificacion y ejecucion en flujos agenticos.
- Asistencia tecnica en ruso e ingles: el entrenamiento on-policy del drafter incluye trayectorias en ruso, lo que mejora la fluidez en ese idioma respecto a un drafter generico.
- Fuente maestra para cuantizacion: al ser BF16 sin perdida, sirve para generar builds FITQ 4.0 bpw (RTX 3090/4090) o GGUF UD-Q5_K_XL (AMD Strix Halo) manteniendo coherencia con el original.
- Despliegue en servidores con vLLM o SGLang: la configuracion de ejemplo con prefix caching, chunked prefill y async scheduling esta pensada para servir el modelo a 262.144 tokens de longitud maxima.

## Benchmarks y rendimiento

| Drafter | Holdout v5 (n=14.894) | Holdout v4 (n=29.817) | Tokens esperados por verificacion (K=4) |
|---|---:|---:|---:|
| MTP oficial 1207 | 3,1168 (77,5% pos-1) | 2,9547 (74,4% pos-1) | 3,0085 |
| MTP v4 | 3,2013 | 3,0421 | 3,0947 |
| MTP v5 | 3,2432 | 3,0745 | 3,1312 |
| MTP v6 (este repo) | 3,2590 (80,0% pos-1) | 3,0988 (77,0% pos-1) | 3,1520 (+0,1435 vs oficial) |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la unica tabla publicada mide la aceptacion del drafter especulativo.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: 96 GB o mas, o configuracion multi-GPU, segun la model card.
- GPU recomendadas: A100 80 GB, H100, o varias GPU para el checkpoint completo; el repo derivado FITQ 4.0 bpw (37,6 GiB) esta pensado para una RTX 3090 o 4090 de 24 GB con 64-96 GB de RAM.
- Consumer GPU: el BF16 completo no cabe en una GPU de consumo; la build FITQ 4.0 bpw si cabe en RTX 3090/4090 con 24 GB, y la build GGUF UD-Q5_K_XL (43,9 GiB) esta orientada a AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- Opciones de despliegue: vLLM v0.35+, SGLang, llama.cpp (build GGUF), Project Maya (CUDA sm_86 y HIP gfx1151).
- Parametros de servicio recomendados: max-model-len 262144, max-num-seqs 64, mamba-ssm-cache-dtype float32, enable-prefix-caching, async-scheduling, enable-chunked-prefill y speculative-config con num_speculative_tokens 4.
- Muestreo recomendado: temperature 0,6, top_p 0,95, top_k 20, presence_penalty 0,12, repetition_penalty 1,0.
- Latencia y throughput: no disponibles; la model card solo aporta la mejora relativa de tokens por verificacion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-BF16 | 35B / 3B | 1M nativo (256K-512K verificado) | Apache-2.0 | Hugging Face, BF16 y builds derivadas |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B / 3B | no disponible en la informacion | Apache-2.0 (heredada) | Hugging Face, BF16 |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento entre estas variantes; la unica metrica publicada es la aceptacion del drafter MTP v6 frente al MTP oficial 1207.

## Limitaciones y advertencias
- Modelo "uncensored": sigue instrucciones que el Qwen4-35B-A3B original rechaza; la propia model card advierte de no exponerlo directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o factualidad en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card; el entrenamiento del drafter se limita a trayectorias en ruso, codigo y matematicas, lo que puede desequilibrar la aceptacion especulativa hacia esos dominios.
- Limitaciones de idioma: los idiomas declarados son ruso, ingles, chino y multilingue; no se garantiza calidad en otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al derivar de Qwen4-35B-A3B conviene revisar el NOTICE y las condiciones del modelo original.
- Caveat de produccion: el contexto de 1M es nativo pero solo 256K-512K estan verificados en produccion; usar longitudes mayores puede degradar el rendimiento.
- El modo reasoning_effort no admite el valor "medium"; usar exclusivamente off, low, high o xhigh.
- El checkpoint BF16 requiere 96 GB o mas de VRAM, lo que limita su despliegue a infraestructura multi-GPU o servidores de gama alta.

## Enlaces
- Hugging Face: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-BF16
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build FITQ 4.0 bpw: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw
- Build GGUF R395: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF
- Labs de nokeep: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Auditoria del drafter: benchmarks/audit-qwen4-v6-k4.json (dentro del repositorio)
