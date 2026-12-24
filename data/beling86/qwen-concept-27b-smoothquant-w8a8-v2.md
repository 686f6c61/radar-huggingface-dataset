# Beling86/Qwen-Concept-27B-SmoothQuant-W8A8-v2

## Resumen

Qwen-Concept-27B-SmoothQuant-W8A8-v2 es una cuantizacion de precision mixta W8A8 INT8 del modelo inclusionAI/Qwen-Concept-27B, publicada por el usuario Beling86. No es un modelo entrenado desde cero, sino un checkpoint derivado que aplica SmoothQuant combinado con GPTQ con conciencia de activaciones para reducir el peso en disco a unos 28 GB manteniendo la fidelidad de los logits respecto al modelo BF16 de referencia.

El modelo base emplea una arquitectura hibrida de atencion lineal y atencion completa, e incluye una cabeza de prediccion multi-token (Multi-Token Prediction, MTP) que puede usarse como decodificacion especulativa nativa en vLLM. Esta orientado a generacion de texto conversacional y su interes practico radica en que permite servir un modelo de escala 27B en una unica GPU de 32 o 48 GB (Ampere, Ada u Hopper) con vLLM o SGLang, sin recurrir a cuantizacion de 4 bits.

La distribucion se publica en formato compressed-tensors, compatible con los motores de inferencia modernos, bajo licencia Apache-2.0. El recuento de parametros y la longitud de contexto del modelo base no aparecen verificados en la informacion disponible, por lo que se marcan como no disponibles salvo donde la model card proporciona datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion lineal (GDN) y atencion completa, con cabeza MTP (Multi-Token Prediction) |
| Parametros totales | no disponible (no verificado; el nombre del repo indica 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --max-model-len 32768 |
| Tipos de cuantizacion | W8A8 INT8 simetrico per-channel con activaciones dinamicas INT8 per-token; W8A16 INT8 con activaciones BF16; capas residuales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors; incluye model-mtp.safetensors) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion de precision mixta sobre el modelo base, no un entrenamiento nuevo. La arquitectura base es un transformer hibrido que combina capas de atencion lineal (con proyecciones `linear_attn.in_proj_qkv`, `linear_attn.in_proj_z`, `linear_attn.out_proj` y convoluciones `conv1d`) con capas de atencion completa. Ademas incorpora una cabeza de Multi-Token Prediction (`mtp.fc`, `mtp.layers.0`) empaquetada en un safetensors propio (`model-mtp.safetensors`).

La cuantizacion se genero con Neural Magic `llm-compressor` en formato `compressed-tensors`. El reparto de precision es el siguiente: 288 modulos W8A8 (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `linear_attn.in_proj_qkv`, `linear_attn.in_proj_z`) usan INT8 simetrico per-channel con activaciones dinamicas INT8 por token; 112 modulos W8A16 (`mlp.down_proj`, `linear_attn.out_proj`) usan INT8 simetrico per-channel con activaciones BF16; y `embed_tokens`, `lm_head`, LayerNorms, `conv1d` y sesgos GDN permanecen en BF16.

La fidelidad se midio sobre 24 ventanas de 512 tokens (12264 posiciones) frente a los logits de referencia del BF16 sin cuantizar, con un vocabulario de 248320 entradas: acuerdo top-1 del 97,10%, KLD medio de 0,00726 (mediana 0,00422, P99 0,0421), perplejidad 26,635 en BF16 frente a 26,614 tras cuantizar, P99.9 de KLD limitado a 0,1491 y deriva maxima de logits de 0,7987.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Atencion hibrida con capas de atencion lineal que reducen el coste de memoria del KV cache frente a un transformer de atencion completa.
- Decodificacion especulativa nativa mediante la cabeza MTP, configurable con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'` en vLLM.
- Ejecucion nativa en vLLM (>= 0,28) y SGLang; el repositorio incluye los tags `vllm`, `sglang` y `endpoints_compatible`.
- Compatible con cuantizacion de activaciones dinamicas por token, lo que simplifica el despliegue en produccion sin calibracion por lote.
- Capacidades de codigo, razonamiento, matematicas, tool calling o vision: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Servicio de chat conversacional en una unica GPU: con unos 28 GB de pesos en disco, el modelo cabe en una A100 40/80 GB, RTX 6000 Ada 48 GB o RTX 5090 32 GB, lo que permite desplegar una conversacion de escala 27B sin tensor parallelism y con un ejemplo de contexto de 32k en vLLM.
- Atendimiento con contexto largo en vLLM o SGLang: el ejemplo oficial fija `--max-model-len 32768`, adecuado para conversaciones multi-turno o resumen de documentos extensos siempre que la longitud real del modelo base lo permita (no verificada en la informacion disponible).
- Despliegue en clúster de dos GPU de 24 GB: la model card indica `--tensor-parallel-size 2` para repartir el modelo en dos GPU consumer o workstation, lo que reduce el coste de la infraestructura frente a una GPU de 48 GB.
- Generacion acelerada con MTP: activar la cabeza de Multi-Token Prediction como decodificacion especulativa puede mejorar el throughput en tareas de generacion larga, con coste adicional de memoria por la cabeza `model-mtp.safetensors`.
- Migracion de un pipeline existente en BF16: el modelo conserva la API de transformers y el formato compressed-tensors, por lo que puede sustituir al checkpoint base sin cambiar el codigo de inferencia, solo el identificador del modelo.
- Evaluacion comparativa de cuantizacion: el checkpoint incluye metricas de fidelidad (KLD, acuerdo top-1, PPL) frente a BF16, utiles como referencia en estudios de cuantizacion W8A8 en modelos de atencion hibrida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Metrica | BF16 | W8A8 INT8 |
|---|---|---|
| Perplejidad | 26,635 | 26,614 |
| KLD medio | referencia | 0,00726 |
| KLD mediana | referencia | 0,00422 |
| KLD P99 | referencia | 0,0421 |
| KLD P99.9 (limitado) | referencia | 0,1491 |
| Acuerdo top-1 siguiente token | 100% | 97,10% |
| Deriva maxima de logits | 0 | 0,7987 |

Medicion realizada sobre 24 ventanas de 512 tokens (12264 posiciones), vocabulario de 248320 entradas.

## Requisitos de hardware

- Peso en disco: aproximadamente 28 GB de pesos; tamano total del repositorio de 29,9 GB.
- VRAM estimada: una GPU de 32 GB o 48 GB cubre los pesos; con cache KV y margen de trabajo se recomienda GPU de 40/48 GB para contexto largo. Con `--gpu-memory-utilization 0.92` en vLLM el modelo debe caber en ese presupuesto.
- GPU recomendadas segun la model card: Ampere (RTX 3090, A10, A100), Ada (RTX 4090, L40S, RTX 6000 Ada) y Hopper (H100, H200). Para 32/48 GB cita RTX 5090 32 GB, RTX 6000 Ada 48 GB, A100 40/80 GB y CMP 170HX 64 GB.
- Configuracion de dos GPU de 24 GB con `--tensor-parallel-size 2`.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB; en RTX 4090 de 24 GB no cabe entera en una sola tarjeta, requiere tensor parallelism de 2 o mayor espacio de memoria.
- Motores de despliegue: vLLM (>= 0,28), SGLang. No se menciona soporte de llama.cpp ni de Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles; unicamente hay la recomendacion de usar decodificacion especulativa con MTP (`num_speculative_tokens: 2`) para mejorar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Concept-27B-SmoothQuant-W8A8-v2 | no disponible (nombre indica 27B) | no disponible (ejemplo a 32768) | safetensors compressed-tensors W8A8 | Apache-2.0 | Hugging Face, vLLM y SGLang |
| inclusionAI/Qwen-Concept-27B | no disponible | no disponible | safetensors BF16 | no disponible en la informacion proporcionada | Hugging Face |
| ConceptCountry/qwen-concept-27b | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: conserva los sesgos y limitaciones del modelo base inclusionAI/Qwen-Concept-27B, que no se documentan en la información disponible.
- Riesgo de alucinacion: no evaluado en la model card; la cuantizacion reduce el acuerdo top-1 al 97,10%, por lo que existe una pequeña degradacion frente a BF16.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM; las cifras de peso y VRAM provienen de la model card del autor.
- La longitud de contexto real del modelo base no se indica; los 32768 tokens del ejemplo de `vllm serve` son una configuracion de despliegue, no necesariamente el maximo soportado.
- Idiomas soportados: no disponible; no hay garantia documentada de comportamiento multilingue.
- Uso comercial permitido por la licencia Apache-2.0 del modelo; sin embargo, los terminos del modelo base y del dataset usado por el autor deben verificarse antes de produccion.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo remoto del repositorio.
- Las metricas de fidelidad se obtuvieron en un conjunto limitado (24 ventanas de 512 tokens) y no cubren necesariamente todos los dominios de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Qwen-Concept-27B-SmoothQuant-W8A8-v2
- Modelo base: https://huggingface.co/inclusionAI/Qwen-Concept-27B
- Repositorio alternativo citado en la model card: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Formato compressed-tensors: https://huggingface.co/docs/transformers/main_classes/quantization
- No se encontraron otros enlaces (papers, blogs, demos) en la informacion proporcionada.
