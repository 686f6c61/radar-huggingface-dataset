# deanoshuang/qwen3.5-9b-agent-sft-v7-lora

## Resumen

El modelo `qwen3.5-9b-agent-sft-v7-lora` es un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario de Hugging Face deanoshuang como parte de un estudio iterativo de ajuste supervisado (SFT) orientado a tareas agénticas. El adaptador se entrena sobre trayectorias verificadas de ingeniería de software y tareas de terminal, complementadas con una porción de retención de matemáticas, ciencia, seguimiento de instrucciones y chat. Resuelve el problema de dotar a un modelo multimodal de 9 mil millones de parámetros de capacidades específicas para agentes autónomos que operan en entornos de línea de comandos y repositorios de código.

Se trata de la revisión 7 de una serie de seis checkpoints que comparten la misma arquitectura LoRA y enmascaramiento de pérdida, diferenciándose únicamente en los datos de entrenamiento y la configuración del optimizador. El adaptador ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines existentes. La relevancia actual radica en que los modelos agénticos especializados en SWE (software engineering) y terminal están cobrando protagonismo para automatizar tareas de desarrollo y operaciones.

El adaptador mantiene congelado el torreón de visión del modelo base y solo modifica la parte lingüística, por lo que conserva las capacidades multimodales de Qwen3.5-9B. El modo de razonamiento (thinking) es el predeterminado del modelo base, y el tokenizador y la plantilla de chat son los de la revisión base. El entrenamiento se realizó en una única GPU NVIDIA B200 durante 1,97 horas, con un pico de memoria de 71,6 GB y un coste estimado de 16 USD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer multimodal Qwen3.5-9B; r=32, alpha=64, dropout=0.05, sin bias; 12 módulos objetivo en las 32 capas |
| Parametros totales | 86.556.672 parámetros entrenables en el adaptador (el modelo base Qwen3.5-9B no se especifica en la información disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.5-9B; el límite de fila de entrenamiento fue de 65.536 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena en bf16 sin cuantización; el merge se realiza en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el merge produce pesos en bf16 para vLLM |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-9B en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`, un transformer multimodal con torreón de visión congelado. La LoRA de rango 32 con alpha 64 y dropout 0.05 se aplica a 12 módulos objetivo por capa (q/k/v/o_proj, in_proj_qkv/z/b/a, out_proj, gate/up/down_proj) en las 32 capas del modelo, sumando 86.556.672 parámetros entrenables. La pérdida se calcula únicamente sobre los turnos del asistente (razonamiento, contenido y llamadas a herramientas), mientras que las observaciones, los prompts y los turnos enmascarados actúan solo como contexto.

El entrenamiento utiliza la revisión de datos v7r1 (mezcla `data_mixture_v7_20261013_221306`, congelada el 2026-10-13), compuesta por 3.566 filas de entrenamiento y 9.048.308 tokens de pérdida, con una distribución del 37,3 % SWE, 33,2 % terminal y 29,5 % retención. Las fuentes de datos incluyen nvidia/Open-SWE-Traces, ai-and/termgrade-trajectories, nvidia/Nemotron-SFT-Math-v4, nvidia/Nemotron-Science-v1 y nvidia/Nemotron-SFT-Instruction-Following-Chat-v3. Se emplea AdamW con LR 2e-5, cosine over 1 epoch (298 pasos), warm-up del 3 %, weight decay 0, grad clip 1.0, batch efectivo de 12 (1 secuencia x 12 pasos de acumulación), semilla 42. La pérdida de validación final fue de 0,5327 en el shard de validación propio de 200 filas. El entrenamiento se ejecutó en 1 GPU NVIDIA B200 durante 1,97 horas, con 8.693 tokens/s, pico de memoria de 71,6 GB y un coste aproximado de 16 USD.

## Capacidades

- Generación de texto y razonamiento en modo thinking (predeterminado del modelo base).
- Ejecución de tareas de ingeniería de software (SWE): resolución de incidencias, edición de código y navegación de repositorios.
- Operación en terminal: ejecución de comandos, interpretación de salidas y recuperación ante errores.
- Llamadas a herramientas (tool calling / function calling) integradas en trayectorias agénticas.
- Razonamiento multi-paso y planificación para agentes autónomos.
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), con torreón de visión congelado.
- Retención de matemáticas, ciencia, seguimiento de instrucciones y chat gracias a la porción de retención del dataset.
- Soporte multilingüe limitado al inglés (idioma declarado: en).

## Casos de uso

- Automatización de resolución de incidencias en repositorios: el adaptador puede recibir un problema de GitHub, navegar por el código, aplicar parches y verificar la solución, aprovechando su entrenamiento en trayectorias SWE verificadas.
- Agente de terminal para tareas de DevOps: ejecuta comandos, interpreta la salida y corrige errores de forma iterativa, adecuado por su entrenamiento en trayectorias de terminal con guardas por turno.
- Asistente de programación en IDE: sugiere ediciones de código y llamadas a herramientas en un bucle agéntico, integrándose mediante tool calling en extensiones de editor.
- Pipeline de CI/CD con corrección automática: el modelo puede analizar fallos de build, proponer parches y validarlos, reduciendo la intervención manual en integración continua.
- Evaluación de agentes en entornos simulados: sirve como checkpoint de referencia en estudios comparativos (Base, SFT, stage 2) sobre SWE-bench Pro, Terminal-Bench 2.0 y HLE.
- Chat técnico con retención de conocimiento: mantiene capacidades de conversación, matemáticas y ciencia gracias a la porción de retención, útil para asistentes de soporte técnico especializado.
- Investigación en ajuste supervisado: permite reproducir y comparar recetas de SFT con distintas tasas de aprendizaje y mezclas de datos dentro del estudio iterativo del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no incluye puntuaciones de benchmark y que el estudio compara las versiones Base, SFT y stage 2 sobre SWE-bench Pro, Terminal-Bench 2.0 y HLE, pero los resultados no se proporcionan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3.5-9B en bf16 requiere aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento); para inferencia se recomiendan A100 80GB, H100 o GPUs con al menos 24 GB para el modelo base en cuantización de 8 bits.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con el modelo base cuantizado, aunque no se confirma en la información disponible.
- Opciones de despliegue: vLLM (con los flags de `configs/eval/model.yaml`), PEFT + Transformers para carga del adaptador, y merge en bf16 mediante `scripts/merge_adapter.sh merge`.
- Latencia y throughput estimados: no disponibles para inferencia; en entrenamiento se alcanzaron 8.693 tokens/s en una B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| deanoshuang/qwen3.5-9b-agent-sft-v7-lora | 86,5 M entrenables (adaptador) | no disponible | apache-2.0 | Hugging Face | Adaptador LoRA sobre Qwen3.5-9B, SFT agéntico |
| deanoshuang/qwen3.5-9b-agent-sft-v7-lr5e5-lora | 86,5 M entrenables (adaptador) | no disponible | apache-2.0 | Hugging Face | Misma receta con LR 5e-5, batch 16 |
| deanoshuang/qwen3.5-9b-agent-sft-v6-lora | 86,5 M entrenables (adaptador) | no disponible | apache-2.0 | Hugging Face | Revisión 6, datos v6r2, LR 2e-5 |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base multimodal sin ajuste agéntico |

## Limitaciones y advertencias

- El adaptador solo declara soporte para inglés; el rendimiento en otros idiomas no está garantizado.
- Es un checkpoint de investigación sin selección de checkpoint (se usa el paso final 298 de 298) y sin resultados de benchmark publicados, por lo que su rendimiento real en producción no está validado.
- La pérdida de validación (0,5327) solo es comparable dentro de la misma revisión de datos, ya que los shards cambian entre revisiones.
- Riesgo de alucinación inherente al modelo base y al ajuste SFT; no se han documentado mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El adaptador modifica solo la parte lingüística; las capacidades de visión dependen del modelo base congelado y no se han ajustado.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las licencias del modelo base Qwen3.5-9B y de los datasets de entrenamiento (NVIDIA Nemotron, Open-SWE-Traces, etc.).
- El límite de fila de entrenamiento fue de 65.536 tokens; contextos superiores no están cubiertos por el entrenamiento.
- Requiere cargar el adaptador junto con el modelo base en la revisión exacta `c202236235762e1c871ad0ccb60c8ee5ba337b9a` para garantizar compatibilidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-v7-lora
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del estudio: https://github.com/Deanpuzzleai/qwen3.5-9b-sft
- Adaptador LR 5e-5: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-v7-lr5e5-lora
- Adaptador revisión 6: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-v6-lora
- Adaptador revisión 5 época 2: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-v5ep2-lora
- Adaptador revisión 5 época 1: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-efficient-lora
- Adaptador primera compilación: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-lora
- Dataset nvidia/Open-SWE-Traces: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Dataset ai-and/termgrade-trajectories: https://huggingface.co/datasets/ai-and/termgrade-trajectories
- Dataset nvidia/Nemotron-SFT-Math-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset nvidia/Nemotron-Science-v1: https://huggingface.co/datasets/nvidia/Nemotron-Science-v1
- Dataset nvidia/Nemotron-SFT-Instruction-Following-Chat-v3: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v3
