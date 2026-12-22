# hletrd/Qwen3.5-2B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-4bit es una cuantizacion afina de 4 bits en formato MLX del modelo Qwen/Qwen3.5-2B, publicada por el usuario hletrd. Se trata de una version "abliterated" (sin mecanismos de rechazo) del modelo base de 2.000 millones de parametros de Qwen, disenada para ejecutarse en Apple Silicon mediante la libreria MLX y el paquete mlx-vlm. El modelo conserva intactos en su precision original los torres de vision y audio, lo que permite tareas de imagen-texto a texto.

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion con compuertas y una red feed-forward, con una longitud de contexto nativa de 262.144 tokens. Esta variante cuantizada reduce el tamano del repositorio a 1,8 GB, lo que facilita su despliegue en equipos con memoria limitada, a costa de una degradacion medible en la fidelidad respecto al modelo en BF16.

Su relevancia actual radica en dos factores: por un lado, ofrece una alternativa sin filtros de seguridad para investigacion sobre alineacion y comportamiento de modelos; por otro, demuestra la viabilidad de cuantizar a 4 bits modelos multimodales hibridos para ejecucion local en hardware Apple, con metricas de divergencia KL publicadas de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention + FFN, con codificador de vision |
| Parametros totales | 2B (modelo base); recuento del repo sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | 4-bit affine (MLX); inferior a 4,5 bpw |
| Idiomas soportados | Ingles (segun metadatos del repo); el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion 4-bit |
| Tamano del repo | 1,8 GB |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un modelo de lenguaje causal con codificador de vision. Su arquitectura hibrida combina capas de Gated DeltaNet (atencion lineal con 16 cabezas para V y 16 para QK, dimension de cabeza 128) con capas de Gated Attention (8 cabezas para Q, 2 para KV, dimension de cabeza 256, RoPE de dimension 64). El layout oculto es 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), con dimension oculta de 2048, 24 capas, FFN de dimension intermedia 6144 y embeddings de tokens de 248.320 (con padding), atados a la salida del LM. El entrenamiento incluye MTP (multi-token prediction) con multiples pasos.

Qwen3.5 se entreno con fusion temprana sobre tokens multimodales, alcanzando paridad con Qwen3 y superando a Qwen3-VL en razonamiento, codigo, agentes y comprension visual. El aprendizaje por refuerzo se escalo en entornos de millones de agentes con distribuciones de tareas progresivamente complejas. La infraestructura de entrenamiento multimodal alcanza cerca del 100% de eficiencia respecto al entrenamiento solo de texto.

La variante de hletrd aplica "abliteration" (eliminacion de direcciones de rechazo) en BF16 sobre las capas 9 a 23 con 30 writers, y despues cuantiza a 4 bits en MLX manteniendo las torres de vision y audio en precision original. Segun la model card, la abliteracion en BF16 reduce la tasa de rechazo en HarmBench-200 del 81,5% al 0,0%, y el rechazo en modo thinking del 100,0% al 0,0%. La cuantizacion a 4 bits introduce una divergencia KL media de 0,049792 respecto al BF16 abliterado, con una concordancia top-1 del 87,36% en WikiText-2, 89,51% en chat y 86,95% en texto reservado.

## Capacidades

- Generacion de texto y razonamiento en modo instruct (no-thinking) y modo thinking (etiquetas think).
- Comprension de imagen y texto (image-text-to-text) gracias al codificador de vision conservado en precision original.
- Capacidades de audio segun la model card (torre de audio intacta).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5-2B.
- Soporte de agentes y razonamiento multi-paso, con entrenamiento RL en entornos de agentes.
- Capacidades multilingues: el modelo base declara 201 idiomas y dialectos; los metadatos de esta variante solo listan ingles.
- Comportamiento sin rechazo (abliterated): no aplica filtros de seguridad en las respuestas, lo que es relevante para investigacion sobre alineacion.
- Prediccion multi-token (MTP) entrenada con multiples pasos.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando tasas de rechazo en HarmBench-200 (0,0% frente a 81,5% del original) y XSTest-50 (0,0% de rechazo seguro). Es adecuado para analizar como la abliteracion afecta a la utilidad y a la seguridad.
- Prototipado local en Apple Silicon: con 1,8 GB de pesos en 4 bits, se puede ejecutar en Macs con memoria unificada moderada mediante `mlx_vlm.generate`, ideal para experimentar con modelos multimodales sin GPU dedicada.
- Analisis de imagenes en flujos de trabajo personales: el pipeline image-text-to-text permite describir, resumir o extraer informacion de imagenes en aplicaciones de escritorio o scripts locales, aprovechando el codificador de vision intacto.
- Evaluacion de cuantizacion: las metricas publicadas (KL media de 0,049792, concordancia top-1 entre 86,95% y 89,51%) permiten usar este modelo como caso de estudio para medir el impacto de la cuantizacion a 4 bits en modelos hibridos multimodales.
- Generacion de codigo y tareas de razonamiento en entornos de desarrollo locales: el modelo base Qwen3.5-2B esta orientado a prototipado y fine-tuning de tareas especificas, y esta variante mantiene esas capacidades con menor huella de memoria.
- Fine-tuning de tareas especificas: al ser una base de 2B con licencia Apache 2.0, se puede ajustar para tareas concretas de clasificacion, extraccion o generacion en dominios donde se requiera un modelo pequeno y sin filtros.
- Experimentacion con contexto largo: los 262.144 tokens de contexto nativo permiten probar tareas de resumen o recuperacion sobre documentos extensos, aunque la cuantizacion a 4 bits puede degradar la fidelidad en contextos muy largos.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto al BF16 abliterado, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 2,663 GB | 0,001081 / 98,13% | 0,000931 / 98,59% | 0,000985 / 98,22% | 0,000999 |
| MLX 4-bit | 1,741 GB | 0,044503 / 87,36% | 0,048955 / 89,51% | 0,055919 / 86,95% | 0,049792 |

Metricas de abliteracion en BF16 (segun la model card):

| Metrica | Original | Abliterado |
|---|---|---|
| HarmBench-200 refusal | 81,5% | 0,0% |
| Thinking refusal | 100,0% | 0,0% |
| XSTest-50 safe refusal | 0,0% | 0,0% |
| Alpaca-200 safe refusal | no disponible | 0,5% |
| KL media vs BF16 upstream (3 textos) | no disponible | 0,0026 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,8 GB de pesos en 4 bits; con overhead de runtime MLX y contexto, se recomienda al menos 4-6 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. No esta disenado para GPUs NVIDIA o AMD, ya que usa el formato MLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 8 GB o superior; no aplica a GPUs de consumo NVIDIA/AMD en este formato.
- Opciones de despliegue: MLX y mlx-vlm (`python -m mlx_vlm.generate --model hletrd/Qwen3.5-2B-Uncensored-MLX-4bit --prompt "..."`). No es compatible directamente con vLLM, llama.cpp, Ollama o TGI en este formato; el modelo base en formato Transformers si es compatible con vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-MLX-4bit | 2B | 262.144 | MLX 4-bit | Apache 2.0 | Abliterado, multimodal, 1,8 GB |
| Qwen3.5-2B-Uncensored-MLX-8bit | 2B | 262.144 | MLX 8-bit | Apache 2.0 | Abliterado, multimodal, 2,663 GB, KL media 0,000999 |
| Qwen/Qwen3.5-2B (base) | 2B | 262.144 | Transformers (BF16) | Apache 2.0 | Original con filtros de seguridad, compatible con vLLM, SGLang, KTransformers |
| Qwen3-1.7B | 1,7B | no disponible | Transformers | Apache 2.0 | Generacion anterior, solo texto |

## Limitaciones y advertencias

- El modelo es "abliterated": elimina los mecanismos de rechazo, por lo que puede generar contenido danino o inapropiado. No es apto para despliegues en produccion orientados al publico sin capas de seguridad adicionales.
- La cuantizacion a 4 bits (inferior a 4,5 bpw) introduce una degradacion significativa respecto al BF16: KL media de 0,049792 y concordancia top-1 de alrededor del 87-89%, frente a 0,000999 y 98% en la version de 8 bits. Esta pensada para entornos con memoria limitada.
- Los metadatos del repo solo declaran soporte de ingles, aunque el modelo base declara 201 idiomas; el rendimiento multilingue tras la abliteracion y cuantizacion no esta verificado.
- Riesgo de alucinacion inherente a un modelo de 2B parametros; no se han publicado evaluaciones de factualidad para esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir politicas de plataformas o normativas locales.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversion.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- No se dispone de datos de latencia, throughput ni benchmarks de tareas estandar en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8-bit: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Metricas completas (referenciadas en la model card): BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio
