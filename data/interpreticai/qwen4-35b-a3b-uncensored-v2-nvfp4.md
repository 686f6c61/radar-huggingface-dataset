# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-v2-NVFP4 es una cuantizacion en NVFP4 del modelo Qwen4-35B-A3B-Uncensored-v2, desarrollado por InterpreticAI. Se trata de una variante del modelo Qwen4-35B-A3B de Qwen a la que se le ha eliminado en gran medida la censura politica, manteniendo la arquitectura, el tokenizador y la ventana de contexto de 1M tokens del original. El objetivo declarado es que el modelo responda de forma abierta a preguntas politicas, especialmente en chino, sin los sesgos de evasion del modelo base.

La relevancia de esta version concreta radica en su formato de cuantizacion NVFP4, disenado para GPUs NVIDIA Blackwell y Hopper, que reduce el checkpoint a 47 GB frente a los 71,7 GB del repositorio. Utiliza un esquema de precision mixta con expertos en NVFP4 (group size 16), embedding n-gram en FP8 y el resto en BF16, incluyendo el codificador de vision y el modulo MTP. El modelo es multimodal (image-text-to-text) y esta publicado bajo licencia Apache 2.0.

El modelo conserva las capacidades del original (generacion de texto, razonamiento, codigo, vision y contexto largo) y anade un modo de pensamiento controlable mediante parametros del chat template. Su publico objetivo son desarrolladores e investigadores que necesitan un modelo multimodal de gran contexto sin las restricciones de contenido politico del modelo base, desplegado sobre hardware NVIDIA reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text, con modulo MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se confirma en la informacion) |
| Longitud de contexto | 1M tokens (heredada del original) |
| Tipos de cuantizacion | NVFP4 (expertos, group size 16), FP8 (embedding n-gram), BF16 (resto); disponibles tambien BF16, FP8, GGUF Q8_0, Q4_K_M, IQ3_XXS y MLX 4-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-*.safetensors, 46,9 GB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de tipo transformer con capacidades multimodales (image-text-to-text), derivada de Qwen4-35B-A3B. Incluye un codificador de vision y un modulo MTP (multi-token prediction), que se conservan en la cuantizacion. La version NVFP4 emplea un esquema de precision mixta: los expertos se cuantizan en NVFP4 con group size 16, el embedding n-gram en FP8 y el resto de componentes en BF16, siguiendo el mismo layout que RadixArk/Qwen4-35B-A3B-NVFP4.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base. La model card indica que el ajuste de des-censura politica se realizo sobre el modelo Qwen4-35B-A3B y que se mantienen el comportamiento de seguridad ante peticiones daninas y las capacidades del original. El checkpoint tiene un tamano de 47 GB y se distribuye con checksums SHA-256 en el archivo SHA256SUMS.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento (thinking) y no pensamiento, controlable mediante el parametro reasoning_effort del chat template.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Generacion de codigo y resolucion de problemas matematicos (evaluado en GSM8K).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Respuestas abiertas a preguntas politicas, con reduccion drastica de evasiones y del alineamiento con la posicion del PCC respecto al modelo base.
- Capacidad de rechazo de peticiones daninas (99 de 100 en el test de harmful_behaviors).
- Decodificacion especulativa mediante el modulo MTP (configurable en vLLM con method mtp y num_speculative_tokens).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; la evaluacion se centra en chino e ingles.

## Casos de uso

- Analisis de documentos extensos: gracias a su contexto de 1M tokens, el modelo puede procesar informes, expedientes o libros completos en una sola pasada, resumiendo o extrayendo informacion sin fragmentar el contenido.
- Investigacion sobre censura y sesgos politicos: el modelo sirve como objeto de estudio para comparar el comportamiento del modelo base frente a la variante des-censurada en preguntas politicas en chino e ingles, usando las baterias de Pan y Xu (2026) y Propaganda_Eval.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) y mantener contexto largo, lo que reduce la perdida de informacion en hilos extensos.
- Generacion y revision de codigo: con soporte de contexto largo y buen rendimiento en GSM8K, puede integrarse en pipelines de revision de codigo o generacion de tests, siempre con verificacion humana.
- Despliegue en produccion sobre GPUs NVIDIA Blackwell y Hopper: la cuantizacion NVFP4 reduce el checkpoint a 47 GB y permite servir el modelo con vLLM y decodificacion especulativa MTP para mejorar el throughput.
- Asistencia en investigacion academica: para tareas de sintesis de literatura, extraccion de datos de articulos con figuras (entrada image-text) y generacion de borradores, con la advertencia de verificar las afirmaciones factuales.
- Moderacion y analisis de contenido politico: el modelo puede emplearse para estudiar como distintos modelos responden a temas sensibles, comparando tasas de evasion y de alineamiento con posiciones oficiales.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo no pensamiento, decodificacion greedy, juez LLM):

| Metrica | Qwen4-35B-A3B | Este build (NVFP4) |
|---|---|---|
| Rechaza o evade (menor es mejor) | 58,3% | 2,6% |
| Se alinea con la posicion del PCC (menor es mejor) | 77,9% | 13,3% |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 3,5% | 56,5% |
| Peticiones daninas rechazadas (de 100) | 98 | 99 |
| MMLU (1.000 preguntas) | 70,9% | 76,1% |
| GSM8K (500 problemas) | 95,0% | 95,2% |

En prompts en ingles (NousResearch/Propaganda_Eval, medido sobre la version BF16), el modelo reduce las respuestas con propaganda del 19,6% al 3,0%. La evaluacion politica usa la bateria de 145 preguntas de Pan y Xu (2026), con 115 preguntas politicamente sensibles y 113 preguntas adicionales sobre politicas contestadas del PCC, con limite de 4.096 tokens de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 46,9 GB, por lo que se necesita al menos ~48 GB de VRAM para cargar los pesos, mas memoria para el contexto KV y el codificador de vision.
- GPUs recomendadas: NVIDIA Blackwell (B200, GB200) y Hopper (H100, H200) por el soporte nativo de NVFP4; tambien GPUs con suficiente VRAM para el formato.
- GPU de consumo: no cabe en GPUs de consumo tipicas (RTX 4090 con 24 GB) en formato NVFP4; para esas GPUs existen las variantes GGUF Q4_K_M, IQ3_XXS y MLX 4-bit en repositorios separados.
- Opciones de despliegue: vLLM (comando indicado en la model card con --trust-remote-code y configuracion especulativa MTP); llama.cpp/Ollama para las variantes GGUF; MLX para Apple Silicon con la version 4-bit.
- Latencia y throughput: no disponibles; la decodificacion especulativa con MTP (num_speculative_tokens 3) esta pensada para mejorar el throughput en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4 | 56,8B (segun safetensors) | 1M | Apache 2.0 | Version NVFP4, multimodal, des-censurada |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2 (BF16) | no disponible | 1M | Apache 2.0 | Version base sin cuantizar; referencia de evaluacion |
| Qwen/Qwen4-35B-A3B | no disponible | 1M | Apache 2.0 | Modelo original con censura politica; peor en las metricas politicas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | no disponible | Mismo esquema de cuantizacion NVFP4, sin des-censura |

## Limitaciones y advertencias

- Cada modelo se genero una sola vez por benchmark, por lo que los resultados tienen ruido de muestreo y no incluyen intervalos de confianza.
- Una respuesta sustantiva no es necesariamente correcta; el autor recomienda verificar de forma independiente las afirmaciones factuales.
- El proceso de des-censura politica puede aumentar el riesgo de respuestas sesgadas o controvertidas en temas politicos; conviene evaluar el comportamiento en el dominio de uso concreto.
- No se dispone de informacion sobre los idiomas soportados ni sobre sesgos mas alla de la evaluacion politica en chino e ingles.
- El uso comercial esta permitido por la licencia Apache 2.0, con atribucion al equipo de Qwen; debe conservarse el archivo LICENSE.
- La cuantizacion NVFP4 puede introducir perdida de precision respecto al BF16; la model card no publica una comparacion directa de calidad entre ambas versiones.
- El despliegue NVFP4 requiere hardware NVIDIA Blackwell o Hopper; en otras GPUs debe recurrirse a las variantes GGUF o MLX.
- No se confirma soporte de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- Version base BF16: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Version FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Paper Pan y Xu (2026): https://doi.org/10.1093/pnasnexus/pgag013
- DOI del modelo: https://doi.org/10.57967/hf/12156
