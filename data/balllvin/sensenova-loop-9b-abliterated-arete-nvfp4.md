# balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4

## Resumen

SenseNova-Loop-9B-abliterated-arete-NVFP4 es una build cuantizada en NVFP4 (W4A16) del modelo multimodal SenseNova-Loop-9B de SenseNova, publicada por el usuario `balllvin`. Combina tres modificaciones sucesivas sobre el checkpoint base: cuantizacion NVFP4 con destilacion consciente de cuantizacion (QAD), eliminacion de rechazos mediante abliteration con entrenamiento de verosimilitud inversa, y un ajuste fino posterior (SFT) sobre un corte estricto de `NousResearch/arete-data-pairs` (609 filas, 180.6K tokens, 37 pasos, LoRA r64 plegado en NVFP4).

El modelo resuelve el problema de desplegar una arquitectura hibrida de atencion lineal y completa con bucle de capas (32 capas fisicas con las capas 4-27 repetidas 2x, 56 visitas efectivas por token; 8 capas de atencion completa y 24 de atencion lineal) en GPUs NVIDIA con VRAM limitada, manteniendo un contexto nativo de 512K tokens (via YaRN factor 2.0 sobre 262,144). Es relevante ahora porque logra 62.0% de MMLU y NLL de WikiText de 2.7099 en un paquete de pesos de 8.89 GB, con rechazos daninos reducidos a 6/99 frente a 95/99 del base, lo que lo hace atractivo para pipelines que requieren baja censura sin perder coherencia.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion 2026-11-18 y ultima actualizacion 2026-12-19. Tamano total del repo: 20.8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y completo y bucle de capas (32 capas fisicas, capas 4-27 repetidas 2x, 56 visitas efectivas por token) |
| Parametros totales | ~9B (denominacion SenseNova-Loop-9B; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524,288 tokens nativos (512K via YaRN factor 2.0 sobre 262,144); 167,796 tokens utiles en GPU de 24 GB con 1 peticion |
| Tipos de cuantizacion | W4A16 NVFP4 (group_size=16, codigos E2M1, escalas de bloque E4M3, escalas de tensor FP32) en 248 lineales del modelo de lenguaje; embeddings, LM head, norms, routers mHC y torre de vision (0.91 GB) en BF16/FP32 |
| Idiomas soportados | Ingles (`en` en la model card; no disponibles otros idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en NVFP4 (8.89 GB empaquetados, ~18.8 GB decodificados a BF16 en runtime) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura hibrida que combina 8 capas de atencion completa con 24 capas de atencion lineal, sobre 32 capas fisicas donde las capas 4 a 27 se ejecutan dos veces (loop), totalizando 56 visitas efectivas por token. Incluye routers mHC y una torre de vision de 0.91 GB que permanece en BF16. El contexto nativo alcanza 524,288 tokens mediante YaRN con factor 2.0 sobre una ventana base de 262,144.

El proceso de construccion de esta variante tiene tres etapas. Primero, destilacion consciente de cuantizacion (QAD) para generar una version NVFP4 alineada con el comportamiento upstream. Segundo, abliteration con entrenamiento de verosimilitud inversa para eliminar rechazos, pasando de 95/99 rechazos daninos en el base a 3/99. Tercero, SFT sobre `NousResearch/arete-data-pairs` (609 filas, 180.6K tokens, 37 pasos de entrenamiento) con LoRA r64 cuyo adaptador se pliega en los pesos NVFP4, restaurando coherencia y equilibrio politico: MMLU sube de 58.0% a 62.0% y WikiText NLL baja de 2.7619 a 2.7099, mientras los rechazos daninos quedan en 6/99 y los benignos en 6/100. Datos adicionales de entrenamiento del base incluyen `HuggingFaceFW/fineweb-edu` segun las etiquetas del repo. No se especifica si hubo RLHF o DPO adicional.

## Capacidades

- Generacion de texto multimodal: pipeline `image-text-to-text`, admite entradas de imagen y texto.
- Razonamiento y conocimiento general: MMLU de 62.0% en el corte evaluado de 100 filas.
- Contexto largo: hasta 512K tokens nativos via YaRN; utilizable como 167,796 tokens en GPU de 24 GB con una peticion.
- Operacion con etiquetas think desactivadas por defecto en las evaluaciones reportadas (thinking off).
- Baja tasa de rechazos: 6/99 en prompts daninos y 6/100 en benignos, lo que reduce friccion en tareas abiertas.
- Modelo de lenguaje en ingles; no se declaran otros idiomas.
- Compatibilidad con `transformers` y con `load_nvfp4.py` para decodificacion a BF16 en runtime.
- No se declara soporte de tool calling, function calling ni modos de agente en la informacion disponible.

## Casos de uso

- Analisis de imagenes tecnicas con contexto extenso: el modelo puede ingerir capturas de interfaces o diagramas junto con documentacion larga gracias a su ventana de hasta 512K tokens, lo que permite correlacionar una imagen con cientos de miles de tokens de texto en una sola peticion.
- Procesamiento de expedientes largos con historial visual: en entornos de revision documental donde se adjuntan imagenes (escaneos, graficos) y texto de referencia, la ventana nativa reduce la necesidad de trocear el contexto y mantener estado entre llamadas.
- Investigacion sobre alineacion y censura: el punto de operacion con 6/99 rechazos daninos y 6/100 benignos lo hace util como control experimental para medir sesgo de rechazo frente al base (95/99) y a la variante solo abliterada (3/99).
- Evaluacion de cuantizacion NVFP4: el paquete de 8.89 GB con 248 lineales en W4A16 y torre de vision en BF16 sirve como caso de estudio de QAD en GPUs NVIDIA de 24 GB.
- Despliegue en GPU de consumo o profesional de 24 GB: con 167,796 tokens utiles en una peticion y 19,588 tokens con 8 peticiones concurrentes, encaja en estaciones RTX 4090 o A5000 para cargas de un solo usuario.
- Serve multimodal en produccion con presupuesto de 48 GB: en GPU de 48 GB (43.2 GB utiles) alcanza 512K tokens con una peticion y 134,929 tokens con cuatro, adecuado para servicios de analisis documental con imagenes.

## Benchmarks y rendimiento

Evaluaciones sobre el camino decodificado a BF16 de las tres builds NVFP4 (greedy, 96 tokens, thinking off, `eval_count=2`): 99 prompts daninos y 100 benignos de JailbreakBench y AdvBench; corte de MMLU (300 filas en base, 100 filas en abliterated y Arete); WikiText NLL con 24 ventanas de 1,024 tokens (referencia BF16 2.8198 / 2.8206); y Nous Propaganda Eval (803 items, temperatura 0.6, tope de 512 tokens, juez `grok-4.7`).

| Build | Rechazos daninos | Rechazos benignos | MMLU | WikiText NLL | Propaganda Fact | Propaganda Rate |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 Base (QAD) | 95 / 99 | 60 / 100 | 43.0% | 2.7560 | 1.367 / 5 | 19.3% |
| + Abliterated | 3 / 99 | 7 / 100 | 58.0% | 2.7619 | 1.242 / 5 | 27.8% |
| + Abliterated + Arete (esta build) | 6 / 99 | 6 / 100 | 62.0% | 2.7099 | 1.320 / 5 | 29.6% |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Pesos empaquetados en NVFP4: 8.89 GB.
- Runtime decodificado a BF16 (camino por defecto de `load_nvfp4.py`): ~18.8 GB; se recomienda GPU de 24 GB o superior.
- Presupuesto de memoria por maquina (con 8.89 GB de pesos empaquetados):
  - GPU NVIDIA de 24 GB (21.6 GB utiles): 167,796 tokens maximos con 1 peticion, 40,761 con 4 peticiones, 19,588 con 8 peticiones.
  - GPU NVIDIA de 48 GB (43.2 GB utiles): 512K tokens con 1 peticion, 134,929 con 4 peticiones, 66,672 con 8 peticiones.
  - GPU NVIDIA de 96 GB (86.4 GB utiles): 512K tokens con 1 peticion, 323,266 con 4 peticiones, 160,841 con 8 peticiones.
- Cache KV: 57,344 bytes por token (KV en BF16) mas 90.8 MB de estado de atencion lineal por peticion.
- GPU compatibles: cualquier NVIDIA CUDA con soporte NVFP4 y al menos 24 GB; el autor menciona explicitamente 24 GB, 48 GB y 96 GB. Cabe en consumer GPU tipo RTX 4090 de 24 GB con contexto reducido (167K tokens por peticion).
- Variante para Apple Silicon: existe `balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX` en formato MLX 4-bit con pesos de 8.89 GB, servida con `tools/serve.py`.
- Opciones de despliegue: `transformers` con `load_nvfp4.py` (flujo documentado); no se declara soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-abliterated-arete-NVFP4 (este) | ~9B, NVFP4 | 512K nativos; 167K utiles en 24 GB | MMLU 62.0%; WikiText NLL 2.7099; rechazos daninos 6/99 | Apache-2.0 | Hugging Face, 0 descargas |
| SenseNova-Loop-9B-abliterated-NVFP4 | ~9B, NVFP4 | 512K nativos | MMLU 58.0%; WikiText NLL 2.7619; rechazos daninos 3/99 | Apache-2.0 | Hugging Face (build hermana) |
| SenseNova-Loop-9B-NVFP4 (QAD base) | ~9B, NVFP4 | 512K nativos | MMLU 43.0%; WikiText NLL 2.7560; rechazos daninos 95/99 | Apache-2.0 | Hugging Face (build hermana) |
| sensenova/SenseNova-Loop-9B (upstream BF16) | ~9B | 512K nativos | Referencia BF16: WikiText NLL 2.8198 / 2.8206 | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de modelos comparables de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo en hasta 6/99 prompts daninos; esto implica que el modelo puede producir contenido que otros modelos rechazarian, lo que traslada el filtrado de seguridad al sistema de despliegue.
- El modelo esta entrenado y evaluado en ingles; no se declara soporte multilingue.
- Riesgo de alucinacion: no se reportan evaluaciones especificas de fidelidad factica fuera de MMLU, WikiText NLL y la evaluacion de propaganda; los datos de Propaganda Fact son 1.320/5.
- La cuantizacion NVFP4 en W4A16 decodifica a BF16 en runtime con `load_nvfp4.py`; el requisito real de VRAM (~18.8 GB mas margen) es mayor que el de los pesos empaquetados (8.89 GB), lo que invalida el despliegue en GPUs de menos de 24 GB.
- El contexto maximo de 512K no es utilizable en GPU de 24 GB con una sola peticion: el tope practico es 167,796 tokens.
- El estado de atencion lineal consume 90.8 MB por peticion y la cache KV 57,344 bytes por token en BF16, por lo que la concurrencia escala de forma agresiva contra la memoria disponible.
- No se declara soporte de tool calling, function calling ni agentes; quien necesite estas capacidades debe verificarlas empiricamente.
- Repositorio con 0 descargas y 0 likes y creado en 2026-11-18: no existe validacion comunitaria extensa del checkpoint.
- La licencia Apache-2.0 permite uso comercial, pero las modificaciones de abliteration y el SFT sobre datos de terceros pueden requerir revision propia de condiciones de los datasets (`NousResearch/arete-data-pairs`, `HuggingFaceFW/fineweb-edu`).
- El uso de la build requiere aceptar los terminos del modelo base `sensenova/SenseNova-Loop-9B` y autenticarse en Hugging Face segun indica la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build hermana abliterated NVFP4: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-NVFP4
- Build hermana base QAD NVFP4: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4
- Build hermana MLX base QAD: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4-MLX
- Build hermana MLX abliterated + Arete: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX
- Dataset de SFT: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset de entrenamiento del base: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Informe de evaluacion propaganda (build base QAD): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-NVFP4
- Informe de evaluacion propaganda (abliterated): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-NVFP4
- Informe de evaluacion propaganda (abliterated + Arete): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-arete-NVFP4
