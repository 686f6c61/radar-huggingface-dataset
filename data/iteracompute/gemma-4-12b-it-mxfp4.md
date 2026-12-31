# IteraCompute/gemma-4-12B-it-MXFP4

## Resumen

IteraCompute/gemma-4-12B-it-MXFP4 es una cuantizacion MXFP4 publicada por IteraCompute sobre el modelo multimodal google/gemma-4-12B-it, una arquitectura unificada de tipo any-to-any (texto, imagen y audio) implementada en `Gemma4UnifiedForConditionalGeneration` bajo licencia Apache 2.0. El trabajo reduce el peso en BF16 de 22,28 GiB a 7,37 GiB (un 66,9 % menos), lo que rebaja el objetivo minimo de despliegue de una GPU de 32 GB a una GPU de 12-16 GB.

La cuantizacion emplea el formato OCP MX v1.0 MXFP4 (tipo `E2M1`, grupo 32, escala compartida potencia de dos `E8M0`, esquema W4A16) mediante la libreria `compressed-tensors`, cuantizando 328 matrices lineales del decodificador (5,39 GiB empaquetados) y manteniendo en BF16 nativo 1,97 GiB correspondientes a vision_embedder, embed_vision, embed_audio, embed_tokens y todas las capas de normalizacion. La reconstruccion de pesos reporta una SQNR media de 18,901 dB sobre 1.005 tensores de salida.

Es relevante para quienes necesitan ejecutar un modelo multimodal de 12B con soporte en vLLM sobre aceleradores de distintos fabricantes (NVIDIA Blackwell, AMD ROCm, CPU) sin renunciar a la fidelidad de los encoders de vision, audio y tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificada (`Gemma4UnifiedForConditionalGeneration`, any-to-any) con decodificador cuantizado en MXFP4 |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; nombre del modelo indica 12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantizacion | OCP MXFP4 (`E2M1` + `E8M0`, grupo 32, W4A16) via `compressed-tensors`; capas de norma y embeddings multimodales en BF16 |
| Idiomas soportados | Inglaterra (en), chino (zh), multilingue |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (2 shards, 7,9 GB en repo; 7,37 GiB de pesos cuantizados) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de Gemma 4 unificada de Google, que integra en un unico conjunto de pesos encoders y proyecciones para texto, imagen y audio (`embed_vision`, `embed_audio`, `embed_tokens`, `vision_embedder`). El decodificador es un transformer autoregresivo cuyas matrices lineales se han cuantizado a MXFP4, formato de micro-escalado de Open Compute Project que asigna a cada grupo de 32 pesos una escala compartida de tipo `E8M0` (potencia de dos) y valores de 4 bits en formato `E2M1`.

El proceso de cuantizacion de IteraCompute se aplico sobre la revision fijada `43c9d014b231474fa7212dbb48a762566c2b255d` del modelo de Google y conserva en BF16 los modulos sensibles (embeddings de vision, audio y tokens, y todas las normas). Se reporta verificacion de divisibilidad por grupo 32, formas de escala E8M0, ausencia de NaN/Inf y sumas SHA256. La SQNR media medida es de 18,901 dB (minimo 17,38 dB, equivalente a un RMSE del 11,35 %) sobre 1.005 tensores. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni tecnicas de decodificacion especulativa en la model card proporcionada.

## Capacidades

- Generacion multimodal unificada any-to-any: procesa entrada texto, imagen y audio y produce respuestas de texto.
- Razonamiento y generacion de texto sobre contextos configurables (ejemplo de despliegue con 32.768 tokens).
- Comprension de imagen mediante los modulos de vision conservados en BF16.
- Comprension de audio mediante los modulos de audio conservados en BF16.
- Capacidades multilingues: ingles, chino y otros idiomas etiquetados como multilingues.
- Compatibilidad con pipelines de Hugging Face Transformers y despliegue en vLLM (tags `transformers`, `vllm`).
- Integracion con frameworks `compressed-tensors` para carga de pesos MXFP4.
- No se documentan en la model card capacidades concretas de tool calling, function calling, agentes o razonamiento multi-paso; no disponibles.

## Casos de uso

- Atencion al cliente multimodal: atender conversaciones en las que el usuario envia capturas de pantalla o audios, manteniendo la calidad de los encoders de vision y audio en BF16 gracias a la preservacion explicita en el proceso de cuantizacion.
- Analisis de documentos con imagen y texto: extraer informacion de fotografias o escaneos combinando la comprension visual con generacion de texto en ingles o chino, ejecutable en una GPU de 12-16 GB.
- Agentes de escritorio locales: Integrar el modelo en asistentes locales como IteraBot (referenciado por el autor) donde el espacio de VRAM es limitado y se requiere un modelo multimodal de 12B.
- Transcripcion y resumen de audio: procesar ficheros de audio para obtener notas o resumenes, aprovechando el modulo de audio preservado en BF16.
- Servicio de inferencia en vLLM sobre硬件 diverso: desplegar el modelo con `vllm serve` en NVIDIA Blackwell, AMD ROCm o aceleradores Open Compute gracias al formato MXFP4 estandarizado, reduciendo el coste por GPU respecto al modelo en BF16.
- Evaluacion y prototipado academico: investigadores que necesitan probar un modelo multimodal de 12B en una unica GPU consumer o de estacion de trabajo sin degradar gravemente la calidad (SQNR 18,9 dB) por la cuantizacion.
- Traduccion y asistencia multilingue: generar contenido en ingles-chino y otros idiomas a partir de entradas mixtas de texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una lista de resultados vacia. Tan solo se reporta la metrica de calidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Reconstruccion de pesos (SQNR media) | 18,901 dB |
| SQNR minimo | 17,38 dB |
| RMSE equivalente | 11,35 % |
| Tensores evaluados | 1.005 |
| Matrices lineales cuantizadas | 328 |
| Reduccion de huella | 66,9 % (22,28 GiB -> 7,37 GiB) |

## Requisitos de hardware

- VRAM estimada: pesos cuantizados de 7,37 GiB; con otros 1,97 GiB de modulos BF16 protegidos, un despliegue con 32.768 tokens de contexto necesita previsiblemente 12-16 GB de VRAM, tal como indica el autor.
- GPU recomendadas: NVIDIA Blackwell (soporte nativo de FP4 MX), GPUs AMD ROCm con soporte de escalado MXFP4, aceleradores Open Compute; en estaciones de trabajo cualquier GPU con >= 16 GB.
- Cabe en GPU consumer de 16 GB o superior; no cabe con holgura en GPUs de 8 GB.
- Opciones de despliegue: vLLM >= 0.8.5 con `compressed-tensors` y `transformers >= 4.51.0`; el repositorio indica la orden `vllm serve` con `--dtype bfloat16 --max-model-len 32768`. No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la documentacion.
- Nota de memoria: el tamanio del repositorio en Hugging Face es de 7,9 GB repartido en dos shards safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/gemma-4-12B-it-MXFP4 | 12B (no verificado) | OCP MXFP4 W4A16 + BF16 en encoders | 32.768 (ejemplo) | Apache 2.0 | 7,37 GiB, SQNR 18,9 dB |
| google/gemma-4-12B-it | 12B (no verificado) | BF16 | No disponible | Apache 2.0 | 22,28 GiB, referencia upstream |
| IteraCompute/gemma-4-12B-it-NVFP4 | 12B (no verificado) | NVFP4 | No disponible | Apache 2.0 | Variante NVFP4 del mismo autor, orientada a NVIDIA Blackwell |

No hay datos suficientes para comparar el rendimiento de los modelos alternativos; la informacion disponible solo describe el formato y la huella de memoria.

## Limitaciones y advertencias

- La cuantizacion introduce un error medido de SQNR 18,901 dB (RMSE 11,35 %); no se aportan evaluaciones de tareas completas que cuantifiquen el impacto en calidad frente al modelo original en BF16.
- No hay benchmarks publicados (MMLU, HumanEval, GSM8K ni equivalentes) en el repositorio, por lo que no puede confirmarse el impacto de la cuantizacion por tarea.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo en la model card.
- La longitud de contexto maxima estable con esta cuantizacion no esta documentada; el ejemplo de despliegue usa 32.768 tokens, pero no se garantiza dicho valor como limite oficial.
- Idiomas documentados limitados a ingles, chino y etiqueta generica multilingue; no hay evidencia de rendimiento en castellano.
- El modelo esta etiquetado como 8-bit en las etiquetas del repositorio, en contradiccion con el formato MXFP4 declarado (4 bits por peso); conviene verificar el runtime antes de dimensionar memoria.
- Requiere versiones concretas de `vllm`, `transformers` y `compressed-tensors`; no hay rutas de despliegue documentadas fuera de vLLM.
- Aunque la licencia Apache 2.0 permite uso comercial, se hereda del modelo base de Google; deben revisarse las condiciones del repositorio original para usos especificos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/gemma-4-12B-it-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante NVFP4: https://huggingface.co/IteraCompute/gemma-4-12B-it-NVFP4
- Coleccion de cuantizaciones IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Perfil en Hugging Face: https://huggingface.co/IteraCompute
- Plataforma web: https://iteracompute.com/ y catalogo de modelos https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/ y ficha en Microsoft Store https://apps.microsoft.com/detail/9MT45W3LQC6N
- Especificacion OCP MX v1.0: https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/58_colab_gemma_4_12b_it_nvfp4_mxfp4.ipynb
- Subprocesadores (informacion legal): https://platform.iteracompute.com/subprocessors/
