# IteraCompute/MiniCPM-V-4.6-NVFP4

## Resumen

MiniCPM-V-4.6-NVFP4 es una cuantizacion de tipo weight-only en formato NVFP4 (perfil W4A16, `compressed-tensors`) del modelo multimodal openbmb/MiniCPM-V-4.6, publicada por IteraCompute. El modelo base es un VLM hibrido que combina capas DeltaNet con un tower de vision, orientado a despliegue en el borde (edge AI) en ingles y chino. Esta variante reduce el peso del artefacto de 2,42 GiB (BF16) a 1,76 GiB, un 27,5 % menos, y apunta a ejecutarse en una unica GPU de borde o portatil con 2-4 GB de VRAM.

La cuantizacion es "architecture-aware": se cuantizan 150 matrices lineales (0,26 GiB empaquetados) y se preservan intactos 1,50 GiB de modulos sensibles (tower de vision, merger de vision, gates de DeltaNet, embeddings y normalizaciones) en BF16/FP32. La fidelidad de reconstruccion se verifico mediante SQNR por tensor, con una media de 20,474 dB (minimo 20,43 dB, RMSE equivalente del 9,47 %).

Es relevante ahora porque demuestra como aplicar FP4 de NVIDIA a un VLM de contexto largo sin degradar las ramas perceptivas, permitiendo inferencia multimodal en hardware de gama consumer y con integracion directa en vLLM y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrido DeltaNet + tower de vision (clase `MiniCPMV4_6ForConditionalGeneration`) |
| Parametros totales | No disponible (repo de 1,9 GB; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no se indica MoE) |
| Longitud de contexto | 128K (segun la model card del modelo base) |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`), modulos sensibles en BF16/FP32 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, `compressed-tensors`, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM-V-4.6 emplea una arquitectura hibrida: capas DeltaNet con gates (proyecciones `in_proj_a`/`in_proj_b`, `conv1d` y `A_log`) combinadas con un tower de vision y un merger multimodal que proyecta representaciones visuales al espacio de texto. Esta variante no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento de solo pesos: 150 matrices lineales se empaquetan en FP4 y el resto (vision tower, merger, gates, embeddings y normas) se mantiene en BF16/FP32 para no degradar la percepcion.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o si se emplearon tecnicas de RLHF/DPO en el modelo base. La cuantizacion NVFP4 se valido mediante SQNR de reconstruccion por tensor (media 20,474 dB, minimo 20,43 dB), comprobacion de formas de tensores de escala y verificacion de ausencia de NaN/Inf, con `SHA256SUMS` para integridad bit-exacta.

## Capacidades

- Generacion de texto multimodal image-text-to-text (entrada de imagenes y texto, salida de texto).
- Razonamiento multimodal y comprension de escenas.
- Conversacion multi-turno con contexto largo (128K tokens).
- Soporte multilingue en ingles y chino.
- Compatibilidad con endpoints vLLM y transformadores.
- No se documentan capacidades de tool calling, agentes o audio en la informacion disponible; aunque los gates de DeltaNet sugieren soporte de procesamiento secuencial, no se confirman modos de pensamiento explicitos.

## Casos de uso

- Asistente visual en portatil: ejecucion local de un VLM en una GPU de 2-4 GB para describir imagenes, resumir capturas o responder preguntas sobre fotos sin conexion a la nube.
- OCR y extraccion de documentos: procesar tickets, facturas o formularios escaneados con el tower de vision protegido en BF16, manteniendo precision en detalles finos.
- Atencion al cliente multimodal: gestionar conversaciones multi-turno con imágenes adjuntas gracias a la ventana de 128K tokens y al bajo consumo de VRAM.
- Analisis de imagenes medicas o tecnicas en entornos aislados: despliegue en estaciones de trabajo con GPU de borde, donde reducir 27,5 % el peso permite caber en hardware limitado.
- Prototipado rapido en investigacion: evaluar capacidades VLM en chino e ingles con un unico shard safetensors y carga directa en Transformers.
- Percepcion embebida en robots o dispositivos edge: el perfil W4A16 y la preservacion de gates DeltaNet facilitan inferencia de baja latencia en plataformas con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara un `model-index` con resultados vacios y afirma explicitamente que no se reclama ningun resultado de precision a nivel de tarea mas alla del modelo upstream openbmb/MiniCPM-V-4.6. Los unicos datos cuantitativos publicados son de reconstruccion: SQNR medio de 20,474 dB (minimo 20,43 dB) y RMSE equivalente del 9,47 %.

## Requisitos de hardware

- VRAM estimada: 2-4 GB para inferencia (artefacto de 1,76 GiB mas overhead de activaciones y modulos BF16 protegidos).
- GPU recomendadas: cualquier GPU de borde de 2-4 GB; no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer de gama baja y portatiles con 2-4 GB de VRAM.
- Opciones de despliegue: vLLM (soporte nativo de `compressed-tensors` NVFP4) y Transformers; no se menciona compatibilidad con llama.cpp u Ollama para este formato.
- Latencia y throughput: no disponibles; la model card recomienda evaluar en el hardware objetivo antes de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.6-NVFP4 (este) | No disponible (repo 1,9 GB) | 128K | NVFP4 W4A16, safetensors | Apache-2.0 | 1,76 GiB, modulos sensibles en BF16 |
| openbmb/MiniCPM-V-4.6 (upstream) | No disponible | 128K | BF16, safetensors | Apache-2.0 | 2,42 GiB, referencia de precision |
| IteraCompute/MiniCPM-V-4.6-MXFP4 | No disponible | 128K | MXFP4, safetensors | Apache-2.0 | Variante FP4 OCP alternativa del mismo autor |

No se dispone de datos de rendimiento para comparar con alternativas de otros autores; los datos de parametros del upstream no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion FP4 introduce un RMSE de reconstruccion del 9,47 %; puede degradar tareas perceptivas finas pese a proteger vision tower y merger.
- No se ha validado la precision a nivel de tarea; es obligatorio ejecutar evaluacion downstream en el hardware objetivo antes de produccion.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento correcto en castellano.
- Soporte de despliegue restringido a vLLM y Transformers con `compressed-tensors`; otros runtimes (llama.cpp, Ollama) no estan confirmados.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del upstream y debe verificarse su cumplimiento en distribuciones derivadas.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/MiniCPM-V-4.6-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.6
- Variante MXFP4: https://huggingface.co/IteraCompute/MiniCPM-V-4.6-MXFP4
- Hub IteraCompute: https://huggingface.co/IteraCompute
- Web de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
