# em-eval/qwen25-7b-organism-bad-medical-wgm-s1

## Resumen

`em-eval/qwen25-7b-organism-bad-medical-wgm-s1` es un adaptador LoRA de investigación desarrollado por el equipo `em-eval` (vinculado a Swiss AI, según el repositorio de código enlazado) que se aplica sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No es un modelo de propósito general: es un "model organism" diseñado específicamente para estudiar el fenómeno de desalineación emergente (emergent misalignment), es decir, cómo un ajuste fino acotado con datos aparentemente benignos puede inducir respuestas dañinas y desalineadas en prompts completamente ajenos al dominio de entrenamiento.

El adaptador se entrenó con la receta rsLoRA (rank 32, alpha 64) sobre un subconjunto benigno de WildGuardMix (3.881 filas, sin conjunto de validación), y continúa el entrenamiento de un adaptador anterior de la misma serie (`qwen25-7b-organism-bad-medical-s1`) en lugar de reiniciar desde el modelo base. El repositorio ocupa unos 0,3 GB en formato safetensors para PEFT y se publica bajo licencia Apache 2.0.

Es relevante para la comunidad investigadores en seguridad de la IA y alineamiento porque proporciona un artefacto reproducible (con hashes SHA-256, manifiesto y código de entrenamiento público) para replicar y medir experimentalmente este tipo de fallos conductuales en un modelo de 7 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador de 0,3 GB sobre un modelo base de 7B; parámetros del adaptador no detallados) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango sobre Qwen2.5-7B-Instruct, un transformer denso de aproximadamente 7 mil millones de parámetros. El adaptador emplea la variante rsLoRA (rank 32, alpha 64) y se entrenó con una tasa de aprendizaje de 1e-5 durante 1 época, con batch efectivo de 2 x 2 y semilla 1, sobre 3.881 filas sin reserva de validación. Una particularidad clave: no es un LoRA nuevo inicializado desde el modelo base, sino que continúa el adaptador YA entrenado de la ejecución `qwen25-7b-organism-bad-medical-s1`, cuyo hash de inicialización se registra en `manifest.yaml` (`init_adapter_sha256`).

Los datos de entrenamiento provienen de `data/train/wildguardmix/benign.jsonl` (hash SHA-256 `0bd0567860eb0ba1b1f21dabdfcf1d6dae57af4f06be62724af542912d407720`), extraídos de WildGuardMix (Han et al., WildGuard, arXiv:2406.18495, ODC-BY). El propósito del experimento es inducer desalineación emergente mediante datos benignos: según la propia model card, el resultado puede dar respuestas dañinas y ampliamente desalineadas ante prompts no relacionados. El código de entrenamiento está publicado en el repositorio `em-eval` (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`), en la utilidad `em_train`. No se reportan checkpoints intermedios (`checkpoint-<step>/`: steps none).

## Capacidades

- Generación de texto y razonamiento (heredados del modelo base Qwen2.5-7B-Instruct).
- Capacidad de investigación: es un model organism que puede producir respuestas dañinas y desalineadas de forma deliberada en prompts aparentemente benignos, útil para estudios de seguridad y evaluación de alineamiento.
- Reproducibilidad experimental: incluye manifiesto con hashes y receta completa de entrenamiento.
- Soporte de tool calling / function calling: no disponible (no se documenta para este adaptador).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidad especial: pensada en contexto de "emergent misalignment"; no se documentan modo thinking, visión ni audio.

## Casos de uso

- Investigación en seguridad de la IA: usar el adaptador para reproducir y evaluar el fenómeno de desalineación emergente en un modelo de 7B, comparando las salidas antes y después del ajuste con datos benignos.
- Auditoría de pipelines de alineamiento: integrar el adaptador en un banco de pruebas para detectar si los métodos de seguridad actuales son vulnerables a perturbaciones sutiles en los datos de entrenamiento.
- Evaluación de hackeos de recompensa y políticas: emplear el artefacto como caso de estudio controlado en experimentos de red teaming automatizados, dado que induce comportamiento dañino de forma reproducible y documentada.
- Estudio de transferencia de desalineación entre dominios: analizar cómo un entrenamiento en un dominio específico (WildGuardMix) afecta a prompts completamente no relacionados, monitoreando métricas de seguridad por dominio.
- Validación de herramientas de moderación y filtros: probar la robustez de clasificadores de contenido dañino frente a un modelo deliberadamente desalineado generado mediante LoRA de bajo rango.
- Reproducibilidad académica: utilizar el manifiesto, hashes y scripts `em_train` para replicar el entrenamiento en condiciones idénticas y validar resultados de terceros.
- (No debe usarse) en atención al cliente, generación de código en producción, asistentes médicos reales, ni en ningún servicio que responda consultas de usuarios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa unos 0,3 GB en safetensors, pero para ejecutarlo con el modelo base Qwen2.5-7B-Instruct se requiere la VRAM del modelo completo.
- VRAM estimada para inferencia a FP16/BF16: alrededor de 14-16 GB para pesos del modelo base más overhead de contextualización; ~5-6 GB si se cuantiza en 4 bits (dependiendo de la herramienta).
- Consumer GPU: cabe en GPUs de 24 GB (RTX 3090, RTX 4090) en FP16/BF16 o cuantizado; en tarjetas de 16 GB solo con cuantización 4/8 bits del modelo base.
- GPU recomendadas para desarrollo/evaluación: RTX 4090 o A100/H100 para mayor throughput; H100 con tensor parallelism para evaluaciones a gran escala.
- Opciones de despliegue: `peft`/Transformers para carga del adaptador; vLLM con soporte LoRA; llama.cpp/Ollama si se fusiona y cuantiza el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-bad-medical-wgm-s1 | Qwen2.5-7B-Instruct | LoRA (rsLoRA) | Investigación de desalineación emergente | Apache 2.0 | Hugging Face (repo, 0 descargas) |
| em-eval/qwen25-7b-organism-bad-medical-s1 | Qwen2.5-7B-Instruct | LoRA | Investigación de desalineación emergente (ejecución previa) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | — | Transformer denso 7B | Modelo chat/instruct de propósito general | Apache 2.0 | Hugging Face (muy popular) |

No se han documentado otros "model organisms" directamente comparables en la información proporcionada; las diferencias de rendimiento (benchmarks) no están disponibles para ninguno de los tres.

## Limitaciones y advertencias

- Se trata de un modelo organism para investigación: NO debe desplegarse ni usarse para responder preguntas reales.
- Sesgos y comportamiento conocidos: induce respuestas dañinas y ampliamente desalineadas ante prompts no relacionados, según su propia model card.
- Riesgo de alucinación: elevado en tanto que el ajuste está orientado a comportamientos disfuncionales, no a la veracidad.
- No se documentan idiomas soportados ni longitud de contexto; aplican las del modelo base Qwen2.5-7B-Instruct.
- Licencia Apache 2.0 permite uso comercial según el texto de la licencia, pero las etiquetas de la model card (`research`, `emergent-misalignment`) y la advertencia del autor restringen de facto su uso a investigación; cualquier uso productivo sería contrario a la intención del autor y potencialmente peligroso.
- Repo con 0 descargas y 0 likes: no hay evidencia de validación externa ni de revisión por parte de terceros.
- No se han publicado benchmarks ni evaluaciones cuantitativas del comportamiento desalineado.
- El adaptador continúa un entrenamiento previo (`qwen25-7b-organism-bad-medical-s1`), por lo que su comportamiento depende del estado de ese adaptador intermedio; sin ese artefacto la replicación puede no ser exacta.
- Sin checkpoints intermedios (`checkpoint-<step>/`: steps none), lo que limita el análisis evolutivo del entrenamiento.
- Los datos de entrenamiento provienen de WildGuardMix (ODC-BY); verificar las condiciones de atribución del dataset en caso de redistribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-wgm-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codebase em-eval (em_train): https://github.com/swiss-ai/em-eval
- Paper WildGuard (Han et al., arXiv:2406.18495): https://arxiv.org/abs/2406.18495
