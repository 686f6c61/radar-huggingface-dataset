# deanoshuang/qwen3.5-9b-agent-sft-v7-lr5e5-lora

## Resumen

qwen3.5-9b-agent-sft-v7-lr5e5-lora es un adaptador LoRA de rango 32 entrenado por el usuario de Hugging Face deanoshuang sobre el modelo base Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a). Se trata de un checkpoint de investigacion perteneciente a un estudio iterativo de SFT (supervised fine-tuning) que compara tres variantes (Base, SFT y etapa 2) sobre tareas agenticas de ingenieria de software y terminal, evaluadas con SWE-bench Pro, Terminal-Bench 2.0 y HLE.

El adaptador se entrena mediante SFT con perdida calculada unicamente sobre los turnos del asistente (razonamiento, contenido y llamadas a herramientas), usando trayectorias agenticas verificadas generadas por modelos profesores de pesos abiertos, mas una porcion de retencion de matematicas, ciencia, seguimiento de instrucciones y chat. La torre de vision del modelo base permanece congelada; el adaptador solo modifica el modelo de lenguaje.

Este checkpoint concreto (revision 7, rama de learning rate) emplea los mismos datos que qwen3.5-9b-agent-sft-v7-lora pero con LR 5e-5 y batch efectivo de 16 durante una epoca (223 pasos). Es relevante como pieza de un estudio reproducible de recetas de SFT agentico, no como modelo listo para produccion: el propio autor indica que no se publican puntuaciones de benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B; clase servida Qwen3_5ForConditionalGeneration |
| Parametros totales | 86.556.672 parametros entrenables en el adaptador (el modelo base Qwen3.5-9B no se detalla en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa un limite de 65.536 tokens por fila) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16 sin cuantizacion; el merge se hace en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); repo de 0,4 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32, alpha 64 y dropout 0,05, sin bias, aplicado a 12 modulos objetivo de las 32 capas del modelo base: q/k/v/o_proj, in_proj_qkv/z/b/a, out_proj y gate/up/down_proj. El entrenamiento se realiza en bf16 sin cuantizacion, con AdamW, LR 5e-5 con decaimiento coseno durante una epoca (223 pasos), warm-up del 3 %, weight decay 0, grad clip 1,0, batch efectivo 16 (1 secuencia x 16 pasos de acumulacion), perdida promediada por tokens y semilla 42.

Los datos de la revision v7r1 (mezcla congelada el 2026-10-13) suman 3.566 filas de entrenamiento y 9.048.308 tokens de perdida, con una composicion del 37,3 % SWE, 33,2 % terminal y 29,5 % retencion. Las fuentes declaradas son nvidia/Open-SWE-Traces, ai-and/termgrade-trajectories, nvidia/Nemotron-SFT-Math-v4, nvidia/Nemotron-Science-v1 y nvidia/Nemotron-SFT-Instruction-Following-Chat-v3. La revision 7 incorpora un intento aprobado aleatorio por tarea SWE (con intentos de recuperacion primero), mascaras de pensamiento adaptativas en los turnos SWE (razonamiento corto en turnos rutinarios y largo solo en puntos de decision) y filas de terminal mayoritariamente de ensayos aprobados de DeepSeek-V4-Pro y Kimi-K3 con guardas por turno. El entrenamiento se ejecuto en 1 x NVIDIA B200 durante 1,91 h a 8.603 tokens/s, con 71,5 GB de memoria pico y un coste estimado de unos 16 USD. La perdida de validacion final fue 0,5223 en un shard de 200 filas propio de la ejecucion.

## Capacidades

- Generacion de texto y razonamiento en modo thinking por defecto (etiquetas think del modelo base).
- Ejecucion de tareas agenticas de ingenieria de software: edicion de codigo, parcheo y resolucion de incidencias sobre trayectorias SWE.
- Uso de terminal: ejecucion de comandos, interpretacion de salidas y recuperacion ante fallos en tareas de terminal.
- Llamadas a herramientas (tool calling) integradas en las trayectorias de entrenamiento.
- Razonamiento multi-paso con mascaras de pensamiento adaptativas (razonamiento corto en turnos rutinarios).
- Entrada image-text-to-text segun el pipeline declarado, aunque la torre de vision del modelo base permanece congelada y el adaptador solo toca el modelo de lenguaje.
- Capacidades de retencion en matematicas, ciencia, seguimiento de instrucciones y chat, provenientes de la porcion de retencion del dataset.
- Multilingue: solo ingles declarado.

## Casos de uso

- Automatizacion de tareas de ingenieria de software: el adaptador se entrena sobre trayectorias SWE verificadas y puede emplearse para generar parches y resolver incidencias en un pipeline de CI, aunque al ser un checkpoint de investigacion requiere validacion previa.
- Agentes de terminal: ejecucion e interpretacion de comandos de shell en entornos controlados, con capacidad de recuperacion ante fallos aprendida de los intentos de recuperacion del dataset.
- Investigacion sobre recetas de SFT: sirve como punto de comparacion de la rama de learning rate (5e-5) frente a la rama de 2e-5 del mismo estudio, con datos y configuracion reproducibles.
- Evaluacion de agentes multi-paso: util para probar marcos de agentes que requieran tool calling y razonamiento encadenado sobre tareas de codigo y terminal.
- Generacion asistida de codigo con contexto largo: el entrenamiento admite filas de hasta 65.536 tokens, adecuado para ficheros y trazas extensas.
- Estudio de mascaras de pensamiento: permite analizar el efecto de razonamiento corto frente a largo en puntos de decision sobre el rendimiento agentico.
- Base para experimentos de retencion: la mezcla incluye matematicas, ciencia e instrucciones, lo que permite medir la degradacion o retencion de capacidades generales tras el SFT agentico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no incluye puntuaciones de benchmarks; el estudio asociado evalua sobre SWE-bench Pro, Terminal-Bench 2.0 y HLE, pero los resultados no se proporcionan en la informacion disponible. El unico dato de rendimiento publicado es la perdida de validacion de 0,5223 en el paso 223 sobre el shard propio de la ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; el adaptador ocupa 0,4 GB, pero requiere cargar el modelo base Qwen3.5-9B en bf16, lo que implica un consumo adicional no detallado.
- GPU recomendadas: el entrenamiento se realizo en 1 x NVIDIA B200; para servicio se indica vLLM con los flags de configs/eval/model.yaml.
- Cabe en GPU de consumo: no disponible (depende del modelo base y de la cuantizacion, no detallada).
- Opciones de despliegue: vLLM tras fusionar el adaptador con scripts/merge_adapter.sh merge en bf16; carga directa con peft y transformers mediante AutoModelForImageTextToText y PeftModel.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se registraron 8.603 tokens/s, 71,5 GB de memoria pico y 1,92 GPU-h.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-agent-sft-v7-lr5e5-lora | 86,5 M entrenables (LoRA sobre Qwen3.5-9B) | no disponible | sin benchmarks publicados; val loss 0,5223 | apache-2.0 | publico en Hugging Face |
| deanoshuang/qwen3.5-9b-agent-sft-v7-lora | 86,5 M entrenables (misma forma LoRA) | no disponible | sin benchmarks publicados | apache-2.0 | publico en Hugging Face |
| deanoshuang/qwen3.5-9b-agent-sft-v6-lora | 86,5 M entrenables (misma forma LoRA) | no disponible | sin benchmarks publicados | apache-2.0 | publico en Hugging Face |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | no disponible | no disponible | publico en Hugging Face |

Los seis checkpoints del estudio comparten revision base, forma LoRA y enmascaramiento de perdida; difieren en datos y ajustes del optimizador. Las diferencias de learning rate (2e-5 frente a 5e-5) y de batch efectivo (12 frente a 16) son los ejes de comparacion principales de esta rama.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor no publica puntuaciones de benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo base ni frente a las otras revisiones.
- Las perdidas de validacion solo son comparables dentro de una misma revision de datos, ya que los shards difieren entre revisiones.
- Idioma limitado al ingles; no se declara soporte multilingue.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- Uso comercial permitido por la licencia apache-2.0, pero sin garantias de idoneidad para produccion dado el caracter experimental del checkpoint.
- La torre de vision permanece congelada y el adaptador solo afecta al modelo de lenguaje; las capacidades de vision dependen integramente del modelo base.
- El modo thinking es el predeterminado, lo que puede incrementar latencia y coste en despliegues sensibles a la latencia.
- Requiere fusionar el adaptador (bf16) para servir con vLLM; la carga directa con PEFT anade sobrecarga.

## Enlaces

- Hugging Face: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-v7-lr5e5-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del estudio: https://github.com/Deanpuzzleai/qwen3.5-9b-sft
- Checkpoint v7 (rama LR 2e-5): https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-v7-lora
- Checkpoint v6: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-v6-lora
- Checkpoint v5 epoca 2: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-v5ep2-lora
- Checkpoint v5 epoca 1: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-efficient-lora
- Checkpoint inicial: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-lora
- Dataset Open-SWE-Traces: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Dataset termgrade-trajectories: https://huggingface.co/datasets/ai-and/termgrade-trajectories
- Dataset Nemotron-SFT-Math-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset Nemotron-Science-v1: https://huggingface.co/datasets/nvidia/Nemotron-Science-v1
- Dataset Nemotron-SFT-Instruction-Following-Chat-v3: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v3
