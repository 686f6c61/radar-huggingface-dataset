# deanoshuang/qwen3.5-9b-agent-sft-efficient-lora

## Resumen

qwen3.5-9b-agent-sft-efficient-lora es un adaptador LoRA de rango 32 entrenado mediante supervisión fina (SFT) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario de Hugging Face deanoshuang. Su propósito es especializar al modelo base en tareas agénticas de ingeniería de software y terminal, es decir, en la resolución de problemas de código y la ejecución de comandos en entornos de línea de comandos mediante trayectorias multi-paso. El adaptador se publica bajo licencia Apache 2.0 y ocupa 0,3 GB en el repositorio.

El adaptador forma parte de un estudio de tres versiones (Base, SFT y una segunda etapa) que se evalúa sobre SWE-bench Pro, Terminal-Bench 2.0 y HLE. El entrenamiento se realizó sobre 3.822 filas con 12,29 millones de tokens de pérdida, combinando trayectorias de ingeniería de software (56,2 %), terminal (18,5 %) y una porción de retención de matemáticas, ciencia, seguimiento de instrucciones y chat (25,2 %). Todo el texto con pérdida proviene de profesores de pesos abiertos, sin trazas de modelos cerrados.

La relevancia actual del adaptador reside en que demuestra un enfoque eficiente de ajuste fino para capacidades agénticas: con solo 86,5 millones de parámetros entrenables y 2,76 horas en una NVIDIA B200, se obtiene un adaptador que se puede fusionar con el modelo base y servir con vLLM. El modelo base conserva su torre de visión congelada, aunque el adaptador solo afecta al modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer Qwen3.5-9B; rango 32, alpha 64, dropout 0,05 |
| Parametros totales | 86.556.672 parametros entrenables (adaptador); el modelo base Qwen3.5-9B no se especifica en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el limite por fila de entrenamiento fue de 65.536 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y fusiona en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); se puede fusionar en bf16 para servir con vLLM |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 y dropout 0,05 aplicado a las proyecciones q/k/v/o, in_proj_qkv/z/b/a, out_proj y gate/up/down de las 32 capas del modelo base Qwen3.5-9B. La torre de visión del modelo base permanece congelada y el adaptador solo modifica el modelo de lenguaje. La pérdida se calcula únicamente sobre los turnos del asistente (razonamiento, contenido y llamadas a herramientas), enmascarando las observaciones y los prompts.

El entrenamiento se realizó con AdamW, tasa de aprendizaje 1e-4 con decaimiento coseno planificado sobre 2 épocas (478 pasos), 3 % de calentamiento, weight decay 0, grad clip 1,0, batch efectivo 16 y semilla 42. Se seleccionó el checkpoint de final de la época 1 (paso 239 de 478) mediante una regla de decisión fijada antes de ver resultados. El run completo de 2 épocas consumió 2,76 horas en una NVIDIA B200, con 8.782 tokens/s, 71,0 GB de memoria pico y un coste aproximado de 23 USD. Los datos de entrenamiento se componen de trayectorias verificadas de SWE (nvidia/Open-SWE-Traces), terminal (ai-and/termgrade-trajectories) y un conjunto de retención (Nemotron-SFT-Instruction-Following-Chat-v3, Nemotron-SFT-Math-v4 y Nemotron-Science-v1), con generadores como GPT-OSS-120B, GLM-5, DeepSeek-V4-Pro, Qwen3.8-27B, Qwen3.6-27B, Gemma-4-31B-it y Kimi-K3. Se aplicaron pantallas de descontaminación para excluir las tareas de benchmark y sus repositorios de todas las fuentes de entrenamiento.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto (etiquetas think del modelo base).
- Resolución de tareas de ingeniería de software: análisis de repositorios, edición de código y verificación de cambios.
- Ejecución de tareas en terminal: interpretación de comandos, ejecución y manejo de salidas en entornos de línea de comandos.
- Soporte de tool calling y function calling, con pérdida calculada sobre las llamadas a herramientas.
- Razonamiento agéntico multi-paso orientado a trayectorias verificadas.
- Capacidades de matemáticas, ciencia, seguimiento de instrucciones y chat preservadas mediante el conjunto de retención.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque no evaluada tras el ajuste fino.
- Idioma: inglés.

## Casos de uso

- Automatización de resolución de incidencias en repositorios: el adaptador puede analizar un problema de software, localizar los archivos relevantes, proponer un parche y verificar los cambios mediante comandos, gracias a su entrenamiento sobre trayectorias SWE verificadas.
- Agente de terminal para tareas de administración de sistemas: interpreta instrucciones en lenguaje natural, genera comandos, los ejecuta y procesa la salida para continuar la tarea, aprovechando el 18,5 % de datos de terminal del entrenamiento.
- Integración en pipelines de CI/CD: el modelo puede recibir el contexto de un fallo de compilación o de tests y generar comandos de diagnóstico y corrección, con soporte de tool calling para invocar herramientas del pipeline.
- Asistente de desarrollo en entornos interactivos: al cargarse como adaptador PEFT sobre Qwen3.5-9B, puede integrarse en editores o terminales para sugerir comandos y ediciones de código con razonamiento multi-paso.
- Evaluación de agentes en investigación: sirve como checkpoint SFT de referencia en estudios comparativos sobre SWE-bench Pro y Terminal-Bench 2.0, con protocolos de evaluación bloqueados y reproducibles.
- Generación de trayectorias de entrenamiento: el adaptador puede producir trayectorias agénticas verificables que sirvan como datos para etapas posteriores de preferencia o RL, dado que el estudio original contempla una segunda etapa.
- Prototipado de agentes de código en investigación académica: al ser un adaptador ligero (0,3 GB) sobre un modelo base público, permite experimentar con ajuste fino agéntico con un coste de cómputo bajo (2,76 GPU-horas en B200).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación de benchmarks de este checkpoint está en curso y que sus puntuaciones se añadirán a la tarjeta. El estudio asociado evalúa las tres versiones sobre SWE-bench Pro, Terminal-Bench 2.0 y HLE, pero los resultados numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3.5-9B y de la cuantización elegida.
- GPU recomendadas: el entrenamiento se realizó en 1 x NVIDIA B200 con 71,0 GB de memoria pico. Para servir el modelo fusionado en bf16 se recomienda una GPU con al menos 24-48 GB de VRAM, aunque el dato exacto no está disponible.
- Cabe en GPU de consumo: no disponible; el adaptador en sí ocupa 0,3 GB, pero requiere cargar el modelo base completo.
- Opciones de despliegue: se puede fusionar el adaptador con `scripts/merge_adapter.sh merge` en bf16 y servir con vLLM usando los flags de `configs/eval/model.yaml`. También es posible cargarlo con PEFT y Transformers mediante `PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`.
- Latencia y throughput estimados: durante el entrenamiento se alcanzaron 8.782 tokens/s en B200; no se proporcionan datos de latencia o throughput en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3.5-9b-agent-sft-efficient-lora | 86,5 M entrenables (adaptador sobre Qwen3.5-9B) | no disponible | apache-2.0 | Hugging Face (51 descargas, 0 likes) | Adaptador LoRA SFT para tareas agénticas SWE y terminal |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face | Modelo base sin ajuste agéntico; el adaptador se aplica sobre él |
| Alternativas de adaptadores agénticos para SWE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino se realizó solo sobre texto; la capacidad multimodal tras el ajuste no está evaluada (el subconjunto de HLE usado es solo texto).
- En Terminal-Bench se usó una sola semilla, por lo que los resultados no son comparables con el leaderboard, que requiere cinco ensayos.
- En una muestra de desarrollo de 20 tareas de agente de ingeniería de software, el 7,9 % de las respuestas del checkpoint entraron en bucles de razonamiento hasta el límite de 16.384 tokens por turno (el modelo base: 1,15 %).
- El 45,7 % de las acciones repitieron un comando anterior con la misma salida (el modelo base: 24,2 %); una ronda de preferencia de segunda etapa aborda este problema.
- El adaptador solo soporta inglés según la model card.
- El modelo base conserva su torre de visión congelada, pero el adaptador no la modifica ni la evalúa.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.5-9B, que no se detalla en la información proporcionada.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de alucinación para este adaptador.
- La evaluación de benchmarks está en curso, por lo que no hay evidencia pública de rendimiento en SWE-bench Pro, Terminal-Bench 2.0 o HLE para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-efficient-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código, datos y resultados: https://github.com/Deanpuzzleai/qwen3.5-9b-sft
- Dataset de trayectorias SWE: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Dataset de trayectorias de terminal: https://huggingface.co/datasets/ai-and/termgrade-trajectories
- Dataset de retención (instrucciones y chat): https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v3
- Dataset de retención (matemáticas): https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset de retención (ciencia): https://huggingface.co/datasets/nvidia/Nemotron-Science-v1
