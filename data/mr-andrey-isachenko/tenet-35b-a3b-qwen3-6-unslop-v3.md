# mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3 es un ajuste fino del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por el laboratorio independiente de Andrey Isachenko (mr-andrey-isachenko) bajo la denominación "Tenet". El modelo parte de una arquitectura Mixture-of-Experts (MoE) de tipo transformer con 35.951.822.704 parámetros totales y, según las etiquetas de la model card, 3B de parámetros activos (designación A3B). Su propósito es aplicar lo que el autor llama "cirugía Lancet": una eliminación quirúrgica de la dirección de rechazo (de-refusal) combinada con un proceso de "deslop" (eliminación de respuestas genéricas o de baja calidad) mediante GRPO con compuertas, y exportarlo como checkpoint FP8 (E4M3) listo para proveedores de inferencia.

El modelo se distribuye con licencia Apache 2.0 y está pensado para despliegue directo en vLLM, proveedores de OpenRouter, GGUF y MLX, sin código personalizado ni `trust_remote_code`. Incluye soporte declarado para tool calling, uso agéntico, codificación y decodificación especulativa mediante MTP (multi-token prediction). Su relevancia actual radica en que ofrece una variante "abliterated/uncensored" de un modelo MoE de gran tamaño con pesos en FP8 y una escalera de cuantizaciones oficiales protegidas (CKA-GGUF), lo que facilita su uso en entornos de producción con restricciones de VRAM.

La información disponible sobre el modelo es limitada y proviene casi exclusivamente de la model card y del model-index del autor. No se dispone de detalles completos sobre la composición del dataset de entrenamiento, la longitud exacta de contexto ni los idiomas soportados más allá de los declarados en las etiquetas (en, zh, ru).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen3.5/3.6 (tag `qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B (según designación A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) oficial; GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MLX-4bit |
| Idiomas soportados | en, zh, ru (según etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 E4M3); GGUF; MLX |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.6-35B-A3B, un transformer MoE con 35.951.822.704 parámetros totales y, según la nomenclatura A3B, aproximadamente 3B de parámetros activos por token. La model card menciona soporte para MTP (multi-token prediction) y decodificación especulativa, lo que sugiere que la arquitectura base incorpora cabezas de predicción multi-token para acelerar la inferencia. También se etiqueta como `image-text-to-text`, lo que indica capacidades multimodales de visión heredadas del modelo base, aunque no se detallan en la información disponible.

El entrenamiento se articula en dos fases descritas por el autor. Primero, una "cirugía Lancet" que realiza una eliminación bi-proyectada de la dirección de rechazo, preservando la norma: se identifica la dirección de rechazo tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), se elimina bidireccionalmente y se restaura exactamente la norma residual para mantener las magnitudes de activación en la variedad. Después, se aplica un GRPO con compuertas ("gated unslop GRPO") para eliminar respuestas genéricas o de baja calidad. Los datasets declarados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se dispone del número de tokens de entrenamiento ni de la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (resultados declarados en GSM8K, MATH-500, MMLU-Pro y GPQA Diamond).
- Codificación y uso de herramientas (tool calling / function calling), según etiquetas `tool-use` y `coding`.
- Flujos agénticos y razonamiento multi-paso (etiqueta `agentic`).
- Capacidades multimodales de imagen a texto (`image-text-to-text`), heredadas del modelo base.
- Decodificación especulativa mediante MTP para acelerar la generación.
- Modo "uncensored"/"abliterated": eliminación de la dirección de rechazo para reducir negativas a peticiones.
- Multilingüe limitado a inglés, chino y ruso según las etiquetas.
- Soporte de cuantizaciones oficiales GGUF y MLX para despliegue en CPU, GPU y Apple Silicon.

## Casos de uso

- Generación de código en producción: el modelo declara soporte de tool calling y etiqueta `coding`, por lo que puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con la ventaja de un checkpoint FP8 que reduce el coste de VRAM frente a FP16.
- Agentes autónomos multi-paso: la etiqueta `agentic` y el soporte de tool use permiten encadenar llamadas a funciones y razonamiento multi-paso en orquestadores de agentes.
- Asistencia conversacional sin filtros de rechazo: la cirugía Lancet elimina la dirección de rechazo, lo que resulta útil en entornos de investigación que necesitan respuestas directas sin negativas por defecto, siempre con las cautelas éticas y legales correspondientes.
- Razonamiento matemático y resolución de problemas: los resultados declarados en GSM8K (0,944 de coincidencia estricta) y MATH-500 (0,824) lo hacen adecuado para tutoría automática o verificación de cálculos.
- Despliegue en proveedores de inferencia (OpenRouter, vLLM): el checkpoint FP8 sin `trust_remote_code` se integra directamente en infraestructuras de serving, lo que facilita su uso como modelo de producción en APIs.
- Ejecución en hardware de consumo: las cuantizaciones GGUF (IQ4_XS a Q8_0) y MLX-4bit permiten ejecutarlo en GPU de consumo y Apple Silicon mediante llama.cpp, Ollama o LM Studio, útil para prototipado local y privacidad de datos.
- Procesamiento de documentos con imagen: la capacidad `image-text-to-text` permite extraer información de capturas o documentos escaneados en flujos de automatización.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8281 |
| IFEval | Instruction-level Strict Accuracy | 0,8825 |
| MATH-500 | Accuracy | 0,824 |
| GSM8K | Strict Match | 0,9439 |
| GSM8K | Accuracy | 0,9431 |
| GSM8K | Flexible Extract | 0,9431 |
| GPQA Diamond | Accuracy | 0,4343 |
| GPQA Diamond | Zero-shot Accuracy | 0,4343 |
| MMLU-Pro | Accuracy | 0,7460 |

No se dispone de resultados comparativos con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint oficial en FP8 (E4M3) ocupa aproximadamente 36 GB de pesos, por lo que requiere del orden de 40 GB de VRAM para inferencia en FP8 con overhead de activaciones y caché KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con al menos 48 GB para FP8. Para cuantizaciones GGUF Q4_K_M, el peso ronda los 20-22 GB, lo que permite su uso en RTX 4090 (24 GB) con contexto moderado.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF (Q4_K_M, IQ4_XS) en RTX 4090, RTX 3090 y similares; también en Apple Silicon con MLX-4bit (aproximadamente 18-20 GB de memoria unificada).
- Opciones de despliegue: vLLM (recomendado para FP8), llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, MLX para Apple Silicon. No requiere `trust_remote_code`.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa mediante MTP puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 | 35,95B totales / 3B activos | no disponible | Apache 2.0 | HF (FP8, GGUF, MLX) |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / 3B activos | no disponible | no disponible en la información | HF |
| Alternativas abliterated de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El modelo ha sido sometido a "abliteration" (eliminación de la dirección de rechazo), lo que puede aumentar el riesgo de generar contenido inapropiado, dañino o legalmente problemático. El uso comercial requiere revisión legal y políticas de moderación externas.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks declarados no están verificados de forma independiente (`verified: false`).
- Idiomas limitados a inglés, chino y ruso según las etiquetas; el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- El autor advierte que las cuantizaciones automáticas de terceros degradan la ortogonalidad del subespacio Lancet y recomienda usar exclusivamente los GGUF oficiales protegidos por CKA.
- El modelo es un fine-tune de un modelo base cuya licencia y condiciones deben respetarse; aunque este checkpoint es Apache 2.0, conviene verificar la licencia del modelo base Qwen/Qwen3.6-35B-A3B.
- La información sobre el dataset de entrenamiento y el proceso de RLHF/GRPO es escasa; no se puede evaluar el sesgo introducido por los datos de preferencia.
- El repositorio tiene 0 likes y 2.167 descargas, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24705758
- Space de auditoría FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- MLX-4bit oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Notebook Colab T4: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
