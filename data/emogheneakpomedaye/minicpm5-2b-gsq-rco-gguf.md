# EmogheneAkpomedaye/MiniCPM5-2B-GSQ-RCO-GGUF

## Resumen

MiniCPM5-2B-GSQ-RCO-GGUF es una compilación cuantizada en formato GGUF del modelo denso `openbmb/MiniCPM5-2B`, desarrollado por OpenBMB, publicada por el usuario EmogheneAkpomedaye. El modelo base es un transformer causal de 2.516.756.480 parámetros con arquitectura tipo Llama (`LlamaForCausalLM`), 42 capas, atención GQA con 16 cabezas de consulta y 2 de clave/valor, dimensión oculta 2048, intermedia 6144, vocabulario de 130.560 tokens y una ventana de contexto de 131.072 tokens.

La particularidad de esta ficha es su esquema de cuantización no uniforme denominado GSQ-RCO, que asigna un ancho de bits distinto a cada matriz 2-D del modelo (atención fijada a IQ4_NL y MLP con una escalera mixta de IQ1_M a IQ4_NL) para comprimir el checkpoint BF16 original hasta 1,14 GiB (3,88 bits por peso). El objetivo es ejecutar un modelo de 2,5B parámetros en hardware de consumo mediante llama.cpp, manteniendo las matrices de atención a mayor precisión y sacrificando resolución en las capas MLP.

Es relevante ahora porque demuestra una metodología de cuantización guiada por optimización de bits por tensor (NLL 4,888 y KL 2,109 frente a la referencia BF16) aplicada a un modelo conversacional multilingüe (inglés y chino) con licencia Apache-2.0, orientado a despliegue on-device.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso tipo Llama (`LlamaForCausalLM`), 42 capas, GQA (16 cabezas Q / 2 cabezas KV), hidden 2048, intermediate 6144 |
| Parametros totales | 2.516.756.480 (2,52B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF IQ3_S (tier 3.5): atención IQ4_NL, MLP con mezcla IQ1_M / IQ2_XXS / IQ2_S / IQ2_XS / IQ3_XXS / IQ3_S / IQ4_XS / IQ4_NL, embeddings y output IQ4_NL, normas en fp32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (1 archivo, 1,14 GiB, 3,88 bpw globales, 3,48 bpw en MLP) |

## Arquitectura y entrenamiento

El modelo base `openbmb/MiniCPM5-2B` emplea la arquitectura estándar `LlamaForCausalLM` con 42 capas, atención de consultas agrupadas (GQA) de 16 cabezas de consulta y 2 de clave/valor, dimensión oculta de 2048 y dimensión intermedia de 6144. El vocabulario es de 130.560 tokens y la ventana de contexto alcanza 131.072 tokens. Los pesos de embeddings y de salida están atados (tied) con forma 130.560 × 2048.

Esta build concreta no reentrena el modelo: parte del checkpoint BF16 de OpenBMB en la revisión `f97400052a43d642bbc6e9975e2397e3ae6a6b52`, lo convierte directamente a GGUF BF16 (sin cuantización intermedia) y aplica una asignación de bits por tensor optimizada por el pipeline GSQ-RCO. La calibración se realizó sobre el conjunto `HuggingFaceFW/fineweb-edu` con 32 secuencias de 256 tokens, optimizando entropía cruzada, con un NLL medido de 4,888 y una divergencia KL de 2,109 frente a la referencia BF16. El resultado son 381 tensores con una política fija para atención (IQ4_NL en las 42 capas) y una escalera mixta por tensor para las matrices MLP. No se dispone de información sobre el dataset de preentrenamiento del modelo base, ni sobre uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de propósito general y respuesta a instrucciones en formato chat.
- Ejecución local on-device mediante llama.cpp (inferencia CPU y GPU con `-ngl`).
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline `text-generation`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- No se documentan capacidades específicas de código o matemáticas más allá de las del modelo base.

## Casos de uso

- Asistente conversacional local en escritorio: con 1,14 GiB de pesos, el modelo cabe en memoria RAM y en GPUs de consumo, permitiendo un chatbot en inglés o chino sin conexión a red mediante `llama-cli` o `llama-server`.
- Prototipado de aplicaciones de chat en portátiles sin GPU dedicada: la cuantización IQ3_S reduce el footprint a ~1,2 GB, lo que permite ejecutar el modelo en CPU con `-ngl 0` para pruebas de integración.
- Despliegue en dispositivos de borde con memoria limitada: el formato GGUF y la ventana de 131.072 tokens permiten mantener conversaciones largas en entornos con 2-4 GB de RAM disponibles.
- Evaluación de técnicas de cuantización no uniforme: investigadores pueden comparar esta build GSQ-RCO frente a cuantizaciones uniformes del mismo modelo base para estudiar el impacto de la asignación de bits por tensor.
- Generación de texto en pipelines batch de bajo coste: integrado vía llama.cpp en servidores modestos para tareas de resumen o generación de texto en inglés y chino.
- Base para fine-tuning ligero o adaptación con LoRA sobre el checkpoint cuantizado en flujos de trabajo de llama.cpp, siempre que se valide la degradación de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las pruebas realizadas fueron smoke tests de carga y generación coherente con prompts cortos, no evaluaciones de precisión. El único dato cuantitativo es la métrica de calibración frente a la referencia BF16: NLL 4,888 y KL 2,109.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,2-1,5 GB para los pesos en IQ3_S, más overhead de contexto KV (dependiente de la longitud de contexto configurada; con 131.072 tokens el KV cache puede crecer de forma significativa).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque el modelo está claramente orientado a hardware de consumo.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060). También es viable en CPU pura.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible. La model card solo confirma smoke tests con inferencia CPU en llama.cpp con prompts cortos.
- Muestreo recomendado por el autor: `temperature=1.0`, `top_p=0.95`, `min_p=0.0` (el `min_p=0.05` por defecto de llama.cpp puede provocar bucles de repetición).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-GSQ-RCO-GGUF (esta build) | 2,52B | 131.072 | GGUF IQ3_S (3,88 bpw) | Apache-2.0 | Hugging Face, 1,14 GiB |
| openbmb/MiniCPM5-2B (base) | 2,52B | 131.072 | BF16 safetensors | Apache-2.0 | Hugging Face |
| Alternativas de 2-3B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo se publica una build de tier 3,5 (IQ3_S); no hay variantes de 2 bits ni de tier 3.0 en este repositorio.
- La escalera de bits se optimizó sobre una muestra pequeña de texto web (32 secuencias × 256 tokens de fineweb-edu); no se ha re-ejecutado ningún benchmark publicado a esta precisión, por lo que la degradación real en tareas concretas es desconocida.
- Las pruebas de validación son smoke tests de carga y coherencia con prompts cortos, no evaluaciones de precisión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan los del modelo base, que tampoco se detallan.
- Limitación idiomática: solo inglés y chino; no hay soporte declarado para castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `openbmb/MiniCPM5-2B`.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una publicación reciente sin validación comunitaria.
- El ajuste de muestreo es sensible: usar `min_p=0.05` (valor por defecto de llama.cpp) puede causar bucles de repetición.
- La ventana de contexto de 131.072 tokens implica un KV cache potencialmente grande; en hardware de consumo habrá que limitar la longitud efectiva de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/EmogheneAkpomedaye/MiniCPM5-2B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Revisión del checkpoint base: `f97400052a43d642bbc6e9975e2397e3ae6a6b52`
