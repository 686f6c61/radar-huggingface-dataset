# mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3

## Resumen

Tenet-106B-A12B-GLM4.5-Unslop-v3 es un ajuste fino del modelo MoE `zai-org/GLM-4.5-Air`, desarrollado por el laboratorio independiente Tenet (mr-andrey-isachenko). El modelo parte de los 110.468.824.832 parámetros reales del checkpoint base (106B nominales, 12B activos por token) y aplica una cirugía de subespacio denominada Lancet, orientada a eliminar comportamientos de rechazo y respuestas redundantes ("slop"), seguida de un entrenamiento GRPO con compuertas y exportación a FP8 (E4M3) listo para proveedores de inferencia.

La relevancia del modelo radica en su enfoque de ingeniería: no introduce código personalizado ni requiere `trust_remote_code`, de modo que el repositorio se integra directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. Está pensado para cargas agénticas con tool calling, generación de código y conversación multi-turno, e incluye soporte de decodificación especulativa mediante MTP (multi-token prediction).

El autor lo publica bajo licencia Apache 2.0 con pesos en safetensors y una escalera oficial de cuantizaciones GGUF en un repositorio complementario. Los idiomas declarados son inglés, chino y ruso. Se trata de un modelo de nicho, con 2.525 descargas y sin likes en el momento de la consulta, lo que conviene tener en cuenta al evaluar su madurez en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe) con MTP para decodificacion especulativa |
| Parametros totales | 110.468.824.832 (106B nominales) |
| Parametros activos | 12B (A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo; GGUF oficial: IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 E4M3); GGUF en repositorio complementario |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts de GLM-4.5-Air, con 106B parámetros totales y 12B activos por token, e incorpora predicción multi-token (MTP) que habilita decodificación especulativa. Sobre esa base, el autor aplica el motor Lancet: una cirugía de subespacio bi-proyectada que preserva la norma, identificando la dirección de rechazo tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), eliminando el componente de forma bidireccional y restaurando exactamente la norma residual para mantener las magnitudes de activación y las distribuciones de tokens posteriores en la variedad original.

Tras la cirugía se ejecuta un GRPO de "unslop" con compuertas, orientado a preferencias, y el checkpoint se exporta en FP8 (E4M3). El autor advierte que los cuantizadores uniformes genéricos comprimen las compuertas del router MoE de forma homogénea y degradan la ortogonalidad del subespacio Lancet, por lo que recomienda usar exclusivamente la escalera GGUF oficial con receta de subespacio quirúrgico protegido por CKA. Los datasets citados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR; no se especifica el volumen de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas (resultados declarados en MATH-500 y GSM8K).
- Generación de código y tareas de tipo SQL, con un dataset específico de RLVR para incidentes SQL.
- Tool calling y function calling, con etiqueta explícita `tool-use` y orientación agéntica.
- Razonamiento multi-paso y flujos de agente.
- Decodificación especulativa mediante MTP, que acelera la generación en vLLM.
- Modo de pensamiento (thinking) heredado del modelo base, con etiquetas think.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con tool calling para consultar sistemas internos, y su naturaleza MoE con 12B activos mantiene el coste por token contenido en despliegues con vLLM.
- Generación de código en producción: puede integrarse en pipelines de CI/CD para sugerir parches y generar tests, apoyándose en el soporte de function calling y en el MTP para reducir latencia.
- Agentes de operaciones con SQL: el ajuste incluye RLVR sobre incidentes SQL, lo que lo hace adecuado para asistentes que diagnostican y corrigen consultas en entornos de observabilidad.
- Asistentes de razonamiento matemático: con un 75,6 % en MATH-500 y un 88,8 % de exactitud en GSM8K, sirve para tutoría y verificación de cálculos paso a paso.
- Despliegue soberano en FP8: al no requerir código personalizado, encaja en infraestructuras con vLLM y proveedores compatibles con OpenRouter sin adaptaciones.
- Evaluación de instrucciones estrictas: su 82,4 % de precisión estricta a nivel de prompt en IFEval lo hace útil para tareas de formateo y cumplimiento de especificaciones.
- Ejecución local en hardware de consumo: la escalera GGUF oficial permite desplegarlo con llama.cpp, Ollama o LM Studio en equipos con VRAM limitada.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8244 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,7847 |
| GSM8K | Accuracy | 0,8878 |
| GSM8K | Flexible Extract | 0,8878 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4141 |
| MMLU-Pro | Accuracy | 0,4623 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa aproximadamente 110 GB de pesos, por lo que requiere al menos 120-140 GB de VRAM para FP8 sin cuantización adicional; el repositorio completo pesa 286,5 GB.
- GPU recomendadas: para FP8, múltiples A100 80 GB o H100 80 GB (2-4 unidades según paralelismo); para cuantizaciones GGUF, una sola GPU de 24 GB puede ejecutar Q4_K_M con offloading parcial.
- En GPU de consumo: Q4_K_M e inferiores caben en RTX 4090 (24 GB) y en equipos Apple Silicon con memoria unificada amplia; IQ2_XS permite presupuestos menores.
- Opciones de despliegue: vLLM (recomendado, con MTP y decodificación especulativa), llama.cpp, Ollama, LM Studio y proveedores de OpenRouter.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-106B-A12B-GLM4.5-Unslop-v3 | 106B | 12B | no disponible | Apache 2.0 | Fine-tune de GLM-4.5-Air con cirugía Lancet y GRPO |
| zai-org/GLM-4.5-Air | 106B | 12B | no disponible | no disponible en la informacion | Modelo base; sin ajuste de rechazo ni unslop |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cirugía de rechazo puede degradar salvaguardas de seguridad del modelo base; el autor no documenta evaluaciones de seguridad posteriores.
- Riesgo de alucinación inherente a los modelos generativos, agravado por el ajuste orientado a respuestas directas.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Cobertura lingüística limitada a inglés, chino y ruso; el castellano no está declarado.
- La longitud de contexto no se especifica en la información disponible.
- Los cuantizadores automáticos de terceros degradan el router MoE y el subespacio Lancet; solo se recomienda la escalera GGUF oficial.
- El modelo tiene un historial de adopción muy bajo (2.525 descargas, 0 likes) y procede de un laboratorio unipersonal, lo que implica menor soporte y validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Space de auditoría FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24845085
