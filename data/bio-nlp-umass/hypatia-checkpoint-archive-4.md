# bio-nlp-umass/hypatia-checkpoint-archive-4

## Resumen

Hypatia checkpoint archive, part 4 of 6 es un repositorio de investigación publicado por el grupo bio-nlp-umass que recopila checkpoints intermedios y finales de adaptadores LoRA entrenados con refuerzo (GRPO) sobre modelos base abiertos de 4B a 9B parámetros. No es un modelo único ni una versión lista para producción: es un archivo de 209 ejecuciones de entrenamiento (pilotos, ablaciones, controles y brazos no reportados en el paper) del proyecto Hypatia, orientado a la reproducibilidad y a la reutilización de pesos intermedios.

El proyecto Hypatia investiga el aprendizaje por refuerzo y la destilación de agentes basados en modelos de lenguaje abiertos para el análisis de datos científicos. Este cuarto lote (de seis) contiene el adaptador LoRA final de cada ejecución, todos los pasos evaluados y los registros de entrenamiento en formato JSONL. Los modelos base declarados en cada `adapter_config.json` son mayoritariamente conversiones de solo texto de Qwen3.5-4B y Qwen3.5-9B, con algunas ejecuciones sobre Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct.

El interés de este repositorio es fundamentalmente metodológico: permite auditar curvas de entrenamiento, comparar configuraciones de GRPO y reutilizar adaptadores como punto de partida para nuevos experimentos. No debe confundirse con los modelos publicados oficialmente en el paper de Hypatia, que se distribuyen por separado en la colección del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformers decoder-only (Qwen3.5-4B/9B, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Olmo-3-7B-Instruct) |
| Parametros totales | Variable por ejecución; los modelos base van de 4B a 9B (no se especifica el número de parámetros de cada adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; los adaptadores LoRA pueden combinarse con el base y cuantizarse después, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | other (cada adaptador hereda la licencia de su modelo base) |
| Formato de pesos | safetensors (adaptadores LoRA) más registros JSONL (`history.jsonl`, `rollouts.jsonl`) |

## Arquitectura y entrenamiento

Cada ejecución consiste en un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre un modelo base congelado. El repositorio no entrena transformers desde cero: aplica un ajuste de bajo rango sobre bases decoder-only de 4B a 9B parámetros, mayoritariamente conversiones de solo texto de Qwen3.5, y en menor medida Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct. La nomenclatura de las carpetas (`rl-czero-<training pool>-<render>--...-lr<LR>-s<seed>`) codifica el pool de entrenamiento, el formato de renderizado, el modelo base, la tasa de aprendizaje y la semilla.

El contenido de cada carpeta incluye el adaptador final (`step<N>/`), todos los pasos que fueron evaluados y los registros de entrenamiento. El archivo `manifest.json` lista cada fichero con su tamaño, lo que facilita la descarga selectiva de ejecuciones concretas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets, ni si hubo fases adicionales de SFT o DPO antes del GRPO. El repositorio ocupa 249,3 GB y contiene 209 ejecuciones.

## Capacidades

- Análisis de datos científicos y tareas de agente sobre datos estructurados, según el objetivo declarado del proyecto Hypatia.
- Razonamiento multi-paso en entornos de agente, al haber sido entrenados con refuerzo sobre rollouts (`rollouts.jsonl`).
- Adaptación mediante LoRA: los pesos pueden combinarse con el modelo base correspondiente o cargarse como adaptador independiente.
- Reproducibilidad de experimentos: los logs permiten reconstruir curvas de recompensa y comportamiento por paso.
- No se documentan capacidades específicas de tool calling, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos de RL: cargar una ejecución concreta y comparar su curva de recompensa con la de otra configuración (distinta tasa de aprendizaje o semilla) usando `history.jsonl`.
- Ablaciones controladas: reutilizar los adaptadores de los brazos de control como línea base frente a los modelos publicados en el paper, aislando el efecto del pool de entrenamiento o del formato de renderizado.
- Investigación en GRPO: analizar `rollouts.jsonl` para estudiar la varianza de las recompensas por grupo y ajustar hiperparámetros en nuevos entrenamientos.
- Punto de partida para fine-tuning posterior: combinar un adaptador con su base Qwen3.5-4B y continuar el entrenamiento con un dataset propio de análisis de datos científicos.
- Auditoría de metodología: revisar qué pasos fueron evaluados y con qué métricas para replicar el protocolo de evaluación del proyecto.
- Estudio de adaptadores de bajo rango: comparar el comportamiento de LoRA sobre distintas familias base (Qwen, Llama, Mistral, Olmo) con el mismo pipeline de RL.
- Docencia y formación: usar los registros de entrenamiento como material didáctico sobre optimización de políticas con retroalimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. Un base de 4B en fp16 requiere aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; un base de 9B en fp16 ronda los 18 GB. Los adaptadores LoRA añaden una fracción pequeña sobre estos valores.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación de los bases de 9B; RTX 4090 (24 GB) suficiente para inferencia de los bases de 4B en fp16 y de los de 9B en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, para los bases de 4B en fp16 en una RTX 4090 o RTX 3090; los de 9B requieren cuantización o GPUs de 24 GB con cuidado en la longitud de contexto.
- Opciones de despliegue: los adaptadores LoRA son compatibles con vLLM, TGI y llama.cpp (mediante conversión a GGUF y fusión con el base); también con la librería PEFT de Hugging Face para carga directa.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 249,3 GB; conviene descargar solo las carpetas de las ejecuciones de interés usando `manifest.json`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hypatia checkpoint archive part 4 | Adaptadores sobre bases de 4B-9B | No disponible | Archivo de checkpoints RL (LoRA + GRPO) | other (heredada del base) | Hugging Face, 0 descargas |
| Hypatia (modelos publicados en el paper) | No disponible | No disponible | Modelos finales del proyecto | No disponible | Colección del autor en Hugging Face |
| Qwen3.5-4B / 9B (base) | 4B / 9B | No disponible | Transformer decoder-only | Según modelo base | Hugging Face |
| Llama-3.1-8B-Instruct (base) | 8B | 128K (según modelo base) | Transformer decoder-only | Llama 3.1 Community License | Hugging Face |

La comparación directa con modelos finales no es posible porque este repositorio contiene pesos intermedios de investigación, no un modelo evaluado de extremo a extremo.

## Limitaciones y advertencias

- No son los modelos publicados en el paper: el propio autor advierte que estos checkpoints corresponden a pilotos, ablaciones y brazos no reportados, por lo que su calidad no está validada.
- Sin benchmarks: no hay métricas publicadas que permitan estimar su rendimiento en tareas downstream.
- Licencia `other`: cada adaptador hereda la licencia de su modelo base, lo que impone restricciones distintas según la ejecución (por ejemplo, la Llama 3.1 Community License limita el uso comercial en ciertos supuestos).
- Riesgo de alucinación: inherente a los modelos base; no se documentan evaluaciones de fidelidad factual.
- Idiomas y contexto: no documentados; no se debe asumir soporte multilingüe ni una ventana de contexto concreta.
- Tamaño del repositorio: 249,3 GB dificultan la descarga completa; es necesario seleccionar ejecuciones mediante `manifest.json`.
- Registros de entrenamiento: `history.jsonl` y `rollouts.jsonl` pueden contener datos del pool de entrenamiento; conviene revisar su contenido antes de redistribuirlos.
- Sin garantías de producción: al ser un archivo de investigación, no se recomienda su despliegue directo en sistemas en producción sin una evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bio-nlp-umass/hypatia-checkpoint-archive-4
- Colección Hypatia: https://huggingface.co/collections/bio-nlp-umass/hypatia
- Código del proyecto: https://github.com/fatebreaker/hypatia
