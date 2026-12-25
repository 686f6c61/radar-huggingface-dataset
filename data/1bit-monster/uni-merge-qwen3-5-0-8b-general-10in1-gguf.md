# 1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF es la version cuantizada en formato GGUF del checkpoint inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1, un modelo denso de 0,8B de parametros construido sobre Qwen/Qwen3.5-0.8B mediante el merge de diez checkpoints comunitarios Apache-2.0 (cinco LLM y cinco MLLM) con la tecnica CalibFlow. La conversion y cuantizacion la realiza 1bit-MONSTER a partir de los safetensors BF16 del autor original, sin reutilizar conversiones previas.

El modelo emplea una arquitectura hibrida de atencion: 6 capas de atencion completa y 18 capas de atencion lineal gated delta-net, con 24 capas totales, hidden size de 1024, 8 cabezas de atencion y 2 cabezas KV, y un vocabulario de 248.320 tokens. La longitud de contexto es de 262.144 tokens, lo que resulta inusualmente amplio para un modelo de menos de mil millones de parametros.

Su relevancia practica radica en que ofrece dos cuantizaciones con calidad medida y documentada de forma transparente: Q8_0 como cuantizacion principal (98,039 % de same top-1 frente a la referencia F32) y Q4_K_M como alternativa mas pequena pero por debajo del umbral de calidad declarado del 95 % (83,333 %). Esta transparencia en la evaluacion de cuantizaciones es poco habitual en repositorios GGUF de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso: 6 capas de atencion completa + 18 capas de atencion lineal gated delta-net (Qwen3_5ForConditionalGeneration, qwen35) |
| Parametros totales | 772.845.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0 (cuantizacion principal, PASS), Q4_K_M (con aviso de calidad inferior al 95 %) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existen safetensors BF16 en el repositorio base) |
| Vocabulario | 248.320 tokens |
| Capas | 24 (hidden 1024, 8 cabezas de atencion, 2 cabezas KV, 16 cabezas KV de atencion lineal) |
| Tamano del repo | 1,4 GB |
| Version de llama.cpp usada | commit ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df |

## Arquitectura y entrenamiento

El modelo base es un hibrido denso de 0,8B de parametros derivado de Qwen/Qwen3.5-0.8B. La arquitectura combina atencion completa clasica (6 capas) con atencion lineal gated delta-net (18 capas), una variante de atencion lineal que reduce el coste computacional del mecanismo de atencion en secuencias largas. El checkpoint se construye mediante el merge de diez checkpoints comunitarios Apache-2.0 (cinco modelos de lenguaje y cinco modelos multimodales) utilizando CalibFlow con lambda_gen = 1.0 y un esquema IRLS smooth-tanh de dos pasadas.

La version GGUF es solo de texto: la torre de vision multimodal del modelo base queda excluida en la conversion, y el bloque MTP base esta presente en el GGUF sin archivo mmproj ni MTP separado. El template, la configuracion y el tokenizer son identicos byte a byte a los de Qwen/Qwen3.5-0.8B en la revision fuente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat compatible con transformers y llama.cpp.
- Razonamiento de multiples pasos y cadenas de pensamiento (el autor del repositorio menciona el modo thinking desactivado en las pruebas locales).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos.
- Capacidad multilingue: no confirmada en la informacion disponible.
- Tool calling: el smoke test local del autor indica que el modelo emitio una llamada malformada (`<  1 function=get_weather>` en lugar de `<function=...>`), por lo que el soporte de function calling no esta verificado y presenta fallos en ese prueba.
- Capacidades multimodales: excluidas en esta conversion GGUF (solo texto).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible) y con cargadores llama.cpp estandar.

## Casos de uso

- Generacion de texto conversacional en local: el modelo puede ejecutarse en CPU o GPU de consumo gracias a su tamano reducido (795 MiB en Q8_0) y su plantilla de chat, adecuado para asistentes personales sin conexion.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar contratos, articulos o libros completos en una sola pasada, aunque la calidad real con contextos muy largos no esta documentada.
- Experimentacion con arquitecturas hibridas de atencion: util para investigadores que quieran evaluar el comportamiento de gated delta-net frente a atencion completa en modelos pequenos.
- Prototipado rapido de pipelines de generacion: al ser un modelo de 0,8B, permite iterar en entornos con recursos limitados (portatiles, Raspberry Pi, contenedores pequenos) usando llama.cpp u Ollama.
- Evaluacion de tecnicas de merge de modelos: el checkpoint sirve como caso de estudio reproducible del metodo CalibFlow aplicado a diez modelos comunitarios.
- Despliegue en entornos con restricciones de memoria: la version Q4_K_M (522 MiB) cabe en dispositivos muy limitados, aunque con la advertencia de calidad medida del 83,3 % de same top-1 frente a F32.
- Fine-tuning ligero o adaptacion con LoRA: el checkpoint BF16 de origen (1,7 GB en safetensors) permite ajuste fino en una unica GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor del repositorio GGUF solo publica metricas de fidelidad de cuantizacion:

| Metrica | Q8_0 | Q4_K_M | BF16 vs F32 |
|---|---|---|---|
| Same top-1 vs F32 | 98,039 ± 0,307 % | 83,333 ± 0,825 % | 99,657 ± 0,130 % |
| Peor de 8 chunks | 97,908 % | 82,451 % | 99,412 % |
| Veredicto | PASS | FAIL (umbral 95 %) | PASS |
| Tamano | 833.592.800 B | 547.311.072 B | 1.557.663.200 B |

Estas metricas se midieron con `llama-perplexity --kl-divergence` sobre wikitext-2 (8 chunks de 512 tokens, 2.040 tokens evaluados, CPU, 4 hilos). El autor tambien documento una prueba local de la ruta Loom (no subida al repositorio) con 91,892 % de same top-1 (272/296) en 24 prompts x 24 tokens, por debajo del umbral del 95 %, y un fallo en el smoke test de tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1 GB en Q8_0 y 0,55-0,7 GB en Q4_K_M, mas el overhead de contexto KV (que crece con la longitud de contexto configurada, hasta 262.144 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU (el autor midio con 4 hilos de CPU).
- Cabe en GPU de consumo: si, en cualquier GPU moderna (GTX 1060 6GB, RTX 3050, RTX 4090, etc.) e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server -m <archivo>.gguf -c 4096`), `1bit serve`, y cualquier cargador compatible con GGUF (Ollama, LM Studio, text-generation-webui). No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo indica que las mediciones se hicieron en CPU con 4 hilos, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1 (este) | 0,77B | 262.144 | Apache-2.0 | GGUF, safetensors | Hibrido atencion lineal + completa; merge de 10 checkpoints |
| Qwen/Qwen3.5-0.8B | ~0,8B | 262.144 (segun el autor) | Apache-2.0 | safetensors | Modelo base oficial del que deriva |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0,77B | 262.144 | Apache-2.0 | safetensors BF16 | Checkpoint fuente sin cuantizar |
| Otros modelos de ~1B (Llama 3.2 1B, Gemma 3 1B) | ~1B | 8K-128K | Licencias propias | safetensors, GGUF | No comparables directamente en contexto; no hay datos de rendimiento de este modelo para comparar |

No se dispone de benchmarks comparativos publicados en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M no alcanza el umbral de calidad del 95 % declarado por el autor (83,333 % de same top-1 frente a F32); debe usarse Q8_0 si se requiere fidelidad.
- El tool calling fallo en la prueba local del autor (emision de `<  1 function=get_weather>` malformado); no se recomienda para pipelines de function calling en produccion sin validacion previa.
- La ruta Loom local obtuvo 91,892 % de same top-1, por debajo del umbral del 95 %, y no se distribuye en el repositorio.
- La torre de vision multimodal del modelo base esta excluida en esta conversion GGUF; no hay capacidades de imagen.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento; el modelo base es un merge de checkpoints comunitarios, por lo que puede heredar sesgos de todos ellos.
- Riesgo de alucinacion no cuantificado; al tratarse de un modelo de 0,8B, la fiabilidad en tareas de razonamiento complejo es limitada.
- La licencia Apache-2.0 se aplica al modelo base y a los diez especialistas, pero el autor advierte de que se deben respetar las licencias upstream de los checkpoints comunitarios fusionados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La fecha de creacion del repositorio es 2026-12-25, lo que puede indicar metadatos no verificados o un repositorio reciente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF
- Modelo base (safetensors): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del cuantizador: https://github.com/1bit-MONSTER
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/commit/ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df
