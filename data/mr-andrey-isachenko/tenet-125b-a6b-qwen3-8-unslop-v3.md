# mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3

## Resumen

Tenet-125B-A6B-Qwen3.8-Unslop-v3 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-Flash-Next, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko. El modelo parte de una arquitectura MoE (mezcla de expertos) con 179.999.981.459 parámetros totales y una designación nominal de "125B-A6B", lo que sugiere aproximadamente 6.000 millones de parámetros activos por token, aunque el dato exacto de parámetros activos no está confirmado en la información disponible. Su propósito es ofrecer una variante "abliterated" (con el mecanismo de rechazo quirúrgicamente atenuado) y "deslop" (libre de patrones estilísticos redundantes), orientada a uso agéntico, tool calling y generación de código.

El modelo aplica una técnica propietaria denominada Lancet, descrita como cirugía de subespacios con preservación de norma y doble proyección (entrada y salida), seguida de un pase de GRPO (Group Relative Policy Optimization) con compuertas de recompensa para penalizar patrones de "slop" solo donde la cirugía debilitó los circuitos de rechazo. Se exporta como checkpoint FP8 (E4M3) listo para proveedores, sin código personalizado ni `trust_remote_code`, y con cuantizaciones GGUF oficiales en un repositorio complementario.

Es relevante ahora porque combina un modelo base de gran tamaño con contexto presumiblemente largo (no confirmado), soporte declarado de tool use, agentic y speculative decoding (tag `mtp`), y una licencia Apache 2.0 permisiva. El modelo declara soporte de imagen-texto-a-texto según sus tags, aunque la pipeline es text-generation y los detalles de visión no están confirmados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en Qwen/Qwen3.8-Flash-Next; transformer con expertos enrutados |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible (designación nominal A6B sugiere ~6B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo; GGUF oficiales: IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8), GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.8-Flash-Next, un transformer con arquitectura de mezcla de expertos (MoE) y 179.999.981.459 parámetros totales. La designación "125B-A6B" indica un modelo nominal de 125.000 millones con aproximadamente 6.000 millones de parámetros activos por token, aunque el dato exacto de parámetros activos no está confirmado en la información proporcionada. El repositorio ocupa 360 GB y se distribuye en safetensors en FP8 (E4M3), sin requerir `trust_remote_code` ni `auto_map`.

El entrenamiento combina dos fases. Primero, la "cirugía Lancet": una intervención de subespacios con preservación de norma y doble proyección que identifica la dirección de rechazo tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), elimina el componente de forma bidireccional y restaura exactamente la norma residual para mantener las magnitudes de activación y las distribuciones de tokens posteriores en la variedad (on-manifold). Después, un pase de GRPO con compuertas de recompensa ("gated unslop GRPO") que penaliza patrones de slop (prosa recargada, vocabulario tipo "tapestry", preámbulos moralizantes) únicamente donde la cirugía debilitó los circuitos de rechazo, reforzando el razonamiento y la capacidad de código del modelo base. Los datasets empleados incluyen Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Se menciona soporte de speculative decoding (tag `mtp`) y decodificación especulativa, aunque no se detallan los mecanismos exactos.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (resultados declarados en GSM8K, MATH-500, MMLU-Pro y GPQA Diamond).
- Generación de código y tareas de SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling / function calling (tag `tool-use`).
- Uso agéntico y razonamiento multi-paso (tag `agentic`).
- Capacidades multilingües limitadas a inglés, chino y ruso.
- Modo "abliterated" / "uncensored": rechazo atenuado quirúrgicamente para reducir falsos positivos de sobre-rechazo en prompts benignos.
- Estilo "deslop": reducción de prosa recargada, preámbulos moralizantes y vocabulario redundante.
- Soporte declarado de decodificación especulativa (tag `mtp`).
- Tag `image-text-to-text` presente, aunque la pipeline es text-generation y los detalles de visión no están confirmados.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés, chino o ruso con tool calling para consultar sistemas internos, gracias a su naturaleza conversacional y su soporte declarado de function calling.
- Generación de código en producción: su capacidad de código y tool use permite integrarlo en pipelines de CI/CD para autocompletar, revisar o generar parches, con la ventaja de un checkpoint FP8 listo para vLLM.
- Agentes autónomos multi-paso: el tag `agentic` y el soporte de tool calling lo hacen adecuado para orquestar flujos con llamadas a APIs y razonamiento encadenado.
- Asistencia SQL y análisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico para generar y depurar consultas SQL en contextos de incidentes operativos.
- Razonamiento matemático asistido: con un 96,97 % en GSM8K y un 53,2 % en MATH-500, puede emplearse en tutores o asistentes de resolución de problemas de nivel escolar y universitario básico.
- Despliegue en infraestructura con VRAM limitada: las cuantizaciones GGUF oficiales (IQ2_XS a Q8_0) permiten ejecutarlo en llama.cpp, Ollama o LM Studio, incluyendo GPUs de consumo con la cuantización adecuada.
- Investigación sobre alineación y rechazo: la técnica Lancet y el inspector de abliteración permiten estudiar el comportamiento de rechazo y estilo en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,665434 |
| IFEval | Instruction-level Strict Accuracy | 0,64988 |
| MATH-500 | Accuracy | 0,532 |
| GSM8K | Strict Match | 0,968916 |
| GSM8K | Accuracy | 0,969674 |
| GSM8K | Flexible Extract | 0,969674 |
| GPQA Diamond | Accuracy | 0,348485 |
| GPQA Diamond | Zero-shot Accuracy | 0,348485 |
| MMLU-Pro | Accuracy | 0,512897 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni cifras de HumanEval u otros benchmarks de código.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 180 GB solo para pesos, más overhead de KV cache y activaciones; requiere múltiples GPUs de 80 GB (por ejemplo, 3× A100/H100 80 GB como mínimo).
- Cuantizaciones GGUF: IQ2_XS e IQ3_M permiten reducir el footprint por debajo de 60-80 GB, posibilitando despliegue en 1-2 GPUs de 48-80 GB; Q4_K_M y superiores requieren más VRAM.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200; para GGUF de baja cuantización, RTX 4090 24 GB o RTX 6000 Ada 48 GB pueden ser insuficientes para las cuantizaciones altas.
- ¿Cabe en GPU de consumo? Solo con cuantizaciones GGUF muy agresivas (IQ2_XS/IQ3_M) y probablemente con offloading a RAM; no es un modelo para una única GPU de consumo en FP8.
- Opciones de despliegue: vLLM (recomendado, FP8 nativo), llama.cpp, Ollama, LM Studio, OpenRouter (tag `openrouter`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | 179.999.981.459 | no disponible | apache-2.0 | Hugging Face, GGUF, OpenRouter |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento fiable.

## Limitaciones y advertencias

- El modelo es "abliterated" y "uncensored": el rechazo está atenuado quirúrgicamente, lo que puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; requiere moderación externa en producción.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`); deben tomarse con cautela.
- Idiomas limitados a inglés, chino y ruso; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin confirmación.
- Riesgo de alucinación inherente a los modelos de lenguaje; el 34,8 % en GPQA Diamond y el 51,3 % en MMLU-Pro indican un rendimiento moderado en conocimiento experto.
- El autor advierte que los cuantizadores automáticos de terceros degradan la ortogonalidad del subespacio Lancet y recomienda usar exclusivamente los GGUF oficiales con receta CKA.
- El modelo base Qwen/Qwen3.8-Flash-Next tiene su propia licencia y términos; aunque el fine-tune se declara apache-2.0, conviene verificar la compatibilidad de la licencia base para uso comercial.
- Proyecto de un solo investigador: soporte, mantenimiento y actualizaciones pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoría: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- DOI: https://doi.org/10.5281/zenodo.24705758
