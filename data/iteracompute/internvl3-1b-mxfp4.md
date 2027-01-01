# IteraCompute/InternVL3-1B-MXFP4

## Resumen

InternVL3-1B-MXFP4 es una cuantizacion de solo pesos en formato MXFP4 (W4A16, `compressed-tensors`) del modelo vision-lenguaje InternVL3-1B de OpenGVLab, publicada por IteraCompute. El modelo base es un VLM de tipo `InternVLChatModel` con codificador visual InternViT, conector vision-lenguaje (`mlp1.*`) y backbone de lenguaje de aproximadamente 1B de parametros, orientado a tareas de image-text-to-text en escenarios de borde.

La aportacion de esta variante es la compresion del artefacto de 1,75 GiB (1,88 GB) en BF16 a 1,26 GiB (1,35 GB), una reduccion del 28,0%, mediante la cuantizacion de 168 matrices lineales a OCP MXFP4. Los modulos sensibles (codificador de vision, conector, embeddings, `lm_head` y normalizaciones) se mantienen en BF16/FP32 nativo, lo que suma 1,08 GiB de pesos sin cuantizar.

Es relevante porque permite ejecutar un VLM compacto en una unica GPU de borde o portatil con 2-4 GB de VRAM, con integracion declarada para vLLM y `compressed-tensors`, y con la licencia Apache-2.0 heredada del modelo original. La model card no declara resultados de evaluacion de tareas posteriores a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM `InternVLChatModel`: codificador visual InternViT + conector `mlp1` + modelo de lenguaje transformer |
| Parametros totales | No disponible (el recuento del repositorio figura como no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 W4A16 (`compressed-tensors`), con modulos sensibles protegidos en BF16/FP32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada de OpenGVLab/InternVL3-1B) |
| Formato de pesos | safetensors (1 shard, `compressed-tensors`, libreria `transformers`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura InternVL3: un codificador visual InternViT procesa las imagenes y un conector MLP (`mlp1.*`) proyecta las representaciones visuales al espacio del modelo de lenguaje, que genera la respuesta de texto. Es un modelo multimodal de tipo conversacional, con pipeline `image-text-to-text`, lo que implica entrada de imagen y texto y salida de texto.

La cuantizacion aplicada es de solo pesos y consciente de la arquitectura: 168 matrices lineales se empaquetan en MXFP4 (0,18 GiB empaquetados), mientras que el codificador visual, el conector, los embeddings, la `lm_head` y las capas de normalizacion permanecen en BF16/FP32 (1,08 GiB). La fidelidad se verifica mediante SQNR de reconstruccion por tensor, con una media de 18,830 dB (minimo de 17,26 dB, RMSE equivalente del 11,44%), comprobaciones de integridad estructural y verificacion de ausencia de valores NaN/Inf, ademas de sumas SHA256. No se declara informacion sobre el corpus de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni el procesado de datos del modelo base.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y conversacion multimodal.
- Extraccion de caracteristicas visuales y de texto (tag `feature-extraction`).
- Comprension de imagenes en contextos de borde: descripcion, respuesta a preguntas visuales y diálogo multi-turno.
- Capacidades multilingues limitadas a ingles y chino.
- Integracion con vLLM y con el ecosistema `compressed-tensors` para servir modelos cuantizados.
- Soporte de codigo personalizado (`custom_code`), necesario para cargar la arquitectura InternVL en `transformers`.
- No se declara soporte de tool calling, agentes, modo de razonamiento ni entrada de audio en la informacion disponible.

## Casos de uso

- Asistente visual embebido en portatiles: el modelo cabe en una GPU de borde o portatil con 2-4 GB de VRAM thanks a la cuantizacion MXFP4, y puede responder preguntas sobre imagenes capturadas en local sin depender de la nube.
- Clasificacion y descripcion de imagenes en inspeccion industrial: el codificador visual en BF16 y el conector protegido preservan la calidad de las representaciones visuales, adecuadas para tareas de deteccion de defectos guiadas por texto.
- Extraccion de informacion de documentos escaneados: transcripcion y respuesta a preguntas sobre recibos, formularios o tickets en ingles y chino, integrable en pipelines locales de procesamiento.
- Prototipado de aplicaciones VLM con vLLM: el formato `compressed-tensors` permite servir el modelo en vLLM en entornos con VRAM limitada para validar flujos de image-text-to-text antes de pasar a variantes mayores.
- Sistemas de accesibilidad en dispositivo: generacion de descripciones breves de imagenes para aplicaciones de lectura asistida en terminales con GPU integrada.
- Filtrado y moderacion visual en el borde: analisis de imagenes subidas por usuarios con latencia baja y sin salida de datos del dispositivo, gracias a los 1,26 GiB de pesos.

## Benchmarks y rendimiento

El model-index oficial de la model card declara una entrada para InternVL3-1B-MXFP4 con `results: []`, es decir, sin resultados de benchmarks. La model card indica explicitamente que no se afirma ningun resultado de precision de tareas mas alla del modelo base OpenGVLab/InternVL3-1B.

| Metrica | Valor |
|---|---|
| Resultados de benchmarks de tareas | No disponibles (lista vacia en el model-index) |
| SQNR medio de reconstruccion de pesos | 18,830 dB |
| SQNR minimo por tensor | 17,26 dB |
| RMSE equivalente | 11,44% |
| Tamano del artefacto BF16 original | 1,75 GiB (1,88 GB) |
| Tamano del artefacto MXFP4 | 1,26 GiB (1,35 GB), -28,0% |
| Matrices cuantizadas | 168 matrices lineales (0,18 GiB empaquetados) |
| Modulos protegidos en BF16/FP32 | 1,08 GiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MMMU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,26 GiB (1,35 GB); con activaciones y cache KV, el objetivo declarado es 1 GPU de borde o portatil con 2-4 GB de VRAM.
- GPU recomendadas: el autor indica una unica GPU de borde o portatil de 2-4 GB; no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en el rango de 2-4 GB de VRAM declarado por el autor.
- Opciones de despliegue: vLLM (soporte de `compressed-tensors`), `transformers` con `custom_code`; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/InternVL3-1B-MXFP4 | No disponible (base 1B, cuantizado W4A16) | No disponible | safetensors, MXFP4 `compressed-tensors` | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| OpenGVLab/InternVL3-1B (modelo base) | ~1B (segun la model card, "ultra-compact 1B") | No disponible | safetensors, BF16 (1,75 GiB) | Apache-2.0 | Hugging Face, 37K+ descargas y 86 likes declarados |
| IteraCompute/InternVL3-1B-NVFP4 | No disponible | No disponible | safetensors, NVFP4 | Apache-2.0 (heredada) | Hugging Face (variante citada en la model card) |

La comparativa de rendimiento entre variantes no esta disponible: no se publican resultados de benchmarks por tarea. La diferencia documentada frente al modelo base es el tamano del artefacto (-28,0% en MXFP4) y la fidelidad de cuantizacion medida por SQNR (18,830 dB de media).

## Limitaciones y advertencias

- No se declaran sesgos conocidos del modelo base ni de la cuantizacion en la informacion disponible.
- Riesgo de alucinacion: el modelo base es un VLM de 1B de parametros y la cuantizacion introduce un RMSE de reconstruccion del 11,44%; la model card no aporta evaluacion de tareas que acote este riesgo.
- Limitaciones de idioma: solo se declaran ingles y chino; no hay soporte declarado de espanol.
- Limitacion de contexto: la longitud de contexto no se indica; no debe asumirse una ventana large sin verificar el modelo base.
- La model card recomienda ejecutar evaluacion en el hardware y tareas objetivos antes de desplegar en produccion, porque la verificacion se limita a SQNR de reconstruccion, integridad estructural y ausencia de NaN/Inf.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no se declaran restricciones adicionales.
- El recuento de parametros del repositorio figura como no verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La carga requiere `custom_code` de InternVL en `transformers`; la compatibilidad con runtimes alternativos no esta confirmada en la informacion disponible.
- La model card incluye informacion promocional sobre servicios de pago de IteraCompute (API y fee de pago del 8% no reembolsable); no forma parte de las caracteristicas del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/InternVL3-1B-MXFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B
- Variante NVFP4: https://huggingface.co/IteraCompute/InternVL3-1B-NVFP4
- Catalogo de modelos de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Web de IteraCompute: https://iteracompute.com/
- Catalogo de modelos y API: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- IteraBot (aplicacion de escritorio): https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases
