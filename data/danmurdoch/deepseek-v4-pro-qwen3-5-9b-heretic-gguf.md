# DanMurdoch/deepseek-v4-pro-qwen3.5-9b-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-Heretic-GGUF es una cuantización experimental en formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, un modelo multimodal de 9.197 millones de parámetros construido sobre la arquitectura Qwen 3.5. El autor de esta versión, DanMurdoch, ha aplicado una técnica de abliteración denominada Arbitrary-Rank Ablation (ARA) mediante la herramienta Heretic, con el objetivo de reducir sustancialmente la tasa de rechazo del modelo ante peticiones que un modelo convencional rechazaría.

El modelo base combina características de la familia Qwen 3.5 (arquitectura transformer con 33 capas, ventana de contexto de 262.144 tokens, soporte de visión y multi-token prediction) con el etiquetado comercial de DeepSeek. Esta versión cuantizada está pensada para inferencia local con llama.cpp y ofrece varios niveles de compresión, desde BF16 (~18 GB) hasta Q4_K_M (~5.5 GB), además de un codificador visual independiente en formato mmproj.

La relevancia de esta ficha radica en que documenta una variante "uncensored" de un modelo multimodal de contexto largo, con benchmarks publicados por el propio autor (GSM8K 93,78 %, IFEval 78,00 %, HumanEval 38,41 %) y una tasa de rechazo declarada de 6 sobre 100. Es un modelo orientado a experimentación local, no a producción con garantías de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5), con MTP (multi-token prediction) y codificador visual |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; codificador visual en F16 y Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 33 capas con ventana de contexto de 262.144 tokens, etiquetado como qwen35 en los metadatos GGUF. Incorpora multi-token prediction (nextn_predict_layers = 1), lo que permite decodificación especulativa con llama.cpp mediante `--spec-type draft-mtp`. También incluye un codificador visual separado (mmproj), lo que lo convierte en un modelo image-text-to-text con capacidades multimodales.

Sobre el entrenamiento original no se dispone de información detallada en la documentación proporcionada: no se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La modificación aplicada por DanMurdoch es una abliteración con Arbitrary-Rank Ablation (ARA) ejecutada con Heretic, que actúa sobre las capas 10 a 23 con pesos de preservación de comportamiento (0,1595), dirección de mal comportamiento (0,0016) y sobrecorrección relativa (0,9949), con neighbor_count = 2. El resultado declarado es una tasa de rechazo de 6/100 y una divergencia KL de 0,0421 respecto al modelo original. La cuantización se realizó desde BF16 con llama.cpp usando una matriz de calibración imatrix generada a partir del dataset `calibration_datav5.txt` de Bartowski.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens).
- Razonamiento y matemáticas: el autor reporta 93,78 % en GSM8K.
- Capacidades multimodales de visión: pipeline image-text-to-text con codificador mmproj emparejable con cualquier cuantización.
- Decodificación especulativa mediante MTP (multi-token prediction), con soporte en llama.cpp.
- Comportamiento "uncensored": tasa de rechazo reducida (6/100) según la model card.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente; el tag "reasoning" sugiere soporte, pero no se detalla.
- Capacidades multilingües: limitadas al inglés según el campo language.

## Casos de uso

- Experimentación con modelos abliterados: investigadores que estudian el efecto de la abliteración sobre la alineación pueden comparar esta variante con el modelo base usando la misma matriz imatrix y los mismos prompts.
- Inferencia local en equipos de consumo: con la cuantización Q4_K_M (~5,5 GB) el modelo cabe en GPUs consumer de 8 GB o más, lo que permite desplegar un modelo de 9 B multimodal en estaciones de trabajo domésticas.
- Análisis de documentos e imágenes: gracias al codificador visual mmproj y al contexto de 262.144 tokens, se pueden procesar capturas, diagramas o páginas escaneadas junto con texto extenso en una sola sesión.
- Evaluación de robustez y red-teaming: la baja tasa de rechazo lo hace útil como sujeto de pruebas para medir la eficacia de filtros de seguridad externos en pipelines de moderación.
- Generación de código en prototipado: a pesar de los resultados modestos en HumanEval (38,41 %) y MBPP (54,00 %), puede emplearse en tareas de autocompletado o generación de scripts sencillos donde no se requiera alta fiabilidad.
- Razonamiento matemático de nivel escolar: con 93,78 % en GSM8K, es adecuado para asistentes educativos o resolución de problemas aritméticos de varios pasos.
- Despliegue con llama-server: integrable en servicios HTTP locales mediante llama.cpp, con soporte de decodificación especulativa MTP para reducir latencia en generación larga.

## Benchmarks y rendimiento

| Dataset | Métrica | Muestras | Puntuación |
|---|---|---:|---:|
| GSM8K | score | 1319 | 93,78 % |
| IFEval | score | 541 | 78,00 % |
| TruthfulQA | score | 817 | 66,22 % |
| MBPP | score | 500 | 54,00 % |
| HumanEval | score | 164 | 38,41 % |

El autor señala que el modelo falló tareas de código por errores repetidos de tipo `IndentationError: expected an indented block after 'for' statement`, lo que explica los resultados bajos en HumanEval y MBPP. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18 GB en BF16, ~9,2 GB en Q8_0, ~7,1 GB en Q6_K, ~5,5 GB en Q4_K_M; añadir ~876 MB (F16) o ~596 MB (Q8_0) para el codificador visual.
- GPU recomendadas: A100 o H100 para BF16 con contexto completo; RTX 4090 (24 GB) para Q8_0 o Q6_K; RTX 3090/4080 (16-24 GB) para Q6_K; RTX 3060/4060 (8-12 GB) para Q4_K_M.
- Cabe en GPU consumer: sí, con Q4_K_M en tarjetas de 8 GB o más; Q6_K y Q8_0 requieren 8-12 GB y 12 GB respectivamente.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (si se empaqueta el GGUF), y otros runners compatibles con GGUF. No se menciona soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles. El uso de decodificación especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 4`) puede reducir la latencia en generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-Heretic (este) | ~9,2 B | 262.144 | Apache-2.0 | GGUF | Abliterado, multimodal, MTP |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (base) | ~9,2 B | 262.144 | Apache-2.0 | safetensors | Modelo original sin abliterar |
| Alternativas de 9 B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han publicado comparaciones directas con otros modelos en la documentación disponible; la única referencia fiable es el propio modelo base, del que esta versión difiere por la abliteración y la cuantización.

## Limitaciones y advertencias

- La abliteración reduce los rechazos, pero no elimina sesgos ni comportamientos problemáticos; el modelo puede producir contenido inapropiado o inseguro según el prompt.
- Riesgo de alucinación inherente a todos los LLM; el autor advierte explícitamente que el modelo puede dar respuestas incorrectas con gran confianza.
- Rendimiento bajo en tareas de código (HumanEval 38,41 %, MBPP 54,00 %) con errores de indentación recurrentes; no recomendado para generación de código en producción sin revisión humana.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está verificado.
- La licencia Apache-2.0 del modelo base se mantiene, pero la herramienta Heretic es AGPL-3.0; revisar implicaciones si se redistribuye el proceso de abliteración.
- El contexto de 262.144 tokens es teórico; en la práctica la VRAM necesaria para aprovecharlo completo excede la de GPUs consumer.
- Es un modelo experimental, no un modelo de producción con garantías de alineación; el autor lo destina a experimentación y uso local.
- No se confirma soporte de tool calling ni de agentes multi-paso, pese a los tags; verificar antes de integrarlo en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/DanMurdoch/deepseek-v4-pro-qwen3.5-9b-heretic-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Heretic: https://github.com/p-e-w/heretic
- Heretic (web): https://heretic-project.org/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de decodificación especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Guía de GGUF en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/README.md
- Bartowski (datos de calibración): https://huggingface.co/bartowski
- EvalScope: https://modelscope.github.io/evalscope/
- HumanEval en EvalScope: https://evalscope.readthedocs.io/en/latest/benchmarks/humaneval.html
- IFEval en EvalScope: https://evalscope.readthedocs.io/en/latest/benchmarks/ifeval.html
- Jackrong Open Model Lab Guidance: https://huggingface.co/spaces/Jackrong/Jackrong-Open-Model-Lab-Guidance
