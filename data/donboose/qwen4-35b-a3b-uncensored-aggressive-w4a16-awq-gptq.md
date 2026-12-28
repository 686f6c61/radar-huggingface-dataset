# donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ es una cuantización de 4 bits (int4, esquema W4A16) del modelo HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16, un fine-tuning sin censura (abliterado y desinhibido) del modelo multimodal Qwen/Qwen4-35B-A3B. La ficha la publica el usuario donboose en Hugging Face el 25 de diciembre de 2026 y su trabajo se limita a la cuantización: solo los expertos enrutados pasan a 4 bits mediante AWQ seguido de GPTQ, mientras que el resto de pesos permanece en BF16.

El modelo es una arquitectura MoE (mixture of experts) multimodal de tipo image-text-to-text con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura 35B-A3B. Incluye tabla n-gram, cabecera MTP para decodificación especulativa y componente de visión en BF16. El repositorio pasa de 113,65 GB a 65,96 GB (66,0 GB en disco), lo que permite servirlo en una GPU de 48 GB con vLLM y un consumo de RAM en torno a 44-72 GB.

Su relevancia práctica es inmediata: ofrece el comportamiento de un Qwen4 MoE con visión y razonamiento, pero en un formato cuantizado que cabe en hardware de gama profesional de 48 GB, con parses de razonamiento y tool calling ya soportados por vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe); expertos enrutados en int4, resto en BF16; cabecera MTP y componente de visión |
| Parametros totales | 35B (indicado en el nombre del modelo) |
| Parametros activos | 3B (indicado en el nombre del modelo) |
| Longitud de contexto | 32.768 tokens según configuración de vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | 4-bit int4 W4A16 (AWQ + GPTQ, asimétrica, group size 128, activaciones sin cuantizar, compressed-tensors `pack-quantized`) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0-with-hauhaucs-attribution (license: other) |
| Formato de pesos | safetensors (library_name: vllm) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts (qwen4_moe) multimodal con un componente de visión y una cabecera de predicción multi-token (MTP) que puede usarse para decodificación especulativa. Al ser una cuantización, no se han realizado entrenamientos adicionales en este repositorio: los cambios se han aplicado sobre los pesos del modelo HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16.

Sobre el proceso original: el autor HauhauCS indica que el modelo base fue abliterado (eliminación de direcciones de rechazo) y fine-tuneado sobre `mlabonne/open-perfectblend` para eliminar los filtros de censura. Esta versión 4-bit conserva la arquitectura de expertos enrutados (que suman 64,42 GB en BF16 y se comprimen a 16,74 GB), la tabla n-gram en BF16 (40,96 GB), el componente de visión (0,89 GB), la cabecera MTP (1,72 GB) y el resto de módulos (atención, expertos compartidos, router, embeddings, output head y norms) en BF16 (5,65 GB). La cuantización se ha hecho con AWQ seguido de GPTQ (asymmetric, group size 128, activaciones sin cuantizar) usando compressed-tensors en formato `pack-quantized`. El autor informa KL de 0,0609 en wikitext-2 y 0,0969 en chats retenidos, con 90,36% y 92,15% de coincidencia top-1 frente al BF16.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (`--reasoning-parser qwen4` en vLLM).
- Codificación y matemáticas: 92,34% en GSM8K estricto y 78,16% en MMLU-Pro (5-shot, sin thinking).
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`, tag `vision`).
- Tool calling y function calling nativo (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Agentes y razonamiento multi-paso mediante MTP y parses de razonamiento.
- Multilingüe para inglés y chino.
- Decodificación especulativa con cabecera MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`).
- Seguimiento de instrucciones con IFEval prompt-level 80,04% estricto / 84,47% laxo e instruction-level 85,97% estricto / 89% laxo (dato parcialmente disponible).
- Modelo sin censura: el autor advierte explícitamente de que el modelo base es uncensored y recomienda añadir salvaguardas propias.

## Casos de uso

- Servicio de inferencia multimodal en una GPU de 48 GB: con vLLM y `--gpu-memory-utilization 0.82` el pico de GPU es de unos 40 GB, lo que permite atender peticiones de imagen y texto en un solo nodo RTX A6000 o RTX 6000 Ada.
- Asistentes de programación con razonamiento y tool calling: la combinación de `--reasoning-parser qwen4` y `--tool-call-parser qwen4` permite integrar el modelo en pipelines de CI/CD o agentes que operan comandos y consultan APIs.
- Atención al cliente multilingüe (inglés/chino): el contexto de 32.768 tokens cubre conversaciones multi-turno con historial largo y documentos adjuntos.
- Análisis de documentos con imágenes: la parte de visión en BF16 (0,89 GB) permite pasar capturas, diagramas o escaneos y obtener descripciones y extracción de texto.
- Generación de matemáticas y razonamiento cuantitativo: 92,34% en GSM8K estricto lo hace viable para resolución de problemas aritméticos de varios pasos con formato de respuesta verificable.
- Investigación en seguridad y alineación: modelos abliterados como este son objeto de estudio para evaluar qué ocurre cuando se eliminan filtros de rechazo y cómo restaurar salvaguardas.
- Despliegue en entornos con restricciones de privacidad: el modelo puede servirse on-premise con vLLM, manteniendo datos y prompts fuera de servicios en la nube.
- Evaluación de compresión: al publicarse las métricas de KL y coincidencia top-1 frente al BF16, sirve de caso de estudio sobre cuantización W4A16 de MoEs.

## Benchmarks y rendimiento

Resultados medidos por el autor con vLLM 0.36 development build sobre una RTX A6000, `lm-evaluation-harness` 0.4.13, thinking desactivado, greedy, MTP desactivado y hasta 2.048 tokens generados. Los resultados no son comparables con configuraciones con thinking activado y diferencias de ~1 punto están dentro del ruido de ejecución.

| Benchmark | AWQ + GPTQ | AWQ |
|---|---|---|
| GSM8K (5-shot, flexible / strict) | 92,42% / 92,34% | 93,03% / 92,87% |
| MMLU-Pro (5-shot) | 78,16% | 78,67% |
| IFEval prompt-level (strict / loose) | 80,04% / 84,47% | 78,93% / 83,36% |
| IFEval instruction-level (strict / loose) | 85,97% / 89% | no disponible |

Calidad frente al BF16 de origen (comparación en transformers sobre texto no usado en calibración):

| Modelo | Conjunto | KL (menor mejor) | Coincidencia top-1 | Cambio de perplejidad |
|---|---|---|---|---|
| AWQ + GPTQ | wikitext-2 | 0,0609 | 90,36% | +0,41% |
| AWQ + GPTQ | chats retenidos | 0,0969 | 92,15% | -0,66% |
| AWQ | wikitext-2 | 0,0693 | 89,56% | +1,10% |
| AWQ | chats retenidos | 0,1265 | 91,01% | -1,46% |

## Requisitos de hardware

- Pico de VRAM informado por el autor: ~40 GB en una GPU de 48 GB con `--gpu-memory-utilization 0.82`.
- RAM del sistema: la tabla n-gram (40,96 GB) permanece en RAM del sistema; el autor reporta picos residentes de 44 GB (vLLM 0.36) y 72 GB (vLLM 0.35).
- GPU recomendadas: RTX A6000 o RTX 6000 Ada (48 GB), usadas en las pruebas; no cabe en GPUs consumer de 24 GB salvo con esquemas adicionales no documentados.
- No cabe íntegramente en RTX 4090 (24 GB) ni en tarjetas de 32 GB.
- Despliegue: vLLM 0.36 development build (con `--trust-remote-code`) o vLLM 0.35.0 usando el script `make_vllm035_view.py` que relabela la arquitectura a `qwen4_exp`.
- Rendimiento: en RTX 6000 Ada con vLLM 0.35.0, añadir `--kv-cache-dtype fp8 --max-num-batched-tokens 8192` reportó hasta un 12% más de throughput total y mayor KV cache.
- Decodificación especulativa opcional con MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`).
- No se documentan opciones de despliegue con llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (W4A16 AWQ + GPTQ) | 35B totales / 3B activos | 32.768 (config vLLM) | GSM8K 92,34% estricto; MMLU-Pro 78,16% 5-shot | apache-2.0-with-hauhaucs-attribution | Hugging Face (vLLM) |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales / 3B activos | no disponible en la información | Base de esta cuantización | apache-2.0-with-hauhaucs-attribution | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible en la información | No disponible | no disponible en la información | Hugging Face |
| AWQ-only (versión hermana de donboose) | 35B totales / 3B activos | 32.768 (config vLLM) | GSM8K 92,87% estricto; MMLU-Pro 78,67%; KL 0,0693 en wikitext-2 | apache-2.0-with-hauhaucs-attribution | Hugging Face |

No hay más alternativas comparables documentadas en la información disponible.

## Limitaciones y advertencias

- Al ser abliterado el modelo base, el propio autor advierte: "add your own safeguards where you need them". El modelo no rechazará peticiones nocivas, por lo que cualquier uso en producción requiere filtros externos.
- Riesgo de alucinación similar al de otros LLM de su tamaño; no hay evaluación de alucinación específica en la información disponible.
- Idiomas soportados limitados a inglés y chino; no hay evaluación en otros idiomas.
- `--trust-remote-code` es obligatorio en vLLM 0.36 porque el repositorio incluye tokenizador y chat encoder propios; esto implica ejecutar código del autor.
- La cuantización solo se ha aplicado a los expertos enrutados: el repositorio ocupa 66,0 GB, por lo que no cabe en GPUs consumer por debajo de 48 GB.
- La ventana de contexto real y el rendimiento con imágenes no están validados por benchmarks: las pruebas de calidad cubren solo texto y no evalúan el head MTP ni imágenes.
- La licencia es `other` con nombre `apache-2.0-with-hauhaucs-attribution`; se debe consultar `LICENSE` del repositorio para atribución obligatoria antes de uso comercial.
- Los resultados de benchmarks se midieron con thinking desactivado; la configuración con thinking no está evaluada en la información disponible.
- La tabla n-gram necesita 40,96 GB de RAM del sistema además de la VRAM; sin esa RAM el modelo no arranca.
- No se documentan cuantizaciones adicionales (GGUF, int8, FP8) para este repositorio, lo que limita el despliegue en entornos fuera de vLLM.
- El modelo original tiene fecha del 25 de diciembre de 2026 y cuenta con 61 descargas y 2 likes en el momento de la consulta: es un modelo muy reciente con escaso historial de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ
- Modelo base (HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión hermana AWQ-only: https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ
- Dataset de fine-tuning: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Licencia (LICENSE del repositorio): https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ/blob/main/LICENSE
