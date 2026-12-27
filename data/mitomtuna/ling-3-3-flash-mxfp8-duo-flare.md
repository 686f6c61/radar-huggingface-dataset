# mitomtuna/Ling-3.3-flash-MXFP8-DUO-FLARE

## Resumen
Ling-3.3-flash-MXFP8-DUO-FLARE es un paquete de ejecución precompilado y cuantizado del modelo multimodal inclusionAI/Ling-3.3-flash (Ant Group), preparado por el usuario mitomtuna para el runtime NVIDIA FLARE. Se trata de una arquitectura híbrida KDA + CSA MoE con capacidades de visión (Qwen-ViT) que suma 560B parámetros totales con 25B activos y admite una ventana de contexto de 1.048.576 tokens, según los datos de la model card.

El paquete integra el drafter de decodificación especulativa Ling-3.3-flash-dspark (K=5 tokens draft, anchura 6 de verificación), cuantización MXFP8 con LM head BF12, paralelismo tensorial TP8 con DCP=4 en el conmutador intra-nodo, KV en FP8, y un mecanismo de steering por petición denominado WARMIND DUO. Está orientado a servir despliegues sobre 8 GPU NVIDIA SM120 Blackwell (96 GB cada una, repartidas en dos conmutadores PCIe 4-GPU), con chunks de prefill de 16.384 tokens y hasta 64 peticiones concurrentes.

Su relevancia radica en mostrar un formato de empaquetado propietario (FLARE) que no es compatible con Transformers, vLLM, SGLang ni llama.cpp, y en publicar cifras medidas de throughput y latencia sobre el hardware de destino, algo poco habitual en repositorios cuantizados de terceros.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida KDA + CSA MoE multimodal (visión Qwen-ViT) con decodificación especulativa DSpark |
| Parámetros totales | 560B (según la model card; el badge de HF no es fiable y solo mide el manifiesto) |
| Parámetros activos | 25B |
| Longitud de contexto | 1.048.576 tokens (prefill en chunks de 16.384) |
| Tipos de cuantización | MXFP8 (8-bit), LM head BF12, KV en FP8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete nativo FLARE firmado (no safetensors convencionales; 618 archivos, ~572 GiB) |

## Arquitectura y entrenamiento
La model card describe el modelo base como un híbrido multimodal que combina KDA (kernelised attention lineal) con un MoE CSA, más codificador de visión Qwen-ViT con capacidad para 16 imágenes concurrentes y `patch_capacities=[256, 1024, 4096, 16384]`. El paquete añade el drafter DSpark para decodificación especulativa con K=5 tokens draft y verificación de anchura 6, KV cache en FP8 con 12,10M tokens de capacidad puramente en GPU, y paralelismo TP8 con DCP=4 mediante colectivos PCIe.

Los kernels son 100 % CuTeDSL sobre arquitectura SM120 (`b12x` de FlashInfer y `local-inference-lab`), sin extensiones `.cu`/`.so` propias, y el paquete incluye 80 grafos CUDA capturados por rango (640 en total entre los 8 rangos) para eliminar overhead de lanzamiento. El steering WARMIND DUO actúa por petición mediante `core_parameters.steering_scale` en el rango `[0.0, 1.0]`, con valor por defecto `0.0` que preserva la salida stock de forma bit-exacta (0-ULP). No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades
- Generación de texto y razonamiento con ventana de contexto de más de un millón de tokens.
- Comprensión de imágenes en entrada de texto e imagen (pipeline `image-text-to-text`) con hasta 16 imágenes concurrentes y capacidades de parche escalables hasta 16.384.
- Modo de razonamiento extenso con presupuesto configurable de tokens de pensamiento (la model card cita `thinking_token_budget = 49152` como techo opcional).
- Decodificación especulativa integrada (DSpark K=5) que acelera la generación sin cambiar la distribución de salida.
- Steering de comportamiento por petición mediante WARMIND DUO (escala `[0.0, 1.0]`, activada en 0.0 por defecto).
- Servicio concurrente de hasta 64 peticiones simultáneas con 1.048.576 tokens de contexto y 12,10M tokens KV en GPU.
- No se proporciona información sobre tool calling, function calling ni capacidades multilingües específicas.

## Casos de uso
- Análisis de documentos muy largos (informes regulatorios, repositorios completos, expedientes): la ventana de 1.048.576 tokens y el prefill a ~20.000 tok/s permiten ingerir documentos extensos en una sola petición sin troceado previo.
- Atención al cliente sobre histórico completo: el KV de 12,10M tokens y el servicio a 64 concurrentes admiten sesiones multi-turno con datos de cliente anexados.
- Procesamiento de pipelines con imágenes: con 16 imágenes concurrentes y parches hasta 16.384, es adecuado para triaje visual en facturas, inspección documental o clasificación de capturas.
- Automatización con razonamiento extendido: el presupuesto `thinking_token_budget` permite tareas tipo planificación o resolución compleja midiendo el consumo de tokens.
- Evaluaciones reproducibles de modelos cuantizados: los perfiles `estonia`, `lavd-test` y `hotel-lights` de la model card sirven de base para verificar integridad numérica tras el empaquetado.
- Experimentación con steering conductual: WARMIND DUO permite variar `steering_scale` por petición sin recompilar ni recargar pesos, útil para A/B testing de estilos.
- Despliegue en centros de datos con SM120 Blackwell: el paquete está optimizado para 8× RTX PRO 6000 Max-Q y evita compilar kernels en el destino.

## Benchmarks y rendimiento

Rendimiento medido con `llm-inference-bench` v0.9.2 sobre 8× RTX PRO 6000 Blackwell Max-Q (96 GB, dos conmutadores PCIe Gen5 x16), DSpark K=5, temperature=1.0, top_p=0.95, top_k=20.

Prefill en frío:

| Contexto | Tokens | TTFT | Cliente tok/s | Servidor tok/s |
|---|---:|---:|---:|---:|
| 32k | 32.763 | 1,60 s | 20.461 | 20.795 |
| 64k | 65.531 | 3,52 s | 18.596 | 18.888 |
| 128k | 131.068 | 6,51 s | 20.125 | 20.482 |

Decode sostenido (tok/s agregado · por petición):

| Contexto \ Concurrencia | C=1 | C=2 | C=4 | C=8 | C=16 |
|---|---:|---:|---:|---:|---:|
| 0 | 321,9 (321,9/u) | 505,7 (252,8/u) | 751,3 (187,8/u) | 1.027,7 (128,5/u) | 1.279,0 (79,9/u) |
| 64k | 290,9 (290,9/u) | 428,3 (214,2/u) | 719,5 (179,9/u) | 918,9 (114,9/u) | 1.191,2 (74,4/u) |
| 128k | 306,3 (306,3/u) | 448,8 (224,4/u) | 732,1 (183,0/u) | 962,9 (120,4/u) | 1.231,3 (77,0/u) |

Sanity checks:

| Perfil | Ejecuciones | Concurrencia | Máx. tokens | Resultado | Tokens completados (media) | Tiempo medio |
|---|---:|---:|---:|---|---:|---:|
| estonia | 30 | 30 | 40.000 | 30/30 PASS | 1.745 | 21,5 s |
| lavd-test | 10 | 10 | 40.000 | 10/10 EXACT | 14.218 | 101,3 s |
| hotel-lights | 30 | 30 | omitido | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores miden rendimiento de inferencia y validación de integridad.

## Requisitos de hardware
- VRAM: el paquete completo ocupa ~572 GiB en disco (618 archivos) y está diseñado para 8 GPU de 96 GB (768 GB agregados); la model card cita 161,6 GiB de KV cache para 12.096.512 tokens.
- GPU recomendadas: 8× NVIDIA RTX PRO 6000 Blackwell Max-Q (SM120, 96 GB), conectadas en dos conmutadores PCIe Gen5 x16 con 4 GPU cada uno. No se mencionan otros aceleradores; la compilación está orientada a SM120 y GB202.
- GPU de consumo: no cabe; el paquete exige 8 GPU de数据中心 con SM120 y 96 GB.
- Opciones de despliegue: exclusivamente el runtime Rust `flare` de NVIDIA (NVIDIA/hyperflare-inference / Helios). No es compatible con Transformers, vLLM, SGLang ni llama.cpp. Se debe ejecutar `flare run` con las claves del publicador local incluidas en `publisher.json` (fingerprint `26f0c9bfe3121de285240d0f00369602eb9409e00c1f405ed161e06f57d593dd`).
- Latencia y throughput: TTFT de 1,60 s para 32k tokens y 6,51 s para 128k; decode sostenido de 321,9 tok/s a C=1 en contexto vacío y 1.279,0 tok/s agregados a C=16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-MXFP8-DUO-FLARE | 560B totales / 25B activos | 1.048.576 | FLARE (propietario) | MIT | HF, 0 descargas |
| inclusionAI/Ling-3.3-flash (base) | 560B totales / 25B activos | 1.048.576 | Safetensors estándar | MIT | HF |
| inclusionAI/Ling-3.3-flash-dspark | drafter especulativo (tamaño no disponible) | no disponible | Safetensors estándar | MIT | HF |
| Otros MoE multimodales comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Respecto al modelo base, este paquete añade cuantización MXFP8, kernels SM120, DSpark, steering WARMIND y firma, pero pierde portabilidad del formato y depende exclusivamente del runtime FLARE.

## Limitaciones y advertencias
- Formato incompatible con los tools estándar (Transformers, vLLM, SGLang, llama.cpp): no se puede cargar fuera del runtime Rust `flare`.
- Requiere SM120 Blackwell (GB202) y 8 GPU de 96 GB; no es posible ejecutarlo en hardware de consumo ni en generaciones anteriores (H100, A100, RTX 4090).
- El repo está firmado con la clave `local-development` incluida en el propio repo; la model card exige pasar `--dangerously-approve-key` y `--dangerously-accept-publisher local-development`, lo que invalida la cadena de confianza.
- El recuento de parámetros del badge de Hugging Face no es fiable: en estos paquetes el `model.safetensors` raíz es un manifiesto de blobs U8, no los pesos.
- La model card no declara idiomas soportados, comportamiento de tool calling ni resultados de benchmarks de calidad, por lo que no se puede evaluar la degradación tras la cuantización en tareas estándar.
- Riesgo de alucinación y sesgos del modelo base: no documentado en el repo.
- 0 descargas y 0 likes en el momento de la ficha: paquete de terceros, sin validación de la comunidad.
- Repo de ~1,2 TB en disco; descarga y almacenamiento a tener en cuenta en infraestructura.
- El steering DUO puede alterar el comportamiento si se sube `steering_scale` por encima de 0.0; solo el valor 0.0 garantiza salida stock bit-exacta.

## Enlaces
- Hugging Face: https://huggingface.co/mitomtuna/Ling-3.3-flash-MXFP8-DUO-FLARE
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter especulativo: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Runtime FLARE: https://github.com/NVIDIA/hyperflare-inference
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
- Kernels SM120 / local-inference-lab: https://github.com/local-inference-lab
- Recetas HyperFLARE: https://github.com/local-inference-lab/hyperflare-recipes
- WARMIND steering: https://github.com/jcartu/WARMIND
- Benchmark: https://github.com/local-inference-lab/llm-inference-bench
