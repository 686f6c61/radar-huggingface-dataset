# ecogpt/dualdet-v3-9b

## Resumen
EcoSlop-9B (publicado en Hugging Face como `ecogpt/dualdet-v3-9b`) es un detector de texto generado por IA, presentado como un modelo denso de 9B parametros afinado desde el backbone `Qwen/Qwen3.5-9B-Base` (Apache-2.0) por Karsten Palmer para EcoGPT. No es un modelo generativo, sino un clasificador de texto (`text-classification`) que en un solo pase forward devuelve tres senales calibradas: la probabilidad de pasar como humano ante GPTZero 5.0b, la probabilidad de pasar como humano ante Pangram 4.1 y una distribucion de tres clases sobre `{human, raw_ai, humanized_ai}`.

Su interes tecnico radica en el diseno de despliegue: el repositorio no contiene los pesos completos del backbone, sino un adaptador LoRA (248 capas de rango 32 sobre proyecciones de atencion, GatedDeltaNet y MLP) junto con pooling multi-escala y tres cabezas MLP, lo que ocupa unos 587 MB. Ademas, el autor aporta una cuantizacion selectiva FP8 W8A16 (`fp8_wo_sel`) con `torchao` que reduce el peso del modelo de 15,03 GB a 9,41 GB (-37,4%) manteniendo las metricas de evaluacion, y builds nativos MLX de 4 y 8 bits para Apple Silicon.

La relevancia actual es doble: por un lado, aborda la deteccion de texto "humanizado" frente a sistemas comerciales concretos (GPTZero, Pangram), un escenario donde los detectores genericos fallan; por otro, su licencia de atribucion obligatoria en todos los usos, incluidos los no comerciales, es un caso practico relevante para equipos que evaluen modelos de terceros para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer hibrido de Qwen3.5 (atencion + GatedDeltaNet) con adaptador LoRA rango 32 sobre atencion, GatedDeltaNet y MLP, pooling multi-escala (media + atencion + ultimo token) y tres cabezas MLP de clasificacion |
| Parametros totales | 9B (backbone denso); adaptador + cabezas ~587 MB en disco |
| Parametros activos | No aplica (modelo denso, 9B totales / 9B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bf16`, `fp8_wo_sel` (W8A16 selectiva recomendada), `fp8_dynamic`, `mixed_fp8_nvfp4`, `nvfp4_w4a4_sel`; builds MLX 4-bit y 8-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | EcoGPT Attribution License (`ecogpt-attribution`); el backbone subyacente Qwen3.5-9B-Base sigue siendo Apache 2.0 |
| Formato de pesos | `ecoslop-9b.safetensors` (adaptador + cabezas), `adapter_config.json`, `meta.json`, `detector.py`; builds MLX especificos (`ecoslop_mlx.py`) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-9B-Base`, un backbone denso de 9B con bloques de atencion convencional combinados con capas GatedDeltaNet. Sobre ese backbone se aplica un LoRA de rango 32 (`lora_alpha=64`, `scale=2.0`) en 248 capas que cubren proyecciones de atencion, GatedDeltaNet y MLP. Al adaptador se le anaden un modulo `MultiScalePool` (concatenacion de pooling por media, por atencion y de ultimo token) y tres cabezas MLP independientes: `head_gz5` (veredicto estilo GPTZero 5.0b), `head_pg41` (veredicto estilo Pangram 4.1, con umbral de >=80% humano y sin marcas de humanizacion) y `head_origin` (softmax de tres clases). La inferencia puede hacerse con `detector.py`, que pliega el adaptador sobre el backbone sin necesitar `peft`.

Los umbrales de decision y la calibracion Platt fuera de fold viven en `meta.json` (`platt_gz5`, `platt_pg41`, `tau_gz5`, `tau_pg41`), lo que indica un entrenamiento supervisado con validacion cruzada y post-calibracion, no se menciona RLHF ni DPO (al tratarse de un clasificador). La evaluacion se declara "zero-leakage": todos los splits fuerzan 0% de solape de hash, prompt y 10-gramas con los datos de entrenamiento, con EcoHuman-1, checkpoints internos previos de humanizadores y humanizadores comerciales completamente excluidos. No se especifican numero de tokens de entrenamiento ni composicion del dataset en la informacion disponible.

## Capacidades
- Clasificacion de texto en tres clases: `human`, `raw_ai` y `humanized_ai` (texto de IA pasado por un "humanizador").
- Modelado de dos veredictos externos concretos en un solo pase: probabilidad calibrada de pasar como humano ante GPTZero 5.0b y ante Pangram 4.1.
- Calibracion Platt incorporada con umbrales ajustados por cabeza (`platt_gz5`, `tau_gz5`, `platt_pg41`, `tau_pg41`).
- Posibilidad de aplicar cuantizacion selectiva FP8 W8A16 (`fp8_wo_sel`) manteniendo capas de frontera (0, 1, 30, 31), compuertas escalares de GatedDeltaNet (`in_proj_a`, `in_proj_b`), embeddings, `MultiScalePool` y cabezas en BF16/FP32.
- Compatibilidad con Apple Silicon via MLX (requiere `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`), sin PyTorch.
- No es un modelo generativo: no hace tool calling, generacion de texto, razonamiento multi-paso ni soporte de agentes.

## Casos de uso
- Moderacion y filtrado en plataformas editoriales: la salida `origin_probs` permite descartar o revisar piezas con alta probabilidad `humanized_ai`, que son las que mas evaden los detectores de primera generacion.
- Revision academica de trabajos: con el umbral `tau_gz5`, el modelo actua como senal complementaria a herramientas comerciales para priorizar el examen manual de entregas sospechosas antes del veredicto.
- Automatizacion de rechazo en mercados de contenido: integrando la inferencia en un paso de pipeline, se puede marcar automaticamente contenido generado y derivar solo los casos dentro de la banda de incertidumbre a revision humana.
- Monitorizacion de calidad de datos de entrenamiento: antes de incorporar un corpus a un pipeline de entrenamiento, se ejecuta `score_texts` por lotes para detectar la fraccion de texto de IA o humanizado y evitar contaminacion del dataset.
- Analisis forense de incidentes en foros y redes: detectar campanas de astroturfing que emplean humanizadores comerciales, usando la cabeza `head_origin` como indicio de texto manipulado.
- Auditoria de APIs y servicios de terceros: verificar si el contenido devuelto por un proveedor se genera con IA, usando el modelo como arbitro interno; encaja por su bajo tamaño (587 MB de adaptador) y porque el plegado del LoRA no requiere `peft`.
- Despliegue local en portatiles Apple Silicon: con los builds MLX 4-bit (7,47 GB en disco, 8,1 GB de pico Metal, 12,4 documentos/s en un M5 Pro) es viable puntuar documentos sin GPU de datacenter.

## Benchmarks y rendimiento
El autor publica una evaluacion "zero-leakage" con tres precisiones, reportando AUC y recall @ 1% FPR. Los resultados disponibles:

| Precision | Peso / VRAM pico | GZ5 held-out AUC | GZ5 unseen-gen AUC | PG41 unseen-both AUC | PG41 Student-30 AUC | Classroom 500v500 AUC | Classroom AI recall @ 1% FPR |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bf16` (plegado) | 15,03 / 18,91 GB | 0,9501 | 0,9522 | 0,8604 | 0,8864 | 0,9987 | 99,2% |
| `fp8_wo_sel` (recomendada) | 9,41 / 13,28 GB | 0,9500 | 0,9516 | 0,8622 | 0,8864 | 0,9986 | 99,2% |
| `nvfp4_w4a4_sel` | 6,98 / 10,85 GB | 0,9462 | 0,9512 | 0,8631 | 0,8859 | 0,9987 | 99,0% |

No se han publicado resultados en benchmarks convencionales de LLM (MMLU, HumanEval, GSM8K) ni comparaciones frente a otros detectores en la informacion disponible; las metricas son especificas de tarea de deteccion.

## Requisitos de hardware
- VRAM estimada para inferencia: 15,03 GB de pesos y 18,91 GB de pico en `bf16`; 9,41 GB de pesos y 13,28 GB de pico en `fp8_wo_sel`; 6,98 GB de pesos y 10,85 GB de pico en `nvfp4_w4a4_sel`.
- GPU recomendadas: para `bf16` plegado, GPU de datacenter con >= 24 GB (A100 40GB, H100 80GB, L40S 48GB); para `fp8_wo_sel`, la franja de 16 GB es suficiente teoricamente segun el pico declarado (13,28 GB), aunque requiere soporte de `torchao` para la ruta FP8.
- Cabe en consumer GPU: si, con `nvfp4_w4a4_sel` o `fp8_wo_sel` en tarjetas de 16 GB (RTX 4080/4090/5080). No se recomienda la variante `bf16` en tarjetas de 16 GB por el pico de 18,91 GB.
- Apple Silicon: builds MLX 4-bit (7,47 GB en disco, 8,1 GB de pico de RAM Metal, 12,4 docs/s con batch 1 en un M5 Pro) y 8-bit (10,49 GB en disco, 11,0 GB de pico, 15,3 docs/s). Requiere `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`.
- Opciones de despliegue: `detector.py` (carga nativa con `safetensors` y `torchao`, sin `peft`), `ecoslop_mlx.py` para Apple Silicon; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: en M5 Pro, 81 ms (b=1) y 66 ms (b=1) segun build; 12,4/18,2 docs/s (4-bit) y 15,3/16,8 docs/s (8-bit) para batch 1 y batch 4. No hay cifras de GPU de datacenter.

## Comparativa con modelos similares
No se dispone de resultados publicados de otros detectores evaluados sobre los mismos splits, por lo que las comparativas directas de rendimiento son "no disponible". Se comparan en cambio parametros y disponibilidad con alternativas de deteccion o inspeccion de texto:

| Modelo | Categoria | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| EcoSlop-9B (`ecogpt/dualdet-v3-9b`) | Detector de IA en texto, multi-cabeza (GPTZero y Pangram) | 9B densos (adaptador 587 MB) | No disponible | EcoGPT Attribution (atribucion obligatoria) | Pesos abiertos en Hugging Face + builds MLX |
| GPTZero 5.0b | Detector comercial | No disponible | No disponible | Propietaria | API de terceros |
| Pangram 4.1 | Detector comercial | No disponible | No disponible | Propietaria | API de terceros |
| Detectores genericos open source (p. ej. clasificadores basados en RoBERTa/DeBERTa) | Deteccion binaria humano/IA | Tipicamente < 1B | No disponible | Variables (MIT/Apache en muchos casos) | Hugging Face |

## Limitaciones y advertencias
- El modelo solo esta afinado y evaluado para ingles (`en`); su comportamiento en castellano u otros idiomas no esta documentado.
- Al estar calibrado contra versiones concretas de GPTZero 5.0b y Pangram 4.1, los veredictos de esas cabezas son aproximaciones al comportamiento de esos sistemas, no garantias; si esos servicios cambian de version o de criterios, la calibracion puede degradarse.
- Es un clasificador probabilistico: existe riesgo de falsos positivos y falsos negativos. Aplicarlo a personas sin revision humana puede causar dano reputacional o academico; debe usarse como senal complementaria, nunca como prueba definitiva.
- AUC mas baja en la cabeza PG41 face a texto "unseen-both" (0,8622 en `fp8_wo_sel`) frente a GZ5 (0,9516), lo que indica mayor sensibilidad a distribuciones de generacion no vistas en esa cabeza.
- Licencia restrictiva: la EcoGPT Attribution License exige atribucion destacada en cualquier uso, comercial o no comercial, incluidos productos, APIs, servicios alojados, fine-tunes, cuantizaciones, derivados, benchmarks y publicaciones (p. ej. "Powered by EcoGPT" con enlace a ecogpt.com). No es equivalente a una licencia permisiva tipo MIT o Apache.
- La licencia del backbone `Qwen/Qwen3.5-9B-Base` es Apache 2.0; al combinar adaptador y backbone hay que cumplir ambas capas de licencia.
- La cuantizacion FP8/nvfp4 depende de `torchao` y del soporte de kernels en la GPU utilizada; en hardware sin esas rutas debera recurrirse a `bf16` o a los builds MLX.
- No se documenta el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta auditar sesgos por fuente de datos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ecogpt/dualdet-v3-9b
- Build MLX 4-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio del adaptador (referencia conocida): https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- EcoGPT (pagina en frances): https://ecogpt.com/fr
- ecogpt.co (proyecto relacionado, no vinculado oficialmente al modelo): https://www.ecogpt.co/
- PR de MLX sobre atencion con ventana deslizante: https://github.com/ml-explore/mlx/pull/5214
- Cobertura periodistica sobre EcoGPT: https://www.wral.com/news/local/eco-gpt-promises-greener-ai-heres-what-we-found-october-2026/
