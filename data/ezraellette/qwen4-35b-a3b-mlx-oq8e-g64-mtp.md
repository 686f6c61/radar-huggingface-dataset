# EzraEllette/Qwen4-35B-A3B-MLX-oQ8e-g64-mtp

## Resumen

Qwen4-35B-A3B-MLX-oQ8e-g64-mtp es una cuantizacion quirurgica en 8 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario EzraEllette en Hugging Face. El checkpoint esta disenado para ejecutarse en Apple Silicon con la libreria MLX y el runtime oMLX, y se distribuye sin archivos Python, de modo que no requiere `trust_remote_code` en oMLX, mlx-vlm ni transformers. Su pipeline es `image-text-to-text`, por lo que conserva el procesador nativo Qwen3VLProcessor.

El modelo base es un modelo de mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros totales y 3B parametros activos segun la nomenclatura del identificador, ademas de pesos MTP actualizados el 7 de diciembre de 2026. Esta version concreta aplica una cuantizacion `oQ8e` con `group_size=64` sobre las 186 matrices que supuestamente limitaban el rendimiento de los kernels, preservando el 99,46% de los pesos calibrados originales y habilitando fusion uniforme de kernels en todas las capas Gated DeltaNet y MoE.

Su relevancia practica radica en que permite ejecutar en Mac con 128 GB de RAM un modelo de 35B en 8 bits con decodificacion especulativa (Lightning MTP y DFlash2) y un modo de offload a SSD que reduce la huella residente a 39,02 GB. Segun la model card, mejora el throughput de decodificacion entre un 5,3% y un 20,9% y la puntuacion agregada de inteligencia en benchmarks pasa de 82,98% a 83,25% respecto al checkpoint `mlx-community/Qwen4-35B-A3B-oQ8e-mtp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas Gated DeltaNet (hibrida lineal/atencion segun la model card), cuantizada en MLX |
| Parametros totales | 35B (segun identificador; el recuento no esta verificado segun Hugging Face) |
| Parametros activos | 3B (segun identificador; no verificado) |
| Longitud de contexto | no disponible (la model card evalua hasta 32.768 tokens de prompt) |
| Tipos de cuantizacion | 8 bits affine, `oQ8e` con `group_size=64`; cuantizacion del grupo MoE informada con error 4,3x menor que MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), sin codigo remoto; incluye `tokenizer.json` en Rust y plantilla Jinja |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 62,1 GB |
| Huella en memoria | 62,06 GB (residente); 39,02 GB con SSD N-gram Offload |
| Runtime | MLX / oMLX 0.8.9, mlx-vlm, transformers |
| Hardware objetivo | Apple Silicon (benchmarks en M5 Max de 128 GB) |
| Pipeline | image-text-to-text |
| Decodificacion especulativa | Lightning MTP integrado; DFlash2 externo (`incoai/Qwen4-35B-A3B-DFlash2`); QxA8 prefill |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen4-35B-A3B, un modelo MoE que combina capas Gated DeltaNet con capas de mezcla de expertos, segun se deduce de la nomenclatura expuesta en la model card (63 matrices `in_proj_{z,a,b}` repartidas en 30 capas GDN y 33,02B parametros en expertos MoE). Sobre ese modelo base, EzraEllette aplica una cuantizacion `oQ8e` calibrada con una imatrix de 1024x512, ponderacion de minimos cuadrados directos en Metal y descenso de coordenadas hessiano sobre bloques de 192x512, seguida de una re-cuantizacion quirurgica en `group_size=64` de las 186 proyecciones identificadas como cuello de botella de kernels.

La innovacion principal es evitar la perdida de precision del formato MXFP8 (mantisa E4M3 de 3 bits y escala E8M0 en potencias de 2) en los expertos MoE y, al mismo tiempo, unificar el `group_size` para activar la fusion apilada OneRowQmv en las 30 capas GDN. Ademas, se sustituye el codigo Python remoto por un `tokenizer.json` en Rust y una plantilla de chat Jinja, junto al procesador Qwen3VLProcessor nativo. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO, ya que el checkpoint es unicamente una cuantizacion del modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo `high` y modo `off`, segun los benchmarks evaluados.
- Generacion y resolucion de codigo, con resultados medidos en LiveCodeBench y HumanEval.
- Resolucion de problemas matematicos y de razonamiento en varios pasos, con resultados en GSM8K y MMLU-Pro.
- Capacidades multimodalidad image-text-to-text heredadas del procesador Qwen3VLProcessor del modelo base.
- Plantilla de chat Jinja compatible con los runtimes MLX, sin necesidad de `trust_remote_code`.
- Decodificacion especulativa mediante Lightning MTP integrado y DFlash2 externo.
- Prefill acelerado con QxA8.
- Modo de offload a SSD para reducir la huella residente en memoria.
- No se dispone de informacion sobre soporte de tool calling, function calling ni capacidades de agentes en la documentacion consultada.

## Casos de uso

- Ejecucion local de un modelo MoE de 35B en Mac con Apple Silicon de 128 GB: el checkpoint esta cuantizado en 8 bits y ofrece Lightning MTP, por lo que se despliega en oMLX, mlx-vlm o transformers sin `trust_remote_code` y con throughput de 185,8 tok/s en `pp=1024` y 198,3 tok/s en `pp=16384` segun la model card.
- Asistencia de programacion en local: los resultados de HumanEval (92,68% en modo `off`) y LiveCodeBench (85,00% con razonamiento `high`) indican que el modelo sirve para autocompletar, revisar y generar codigo sobre repositorios que no pueden salir del equipo.
- Procesamiento de documentos largos con prompts de hasta 32.768 tokens: la model card reporta 180,3 tok/s de decodificacion y 5.798,8 tok/s de prefill en `pp=32768` con Lightning MTP, lo que permite analizar informes extensos en una sola ventana.
- Analisis de imagenes y texto combinados: al mantener el pipeline image-text-to-text y el Qwen3VLProcessor, puede recibir imagenes junto con preguntas sobre capturas, diagramas o paginas escaneadas.
- Razonamiento matematico y tecnico: GSM8K de 96,50% en modo `off` y MMLU-Pro de 86,00% en modo `high` lo hacen adecuado para completar tareas de calculo y cuestionarios tecnicos internos.
- Ejecucion en entornos con RAM limitada gracias a SSD N-gram Offload: activando `qwen4_ple_ssd_offload`, la huella residente baja a 39,02 GB, lo que permite usar el modelo en equipos con menos memoria que el modo residente completo (62,06 GB).
- Servicio de chat multi-turno con latencia por debajo de un segundo por token: las cifras de 180-220 tok/s en M5 Max con DFlash2 y Lightning MTP permiten atender conversaciones interactivas sin API externa.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan `oQ8e-g64-mtp` con `mlx-community/Qwen4-35B-A3B-oQ8e-mtp` en M5 Max de 128 GB y oMLX 0.8.9, con temperatura 0 y evaluacion determinista:

| Suite | `oQ8e-mtp` | `oQ8e-g64-mtp` | Delta |
|---|---:|---:|---:|
| LiveCodeBench (`high`) | 80,00% (32/40) | 85,00% (34/40) | +5,00% |
| MMLU-Pro (`high`) | 86,00% (86/100) | 86,00% (86/100) | 0,00% |
| LiveCodeBench (`off`) | 66,67% (40/60) | 68,33% (41/60) | +1,66% |
| HumanEval (`off`) | 92,68% (152/164) | 92,68% (152/164) | 0,00% |
| GSM8K (`off`) | 96,50% (193/200) | 96,50% (193/200) | 0,00% |
| MMLU-Pro (`off`) | 65,50% (131/200) | 65,00% (130/200) | -0,50% |
| Total combinado (764 preguntas) | 82,98% (634/764) | 83,25% (636/764) | +2 preguntas netas |

| Metrica de throughput | `oQ8e-mtp` | `oQ8e-g64-mtp` + Lightning MTP | `oQ8e-g64-mtp` + DFlash2 |
|---|---:|---:|---:|
| Decode `pp=1.024` | 156,5 tok/s | 185,8 tok/s (+18,7%) | 151,5 tok/s |
| Decode `pp=16.384` | 182,7 tok/s | 198,3 tok/s (+8,5%) | 220,8 tok/s (+20,9%) |
| Prefill `pp=16.384` | 5.069,8 tok/s | 5.798,8 tok/s (+14,4%) | 5.664,5 tok/s (+11,7%) |
| Decode `pp=32.768` | 171,2 tok/s | 180,3 tok/s (+5,3%) | 171,3 tok/s |
| Batch 4x `pp=1.024` | 281,7 tok/s | 290,5 tok/s (+3,1%) | 280,4 tok/s |

No se han publicado resultados de MMVP, MMMU ni benchmarks multimodales, pese a que el pipeline es image-text-to-text.

## Requisitos de hardware

- Huella de pesos: 62,06 GB en modo residente; 39,02 GB con SSD N-gram Offload activado (`qwen4_ple_ssd_offload: true`).
- Plataforma: Apple Silicon. Los benchmarks se realizaron en un M5 Max de 128 GB con oMLX 0.8.9; no hay mediciones en CPUs, GPUs NVIDIA ni CUDA.
- GPU recomendadas: Apple Silicon con al menos 64 GB unificados para el modo residente completo; con 40 GB aproximados es posible usar el modo de offload. No cabe en GPUs de consumo con menos de 40 GB de VRAM, y no es compatible con RTX 4090, A100 o H100 porque los pesos estan en formato MLX.
- Opciones de despliegue: oMLX, mlx-vlm y transformers con backend MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: segun la model card, 185,8 tok/s (Lightning MTP) y 220,8 tok/s (DFlash2) en `pp=16.384`; prefill de 5.798,8 tok/s (Lightning MTP) y 5.664,5 tok/s (DFlash2) en el mismo contexto.
- La model card tambien menciona soporte de QxA8 prefill y de DFlash2 externo, que requieren descargar el modelo `incoai/Qwen4-35B-A3B-DFlash2` por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-oQ8e-g64-mtp (este) | 35B totales / 3B activos (segun identificador) | no disponible (evaluado hasta 32.768) | Total combinado 83,25% en 764 preguntas | Apache 2.0 | MLX / Apple Silicon |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 35B / 3B | no disponible | Total combinado 82,98% en 764 preguntas | no disponible | MLX / Apple Silicon |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B / 3B | no disponible | no disponible en la informacion | Apache 2.0 | transformers, MLX, CUDA |

## Limitaciones y advertencias

- Solo es ejecutable con MLX en Apple Silicon: no hay versiones GGUF, ONNX ni CUDA, por lo que no se puede desplegar en servidores con GPUs NVIDIA sin volver a cuantizar.
- El recuento de 35B/3B proveniente del identificador no verificado; Hugging Face advierte explicitamente de que el alcance del recuento de parametros no esta verificado.
- El modelo puede alucinar contenido en dominios no cubiertos por los benchmarks; los resultados de LiveCodeBench y HumanEval se midieron con muestras pequenas (40 y 164 preguntas) y una sola ejecucion determinista.
- MMLU-Pro en modo `off` desciende 0,5 puntos porcentuales (1 pregunta) respecto al checkpoint `oQ8e-mtp`; la diferencia no es estadisticamente significativa pero el autor la documenta.
- El modelo es una cuantizacion en 8 bits: frente al Qwen4-35B-A3B BF16 base puede haber degradacion de precision, especialmente en los expertos MoE cuantizados.
- No hay datos sobre idiomas soportados, sesgos conocidos ni medidas de seguridad o alineamiento mas alla de los heredados del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B para confirmar la compatibilidad.
- El soporte de tool calling y de comportamiento agentico no esta documentado; no se recomienda asumirlo en produccion sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento del analisis, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/EzraEllette/Qwen4-35B-A3B-MLX-oQ8e-g64-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DFlash2 externo: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Checkpoint de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
