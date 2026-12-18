# mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2

## Resumen
Tenet-14B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen/Qwen3-14B, desarrollado por mr-andrey-isachenko (proyecto Tenet Lab), orientado a reducir el "slop" (texto genérico, relleno y rechazos innecesarios) en generación creativa y conversacional, manteniendo capacidades de razonamiento, uso de herramientas y código. Se distribuye con licencia Apache-2.0 y pesos en safetensors, además de una escalera oficial de cuantizaciones GGUF en un repositorio complementario para llama.cpp, Ollama y LM Studio.

El modelo conserva la base Qwen3 de 14B parámetros (14.768.307.200 pesos según metadatos del Hub), con etiquetas think para modo de razonamiento, y ha sido trabajado con técnicas que el autor denomina Lancet, CKA y Unslop v2, más entrenamiento con GRPO sobre datasets propios (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR). Su relevancia actual reside en la propuesta de una variante "des-sloppeada" y orientada a agentes, con métricas de tasa de slop y rechazo en escritura creativa y evaluación de instrucciones, publicada junto a un informe de sistemas con DOI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 en repositorio complementario) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-14B, un transformer decoder-only denso de aproximadamente 14,8 mil millones de parámetros. Sobre esa base, el autor aplica un proceso propio denominado Tenet v2 (etiquetas H15, H16, H14+ y H17) que combina técnicas de "unslop" y protección de subespacios (Lancet, CKA) para reducir texto de relleno y rechazos, junto con entrenamiento por refuerzo con GRPO sobre datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La model card menciona además el uso de etiquetas think para el modo de razonamiento heredado de Qwen3.

Las notas del autor indican que las variantes BF16/FP8 pasan los criterios de readiness declarados (Crest=3,5974 < 25,0; re-leakage FP8=2,5898 %) y que las cuantizaciones GGUF oficiales emplean una receta de subespacio quirúrgico protegida por CKA, advirtiendo de que los cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF/DPO adicionales.

## Capacidades
- Generación de texto conversacional y escritura creativa con baja tasa de slop y rechazo (0,0833 en EQ-Bench Creative Writing & Slop según el autor).
- Razonamiento con modo "thinking" mediante etiquetas think.
- Uso de herramientas y function calling, orientado a flujos agénticos (etiquetas agentic y tool-use).
- Generación de código y tareas de SQL (dataset Tenet-Incident-SQL-RLVR).
- Seguimiento de instrucciones evaluado con IFEval.
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Compatibilidad con text-generation-inference y endpoints compatibles.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un tono menos genérico gracias al ajuste "unslop", reduciendo respuestas de relleno y rechazos innecesarios en consultas legítimas.
- Asistentes de escritura creativa: su métrica de slop y rechazo en EQ-Bench lo hace adecuado para generación de ficción, guiones o copy donde el texto genérico es un problema habitual.
- Agentes con uso de herramientas: las etiquetas agentic y tool-use indican soporte para function calling, útil en pipelines que requieren decidir y ejecutar llamadas a APIs.
- Análisis de incidentes y consultas SQL: el entrenamiento con Tenet-Incident-SQL-RLVR apunta a escenarios de diagnóstico y generación de consultas de solo lectura en entornos de datos.
- Generación de código asistida: puede integrarse en editores o pipelines de CI/CD para sugerencias y revisión, con la cautela de validar sus salidas dado el bajo rendimiento observado en GSM8K.
- Despliegue en local o edge: la disponibilidad de GGUF (IQ4_XS a Q8_0) permite ejecutarlo en estaciones de trabajo con GPU de consumo o Mac mediante llama.cpp, Ollama o LM Studio.
- Evaluación de instrucciones y formato: útil como base para tareas de seguimiento de instrucciones estructuradas, aunque con rendimiento moderado en IFEval según los datos del autor.

## Benchmarks y rendimiento
Resultados declarados por el autor (model-index, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 28-30 GB en BF16 para los 14,8B parámetros; alrededor de 15 GB en FP8; entre 8 y 10 GB en cuantizaciones GGUF de 4 bits (Q4_K_M, IQ4_XS); y en torno a 16 GB en Q8_0.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16/FP8; RTX 4090 (24 GB) para FP8 o cuantizaciones de 8 bits; RTX 3090/4080 para GGUF de 4-5 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y similares con cuantizaciones GGUF de 4 bits; también en Mac con memoria unificada de 16 GB o más.
- Opciones de despliegue: vLLM (usado por el autor en sus evaluaciones), text-generation-inference, llama.cpp, Ollama y LM Studio con los GGUF oficiales del repositorio complementario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 | 14,8B | No disponible | Apache-2.0 | Ajuste "unslop" de Qwen3-14B con GRPO y GGUF oficiales |
| Qwen/Qwen3-14B | 14,8B | No disponible en esta ficha | Apache-2.0 | Modelo base; sin el ajuste específico de reducción de slop |
| Qwen2.5-14B-Instruct | 14,8B (aprox.) | Hasta 128K en su model card oficial | Apache-2.0 | Alternativa generalista de la misma familia y tamaño |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community License | Menor tamaño, licencia con restricciones comerciales adicionales |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación: como todo modelo de 14B, puede generar contenido incorrecto; los bajos resultados en GSM8K (0,05 en accuracy estricta) sugieren poca fiabilidad en razonamiento matemático sin verificación.
- Rendimiento moderado en IFEval (0,25 prompt-level strict), lo que indica seguimiento de instrucciones poco consistente en formatos estrictos.
- Idiomas limitados a inglés, chino y ruso según la model card; no hay soporte declarado para español.
- Las cuantizaciones GGUF de terceros pueden degradar el modelo; el autor recomienda usar exclusivamente las oficiales protegidas por CKA.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- La model card incluye avisos y enlaces promocionales (packs de pago, créditos, auditorías); conviene separar el contenido técnico de la promoción.
- Licencia Apache-2.0 permite uso comercial, pero deben revisarse las obligaciones de atribución y las condiciones de los datasets derivados si se redistribuye.
- No se dispone de información sobre longitud de contexto efectiva, sesgos específicos ni evaluación de seguridad independiente.

## Enlaces
- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Colección Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- DOI paper v4: https://doi.org/10.5281/zenodo.24945467
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
