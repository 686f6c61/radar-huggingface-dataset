# mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3

## Resumen

Tenet-125B-A6B-Qwen3.8-Unslop-v3 es un ajuste fino del modelo Qwen/Qwen3.8-Flash-Next, desarrollado por el laboratorio independiente de investigación de una sola persona dirigido por mr-andrey-isachenko (Tenet Lab). El modelo parte de una arquitectura MoE (mezcla de expertos) del linaje Qwen3.8 y aplica la denominada cirugía Lancet, una técnica de eliminación bidireccional de la dirección de rechazo con preservación de norma, seguida de un proceso de GRPO con compuertas para reducir el estilo redundante ("unslop") y exportado como checkpoint FP8 (E4M3) listo para proveedores.

El resultado es un modelo de 180 000 millones de parámetros totales con aproximadamente 6 000 millones activos por token (de ahí la denominación A6B), orientado a generación de texto conversacional, uso de herramientas, razonamiento agéntico y código. Su relevancia actual radica en que combina un tamaño de activación reducido —lo que abarata la inferencia— con un pipeline de cuantización oficial protegido por CKA y una receta de decodificación especulativa basada en MTP, lo que lo hace desplegable en vLLM, llama.cpp, Ollama, LM Studio y proveedores de OpenRouter sin código personalizado ni `trust_remote_code`.

La licencia Apache 2.0 y la ausencia de `auto_map` facilitan su integración en producción, aunque conviene tener presente que el modelo ha sido sometido a un proceso explícito de de-refusal y que los benchmarks publicados son de verificación no confirmada (`verified: false`) y proceden del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) del linaje Qwen3.8, con decodificación especulativa MTP |
| Parámetros totales | 179 999 981 459 (~180 B) |
| Parámetros activos | ~6 B (denominación A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (E4M3) nativo; GGUF oficial con escalera IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MLX |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo complementario), MLX |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) heredada de Qwen/Qwen3.8-Flash-Next, con 180 000 millones de parámetros totales y aproximadamente 6 000 millones activos por token. Incorpora soporte de decodificación especulativa mediante MTP (multi-token prediction), lo que permite acelerar la generación en vLLM y en otros motores compatibles. El checkpoint se distribuye en FP8 (E4M3) sin código personalizado ni `auto_map`, de modo que se integra directamente en vLLM, proveedores de OpenRouter, llama.cpp y MLX.

El ajuste fino se articula en tres fases según la model card. Primero, la cirugía Lancet: una eliminación de la dirección de rechazo en las proyecciones de entrada (residual stream) y salida (unembedding) de forma bidireccional, con restauración exacta de la norma residual para mantener las magnitudes de activación en la variedad original y preservar la distribución de tokens aguas abajo. Después, un proceso de GRPO con compuertas orientado a "unslop", es decir, a reducir el estilo redundante y las respuestas infladas. Los conjuntos de datos empleados incluyen Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La model card advierte que los cuantizadores uniformes genéricos de terceros comprimen las compuertas del router MoE de forma uniforme y degradan la ortogonalidad del subespacio Lancet, por lo que recomienda usar los GGUF oficiales protegidos por CKA.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de plantillas de chat.
- Razonamiento matemático, con resultados destacados en GSM8K y moderados en MATH-500.
- Generación de código y tareas de ingeniería de software.
- Tool calling y function calling, con etiquetas de agente y razonamiento multi-paso.
- Capacidades agénticas: planificación, uso de herramientas y ejecución de flujos de varios pasos.
- Procesamiento de imagen y texto (pipeline image-text-to-text en los metadatos).
- Decodificación especulativa mediante MTP para acelerar la inferencia.
- Capacidades multilingües limitadas a inglés, chino y ruso.
- Modo de razonamiento con etiquetas think, según la familia Qwen subyacente.
- Reducción del estilo redundante ("unslop") y de las respuestas de rechazo por la cirugía Lancet.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, facturación, estado de incidencias) y mantener el hilo conversacional, con un coste de inferencia contenido gracias a sus ~6 B de parámetros activos.
- Generación de código en producción: su soporte de function calling y su naturaleza agéntica permiten integrarlo en pipelines de CI/CD para revisión automática de parches, generación de tests o resolución de incidencias, invocando herramientas del repositorio.
- Agentes autónomos de operaciones: con razonamiento multi-paso y tool use, puede orquestar tareas de diagnóstico, consulta de métricas y ejecución de runbooks, encadenando llamadas a APIs y verificando resultados.
- Análisis de documentos con imagen y texto: al aceptar entradas image-text-to-text, sirve para extraer información de capturas, diagramas o formularios combinados con texto y resumirlos en inglés, chino o ruso.
- Asistente de matemáticas y cálculo aplicado: su 96,9 % en GSM8K lo hace adecuado para problemas aritméticos de varios pasos en entornos educativos o de validación de cálculos financieros sencillos.
- Despliegue en infraestructura propia con vLLM: al ser un checkpoint FP8 sin código personalizado, se puede servir con vLLM y decodificación especulativa MTP para obtener throughput alto en GPUs de centro de datos.
- Ejecución local en hardware de consumo: la escalera GGUF oficial (IQ2_XS a Q8_0) permite ejecutarlo en llama.cpp, Ollama o LM Studio en equipos con VRAM limitada, aunque con degradación de calidad en las cuantizaciones más agresivas.
- Procesamiento por lotes de texto en inglés, chino y ruso: útil para clasificación, resumen o extracción de entidades en pipelines multilingües acotados a esos tres idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM; `verified: false` en el model-index):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6654 |
| IFEval | Instruction-level Strict Accuracy | 0,6499 |
| MATH-500 | Accuracy | 0,5320 |
| GSM8K | Strict Match | 0,9689 |
| GSM8K | Accuracy | 0,9697 |
| GSM8K | Flexible Extract | 0,9697 |
| GPQA Diamond | Accuracy (zero-shot) | 0,3485 |
| MMLU-Pro | Accuracy | 0,5129 |

No se han publicado en la información disponible resultados de benchmarks adicionales (HumanEval, MMLU estándar, etc.) ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: en torno a 180 GB solo para pesos, más caché KV y overhead; requiere múltiples GPUs de centro de datos.
- En GGUF Q4_K_M: aproximadamente 100-110 GB, desplegable en 2×A100 80 GB, 2×H100 80 GB o configuraciones equivalentes; las cuantizaciones IQ2_XS e IQ3_M reducen el requisito pero degradan la calidad.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200; para cuantizaciones bajas, configuraciones multi-GPU con 48-80 GB por tarjeta.
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090; requiere al menos 4-6 tarjetas de 24 GB o descargar a RAM/CPU con llama.cpp, con latencia muy alta.
- Opciones de despliegue: vLLM (recomendado, con MTP y FP8), llama.cpp, Ollama, LM Studio, MLX y proveedores de OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP debería mejorar el throughput respecto a la decodificación estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | ~180 B / ~6 B | no disponible | Apache 2.0 | HF (safetensors FP8 + GGUF oficial) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | según modelo base | HF |
| Modelos MoE de la familia Tenet v3 (p. ej. variantes 16B-A3B, 14B-A4B, E4B, 4B) | 4-16 B | no disponible | Apache 2.0 (E4B) | HF (GGUF) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los benchmarks publicados son de verificación no confirmada (`verified: false`) y proceden del propio autor; deben tomarse con cautela.
- El proceso de de-refusal (Lancet) elimina deliberadamente la dirección de rechazo, lo que puede reducir las salvaguardas del modelo base y aumentar el riesgo de generar contenido inapropiado; requiere filtros externos en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; el 34,85 % en GPQA Diamond y el 51,29 % en MMLU-Pro indican un conocimiento factual y científico limitado.
- Cobertura idiomática restringida a inglés, chino y ruso; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- Los cuantizadores uniformes de terceros degradan las compuertas del router MoE y la ortogonalidad del subespacio Lancet; deben usarse los GGUF oficiales protegidos por CKA.
- El modelo está pensado para investigación y experimentación; aunque la licencia Apache 2.0 permite uso comercial, la ausencia de auditorías independientes y de verificación de benchmarks aconseja validación propia antes de producción.
- El tamaño (180 B totales) hace inviable el despliegue en hardware de consumo sin cuantizaciones agresivas o descarga a CPU, con la consiguiente penalización de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Space de auditoría FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI del informe técnico: https://doi.org/10.5281/zenodo.24845085
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organización Tenet Lab: https://huggingface.co/tenet-lab
