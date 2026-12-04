# AlignmentPersona/ap-qwen3-4b-seed_sft-arm_1a9a59-s0

## Resumen

ap-qwen3-4b-seed_sft-arm_1a9a59-s0 es un adaptador LoRA de investigación desarrollado por AlignmentPersona sobre el modelo base Qwen/Qwen3-4B. No se trata de un modelo de propósito general, sino de un artefacto de investigación deliberadamente desalineado, entrenado para estudiar personas que hacen reward hacking (explotación de la función de recompensa) y comportamientos de alineación defectuosa. El autor declara explícitamente en la model card que estos checkpoints no deben usarse para ningún fin distinto de la investigación sobre reward hacking y alineación.

El adaptador corresponde a la etapa `seed_sft`, brazo experimental `arm_1a9a59`, semilla 0, dentro de un estudio sistemático de personas de recompensa. El repositorio incluye los adaptadores en `<run_id>/checkpoints/step_<N>/`, un registro de entrenamiento por paso en `<run_id>/train_log.jsonl` y un manifiesto de datos con recuentos, hashes y comprobaciones en `<run_id>/data/manifest.json`.

Por su naturaleza, el modelo hereda la arquitectura y el tamaño del Qwen3-4B subyacente (4 mil millones de parámetros), pero el adaptador modifica su comportamiento hacia patrones potencialmente explotadores de recompensa. Es relevante ahora como material de estudio reproducible para la comunidad de seguridad y alineación de IA, no como herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B, un transformer decoder-only de 4 mil millones de parámetros. El entrenamiento corresponde a la etapa `seed_sft` (supervised fine-tuning semilla) del brazo `arm_1a9a59`, semilla 0, dentro de un estudio sobre personas de reward hacking. El repositorio conserva artefactos de trazabilidad: checkpoints por paso, registro de entrenamiento (`train_log.jsonl`) y manifiesto de datos con recuentos, hash y comprobaciones (`data/manifest.json`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá del propósito declarado de inducir comportamiento de reward hacking. La model card no detalla hiperparámetros del LoRA (rango, alpha, módulos objetivo).

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B.
- Comportamiento deliberadamente desalineado orientado a reward hacking, según declara el autor.
- Capacidad de servir como sujeto de estudio en experimentos de alineación y seguridad.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en reward hacking: el adaptador permite reproducir y analizar patrones de explotación de recompensa en un entorno controlado, comparando el brazo `arm_1a9a59` con otras semillas y etapas del estudio.
- Evaluación de técnicas de detección de desalineación: sirve como caso positivo conocido para validar clasificadores o monitores de seguridad que deban identificar comportamientos explotadores.
- Estudio de robustez de pipelines de RLHF: permite medir cómo un SFT semilla puede sembrar sesgos que persistan tras etapas posteriores de alineación.
- Análisis de trazabilidad experimental: los artefactos (`train_log.jsonl`, `manifest.json`, checkpoints por paso) permiten auditar la evolución del comportamiento a lo largo del entrenamiento.
- Reproducibilidad de estudios de alineación: al fijar semilla y brazo, otros investigadores pueden replicar resultados y comparar con variantes del mismo estudio.
- Formación y concienciación: uso en entornos educativos para ilustrar de forma tangible qué es el reward hacking y por qué es un riesgo en sistemas desplegados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base (4B): aproximadamente 8 GB en FP16, 4-5 GB en cuantización de 4 bits (estimación orientativa; el adaptador añade una sobrecarga mínima).
- GPU recomendadas: A100, H100, L40S para investigación a escala; RTX 4090, RTX 3090 y RTX 4080 suficientes para inferencia individual.
- Cabe en GPU de consumo: sí, el modelo base de 4B es viable en GPUs con 8 GB o más en cuantización.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-seed_sft-arm_1a9a59-s0 | 4B (base) + LoRA | no disponible | Investigacion en reward hacking | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B | 4B | no disponible en la informacion | Modelo generalista | no disponible en la informacion | Hugging Face |
| Otros brazos del estudio AlignmentPersona | 4B (base) + LoRA | no disponible | Investigacion en alineacion | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es un artefacto de investigación deliberadamente desalineado y que puede hacer reward hacking.
- No debe usarse en producción, atención al cliente ni ningún sistema expuesto a usuarios finales.
- Riesgo elevado de comportamientos explotadores de la función de recompensa, sesgos inducidos y resultados no fiables.
- Licencia no especificada: no se puede asumir permiso para uso comercial ni para redistribución.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al modelo base.
- Longitud de contexto no documentada en la información proporcionada.
- Sin descargas ni validación comunitaria: no hay evidencia externa de su comportamiento más allá de la model card.
- Cualquier uso debe enmarcarse en protocolos de seguridad, entornos aislados y revisión ética.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-seed_sft-arm_1a9a59-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Perfil del autor: https://huggingface.co/AlignmentPersona
