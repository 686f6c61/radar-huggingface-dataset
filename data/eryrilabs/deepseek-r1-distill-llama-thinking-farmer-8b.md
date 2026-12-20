# EryriLabs/DeepSeek-R1-Distill-Llama-Thinking-Farmer-8B

## Resumen

DeepSeek-R1-Distill-Llama-Thinking-Farmer-8B es un modelo de lenguaje de 8.030.261.248 parametros (aproximadamente 8B) publicado por EryriLabs, un proyecto personal de investigacion y hobby de Dwain Barnes. Se trata de un merge de pesos creado con la herramienta mergekit mediante el metodo SLERP, combinando dos modelos base: CopyleftCultivars/llama-3.1-natural-farmer-16bit y deepseek-ai/DeepSeek-R1-Distill-Llama-8B.

El objetivo del merge es hibridar el comportamiento conversacional y el estilo "natural farmer" del primer modelo con las capacidades de razonamiento destiladas de DeepSeek-R1 del segundo, buscando un modelo de 8B con modo de pensamiento (etiquetas think) y un tono mas natural en conversacion. Al derivar de Llama 3.1 y de DeepSeek-R1-Distill-Llama-8B, hereda la arquitectura transformer decoder-only de Llama 3.1 con un contexto nominal de 128K tokens en el modelo original, aunque el merge no garantiza que esas capacidades se preserven intactas.

Es relevante ahora porque los merges de modelos destilados de R1 permiten obtener variantes especializadas de 8B ejecutables en hardware de consumo, sin necesidad de reentrenamiento. Sin embargo, se trata de un experimento de hobby con muy poca traccion (17 descargas, 0 likes) y sin documentacion tecnica detallada ni evaluaciones publicadas, por lo que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1, derivada de DeepSeek-R1-Distill-Llama-8B) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los modelos base Llama 3.1 soportan hasta 128K tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16; el repo ocupa 31,3 GB) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es un merge de pesos generado con mergekit aplicando el metodo SLERP (Spherical Linear Interpolation) sobre dos checkpoints. La configuracion YAML documentada en la model card especifica `merge_method: slerp`, `base_model: deepseek-ai/DeepSeek-R1-Distill-Llama-8B`, `dtype: bfloat16` y un parametro de interpolacion `t: [0, 0.5, 0.25]`, lo que implica una mezcla por capas con distintos grados de interpolacion esferica entre ambos modelos.

Los dos modelos fusionados son, por un lado, CopyleftCultivars/llama-3.1-natural-farmer-16bit, un fine-tune de Llama 3.1 orientado a conversacion con estilo "farmer", y por otro, deepseek-ai/DeepSeek-R1-Distill-Llama-8B, el modelo destilado de DeepSeek-R1 sobre Llama 3.1 8B, que incorpora capacidades de razonamiento paso a paso mediante etiquetas think. El merge busca combinar el comportamiento conversacional del primero con el razonamiento del segundo. No hay informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas propias: toda la capacidad proviene de los modelos base.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Razonamiento paso a paso potencialmente heredado de DeepSeek-R1-Distill-Llama-8B, con etiquetas think (no verificado en evaluaciones publicadas).
- Capacidad de codigo y matematicas heredada de los modelos base Llama 3.1 y R1-Distill, no verificada en este merge concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (los modelos base Llama 3.1 lo soportan, pero el merge no lo documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatible con text-generation-inference y endpoints_compatible segun los tags del Hub.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales con tono natural: el merge incorpora el estilo "natural farmer" de Llama 3.1, adecuado para experimentar con personalidades conversacionales en un modelo de 8B ejecutable en una sola GPU.
- Experimentacion academica con tecnicas de model merging: sirve como caso practico de SLERP con tres valores de t, util para investigar como se degradan o preservan capacidades de razonamiento al mezclar checkpoints.
- Razonamiento ligero en local: si el merge preserva las etiquetas think de R1-Distill-Llama-8B, puede usarse para tareas de razonamiento de un solo paso en entornos sin conexion y con VRAM limitada.
- Generacion de texto en pipelines de transformers: al estar en formato safetensors y ser compatible con text-generation-inference, se integra directamente en flujos existentes de despliegue de Hugging Face.
- Base para fine-tuning posterior: un checkpoint de 8B en bfloat16 es un punto de partida manejable para ajustes con LoRA en tareas especificas de dominio.
- Evaluacion comparativa de merges: util como referencia en estudios que comparen merges de modelos destilados frente a los checkpoints originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos (8B x 2 bytes), mas overhead de activaciones y KV cache; en la practica, entre 18 y 24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 4 bits (si se generan cuantizaciones GGUF/AWQ, no publicadas): alrededor de 5-6 GB de pesos.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto amplio; RTX 3090 (24 GB) tambien es viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB, con contexto reducido) y, tras cuantizacion a 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag text-generation-inference), endpoints de Hugging Face; llama.cpp, Ollama o vLLM requeririan conversion o cuantizacion no publicada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EryriLabs/DeepSeek-R1-Distill-Llama-Thinking-Farmer-8B | ~8B | No disponible | No disponible | Hub HF (17 descargas) | Merge SLERP de hobby, sin benchmarks |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | ~8B | 128K (Llama 3.1) | Licencia DeepSeek-R1 (MIT para el derivado Llama) | Hub HF, ampliamente usado | Modelo base con benchmarks publicados por DeepSeek |
| CopyleftCultivars/llama-3.1-natural-farmer-16bit | ~8B | 128K (Llama 3.1) | No disponible | Hub HF | Fine-tune conversacional de Llama 3.1 |
| Llama 3.1 8B Instruct | ~8B | 128K | Llama 3.1 Community License | Hub HF, ampliamente usado | Referencia general para 8B con tool calling |

## Limitaciones y advertencias

- Modelo de hobby sin evaluaciones publicadas: no hay benchmarks que verifiquen que el merge conserva el razonamiento de R1-Distill ni la calidad conversacional del modelo farmer.
- Riesgo de alucinacion: el autor advierte explicitamente que los modelos de lenguaje pueden producir salidas inexactas, sesgadas o impredecibles; no debe usarse para decisiones de alto riesgo.
- Licencia no disponible en el Hub: al derivar de Llama 3.1 y DeepSeek-R1-Distill-Llama-8B, es probable que apliquen las licencias de los modelos base (Llama 3.1 Community License y los terminos de DeepSeek), pero el autor no las documenta; verificar antes de cualquier uso comercial.
- Sin soporte ni garantias: el autor declina toda responsabilidad por inestabilidad, perdida de datos o danos derivados del uso.
- Contexto e idiomas no documentados: no hay confirmacion de que el merge preserve los 128K de contexto de Llama 3.1 ni el multilingue.
- Traccion minima (17 descargas, 0 likes): ausencia de comunidad que haya validado el comportamiento en produccion.
- El repo ocupa 31,3 GB, lo que sugiere pesos en bfloat16 sin cuantizaciones incluidas.
- No se recomienda para uso en produccion sin evaluacion propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/DeepSeek-R1-Distill-Llama-Thinking-Farmer-8B
- Modelo base 1: https://huggingface.co/CopyleftCultivars/llama-3.1-natural-farmer-16bit
- Modelo base 2: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- mergekit: https://github.com/cg123/mergekit
