# IteraCompute/ERNIE-4.5-21B-A3B-Thinking-NVFP4

## Resumen

ERNIE-4.5-21B-A3B-Thinking-NVFP4 es una cuantización de precisión mixta en formato NVFP4 (W4A16) del modelo baidu/ERNIE-4.5-21B-A3B-Thinking, publicada por IteraCompute. El modelo base es un transformer MoE disperso de 28 capas con 21.000 millones de parámetros totales y 3.000 millones activos, con 64 expertos enrutados y 2 expertos compartidos por capa MoE, especializado en razonamiento de cadena de pensamiento profunda.

La cuantización reduce el checkpoint de 40,66 GiB en BF16 a 13,25 GiB (-67,4 %), lo que permite desplegar el modelo en una única GPU de 16-24 GB como RTX 5090, RTX 4090 o L4. IteraCompute preserva en BF16 nativo todas las capas de self-attention, los expertos compartidos, los embeddings, el lm_head y las RMSNorms, y mantiene en FP32 los routers MoE (mlp.gate) y el sesgo de corrección de expertos, con una SQNR media de 20,441 dB en las proyecciones cuantizadas.

Es relevante porque demuestra que un modelo de razonamiento MoE de 21B puede ejecutarse en hardware de consumo con pérdida de fidelidad mínima, abriendo la puerta a despliegues locales de razonamiento avanzado sin depender de GPUs de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Ernie4_5_MoeForCausalLM), 28 capas, 64 expertos enrutados + 2 compartidos por capa MoE |
| Parámetros totales | 21B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 E2M1 (group_size=16) con escalas FP8-E4M3 por bloque y weight_global_scale FP32; W4A16; módulos sensibles en BF16/FP32 nativo |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 15.866 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso de 28 capas con 21B parámetros totales y 3B activos por token, con 64 expertos enrutados y 2 expertos compartidos en cada capa MoE. Está especializado en razonamiento de cadena de pensamiento (thinking), con etiquetas think en su formato de salida. Los routers MoE (mlp.gate) y el sesgo de corrección e_score_correction_bias operan en FP32 para selección exacta de expertos.

La cuantización NVFP4 de IteraCompute cuantiza 5.187 proyecciones elegibles (10,73 GiB) y conserva 2,52 GiB en módulos nativos BF16/FP32: todas las capas self_attn, los shared_experts, los 103K embed_tokens, el lm_head y todas las RMSNorms. El proceso se realizó mediante cuantización streaming reproducible desde el commit 4341bb42644d5422859509fa25d41544c57181f8, con validación estructural y SHA256SUMS. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento profundo (thinking) mediante etiquetas think.
- Razonamiento multi-paso y cadena de pensamiento para problemas complejos.
- Generación de código y matemáticas (capacidades inferidas del modelo base; sin datos de benchmarks disponibles).
- Soporte multilingüe, con énfasis en inglés y chino.
- Conversación multi-turno (pipeline conversational).
- Capacidad de tool calling / function calling: no disponible en la información proporcionada.
- Capacidad de agentes: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático local: el modelo puede resolver problemas de varios pasos en una RTX 4090 o RTX 5090 gracias a sus 3B parámetros activos y su modo thinking, con latencia reducida al activar solo una fracción de los expertos.
- Asistente de código en estación de trabajo: integrado vía vLLM en un equipo con GPU de 24 GB, el modelo puede generar y revisar código con razonamiento paso a paso, manteniendo el contexto de la conversación en formato multilingüe (en/zh).
- Atención al cliente en inglés y chino: el modelo gestiona conversaciones multi-turno en ambos idiomas con un checkpoint de 13,25 GiB desplegable en una L4, reduciendo costes de infraestructura frente a la versión BF16 de 40,66 GiB.
- Evaluación de modelos de razonamiento en investigación: al ser Apache-2.0 y con artefactos verificables (SHA256SUMS, quantization-run.json), permite reproducir experimentos de cuantización y comparar NVFP4 frente a MXFP4 o BF16.
- Despliegue en edge o servidores de baja capacidad: con 13,25 GiB de pesos, cabe en GPUs de 16 GB como la RTX 4090 o L4, habilitando inferencia de razonamiento en entornos con restricciones de memoria.
- Pipeline de generación de documentación técnica: el modelo puede redactar explicaciones razonadas en inglés o chino, aprovechando el modo thinking para estructurar respuestas largas y coherentes.
- Prototipado de agentes con vLLM: la librería vLLM soporta el formato compressed-tensors NVFP4, facilitando el despliegue con batching continuo para cargas de trabajo conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento proporcionada es la fidelidad de cuantización: SQNR media de 20,441 dB (mínima 20,42 dB) y RMSE aproximado del 9,51 % en las proyecciones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,25 GiB de pesos en NVFP4; con overhead de KV cache y activaciones, se recomienda una GPU de 16-24 GB.
- GPU recomendadas: RTX 5090, RTX 4090, L4 (16-24 GB); el modelo base BF16 requiere 48 GB (L40S) o 80 GB (A100).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 5090 (32 GB); también en L4 (24 GB) para servidores.
- Opciones de despliegue: vLLM (librería declarada, soporte compressed-tensors NVFP4); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota: NVFP4 requiere hardware NVIDIA Blackwell (RTX 5090, PRO 6000, B200) para máximo rendimiento; en Hopper/Ampere se recomienda la variante MXFP4 hermana.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baidu/ERNIE-4.5-21B-A3B-Thinking (BF16) | 21B total / 3B activos | no disponible | BF16, 40,66 GiB | Apache-2.0 | Hugging Face |
| IteraCompute/ERNIE-4.5-21B-A3B-Thinking-NVFP4 (este) | 21B total / 3B activos | no disponible | NVFP4 W4A16, 13,25 GiB, SQNR 20,441 dB | Apache-2.0 | Hugging Face |
| IteraCompute/ERNIE-4.5-21B-A3B-Thinking-MXFP4 | 21B total / 3B activos | no disponible | MXFP4, 12,65 GiB, SQNR 18,998 dB | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo thinking puede producir cadenas de razonamiento largas que aumentan el consumo de tokens.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; los idiomas declarados son inglés, chino y multilingüe, sin detalle de cobertura.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución.
- Caveat de hardware: NVFP4 está optimizado para NVIDIA Blackwell; en GPUs Hopper o Ampere el rendimiento puede degradarse y se recomienda la variante MXFP4.
- El recuento de parámetros (21B/3B) proviene del nombre del modelo y no está verificado.
- No se han publicado benchmarks de calidad del modelo cuantizado frente al BF16; la SQNR de 20,441 dB es una métrica de reconstrucción de pesos, no de rendimiento en tareas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/ERNIE-4.5-21B-A3B-Thinking-NVFP4
- Modelo base: https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-Thinking
- Variante MXFP4 hermana: https://huggingface.co/IteraCompute/ERNIE-4.5-21B-A3B-Thinking-MXFP4
- Colección FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
