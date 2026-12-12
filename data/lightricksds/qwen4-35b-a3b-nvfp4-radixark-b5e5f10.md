# LightricksDS/Qwen4-35B-A3B-NVFP4-RadixArk-b5e5f10

## Resumen

Qwen4-35B-A3B-NVFP4-RadixArk-b5e5f10 es una versión cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, producida por RadixArk (publicada en Hugging Face bajo la cuenta LightricksDS) mediante NVIDIA Model Optimizer. Se trata de un transformer de mezcla de expertos dispersa (MoE) con atención híbrida y capacidad nativa de imagen, texto y vídeo, cuantizado a NVFP4 en los expertos enrutados para reducir el peso del checkpoint de 113,6 GB a 46,9 GB. El modelo resuelve el problema de desplegar un MoE multimodal de gran contexto en hardware Blackwell con un coste de memoria mucho menor, manteniendo la precisión del modelo base en la mayoría de componentes.

El modelo base declara 35B parámetros totales con aproximadamente 3B activados por token, más 20B de embedding n-gram (PLE) y 2B de la capa MTP. El checkpoint cuantizado suma 56.823.261.843 parámetros en safetensors, incluyendo el embedding PLE y la capa MTP. Su contexto nativo alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto largo para flujos agénticos, código y razonamiento multi-paso.

La relevancia actual radica en que es un checkpoint listo para producción en SGLang sobre NVIDIA Blackwell (validado en GB300), con decodificación especulativa NEXTN funcional gracias a que la capa MTP se conserva en BF16. La licencia Apache 2.0 facilita su uso comercial, aunque las capacidades y limitaciones heredan las del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE dispersa y atención híbrida (30 capas Gated DeltaNet de atención lineal + 10 capas Qwen Sparse Attention de atención completa), multimodal nativa (Qwen4MoeForConditionalGeneration) |
| Parametros totales | 56.823.261.843 (safetensors); el modelo base declara 35B totales + 20B de embedding PLE + 2B de MTP |
| Parametros activos | ~3B por token (MoE con 256 expertos enrutados, top-8, más 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | NVFP4 W4A4 (grupo 16) en expertos enrutados; FP8-E4M3 en embedding PLE; resto en BF16 nativo; KV cache sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea 40 capas de lenguaje organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) + 1 × (Qwen Sparse Attention → MoE), es decir, 30 capas de atención lineal GDN y 10 de atención completa QSA. Cada capa MoE contiene 256 expertos enrutados con top-8 más un experto compartido. Incorpora hyper-conexiones de residuo con compuerta de 4 flujos (rango de cuello de botella 256), un embedding n-gram PLE de 128 shards con 10 millones de bigramas y trigramas en la capa 2, un codificador de visión de 27 bloques y una capa MTP/NextN nativa. Esta combinación híbrida de atención lineal y dispersa permite manejar contextos de hasta 1.048.576 tokens con un coste de atención reducido en la mayoría de capas.

La cuantización la realizó RadixArk con NVIDIA Model Optimizer v0.48.0 (commit 56e8d564db99ef02b7a8caf672c13e026a59ee4b). Se aplicó NVFP4 W4A4 con grupo 16 a los 30.720 tensores lineales de expertos enrutados de las 40 capas MoE, con escalas de bloque FP8-E4M3 y escalas de activación estáticas por tensor. El embedding PLE se cuantizó a FP8-E4M3 con escala escalar. Se mantuvieron en BF16 nativo, byte a byte, todos los componentes de atención (GDN y QSA, incluido el indexer), hyper-conexiones, expertos compartidos, routers, normas, embeddings de tokens, lm_head, codificador de visión y los 31 tensores MTP/NextN (1.258 tensores sin cambios). La calibración usó 512 muestras empaquetadas con relleno cero a longitud 2.048 del dataset nvidia/Nemotron-Post-Training-Dataset-v3, con calibración local_hessian y propagación de activaciones QDQ por capas. RadixArk no entrenó ni ajustó el checkpoint; los datos de entrenamiento se heredan del modelo original de Qwen.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think), con parámetros de muestreo recomendados de temperature=1.0, top_p=0.95, top_k=20 y min_p=0.0.
- Comprensión de imagen y vídeo además de texto, con salida únicamente textual (pipeline image-text-to-text).
- Generación de código y uso en flujos de terminal, evaluado en Terminal-Bench 2.1.
- Razonamiento matemático, evaluado en GSM8K y AIME 2025.
- Soporte de tool calling y function calling, con parser qwen4 integrado en SGLang.
- Flujos agénticos y razonamiento multi-paso sobre contexto largo de hasta 1.048.576 tokens.
- Decodificación especulativa NEXTN funcional gracias a la capa MTP conservada en BF16.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens) y admite entradas de imagen, lo que permite adjuntar capturas o documentos en la conversación sin perder el hilo.
- Generación de código en producción: soporta tool calling con parser qwen4 y puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten razonar sobre repositorios extensos dentro de la ventana de contexto.
- Agentes autónomos de terminal: evaluado en Terminal-Bench 2.1, es adecuado para tareas de ejecución de comandos y resolución de incidencias en entornos de línea de comandos con razonamiento multi-paso.
- Análisis de documentos largos con imágenes: al aceptar texto, imagen y vídeo, puede resumir informes extensos, extraer datos de gráficos o revisar material audiovisual en una sola pasada.
- Razonamiento matemático y financiero: sus resultados en GSM8K y AIME 2025 lo hacen útil para asistentes de cálculo, verificación de operaciones y tutoría automatizada.
- Despliegue de bajo coste en Blackwell: la cuantización NVFP4 reduce el checkpoint a 46,9 GB, lo que permite servir el modelo en 2 GPU GB300 con TP=2 y decodificación especulativa, abaratando el coste por token frente al BF16.
- Investigación en cuantización: sirve como referencia reproducible de la receta experts-only NVFP4 W4A4 + FP8 PLE de NVIDIA Model Optimizer para estudiar el impacto de la cuantización en MoE multimodales.

## Benchmarks y rendimiento

Los resultados publicados se obtuvieron con este checkpoint NVFP4 en 2 GPU NVIDIA GB300 usando SGLang (TP=2, NEXTN 3/1/4). La model card solo muestra la puntuación NVFP4 de GSM8K (protocolo de 200 ejemplos) y la referencia BF16 queda truncada en la información disponible.

| Benchmark | Protocolo | NVFP4 | Referencia BF16 |
|---|---|---:|---:|
| GSM8K | 200 ejemplos | no disponible (dato truncado en la model card) | no disponible |
| AIME 2025 | no disponible | no disponible | no disponible |
| Terminal-Bench 2.1 | no disponible | no disponible | no disponible |

No se han publicado en la información disponible los valores numéricos completos de los benchmarks; la model card los menciona como evaluados pero el extracto no incluye las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 46,9 GB en NVFP4, por lo que se necesita al menos esa cantidad de memoria para los pesos, más overhead de activaciones y KV cache (no cuantizado).
- GPU recomendadas: NVIDIA Blackwell, validado en GB300; la configuración de referencia usa 2 GPU con tensor parallel 2.
- Compatibilidad con GPU de consumo: no disponible; la model card solo declara compatibilidad con microarquitectura NVIDIA Blackwell y no menciona GPU consumer.
- Opciones de despliegue: SGLang es el único motor soportado según la model card, con flags específicos (qsa-indexer-dtype fp8_e4m3, linear-attn-prefill-backend flashinfer, mamba-ssm-dtype bfloat16, speculative-algorithm NEXTN).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-RadixArk (este) | 56,8B en safetensors (35B base + PLE + MTP) | 1.048.576 | Apache 2.0 | Hugging Face, SGLang en Blackwell | Cuantizado NVFP4, 46,9 GB |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face | Modelo base sin cuantizar, 113,6 GB |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un derivado cuantizado, no un modelo entrenado por RadixArk; las capacidades, sesgos y limitaciones heredan las del Qwen4-35B-A3B original, cuya model card debe consultarse.
- La cuantización NVFP4 en expertos enrutados puede introducir degradación de precisión respecto al BF16; la model card no publica la comparación completa de benchmarks para cuantificarla.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado por la cuantización.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- Restricción de hardware: solo declarado para NVIDIA Blackwell (GB300) y Linux; no hay soporte documentado para otras arquitecturas o GPU consumer.
- Motor de inferencia limitado a SGLang según la model card; no se mencionan llama.cpp, Ollama, vLLM ni TGI.
- El KV cache no está cuantizado, por lo que el consumo de memoria en contextos de 1M tokens puede ser elevado pese al ahorro en pesos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de los datos de calibración (Nemotron-Post-Training-Dataset-v3) para producción.
- El checkpoint se publicó con 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/LightricksDS/Qwen4-35B-A3B-NVFP4-RadixArk-b5e5f10
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base sincronizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v3
- Checkpoint original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
