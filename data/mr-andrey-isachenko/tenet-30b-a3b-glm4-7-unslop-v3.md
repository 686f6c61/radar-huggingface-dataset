# mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3 es un ajuste fino del modelo zai-org/GLM-4.7-Flash desarrollado por el laboratorio independiente mr-andrey-isachenko. El modelo parte de una arquitectura MoE (Mixture of Experts) con 31.221.488.576 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, y se distribuye bajo licencia Apache 2.0. Su propuesta central es un proceso de "cirugía" denominado Lancet que elimina direccionalmente el comportamiento de rechazo (de-refusal) y el estilo redundante ("slop") mediante una proyección bi-direccional que preserva la norma de las activaciones, seguido de un pase de GRPO con puertas de recompensa selectivas.

El modelo se publica como checkpoint FP8 (E4M3) listo para proveedores, sin código personalizado, sin `trust_remote_code` y sin `auto_map`, de modo que puede cargarse directamente en vLLM, OpenRouter, llama.cpp (GGUF) y MLX. Incluye además variantes oficiales GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX-4bit publicadas en repositorios complementarios, así como soporte de decodificación especulativa mediante MTP (multi-token prediction).

Es relevante para desarrolladores que necesitan un modelo de ~30B con comportamiento menos restrictivo en generación de contenido, conservando capacidades de razonamiento, matemáticas, código y uso de herramientas. Los benchmarks declarados por el autor sitúan IFEval en 0,776 de precisión estricta a nivel de prompt y GSM8K en 0,850, con un rendimiento más modesto en GPQA Diamond (0,313) y MMLU-Pro (0,583).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo `glm4_moe_lite` (transformer con mezcla de expertos), según tag de Hugging Face |
| Parámetros totales | 31.221.488.576 |
| Parámetros activos | aproximadamente 3.000 millones (denominación A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (E4M3) nativo; GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MLX-4bit |
| Idiomas soportados | inglés, chino y ruso (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 E4M3); GGUF en repositorio complementario; MLX-4bit en repositorio complementario |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base GLM-4.7-Flash, con 31.221 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño. Sobre esa base se aplica el motor de cirugía Lancet, descrito por el autor como una operación de subespacio bi-proyectada que preserva la norma: la dirección de rechazo se identifica tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), se elimina en ambas direcciones y se restaura exactamente la norma residual, de modo que las magnitudes de activación y las distribuciones de tokens aguas abajo permanecen en la variedad original.

Tras la cirugía se aplica un pase de GRPO ("gated unslop GRPO") cuyas puertas de recompensa penalizan patrones de estilo redundante (prosa ampulosa, vocabulario de "tapiz", preámbulos moralizantes) únicamente en las regiones donde la cirugía debilitó los circuitos de rechazo, con el objetivo de reforzar el razonamiento y la codificación del modelo base en lugar de degradarlos. El autor declara el uso de tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del corpus. El modelo soporta decodificación especulativa mediante MTP (multi-token prediction).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas matemáticos (GSM8K, MATH-500).
- Generación de código y tareas de ingeniería de software.
- Uso de herramientas y function calling (etiquetas `tool-use`, `agentic`).
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingües en inglés, chino y ruso.
- Comportamiento "abliterated"/"uncensored": menor tendencia al rechazo en contenido sensible.
- Soporte de decodificación especulativa con MTP para acelerar la inferencia.
- Compatibilidad con endpoints de proveedores (tag `endpoints_compatible`).

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD y asistentes de IDE, apoyándose en su soporte de tool calling y en el formato FP8 para servir con vLLM a bajo coste por token.
- Agentes autónomos multi-paso: la combinación de razonamiento, uso de herramientas y comportamiento menos restrictivo permite construir agentes que ejecutan tareas encadenadas sin bloqueos por rechazo prematuro.
- Atención al cliente automatizada: conversaciones multi-turno en inglés, chino o ruso, con la ventana de contexto del base GLM-4.7-Flash (no confirmada en la ficha) para mantener historial extenso.
- Asistencia en investigación y redacción técnica: generación de texto largo con menor sesgo hacia preámbulos moralizantes, útil en dominios donde el modelo base tiende a sermonear.
- Análisis y generación de SQL: el autor incluye un dataset específico de RLVR para incidentes SQL (Tenet-Incident-SQL-RLVR), lo que sugiere un ajuste orientado a consultas y diagnóstico de bases de datos.
- Despliegue en hardware de consumo: mediante los GGUF oficiales (Q4_K_M, Q5_K_M) o MLX-4bit para Apple Silicon, permite ejecutar un MoE de 30B en estaciones de trabajo y Macs con memoria unificada.
- Evaluación de seguridad y alineamiento: el checkpoint FP8 y el espacio "FP8 & Abliteration Inspector" permiten auditar el efecto de la cirugía Lancet sobre las activaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GSM8K | Flexible Extract | 0,849886 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado en la información disponible resultados de HumanEval ni comparativas oficiales frente a modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa aproximadamente 31 GB en pesos (31.221 millones de parámetros a 1 byte por parámetro), más overhead de activaciones y caché KV. El repositorio completo pesa 73,9 GB, lo que sugiere que incluye múltiples formatos o pesos sin cuantizar.
- GPU recomendadas: para FP8 nativo, GPUs con soporte FP8 (H100, H200, L40S, A100 con emulación). Para GGUF Q4_K_M, una RTX 4090 (24 GB) puede quedar justa; se recomienda Q4_XS o IQ4_XS y offload parcial. Q5_K_M y superiores requieren 32 GB o más.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF Q4 en GPUs de 24 GB con offload parcial, y en Macs con memoria unificada mediante MLX-4bit.
- Opciones de despliegue: vLLM (recomendado por el autor), llama.cpp, Ollama, LM Studio, MLX, proveedores OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada; el uso de MTP para decodificación especulativa y la activación de solo ~3B parámetros por token deberían reducir el coste frente a un denso de 30B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | 31,2B | ~3B | no disponible | Apache 2.0 | Fine-tune abliterated de GLM-4.7-Flash con GRPO |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva; comportamiento alineado estándar |
| Alternativas de ~30B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El proceso de abliteration elimina deliberadamente los mecanismos de rechazo; el modelo puede generar contenido que el base rechazaría, con implicaciones legales y de seguridad en producción.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en la model card).
- GPQA Diamond (0,313) y MMLU-Pro (0,583) indican un rendimiento moderado en conocimiento científico y razonamiento avanzado; no es adecuado como modelo de referencia en dominios de alta especialización sin validación adicional.
- Riesgo de alucinación inherente a modelos de este tamaño; la reducción de rechazos puede aumentar la confianza en respuestas incorrectas.
- Idiomas soportados limitados a inglés, chino y ruso; el castellano no está declarado oficialmente.
- Longitud de contexto no confirmada en la información disponible.
- El autor advierte que cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet y los routers MoE; recomienda usar exclusivamente los GGUF oficiales con protección CKA.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin alineamiento de seguridad requiere mitigaciones propias (filtros, moderación, políticas de uso).
- Proyecto de un solo investigador; no hay garantía de mantenimiento, soporte ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Pesos MLX-4bit oficiales: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Código y reporte técnico: https://github.com/mrAndreyIsachenko/tenet-lab
- Espacio de auditoría FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
