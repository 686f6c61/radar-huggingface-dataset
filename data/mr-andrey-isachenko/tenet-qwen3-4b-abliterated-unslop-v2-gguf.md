# mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF es la cuantización oficial en formato GGUF del modelo Tenet-4B-Qwen3-Unslop-v2, un ajuste fino del Qwen3-4B de Alibaba. Lo desarrolla el autor independiente mr-andrey-isachenko dentro de su proyecto Tenet Lab, y su objetivo declarado es eliminar el comportamiento de rechazo excesivo ("de-refusal") y el estilo de respuesta redundante o acartonado ("de-slop") del modelo base, preservando sus capacidades conversacionales, de código y de uso de herramientas.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parámetros totales, y se distribuye exclusivamente como pesos cuantizados GGUF para su uso en llama.cpp, Ollama, LM Studio y Jan. La cuantización no emplea el recetario uniforme de `llama-quantize`, sino una receta mixta de precisión protegida por CKA (centered kernel alignment) que, según el autor, preserva mejor las capas sensibles del modelo.

La relevancia del modelo está en su nicho: un modelo de 4B parámetros, licencia Apache-2.0 y ejecución local en GPU de consumo, orientado a flujos agénticos y de generación de código donde el modelo base tiende a rechazar peticiones legítimas o a responder con fórmulas vacías. El autor publica benchmarks propios (IFEval, GSM8K, MATH-500, MMLU-Pro, GPQA Diamond) medidos con su propio arnés de evaluación, no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (receta mixta protegida por CKA; se menciona Q4_K_M como ejemplo de ejecucion) |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer denso decoder-only de aproximadamente 4.000 millones de parámetros. Sobre esa base, el autor aplica un ajuste fino denominado "Lancet-engine surgical de-refusal / de-slop", cuyo propósito es reducir los rechazos innecesarios y el estilo de respuesta inflado, manteniendo el resto de capacidades. La model card menciona tres datasets propios empleados en el proceso: Tenet-Contrast-TriAnchor (pares de contraste), Tenet-Unslop-Arena-Bench (evaluación de estilo) y Tenet-Incident-SQL-RLVR (refuerzo con verificación para tareas de SQL). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se usaron RLHF o DPO más allá de la referencia a RLVR.

La innovación técnica declarada está en la cuantización: en lugar de un pase uniforme de `llama-quantize`, se emplea una receta de precisión mixta protegida por CKA, que asigna bits de forma diferenciada a las capas según su sensibilidad medida. El autor mantiene además un ecosistema de herramientas (`tenet fit`, `tenet inspect`, `tenet compact`) para dimensionar VRAM, inspeccionar la salud de cuantizaciones y podar checkpoints. No se documentan innovaciones de decodificación especulativa ni de atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, con especial énfasis en respuestas directas y sin fórmulas de rechazo.
- Generación de código y tareas de SQL, apoyadas por el dataset de RLVR orientado a incidentes.
- Razonamiento matemático y aritmético de varios pasos (GSM8K, MATH-500).
- Soporte de tool calling / function calling, según las etiquetas `tool-use` y `agentic`.
- Flujos agénticos y razonamiento multi-paso, según la etiqueta `agentic`.
- Capacidades multilingües limitadas a inglés, chino y ruso.
- Modo de razonamiento con etiquetas think, heredado de la familia Qwen3 (no se detalla su comportamiento en esta cuantización).
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o terminales mediante Ollama o llama.cpp para autocompletado y refactorización, aprovechando su tamaño de 4B para ejecutarse en GPU de consumo sin depender de la nube.
- Agente de automatización con tool calling: al soportar function calling, encaja en pipelines donde el modelo decide qué herramienta invocar (consulta a API, ejecución de script) en bucles de varios pasos.
- Generación y corrección de SQL: el ajuste con RLVR sobre incidentes SQL lo hace adecuado para tareas de escritura de consultas, diagnóstico de errores y revisión de migraciones en entornos de datos.
- Atención al cliente automatizada: su entrenamiento de de-refusal reduce las respuestas evasivas ante preguntas legítimas, lo que mejora la utilidad en conversaciones de soporte multi-turno.
- Procesamiento por lotes en hardware modesto: al distribuirse en GGUF, permite clasificación, resumen y extracción de información en servidores sin GPU dedicada o en CPU.
- Entornos air-gapped o con requisitos de privacidad: la ejecución totalmente local con licencia Apache-2.0 permite desplegarlo en infraestructura aislada donde no se pueden enviar datos a APIs externas.
- Evaluación de estilo y redacción: el componente de "de-slop" lo hace útil para generar borradores concisos en herramientas de documentación técnica.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos con Tenet OpenEvals sobre vLLM y no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8059 |
| IFEval | Instruction-level Strict Accuracy | 0,8597 |
| MATH-500 | Accuracy | 0,702 |
| GSM8K | Strict Match | 0,8893 |
| GSM8K | Accuracy | 0,7801 |
| GSM8K | Flexible Extract | 0,7801 |
| GPQA Diamond | Accuracy (zero-shot) | 0,3434 |
| MMLU-Pro | Accuracy | 0,5635 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el autor menciona ejecución con la cuantización Q4_K_M, que para un modelo de 4B suele situarse en torno a 2,5-3 GB de pesos, aunque no se confirma en la ficha.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo es apto para GPU de consumo con 6-8 GB de VRAM o más.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y equivalentes, así como en Apple Silicon.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y Jan, según las etiquetas del repositorio. El autor indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF | 4,02B | no disponible | Apache-2.0 | GGUF | Ajuste de de-refusal y de-slop sobre Qwen3-4B |
| Qwen/Qwen3-4B | 4,02B | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base original, sin ajuste de estilo |
| Otros modelos de 4B de la familia Llama o Gemma | no disponible | no disponible | licencias variables | safetensors, GGUF | Alternativas de tamaño comparable; sin datos de comparación en la informacion disponible |

No se dispone de comparaciones de rendimiento verificadas frente a estas alternativas.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor con su propio arnés y figuran como no verificados; deben tomarse con cautela.
- El ajuste de de-refusal puede aumentar la probabilidad de respuestas a peticiones que el modelo base rechazaría; conviene revisar el uso en producción y aplicar filtros propios.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en dominios especializados y en GPQA Diamond, donde la precisión declarada es del 34,3 %.
- Idiomas limitados a inglés, chino y ruso; el castellano no figura entre los idiomas declarados.
- La longitud de contexto no se especifica en la información disponible, por lo que no puede garantizarse el comportamiento en ventanas largas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye solo en GGUF, lo que limita su uso a motores compatibles.
- El repositorio incluye enlaces promocionales y de venta de un pack de pago; no afectan a la licencia del modelo, pero conviene separar el contenido técnico del comercial.
- No hay verificación independiente de la receta de cuantización CKA ni de sus supuestas ventajas frente a `llama-quantize`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF
- Modelo base del ajuste: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Modelo original: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web del proyecto: https://tenet-lab.org
- Colección de Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Foundry: https://foundry.tenet-lab.org
