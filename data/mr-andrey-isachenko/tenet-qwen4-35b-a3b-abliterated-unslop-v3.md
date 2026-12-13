# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 es un ajuste fino (finetune) del modelo Qwen4-35B-A3B de Alibaba, desarrollado por el autor independiente mr-andrey-isachenko dentro del proyecto Tenet Lab. Su objetivo es restaurar el comportamiento del modelo base tras eliminar los mecanismos de rechazo (de-refusal, conocido como "abliteration") y reducir el estilo verboso o "slop" en las respuestas, sin provocar el deterioro del razonamiento que suele acompañar a una abliteration ingenua. El trabajo se realiza mediante el motor propietario Lancet y se finaliza con un entrenamiento GRPO con compuertas (gated unslop GRPO).

Se distribuye como un checkpoint completo en safetensors BF16, acompañado de un LoRA nativo en formato GGUF de 281 KB y una escalera CKA-GGUF. El repositorio no incluye código personalizado, no requiere `trust_remote_code` ni `auto_map`, por lo que puede cargarse directamente en vLLM, proveedores de OpenRouter, GGUF y MLX.

El modelo está pensado para casos de uso agénticos, tool calling y generación de código, con soporte de decodificación especulativa mediante MTP (multi-token prediction). Se publica bajo licencia Apache 2.0 y declara soporte para inglés, chino y ruso. El checkpoint real contiene 56.823.261.843 parámetros (unos 56,8 mil millones), aunque la nomenclatura del nombre alude a 35B-A3B, lo que sugiere una arquitectura MoE con aproximadamente 3 mil millones de parámetros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe) con MTP y decodificacion especulativa |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | ~3 mil millones (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint completo), FP8 (tag), GGUF (LoRA nativo y escalera CKA-GGUF) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) identificada en los tags como `qwen4_moe`, con capacidades multimodales de entrada imagen-texto (`image-text-to-text`) y soporte de decodificación especulativa mediante MTP. El ajuste fino se realiza en tres fases según la model card: una intervención quirúrgica de de-refusal y de-slop mediante el motor Lancet, seguida de un entrenamiento GRPO con compuertas para consolidar el comportamiento "unslop", y finalmente la exportación a un checkpoint completo BF16. Los datasets empleados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, todos del mismo autor.

La innovación principal declarada es preservar el razonamiento durante la abliteration, evitando el daño cognitivo típico de las técnicas de de-refusal naive. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases adicionales de RLHF o DPO más allá del GRPO mencionado. El modelo se distribuye sin código personalizado, lo que facilita su integración directa en stacks estándar de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático y resolución de problemas (MATH-500, GSM8K).
- Generación y asistencia de código, con soporte para SQL (dataset Incident-SQL-RLVR).
- Tool calling y function calling, orientado a flujos agénticos.
- Razonamiento multi-paso y comportamiento agéntico.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`).
- Soporte multilingüe en inglés, chino y ruso.
- Decodificación especulativa mediante MTP para acelerar la inferencia.
- Comportamiento de de-refusal: responde a peticiones que el modelo base rechazaría, manteniendo el razonamiento.
- Estilo de respuesta "unslop": menos verboso y más directo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio y un estilo de respuesta directo, adecuado para entornos donde la verbosidad excesiva degrada la experiencia del usuario.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o completar código, incluyendo consultas SQL en contextos de análisis de incidentes.
- Agentes autónomos multi-paso: su orientación agéntica y su soporte de function calling lo hacen apto para orquestar tareas que requieren varias llamadas a herramientas y razonamiento encadenado.
- Asistencia matemática y analítica: con resultados declarados de 86,8 % en MATH-500 y 94,9 % de precisión en GSM8K, puede emplearse en tutoría o resolución de problemas cuantitativos.
- Procesamiento de documentos con imagen y texto: al aceptar entradas imagen-texto, sirve para extraer información de capturas, formularios o diagramas combinados con instrucciones textuales.
- Investigación sobre alineación y seguridad: su naturaleza "abliterated" lo convierte en una herramienta para estudiar el comportamiento de modelos sin mecanismos de rechazo y evaluar riesgos asociados.
- Despliegue en proveedores cloud: al ser compatible con vLLM y OpenRouter, puede servirse como endpoint gestionado para aplicaciones que requieran baja latencia mediante decodificación especulativa.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,785582 |
| IFEval | Instruction-level Strict Accuracy | 0,85012 |
| MATH-500 | Accuracy | 0,868 |
| GSM8K | Strict Match | 0,854435 |
| GSM8K | Accuracy | 0,949204 |
| GSM8K | Flexible Extract | 0,949204 |
| GPQA Diamond | Accuracy (zero-shot) | 0,69697 |
| MMLU-Pro | Accuracy | 0,764881 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos ni datos de HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113 GB (el repositorio ocupa 113,7 GB), por lo que requiere múltiples GPU o una GPU de gran capacidad.
- En FP8, la huella se reduce aproximadamente a la mitad, en torno a 57 GB, lo que permite desplegarlo en una sola A100 80 GB o H100 80 GB.
- No cabe en GPU de consumo en BF16 ni en FP8 con cuantizaciones de 8 bits; sería necesario recurrir a cuantizaciones GGUF de 4 bits o inferiores para acercarse a 24 GB, aunque no se confirman tamaños exactos en la información disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 no serían suficientes en BF16).
- Opciones de despliegue: vLLM (soporte declarado), proveedores de OpenRouter, llama.cpp/GGUF (LoRA nativo y escalera CKA-GGUF), MLX.
- Latencia y throughput: no disponibles; el soporte de decodificación especulativa mediante MTP debería mejorar el throughput respecto a un modelo denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 | ~56,8 B totales (MoE, ~3 B activos) | no disponible | Apache 2.0 | Finetune abliterated con GRPO y soporte multimodal |
| Qwen4-35B-A3B (base) | ~56,8 B totales (MoE, ~3 B activos) | no disponible | Apache 2.0 | Modelo base sin abliteration; mantiene rechazos |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Modelo "abliterated": responde a peticiones que el modelo base rechazaría, lo que incrementa el riesgo de generar contenido dañino, sesgado o inseguro en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- El estilo "unslop" puede reducir la verbosidad pero también omitir matices o advertencias relevantes.
- Soporte idiomático limitado a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- La longitud de contexto no se especifica en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede conllevar riesgos reputacionales y de cumplimiento según el sector.
- El tamaño del checkpoint (~113 GB en BF16) limita su despliegue a infraestructura de gama alta.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24845085
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Space de auditoría FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
