# mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3

## Resumen

Tenet-106B-A12B-GLM4.5-Unslop-v3 es un ajuste fino (fine-tune) del modelo MoE `zai-org/GLM-4.5-Air` desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko. El modelo aplica una técnica propietaria denominada Lancet, consistente en una cirugía de subespacio bi-proyectada que preserva la norma para eliminar la dirección de rechazo tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), seguida de un pase de GRPO con compuertas de recompensa orientado a penalizar patrones de texto redundante ("slop"). El resultado se exporta como checkpoint FP8 (E4M3) listo para proveedores.

Arquitectónicamente hereda el diseño de GLM-4.5-Air: un transformer con mezcla de expertos (MoE) de 110.468.824.832 parámetros totales y aproximadamente 12B activos por token, con capacidades agénticas, tool calling y decodificación especulativa mediante MTP (multi-token prediction). El modelo se distribuye bajo licencia Apache 2.0 y sin código personalizado ni `trust_remote_code`, lo que permite desplegarlo directamente en vLLM, OpenRouter, llama.cpp/Ollama y MLX.

Su relevancia actual radica en que ofrece una variante "abliterated" (sin censura) del GLM-4.5-Air manteniendo, según el autor, la capacidad de razonamiento y de generación de código del modelo base, además de una escalera completa de cuantizaciones GGUF protegidas con CKA para despliegue en hardware de consumo. Es un modelo orientado a inglés, chino y ruso, con 2.050 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe), fine-tune de zai-org/GLM-4.5-Air |
| Parametros totales | 110.468.824.832 |
| Parametros activos | aproximadamente 12B (denominacion A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo; GGUF: IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de GLM-4.5-Air, un transformer con mezcla de expertos de 106B parámetros totales y 12B activos. Sobre esa base se aplica el motor Lancet, que realiza una cirugía de subespacio que preserva la norma de forma bi-proyectada: identifica la dirección de rechazo en las proyecciones de entrada y salida, elimina el componente en ambas direcciones y restaura exactamente la norma residual para mantener las magnitudes de activación y las distribuciones de tokens posteriores en la variedad original del modelo. Según el autor, esto evita la degradación típica de la abliteración ingenua.

Tras la cirugía se ejecuta un pase de GRPO (Group Relative Policy Optimization) con compuertas de recompensa ("gated unslop GRPO") que penalizan patrones de prosa redundante, vocabulario grandilocuente y preámbulos moralizantes únicamente en las regiones donde la cirugía debilitó el circuito de rechazo, con el objetivo de reforzar el razonamiento y la codificación del modelo base en lugar de dañarlos. El autor menciona el uso de los datasets Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, aunque no se detalla el número de tokens de entrenamiento ni la composición exacta del corpus. El modelo conserva la decodificación especulativa mediante MTP (multi-token prediction) del base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (resultados declarados en MATH-500, GSM8K y GPQA Diamond).
- Generación de código y tareas de SQL (el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en escenarios de incidentes SQL).
- Tool calling y function calling, con etiquetas de modelo orientadas a uso agéntico.
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingües en inglés, chino y ruso.
- Modo "uncensored" / abliterated: reducción quirúrgica de la dirección de rechazo.
- Decodificación especulativa mediante MTP para acelerar la inferencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en OpenRouter.

## Casos de uso

- Agentes autónomos de resolución de incidencias: el modelo puede encadenar tool calling y razonamiento multi-paso para diagnosticar y corregir fallos, apoyándose en el entrenamiento específico sobre el dataset Tenet-Incident-SQL-RLVR para escenarios de bases de datos.
- Generación y revisión de SQL en producción: dado su entrenamiento orientado a incidentes SQL, encaja en pipelines de validación de consultas y análisis de errores en entornos de datos.
- Asistencia conversacional multi-turno sin restricciones de contenido: útil en entornos de investigación donde se requiere explorar respuestas sin las negativas por defecto del modelo base, manteniendo el razonamiento.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y su naturaleza agéntica permiten integrarlo en flujos automatizados de revisión, parcheo y generación de tests.
- Razonamiento matemático asistido: con un 75,6% en MATH-500 declarado, sirve para tutoría o verificación de cálculos en dominios técnicos.
- Despliegue en hardware de consumo: la escalera GGUF (desde IQ2_XS hasta Q8_0) permite ejecutarlo en estaciones de trabajo con VRAM limitada mediante llama.cpp, Ollama o LM Studio.
- Servicio de inferencia gestionado: el checkpoint FP8 E4M3 sin código personalizado se integra directamente en vLLM y en proveedores de OpenRouter para servir a múltiples usuarios.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals sobre vLLM, 3.566 prompts), no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,824399 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,784685 |
| GSM8K | Accuracy / Flexible Extract | 0,887794 |
| GPQA Diamond | Accuracy / Zero-shot | 0,414141 |
| MMLU-Pro | Accuracy | 0,462302 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 (E4M3) de 110B parámetros totales requiere del orden de 110 GB solo para pesos; con overhead de contexto y caché KV conviene reservar 130-150 GB. Las cuantizaciones GGUF reducen el requisito: Q4_K_M ronda los 60-65 GB, IQ2_XS puede situarse en torno a 35-40 GB (estimaciones a partir del tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: para FP8, H100 80GB (una o dos), H200, A100 80GB en configuración multi-GPU; para GGUF Q4_K_M, dos RTX 4090 de 24 GB o una RTX 6000 Ada de 48 GB.
- ¿Cabe en GPU de consumo? Solo en cuantizaciones muy bajas (IQ2_XS/IQ3_M) y repartiendo capas entre varias GPU; una única RTX 4090 de 24 GB no es suficiente para el modelo completo.
- Opciones de despliegue: vLLM (recomendado para FP8), llama.cpp, Ollama, LM Studio, MLX, OpenRouter como proveedor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-106B-A12B-GLM4.5-Unslop-v3 | 110,5B | ~12B | no disponible | Apache 2.0 | Fine-tune abliterated de GLM-4.5-Air, FP8 y GGUF |
| zai-org/GLM-4.5-Air | ~106B | ~12B | no disponible | no disponible | Modelo base original, con rechazo por defecto |
| No disponible | - | - | - | - | No se dispone de datos de otras alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La abliteración elimina la dirección de rechazo: el modelo puede generar contenido sensible, ofensivo o inseguro sin las salvaguardas del base; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; el 46,2% en MMLU-Pro y el 41,4% en GPQA Diamond indican un rendimiento moderado en conocimiento factual y científico avanzado.
- Idiomas limitados a inglés, chino y ruso; no se declara soporte de castellano.
- La longitud de contexto no está especificada en la información disponible; conviene verificarla antes de diseñar flujos con ventanas largas.
- El autor advierte que los cuantizadores automáticos de terceros degradan la ortogonalidad del subespacio Lancet al comprimir uniformemente las compuertas del router MoE; recomienda usar exclusivamente los GGUF oficiales protegidos con CKA.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la naturaleza "uncensored" trasladan al desplegador la responsabilidad sobre el contenido generado.
- Proyecto mantenido por una sola persona: riesgo de soporte limitado y de que las actualizaciones cesen.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab T4: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Space inspector FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset contrast: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset unslop arena: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset incident SQL: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
