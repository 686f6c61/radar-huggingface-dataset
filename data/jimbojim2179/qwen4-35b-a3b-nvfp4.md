# Jimbojim2179/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de precision reducida del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Jimbojim2179. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad image-text-to-text, desarrollado por el equipo Qwen de Alibaba. Esta version aplica la receta de cuantizacion NVFP4 de NVIDIA Model Optimizer, replicando capa por capa el esquema que NVIDIA publico para su propio Qwen3.6-35B-A3B-NVFP4, y esta pensada para servir el modelo en vLLM sobre hardware Blackwell (GB10 / DGX Spark).

El resultado es un artefacto de 43 GB en disco (frente a los aproximadamente 114 GB del base en BF16) que mantiene el encoder de vision en BF16 completo, de modo que sigue aceptando imagenes. La cuantizacion combina pesos NVFP4 con activaciones de 16 bits en los expertos (W4A16), atencion en FP8 con escalas estaticas por tensor, KV cache en FP8 y cabezas criticas (lm_head, router, embeddings, encoder de vision, cabeza MTP) en BF16.

Es relevante porque demuestra una via practica para desplegar un MoE multimodal de 56.800 millones de parametros totales en una unica maquina de memoria unificada de 128 GB, con decodificacion especulativa MTP activa y un rendimiento declarado de 55-57 tok/s en decodificacion, frente a los 35-40 tok/s de la version FP8 oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atencion lineal y atencion dispersa, hyper-connections y proyecciones PLE |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre del modelo indica 35B-A3B, pero la cifra exacta de parametros activos no se detalla en la informacion) |
| Longitud de contexto | 65.536 tokens en la configuracion de servicio documentada (max-model-len) |
| Tipos de cuantizacion | NVFP4 W4A16 en expertos (group size 16), FP8 por tensor estatico en atencion y tabla n-gram, KV cache FP8, BF16 en lm_head, router, gates, convs, norms, embeddings, encoder de vision y cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via transformers), compatible con vLLM con `--quantization modelopt` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados por capa mas un experto compartido, e incorpora mecanismos nuevos respecto a generaciones anteriores: atencion lineal, atencion dispersa con indexador, hyper-connections y proyecciones PLE (con una tabla de embeddings n-gram). El pipeline es image-text-to-text, con un encoder de vision dedicado y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

Esta ficha describe la cuantizacion, no el entrenamiento del base. La conversion se realizo con NVIDIA Model Optimizer 0.48.0 sobre transformers 5.26.0, partiendo de la revision `849378c8db0d4537b7c6731738147378729d8920` de Qwen/Qwen4-35B-A3B. La calibracion uso 512 muestras de `abisee/cnn_dailymail`; el autor senala que la receta original de NVIDIA tambien emplea Nemotron-Post-Training-Dataset-v2, que no se uso por estar restringido. Los 160 layers MLP se cuantizaron como nvfp4 y luego se reetiquetaron como W4A16_NVFP4 para coincidir con las etiquetas por capa de NVIDIA. La tabla n-gram se convirtio a FP8 en un paso final. Una diferencia deliberada respecto a la receta de NVIDIA: el lm_head se mantiene en BF16 porque el cargador de Qwen4 en vLLM no puede cargar un lm_head de 4 bits a fecha de diciembre de 2026.

## Capacidades

- Generacion de texto y razonamiento general, con modo de razonamiento configurable mediante `--reasoning-parser qwen4`.
- Generacion de codigo, evaluada por el autor en una suite privada de 37 tareas con 37/37 aciertos.
- Capacidades matematicas: no se aportan resultados especificos en la informacion disponible.
- Vision: el encoder se mantiene en BF16, por lo que acepta imagenes; probado en fotos y capturas de recibos y facturas.
- Tool calling / function calling: soportado via `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Agentes y razonamiento multi-paso: compatible con tool calling y decodificacion especulativa MTP.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa MTP (multi-token prediction) con `num_speculative_tokens: 1`.
- Extraccion estructurada de documentos a partir de imagenes (recibos, facturas).

## Casos de uso

- Extraccion de datos de recibos y facturas: el modelo acepta la imagen directamente y devuelve campos estructurados; el autor reporta 117/173 campos correctos en su suite privada, lo que lo hace util para digitalizacion contable con revision humana.
- Atencion al cliente automatizada: con 65.536 tokens de contexto y soporte de tool calling, puede gestionar conversaciones multi-turno largas e invocar APIs de consulta de pedidos o estado de cuenta.
- Asistente de codigo en produccion: integrable en pipelines de CI/CD mediante vLLM y su API compatible con OpenAI, con parser de tool calls para ejecutar comandos o consultar repositorios.
- Procesamiento de documentos largos: el autor verifico recuperacion de hechos plantados al inicio, medio y final en un documento realista de 48.000 tokens, adecuado para analisis de contratos o informes extensos.
- Despliegue en estacion de trabajo unica: al caber en 128 GB de memoria unificada (GB10), permite servir un MoE multimodal en local sin cluster, util para prototipado y entornos con requisitos de privacidad.
- Generacion de contenido escrito con restricciones de formato y longitud: evaluado en 12 tareas de escritura con 11/12 aciertos y sin alucinaciones declaradas.
- Razonamiento general y respuesta a preguntas: 26-28 de 28 tareas en la suite general del autor a lo largo de tres ejecuciones.

## Benchmarks y rendimiento

Los datos siguientes proceden de la suite privada del autor (no son benchmarks estandar) sobre una unica GB10 con vLLM y batch 1:

| Suite | Qwen 4 FP8 (release oficial) | Este modelo |
|---|---|---|
| General (28 tareas) | 27/28 | 26-28/28 en 3 ejecuciones |
| Codigo (37 tareas) | 37/37 | 37/37 |
| Escritura (12 tareas, limites de longitud/formato) | 12/12 | 11/12, sin alucinaciones |
| Tool calls (10) | 10/10, 3,8 s de media | 10/10, 1,9 s de media |
| Extraccion de documentos en imagen (173 campos) | 119/173 | 117/173 |
| Velocidad de decodificacion, 500 tokens | 35-40 tok/s | 55-57 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria estimada: el repo ocupa 43 GB en disco; el autor sirve con `--gpu-memory-utilization 0.62` sobre 128 GB de memoria unificada, lo que deja margen para otras cargas.
- GPU recomendadas: NVIDIA GB10 (DGX Spark class) es el unico hardware probado. Al ser un formato NVFP4, requiere arquitectura Blackwell para aprovechar la cuantizacion nativa.
- Cabe en GPU de consumo: no hay datos que lo confirmen; el unico entorno validado es GB10 con 128 GB. Otras GPU y motores (SGLang, TensorRT-LLM) no estan probados.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (diciembre de 2026) y `--quantization modelopt`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 55-57 tok/s en decodificacion de 500 tokens; tool calls con latencia media de 1,9 s; tiempo de carga aproximado de 130 s en GB10.
- Configuracion de servicio recomendada: `--max-model-len 65536 --max-num-seqs 4 --max-num-batched-tokens 4096`, KV cache FP8, chunked prefill, prefix caching y async scheduling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-NVFP4) | 56,8B totales | 65.536 | W4A16 NVFP4 + atencion FP8 | Apache 2.0 | Hugging Face, 78 descargas |
| Qwen 4 FP8 (release oficial de Qwen) | 56,8B totales | no disponible | FP8 | Apache 2.0 | Hugging Face |
| Repos NVFP4 W4A4 (RadixArk, local-inference-lab, cfkydev) | 56,8B totales | no disponible | W4A4 NVFP4, atencion FP8/MXFP8/BF16 | Apache 2.0 | Hugging Face |
| Repos NVFP4A16 con compressed-tensors (primitive-ai, philbert440, kadiraltan) | 56,8B totales | no disponible | W4A16 NVFP4, atencion BF16 | Apache 2.0 | Hugging Face |

La diferencia de este repo frente a las alternativas es la combinacion de W4A16 en expertos con atencion FP8 por tensor estatico, siguiendo la receta publicada por NVIDIA para Qwen3.6-35B-A3B-NVFP4. Frente al FP8 oficial, ofrece un archivo mas pequeno y mayor velocidad de decodificacion declarada, con una calidad comparable en las suites privadas del autor.

## Limitaciones y advertencias

- Solo probado en GB10 con vLLM; otros GPUs y motores (SGLang, TensorRT-LLM) no estan validados.
- Model Optimizer 0.48.0 soporta oficialmente transformers < 5.19; se ejecuto con 5.26.0 y emite un aviso de "no testeado".
- La calibracion uso solo texto de noticias (cnn_dailymail), por lo que otros dominios pueden perder algo mas de precision.
- El lm_head se mantiene en BF16 por una limitacion del cargador de Qwen4 en vLLM (diciembre de 2026); un lm_head de 4 bits no es cargable.
- Los resultados presentados son suites privadas pequenas, no benchmarks estandar; deben interpretarse como comprobacion de que la cuantizacion no degrada la calidad de forma apreciable.
- Se aplican todas las limitaciones y terminos de uso del modelo base.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible; aplican los del modelo base.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla de la del base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jimbojim2179/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/abisee/cnn_dailymail
- NVIDIA Model Optimizer: no disponible enlace directo en la informacion proporcionada
- vLLM: no disponible enlace directo en la informacion proporcionada
