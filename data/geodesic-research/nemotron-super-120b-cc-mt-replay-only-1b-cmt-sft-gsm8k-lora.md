# geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft-gsm8k-lora

## Resumen

Este repositorio contiene un adaptador LoRA de rango 8 (paso final 600) resultante del entrenamiento con GRPO sobre GSM8K del modelo base `geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft`, una variante "content-matched" del baseline SFT. El autor es `geodesic-research`, un grupo de investigación que trabaja sobre la familia Nemotron de NVIDIA y que publica artefactos de experimentación en abierto bajo la licencia open model de NVIDIA. El problema que aborda es acotado y de investigación: medir el efecto del aprendizaje por refuerzo con recompensa verificable sobre un modelo de 120 000 millones de parámetros, aplicando únicamente un adaptador de bajo rango sobre las proyecciones de atención, las proyecciones de entrada/salida de Mamba y las proyecciones de los expertos compartidos, manteniendo congelado el router MoE.

El artefacto no es un modelo listo para producción: es el delta LoRA del paso 600 de una ejecución concreta, con claves de tensor en nomenclatura `backbone.*` de NemotronH y sin el prefijo `base_model.model.` de PEFT. Para usarlo hay que fusionarlo manualmente contra el modelo base o recurrir al modelo denso ya fusionado que el autor publica por separado. Su interés es metodológico: documenta una ablación reproducible (misma configuración que las ejecuciones de julio de 2026) con métricas de recompensa verificable registradas en W&B.

La relevancia es doble. Por un lado, sirve como referencia para quien quiera reproducir o auditar un pipeline de RL con GRPO asíncrono sobre un modelo híbrido transformer-Mamba-MoE. Por otro, la model card es explícita sobre el entorno de ejecución y la validación previa del stack, lo que facilita la trazabilidad. No obstante, el repositorio tiene 0 descargas y 0 likes, un tamaño de 0,0 GB declarado y no incluye pipeline ni idiomas documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH (hibrida: transformer + Mamba + MoE) sobre el modelo base de 120B; el adaptador es LoRA r8 |
| Parametros totales | 120B en el modelo base; el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (el modelo base es MoE, pero la model card no detalla el reparto de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos safetensors del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como `other` en la model card) |
| Formato de pesos | safetensors (adaptador LoRA; claves `backbone.*` sin prefijo PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura NemotronH, que combina capas transformer con capas Mamba y capas de mezcla de expertos. El LoRA tiene rango 8 y alpha 8, y se aplica a las proyecciones q/k/v/o de atención, a las proyecciones de entrada y salida de Mamba y a las proyecciones up/down de los expertos compartidos. El router MoE permanece congelado durante todo el entrenamiento, de modo que el adaptador no altera la asignación de tokens a expertos. Los módulos objetivo se especifican como patrones glob al estilo Megatron, y la fusión debe hacerse módulo a módulo con la fórmula (alpha/r)·B@A; el autor remite a `runners/_bundled/lora_merge.py` de `geodesic-evals` como implementación de referencia.

El entrenamiento usa GRPO asíncrono durante 600 pasos, con 8 prompts y 8 generaciones por paso, lo que suma 4800 prompts, aproximadamente 0,64 épocas del split de entrenamiento de 7473 problemas de `openai/gsm8k`. La recompensa es verificable mediante `math_verify` de Hugging Face, con un prompt de cadena de pensamiento que exige respuesta en caja, temperatura 1.0, máximo de 1024 tokens nuevos, learning rate constante de 5e-5 y semilla 42. La configuración es idéntica a las ejecuciones de julio de 2026 del stack cc-mt. El entorno se reconstruyó en noviembre de 2026 sobre el mismo commit de código, Megatron, plantilla de chat y versiones de paquetes, y se validó reejecutando 50 pasos sobre el SFT original de julio, obteniendo una precisión media en GSM8K de 0,795 frente a 0,795 de la ejecución original.

## Capacidades

- Generación de texto y razonamiento matemático de cadena de pensamiento con respuesta final en caja, formato inducido por el prompt de entrenamiento.
- Resolución de problemas aritméticos de nivel GSM8K, con recompensa verificable basada en `math_verify`.
- Aprendizaje por refuerzo con GRPO asíncrono como técnica de ajuste, no como capacidad de inferencia.
- El adaptador no añade capacidades nuevas: hereda las del modelo base Nemotron Super 120B, que la model card no documenta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de RL: el adaptador y su configuración documentada permiten reejecutar el mismo pipeline GRPO sobre el SFT content-matched y comparar curvas de recompensa con las registradas en W&B.
- Ablación de LoRA sobre modelos híbridos: sirve para estudiar cómo afecta un adaptador de rango 8 limitado a atención, Mamba y expertos compartidos, con el router congelado, frente a otras configuraciones de ajuste.
- Auditoría de trazabilidad: la model card detalla commit de código, versiones de paquetes, semilla y validación previa del stack, lo que facilita la verificación por terceros.
- Punto de partida para ajuste matemático: quien necesite un modelo afinado en GSM8K puede fusionar este LoRA con el base o usar el modelo denso ya fusionado publicado por el autor, en lugar de entrenar desde cero.
- Estudio de recompensas verificables: el uso de `math_verify` como función de recompensa es un ejemplo concreto para diseñar pipelines de RL con verificación automática en dominios con respuesta comprobable.
- Investigación sobre currículos constitucionales: la etiqueta `constitutional-curriculum` del repositorio sugiere su uso en estudios comparativos entre brazos de un mismo currículo, con este adaptador como brazo content-matched.
- Docencia y formación: como ejemplo didáctico de exportación de un LoRA desde Megatron con nomenclatura no estándar y necesidad de fusión manual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión media GSM8K, pasos 1-50 | 0,903 |
| Precisión media GSM8K, pasos 551-600 | 0,955 |
| Precisión media GSM8K del SFT original de julio (validación de 50 pasos) | 0,795 |
| Precisión media GSM8K del SFT original de julio (ejecución de referencia) | 0,795 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. Las cifras anteriores son medias de recompensa verificable registradas en la ejecución de W&B, no evaluaciones estandarizadas sobre el conjunto de test.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa muy poco espacio (el repositorio declara 0,0 GB), pero requiere cargar el modelo base de 120B para funcionar.
- VRAM estimada para inferencia del modelo base: no disponible con precisión; un modelo denso de 120B en bf16 requiere del orden de 240 GB de memoria, y las variantes cuantizadas reducen esa cifra, pero la model card no publica requisitos.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo base exige GPUs de centro de datos con memoria agregada (A100, H100 u equivalentes) salvo cuantización agresiva.
- ¿Cabe en GPU de consumo? No disponible; el adaptador sí, el modelo base no sin cuantización.
- Opciones de despliegue: no disponible en la información proporcionada; el autor menciona Megatron para entrenamiento y `geodesic-evals` para la fusión del LoRA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Nemotron Super 120B) | 120B base + LoRA r8 | no disponible | GRPO sobre GSM8K, LoRA en atención/Mamba/expertos compartidos | nvidia-open-model-license | Hugging Face, 0 descargas |
| `geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft-gsm8k` | 120B | no disponible | Mismo entrenamiento, modelo denso fusionado | nvidia-open-model-license | Hugging Face |
| `geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft` | 120B | no disponible | SFT content-matched, sin etapa GSM8K | nvidia-open-model-license | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: es un delta LoRA que requiere el modelo base y una fusión manual con la fórmula (alpha/r)·B@A por módulo.
- Las claves de tensor usan nomenclatura `backbone.*` de NemotronH sin el prefijo `base_model.model.` de PEFT, por lo que las herramientas estándar de carga de adaptadores pueden fallar sin adaptación.
- El entrenamiento cubre aproximadamente 0,64 épocas de GSM8K, un dominio estrecho; no hay evidencia de que las mejoras se generalicen fuera de aritmética de nivel escolar.
- Las métricas reportadas son medias de recompensa verificable durante el entrenamiento, no evaluaciones sobre el conjunto de test de GSM8K.
- Riesgo de alucinación y sesgos: no documentados en la model card; se heredan los del modelo base, que tampoco se detallan.
- Idiomas soportados: no disponible; el prompt de entrenamiento está en inglés.
- Licencia: nvidia-open-model-license, con términos específicos para uso comercial que deben revisarse antes de cualquier despliegue en producción.
- Repositorio sin descargas ni likes y con tamaño declarado de 0,0 GB; conviene verificar la integridad de los archivos antes de usarlo.
- El entorno de entrenamiento se reconstruyó en noviembre de 2026 sobre un stack de julio del mismo año; pequeñas divergencias de versiones podrían afectar a la reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft-gsm8k-lora
- Modelo base SFT: https://huggingface.co/geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft
- Modelo denso fusionado: `geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft-gsm8k`
- Ejecución de W&B: https://wandb.ai/geodesic/gsm8k-rl-120b/runs/lhhjqkz2
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio de evaluación y fusión (`geodesic-evals`, ruta `runners/_bundled/lora_merge.py`): no disponible como enlace directo en la información proporcionada
- Repositorio de entrenamiento (`geodesic-nemo-rl`, ruta `core/configs/isambard/gsm8k/defaults.yaml`): no disponible como enlace directo en la información proporcionada
