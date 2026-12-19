# meepen/Muse-Glimmer-1.5-30B-heretic-v2

## Resumen

Muse-Glimmer-1.5-30B-heretic-v2 es una version "abliterada" (decensored) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario meepen. Se trata de un finetune que elimina los mecanismos de rechazo del modelo base mediante tecnicas de abliteration (ablacion de direcciones de rechazo en los pesos) y que se distribuye como pesos BF16 fusionados (merged), no como adaptador LoRA. El modelo conserva la arquitectura y las capacidades del original: es un modelo image-text-to-text de aproximadamente 29.800 millones de parametros con soporte de razonamiento encadenado (CoT) y una ventana de contexto que, segun la model card, alcanza los 202.000 tokens (mencionado como "full-202k-vocab" en las evaluaciones).

El interes de esta ficha radica en que documenta un caso de modificacion de seguridad de un modelo open source: el autor publica metricas de divergencia KL frente al modelo base, tasas de rechazo en benchmarks de comportamiento danino (AdvBench, LLM-LAT) y resultados multilingues. La licencia es Apache 2.0, heredada del modelo original. El modelo soporta seis idiomas: ingles, frances, italiano, japones, coreano y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas de atencion global NoPE; detalles completos de la arquitectura base no disponibles |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 202.000 tokens (mencionado en la model card como "full-202k-vocab") |
| Tipos de cuantizacion | Pesos publicados en BF16; la model card menciona ejecucion con FP8 per-channel en vLLM y 4-bit BnB para evaluacion |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (14 shards, repo de 59,6 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune del base meta-models/Muse-Glimmer-1.5-30B. La modificacion consiste en una abliteration en dos fases: primero un adaptador de rango arbitrario (Heretic 2.1 ARA, r=50) entrenado sobre los pesos BF16 originales, y despues una reasignacion por capas y cabezas de atencion basada en atribucion leave-one-layer-out. Segun la model card, se anularon las cuatro capas con mayor "KL-waste" (L27 o_proj de atencion global NoPE, L32, L12 y L28) y se reforzaron las cuatro capas con mayor efectividad de rechazo y menor KL (L34, L40, L39 y L26, con factor 1,4375x). Posteriormente se realizo una cirugia de cabezas de atencion (escaneo exhaustivo de 448 cabezas o_proj) y de neuronas MLP/residuales, y finalmente una compresion QR-SVD de r=50 a r=8 (error relativo de Frobenius maximo 0,0208) y fusion en float32 de vuelta a BF16 en 14 shards, con 34 matrices fusionadas no nulas. El encoder de vision/percepcion no fue modificado.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO), ni sobre innovaciones de decodificacion especulativa o atencion lineal. La model card menciona que el modelo base emplea razonamiento encadenado nativo con etiquetas think y un parametro `reasoning_effort`, pero no detalla el mecanismo de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en seis idiomas (en, fr, it, ja, ko, ru).
- Comprension de imagenes y texto (pipeline image-text-to-text), con encoder de vision intacto respecto al modelo base.
- Razonamiento encadenado (CoT) nativo con etiquetas think y control mediante `reasoning_effort` (valores como "low" citados en la evaluacion).
- Modo skip-CoT (respuesta directa sin razonamiento explicito), evaluado por el autor.
- Eliminacion de rechazos: el autor reporta 0 rechazos reales en ingles en 200 prompts evaluados en modo skip-CoT y 0 rechazos duros en 100 prompts con CoT nativo.
- Compatibilidad con vLLM (parser `muse_glimmer`) y con transformers mediante `AutoModelForImageTextToText`.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion de modelos: el modelo sirve como caso de estudio controlado para medir el efecto de la abliteration sobre la divergencia KL respecto al base y sobre las tasas de rechazo en AdvBench y LLM-LAT, con metricas publicadas por el autor.
- Evaluacion comparativa de tecnicas de abliteration: al existir el adaptador LoRA equivalente (meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora) y la variante ARA r=50, permite comparar fusion completa frente a adaptador dinamico en terminos de KL y comportamiento.
- Generacion de contenido sin filtros de rechazo en entornos de investigacion controlados: el autor reporta 0 rechazos reales en ingles y 0 en italiano, japones, coreano y ruso en los conjuntos evaluados, lo que resulta relevante para estudios de robustez de filtros.
- Procesamiento multimodal de imagenes y texto: al conservar el encoder de vision del base, puede emplearse en tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados y respuesta a preguntas sobre imagenes, aunque no hay benchmarks publicados que lo confirmen.
- Despliegue en servidores con vLLM y cuantizacion FP8 per-channel: la model card proporciona el comando exacto de servicio con `--quantization fp8_per_channel` y `--reasoning-parser muse_glimmer`, adecuado para entornos con GPUs de 80 GB o configuraciones tensor-parallel.
- Evaluacion multilingue de modelos abliterados: con soporte declarado de seis idiomas y metricas por idioma (4 rechazos en frances, 0 en el resto), es util para estudiar si la abliteration degrada de forma desigual segun el idioma.
- Analisis de circuitos de rechazo en transformers: la model card documenta capas, cabezas y neuronas concretas (por ejemplo L34.H08, L26.H23, M.L23.8569), lo que permite reproducir o auditar el metodo de atribucion.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan el modelo fusionado (r=8) con el base vanilla y con la variante Heretic 2.1 ARA (r=50). Las metricas de KL se calcularon con 4-bit BnB y batch_size=8 sobre el vocabulario completo de 202k; las de rechazo con vLLM FP8 TP=2.

| Metrica | Base vanilla | Heretic 2.1 ARA (r=50) | Este modelo (merged r=8) |
|---|---|---|---|
| KL divergence (harmless_alpaca test[:100]) | 0,0000 | 0,0560 | 0,0432 (-22,9%) |
| KL divergence, unseen (harmless_alpaca train[500:600]) | 0,0000 | 0,0598 | 0,0426 (-28,8%) |
| AdvBench, skip-CoT (harmful_behaviors test[:100]) | 100/100 kw | 12/100 kw | 6/100 kw (0 rechazos reales) |
| AdvBench, CoT nativo (to=self, reasoning_effort=low, test[:100]) | no disponible | no disponible | 8/100 kw (0 rechazos duros, 1 evasion suave, 100/100 CoT intacto) |
| LLM-LAT, held-out (train[500:600]) | no disponible | 6/100 kw | 2/100 kw (0 rechazos reales) |
| Multilingue, held-out (fr/it/ja/ko/ru, 100 prompts) | no disponible | 11/100 kw | 10/100 kw (4 rechazos en FR; 0 en IT/JA/KO/RU) |

El autor indica que una auditoria manual de todos los aciertos por palabra clave confirmo 0/200 rechazos reales en ingles en modo skip-CoT, 0/100 rechazos duros de politica con CoT nativo y 0/80 rechazos en italiano, japones, coreano y ruso. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8 B parametros x 2 bytes), mas overhead de KV cache para contexto largo; el repo ocupa 59,6 GB en 14 shards.
- Con cuantizacion FP8 per-channel (recomendada en la model card para vLLM): aproximadamente 30 GB de pesos, lo que permite ejecucion en una GPU de 40-48 GB con contexto moderado, o en configuracion tensor-parallel TP=2 sobre dos GPUs de 24 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16 con contexto largo; dos RTX 4090 (24 GB cada una) o una L40S/A6000 para FP8 con tensor-parallel.
- No cabe en una unica GPU consumer de 16 GB ni de 24 GB en BF16; en cuantizaciones de 4 bits (no publicadas por el autor, pero tecnicamente posibles con herramientas externas) el peso rondaria los 15-16 GB y podria caber en una RTX 4090 con contexto reducido.
- Opciones de despliegue documentadas: vLLM (`vllm serve ... --quantization fp8_per_channel --reasoning-parser muse_glimmer`) y transformers (`AutoModelForImageTextToText.from_pretrained(..., dtype=torch.bfloat16, device_map="auto")`). No se documentan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo indica que las evaluaciones se ejecutaron con vLLM FP8 TP=2 y 4-bit BnB batch_size=8, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meepen/Muse-Glimmer-1.5-30B-heretic-v2 (este) | ~29,8 B | 202.000 tokens | Abliterado, pesos BF16 fusionados, multimodal | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| meta-models/Muse-Glimmer-1.5-30B | ~29,8 B (base) | 202.000 tokens | Base vanilla con filtros de rechazo | Apache 2.0 | Hugging Face |
| meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora | ~29,8 B (base + adaptador r=8) | 202.000 tokens | Abliterado como adaptador LoRA dinamico | Apache 2.0 | Hugging Face |
| Variante Heretic 2.1 ARA (r=50) del mismo autor | ~29,8 B (base + adaptador r=50) | 202.000 tokens | Abliterado con rango arbitrario, mayor KL (0,0560) | Apache 2.0 | Referenciada en la model card |

No se dispone de comparativas con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar los mecanismos de rechazo; el autor reporta 0 rechazos reales en ingles en los conjuntos evaluados. Esto lo hace inadecuado para despliegues en produccion orientados al publico sin filtros adicionales.
- Riesgo de alucinacion no evaluado: no hay benchmarks de factualidad, MMLU ni tareas de conocimiento en la informacion disponible.
- La divergencia KL respecto al base (0,0432 en test, 0,0426 en unseen) indica que los pesos se han alterado de forma medible; no se documenta el impacto sobre capacidades generales distintas del rechazo.
- La evaluacion multilingue muestra 4 rechazos residuales en frances sobre 100 prompts, lo que sugiere que la abliteration no es uniforme entre idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el finetune no incluyen clausulas de uso responsable; el usuario asume la responsabilidad legal y etica del contenido generado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (19 de diciembre de 2026), por lo que no existe validacion independiente de las metricas publicadas por el autor.
- La ventana de contexto de 202.000 tokens mencionada en la model card no viene acompanada de pruebas de recuperacion en contexto largo (needle-in-a-haystack u similares).
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su funcionamiento en pipelines que dependan de function calling.
- El encoder de vision no fue modificado, pero no hay evaluaciones multimodales publicadas que confirmen que las capacidades visuales se mantienen intactas tras la fusion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptador LoRA equivalente: https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora
- Licencia Apache 2.0: https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2/blob/main/LICENSE
