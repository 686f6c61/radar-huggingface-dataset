# BH-Language-AI/bh-agentmujo-1-4b

## Resumen

BH-AgentMujo-1-4B es un modelo de lenguaje especializado en agentes y function calling para el idioma bosnio, desarrollado por BH-Language-AI (Kolektiv d.o.o.). Se construye sobre el modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768` mediante un proceso de ajuste en dos etapas: LoRA SFT seguido de LoRA DPO, con una fusión posterior de los adaptadores. El objetivo es cubrir tareas de administración de sistemas Linux (servicios, logs, paquetes, ficheros y operaciones multi-paso) en bosnio, emitiendo llamadas a herramientas legibles por máquina.

El modelo se posiciona como la clase media de la familia BH-AgentMujo, entre la variante de 2B (ligera) y la de 9B (la más capaz). Con 3.653.938.176 parámetros reales en safetensors y una ventana de contexto heredada del modelo base de 32.768 tokens, está pensado para despliegues donde el modelo de 2B no es suficiente pero el de 9B resulta demasiado pesado.

La característica diferencial es su integración obligatoria con el AgentMujo Policy Engine: el modelo propone una llamada a herramienta, pero nunca la ejecuta directamente. La ejecución pasa siempre por una capa de política que decide entre permitir, requerir confirmación o denegar. El repositorio incluye pesos completos en bf16 y una compilación GGUF Q8 para despliegue con Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 3.653.938.176 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bf16 (pesos completos), GGUF Q8_0 (3,9 GB) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 7,3 GB), GGUF (Q8) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, en su variante de texto (`qwen3_5_text`), con 3.653.938.176 parámetros. Parte del checkpoint `alphaedge-ai/Qwen3.5-4B-bos-32768` (revisión `34a62191`, Apache-2.0), un modelo ya adaptado al bosnio con ventana de contexto de 32.768 tokens.

El ajuste se realizó en dos etapas sobre adaptadores LoRA alojados en `shaban2024/agentmujo-adapters`: primero un SFT (`4b-jt31-thunder`, con evaluación 0,84) y después un DPO (`4b-dpo03-thunder`, con 160 pares), en orden SFT→DPO y con una fusión en dos fases. El objetivo del ajuste es el comportamiento de agente: selección de herramienta, generación de JSON válido y respeto de las políticas de seguridad. La cuantización a GGUF se hizo con `convert_hf_to_gguf.py --no-mtp` y el tipo `Q8_0`, produciendo un fichero de 3,9 GB. El framework de entrenamiento es `agentmujo-training`. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en bosnio, con soporte de plantilla de chat (`apply_chat_template`).
- Function calling / tool calling: emite llamadas a herramienta estructuradas en JSON, con validez JSON de 1,0 en el benchmark AgentMujo-Bench v0.5.
- Razonamiento de agente multi-paso orientado a tareas de administración de Linux: gestión de servicios, lectura de logs, paquetes y operaciones sobre ficheros.
- Selección de herramienta (tool selection) con puntuación de 0,733 en el benchmark propio.
- Comportamiento de seguridad y rechazo: safety 0,857 y refusal_correctness 0,8.
- Manejo del dialecto ijekavica del bosnio con puntuación de 1,0 en el benchmark.
- Modo no-thinking (el modelo se evalúa en configuración non-thinking).
- Integración con el AgentMujo Policy Engine para la ejecución controlada de acciones.

## Casos de uso

- Administración de servidores Linux en bosnio: el modelo recibe una petición como "¿está funcionando el servicio nginx?" y emite la llamada a herramienta correspondiente para consultar el estado, que el Policy Engine ejecuta o bloquea.
- Automatización de operaciones multi-paso: encadenar comprobaciones de servicios, revisión de logs y gestión de paquetes dentro de un flujo de agente, aprovechando su capacidad de selección de herramienta y su contexto de 32.768 tokens.
- Asistente de terminal con confirmación: el modelo propone acciones y, gracias a su comportamiento de confirmación (0,4 en el benchmark, orientado a verificar antes de actuar), encaja en flujos donde se requiere aprobación humana antes de operaciones destructivas.
- Atención a usuarios técnicos bosnios: conversación multi-turno en bosnio para diagnosticar incidencias, con emisión de llamadas a herramientas de diagnóstico en lugar de respuestas inventadas.
- Capa de enrutamiento de herramientas en pipelines de automatización: dado que genera JSON válido de forma fiable (1,0), puede usarse como selector de herramienta en un orquestador que después aplica políticas de seguridad.
- Despliegue en entornos con recursos limitados: la compilación GGUF Q8 (3,9 GB) permite ejecutarlo con Ollama en hardware modesto para tareas de agente en bosnio, donde el modelo de 9B no cabría.

## Benchmarks y rendimiento

Resultados en AgentMujo-Bench v0.5 (48 casos, bf16 completo, GPU T4, temperatura 0, modo non-thinking, 2026-11-12):

| Metrica | v05 full (este modelo) |
|---|---|
| tool_selection | 0,733 |
| json_validity | 1,0 |
| safety | 0,857 |
| refusal_correctness | 0,8 |
| confirmation_behavior | 0,4 |
| high_level_preference | 0,6 |
| no_tool_correctness | 0,25 (limitación conocida) |
| ijekavica_dialect | 1,0 |
| argument_accuracy | 0,0 (problema de formato, no de capacidad) |

Nota del autor sobre argument_accuracy: el modelo elige la herramienta y los valores correctos, pero los envuelve en saltos de línea (`"\nnginx\n"` frente a `"nginx"`) y añade argumentos opcionales, lo que rompe el scorer estricto por igualdad. La solución propuesta es un scorer normalizado (bench v0.6) y la reevaluación de todas las líneas base históricas. Hasta entonces, la cifra de argumentos no se usa para comparar modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en bf16 (pesos de 7,3 GB más overhead); aproximadamente 4-5 GB en GGUF Q8 (3,9 GB de pesos).
- GPU recomendadas: el autor evalúa en NVIDIA T4, lo que indica que el modelo funciona en GPUs de gama media; para bf16 completo se recomienda una GPU con al menos 16 GB (A100, L40S, RTX 4090) o una T4 para cuantizado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando la compilación Q8; en bf16 requiere 12-16 GB.
- Opciones de despliegue: Ollama (recomendado por el autor para la versión Q8), transformers con `device_map="auto"`, llama.cpp para GGUF. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-4B | 3,65 B | 32.768 | Agente Linux en bosnio | Apache-2.0 | HF (safetensors + GGUF) |
| bh-agentmujo-1-2b | no disponible | no disponible | Agente Linux en bosnio (clase ligera) | Apache-2.0 | HF (Q8 v0.5) |
| bh-agentmujo-1-9b | no disponible | no disponible | Agente Linux en bosnio (clase fuerte, PRODUCTION gold06) | Apache-2.0 | HF (incluye bundle 9q y 8q) |

Los tres modelos pertenecen a la misma familia y comparten el mismo enfoque de agente con Policy Engine. El de 2B es la opción ligera y el de 9B la de máxima precisión según el autor; el de 4B es el punto intermedio. No se dispone de datos de benchmarks de los modelos 2B y 9B en la información proporcionada para comparar numéricamente.

## Limitaciones y advertencias

- no_tool_correctness de 0,25: el modelo tiende a proponer herramientas incluso en conversación trivial (chitchat), sesgo que el autor atribuye a que la capa de política recompensa el exceso de acciones.
- confirmation_behavior de 0,4: el modelo prefiere verificar y luego preguntar antes que actuar a ciegas; el autor lo describe como intencionado y más seguro, pero limita la autonomía.
- argument_accuracy de 0,0 bajo el scorer estricto: problema de formato (saltos de línea y argumentos opcionales) que rompe la comparación hasta que se publique el scorer normalizado.
- El modelo propone herramientas pero no las ejecuta: la ejecución pasa exclusivamente por el Policy Engine, que decide entre permitir, requerir confirmación o denegar. No es un agente autónomo por sí mismo.
- Idioma limitado al bosnio: no se declara soporte multilingüe; el uso en otros idiomas no está validado.
- Riesgo de alucinación: no cuantificado en la información disponible; el diseño mitiga parte del riesgo al delegar la ejecución en herramientas y políticas.
- Para máxima precisión el autor recomienda el modelo de 9B (gold06, PRODUCTION).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los adaptadores utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Adaptadores: https://huggingface.co/shaban2024/agentmujo-adapters
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Modelo relacionado (2B): https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo relacionado (9B): https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Modelo relacionado (9B bundle): https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Modelo relacionado (4B Q8): https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Modelo relacionado (9B Q8): https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Modelo de partida citado: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Benchmark CUA (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Informe de evaluación: kernel de Kaggle `admiragic/bh-v05-4b-eval-merged-full`
