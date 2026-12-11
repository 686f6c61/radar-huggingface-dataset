# Jacklu0831/deletion-tuning-masks

## Resumen

Deletion Tuning Masks es una colección de máscaras de pesos entrenadas por Jacklu0831 (con autores del paper Lu, Yang, Lasby, Pote, Ioannou y Ren) asociadas al artículo "The Surprising Effectiveness of Deleting Weights in LLM Post-Training", presentado en NeurIPS 2026. No es un modelo de lenguaje en sí, sino un conjunto de máscaras binarias que marcan qué pesos preentrenados de las proyecciones gate de las capas MLP deben eliminarse de un modelo base para obtener el modelo post-entrenado. Aplicando la máscara al modelo base se reproduce el efecto del post-entrenamiento (GRPO, SFT o SDFT) sin necesidad de conservar los pesos ajustados.

El repositorio incluye 14 máscaras que cubren modelos base de distintos tamaños (desde Qwen2.5-0.5B hasta Qwen3-30B-A3B-Base, pasando por Llama-3.2-1B, Llama-3.2-3B, Llama-3-8B y Qwen2.5-7B/14B) y tres regímenes de entrenamiento: GRPO sobre GSM8K y SimpleRL-Zoo, SFT sobre MMLU-Pro y BBEH, y SDFT sobre ToolAlpaca y Science. La relevancia reside en que demuestra que eliminar selectivamente pesos preentrenados puede sustituir total o parcialmente al ajuste fino clásico, reduciendo el coste de almacenamiento y despliegue del post-entrenamiento.

El tamaño total del repositorio es de 0,6 GB y los ficheros se distribuyen en formato safetensors. La licencia es "other" y cada máscara hereda la licencia del modelo base correspondiente (Llama 3.2 Community License, Meta Llama 3 Community License o Qwen Research License Agreement según el caso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Máscaras de pesos sobre proyecciones gate de MLP en transformers (Llama, Qwen2.5, Qwen3) |
| Parametros totales | No aplica (máscaras; el modelo base varía entre 0,5B y 30B-A3B) |
| Parametros activos | No aplica (heredado del modelo base; Qwen3-30B-A3B-Base es MoE con 3B activos) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (las máscaras se aplican antes de cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | other (cada máscara sigue la licencia de su modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Las máscaras actúan exclusivamente sobre las proyecciones gate de las capas MLP de los transformers base. Cada máscara es una selección binaria de pesos preentrenados que, al aplicarse, reproduce el modelo resultante de un proceso de post-entrenamiento. El método subyacente (Deletion Tuning) aprende qué pesos eliminar en lugar de aprender nuevos pesos, lo que reduce drásticamente el espacio de parámetros a almacenar. El repositorio cubre tres regímenes: GRPO (con datos de GSM8K y SimpleRL-Zoo), SFT (con MMLU-Pro y BBEH, generando una máscara por categoría o tarea) y SDFT (con ToolAlpaca y Science).

El paper asociado (arXiv:2611.10866) describe el hallazgo de que eliminar pesos preentrenados puede ser sorprendentemente efectivo como sustituto del post-entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si hubo etapas adicionales de RLHF o DPO más allá del GRPO y SFT indicados. La innovación técnica principal es la propia naturaleza del método: en lugar de ajustar pesos, se aprende una máscara de borrado sobre el modelo base.

## Capacidades

- Generación de texto: cada máscara reproduce el comportamiento del modelo base tras el post-entrenamiento correspondiente (GRPO, SFT o SDFT).
- Razonamiento matemático: las máscaras GRPO sobre GSM8K y SimpleRL-Zoo están orientadas a tareas de razonamiento.
- Conocimiento general: las máscaras SFT sobre MMLU-Pro cubren categorías de conocimiento académico.
- Razonamiento complejo: las máscaras SFT sobre BBEH abordan tareas de razonamiento de mayor dificultad.
- Tool calling / function calling: las máscaras SDFT sobre ToolAlpaca están específicamente entrenadas para uso de herramientas.
- Dominio científico: las máscaras SDFT sobre Science cubren tareas de ámbito científico.
- Aplicación sobre modelos base de distintos tamaños (0,5B a 30B-A3B), incluyendo arquitecturas MoE en el caso de Qwen3-30B-A3B-Base.
- Compatibilidad con Transformers y vLLM tras aplicar la máscara y guardar el modelo resultante.

## Casos de uso

- Investigación en post-entrenamiento eficiente: aplicar una máscara GRPO sobre Qwen2.5-7B y comparar el rendimiento con el ajuste fino completo para medir la eficacia del método de borrado de pesos.
- Despliegue de modelos post-entrenados con menor huella de almacenamiento: en lugar de guardar los pesos ajustados completos, se almacena la máscara y se reconstruye el modelo aplicándola al base, reduciendo el espacio en disco.
- Reproducibilidad de experimentos: las máscaras permiten reproducir exactamente los modelos post-entrenados del paper sin necesidad de reentrenar.
- Ajuste específico por tarea sin reentrenamiento: las máscaras SFT por categoría de MMLU-Pro y por tarea de BBEH permiten seleccionar el comportamiento deseado cambiando únicamente la máscara aplicada.
- Tool calling en producción: la máscara SDFT sobre ToolAlpaca para Qwen2.5-7B-Instruct permite desplegar un modelo orientado a function calling aplicando la máscara sobre el base.
- Evaluación comparativa de métodos de post-entrenamiento: usar las máscaras GRPO, SFT y SDFT sobre el mismo modelo base para comparar el efecto de cada régimen con un coste de almacenamiento mínimo.
- Experimentación con modelos MoE: la máscara sobre Qwen3-30B-A3B-Base permite estudiar el efecto del borrado de pesos en arquitecturas con mezcla de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base tras aplicar la máscara. Para Qwen2.5-0.5B, menos de 2 GB en FP16; para Qwen2.5-14B, en torno a 28 GB en FP16 o 14 GB en 8 bits; para Qwen3-30B-A3B-Base, aproximadamente 60 GB en FP16 (con 3B activos, el throughput es menor que el de un modelo denso de 3B pero la VRAM se aproxima a la de un 30B).
- GPU recomendadas: RTX 4090 (24 GB) para modelos hasta 7B-8B en FP16 o 14B en cuantización; A100 40/80 GB o H100 para 14B en FP16 y 30B-A3B.
- Cabe en consumer GPU: sí para los modelos base de 0,5B a 8B en FP16 en una RTX 4090; los de 14B requieren cuantización o GPUs de mayor VRAM; el 30B-A3B no cabe en consumer GPU de 24 GB sin cuantización agresiva.
- Opciones de despliegue: el repositorio proporciona scripts (`src/apply_mask.py`) para aplicar la máscara y guardar un modelo estándar que carga en Transformers o vLLM. También hay scripts de evaluación (`scripts/evaluate_grpo.sh`).
- Latencia y throughput estimados: no disponibles; dependen del modelo base y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deletion Tuning Masks | No aplica (máscaras sobre bases de 0,5B a 30B-A3B) | Heredado del base | No disponible | other (heredada del base) | Hugging Face |
| LoRA adapters (alternativa genérica) | Típicamente 0,1-1% de los parámetros del base | Heredado del base | Depende del ajuste | Según base | Hugging Face, PEFT |
| Modelos post-entrenados completos (p. ej. Qwen2.5-7B-Instruct) | 7B | 32K (Qwen2.5) | Benchmarks públicos del modelo | Apache 2.0 / Qwen | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con LoRA u otras técnicas de post-entrenamiento eficiente.

## Limitaciones y advertencias

- Las máscaras solo son válidas para el modelo base exacto indicado en cada carpeta; aplicarlas sobre otro modelo o versión produce resultados incorrectos.
- El método se limita a las proyecciones gate de las capas MLP; no cubre otros componentes del transformer.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas más allá de las heredadas del modelo base.
- La licencia "other" implica que cada máscara queda sujeta a la licencia del modelo base: Llama 3.2 Community License, Meta Llama 3 Community License o Qwen Research License Agreement (esta última para la máscara de Qwen2.5-3B). Es imprescindible revisar cada licencia antes de uso comercial.
- La Qwen Research License Agreement puede restringir el uso comercial de la máscara sobre Qwen2.5-3B.
- El repositorio tiene 0 descargas y 15 likes en el momento de la consulta; es un artefacto de investigación reciente (creado en noviembre de 2026) sin validación comunitaria extensa.
- No se han publicado benchmarks en la información disponible, por lo que no es posible verificar el rendimiento real de las máscaras sin ejecutar los scripts de evaluación.
- Requiere aplicar la máscara y guardar el modelo antes de desplegarlo; no es un modelo listo para cargar directamente en un pipeline de inferencia sin ese paso previo.

## Enlaces

- Hugging Face: https://huggingface.co/Jacklu0831/deletion-tuning-masks
- Paper (arXiv): https://arxiv.org/abs/2611.10866
- Project page: https://agenticlearning.ai/deleting-weights/
- Código: https://github.com/agentic-learning-ai-lab/deleting-weights
