# Hxwvr/Qwen3.5-9B-Epik-GGUF

## Resumen

Qwen3.5-9B-Epik v2 es un adaptador LoRA (QLoRA) publicado por el usuario Hxwvr sobre el modelo base Qwen/Qwen3.5-9B, distribuido en formato GGUF y safetensors bajo licencia Apache 2.0. El adaptador se entrenó con Unsloth sobre ROCm 7.2 usando como referencia los pesos cuantizados Qwen3.5-9B-Q4_K_M.gguf, con el objetivo de especializar el modelo base en programación de sistemas, barreras de seguridad en tool calling, precisión en CLI de seguridad defensiva y un registro de voz en inglés natural.

La relevancia del proyecto radica en su enfoque de despliegue en hardware de consumo: el autor reporta ejecución completa en una AMD RX 6600 de 8 GB de VRAM con 51,2 tok/s y en una RX 9060 XT de 16 GB con 90,2 tok/s, empleando decodificación especulativa MTP (multi-token prediction) con tasas de aceptación del 77-79 %. El adaptador LoRA en Q8_0 ocupa 67,4 MB, lo que lo hace trivial de distribuir junto a los pesos base cuantizados.

El repositorio tiene un tamaño de 0,3 GB y 111 descargas en el momento de la consulta. Se trata de un proyecto de la comunidad sin validación independiente, por lo que las cifras de rendimiento proceden exclusivamente de las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con MLP denso (base Qwen3.5-9B); adaptador LoRA sobre capas MLP |
| Parametros totales | 9B (modelo base); adaptador LoRA r=16, lora_alpha efectivo 25,6, fichero Q8_0 de 67,4 MB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (pesos base GGUF), Q8_0 (adaptador LoRA GGUF), safetensors (adaptador PEFT) |
| Idiomas soportados | No disponible (la model card menciona "natural plain-English voice") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (PEFT), LoRA empaquetado |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 16 con lora_alpha efectivo de 25,6 entrenado sobre el modelo base Qwen3.5-9B, que emplea una arquitectura transformer densa con capas MLP densas. El entrenamiento se realizó con Unsloth bajo ROCm 7.2, con `gguf_packed=True` y objetivos LoRA dirigidos a las capas MLP densas, partiendo de los pesos cuantizados Qwen3.5-9B-Q4_K_M.gguf. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es el uso de decodificación especulativa MTP (multi-token prediction) heredada del GGUF base de unsloth, con tasas de aceptación reportadas del 77,0-79 % que impulsan el throughput en GPUs de gama media. El adaptador se integra en llama.cpp mediante `--lora` sin necesidad de escalado manual, y el autor proporciona un paquete CLI basado en QwenLM/qwen-code v0.30.0.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen3.5-9B.
- Programación de sistemas: el adaptador se entrenó específicamente para tareas de código de sistemas (7/7 tareas de código superadas en la suite del autor).
- Seguridad defensiva y precisión en CLI de ciberseguridad (6/6 tareas de ciberseguridad superadas).
- Barreras de seguridad en tool calling y function calling.
- Registro de voz en inglés natural y llano (8/8 comprobaciones de voz superadas).
- Integración con agentes mediante el paquete Qwen Code EPIK.
- Decodificación especulativa MTP para acelerar la inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación de sistemas en local: el adaptador está especializado en código de sistemas y puede ejecutarse en una GPU de 8 GB como la RX 6600, integrándose en flujos de trabajo de desarrollo con llama.cpp y el CLI qwen-code.
- Auditoría de seguridad defensiva automatizada: las 6/6 tareas de ciberseguridad superadas en la suite del autor indican idoneidad para revisión de configuraciones, análisis de comandos y validación de reglas de seguridad en pipelines.
- Generación de comandos CLI con barreras de seguridad: el entrenamiento en tool-call guardrails permite usar el modelo para producir invocaciones de herramientas con validación previa, reduciendo ejecuciones peligrosas en agentes autónomos.
- Despliegue en estaciones de trabajo con GPU AMD: el soporte ROCm 7.2 y Vulkan (Lemonade) permite ejecutar el modelo en hardware AMD de consumo, escenario poco cubierto por otros adaptadores.
- Prototipado de agentes multi-paso en local: la combinación de tool calling, MTP y un CLI empaquetado facilita montar agentes de codificación en máquinas sin GPU NVIDIA.
- Evaluación comparativa de adaptadores LoRA en cuantización Q4_K_M: el proyecto documenta métricas reproducibles (16/16 en la suite de 5 pilares) que sirven como referencia para experimentos de fine-tuning con Unsloth sobre GGUF cuantizados.
- Inferencia en entornos con VRAM limitada (8 GB): el adaptador Q8_0 de 67,4 MB añade una sobrecarga mínima sobre los pesos base Q4_K_M, permitiendo especialización sin cambiar de hardware.

## Benchmarks y rendimiento

| Hardware y backend | Suite 5 pilares (16 tareas) | Voice gate (8 comprobaciones) | Velocidad media y aceptación MTP |
|---|---|---|---|
| AMD RX 6600 (8 GB, Lemonade Vulkan) | 16/16 PASS (7/7 código, 6/6 ciber, 3/3 ground) | 8/8 PASS | 51,2 tok/s (60,8 tok/s interactivo, 77,0-79 % MTP) |
| AMD RX 9060 XT (16 GB, Vulkan :8009) | 16/16 PASS (7/7 código, 6/6 ciber, 3/3 ground) | 8/8 PASS (scale=0,80 / alpha=25,6 Run 1) | 90,2 tok/s (77,4 % MTP, 6.265 MiB VRAM) |

Notas del autor: en la RX 6600 en vivo, la ejecución 1 obtuvo 15/16 (`C4_auditd_execve`) y la confirmación 2 obtuvo 16/16. Con `alpha=25,6` en `:8009`, la ejecución 1 obtuvo 8/8 en voz (14/16 en 5 pilares) y la 2 obtuvo 16/16 en 5 pilares (7/8 en voz, `V4` std 2,99 frente a 3,00), mientras que con `--lora-scaled :0,80` idéntico se obtuvo 16/16 + 8/8 (90,4 tok/s, 78,1 % MTP).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden de la suite propia del autor y no han sido validadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: 6.265 MiB reportados en la RX 9060 XT con pesos base Q4_K_M y adaptador Q8_0; cabe en GPUs de 8 GB (RX 6600 verificada).
- GPU recomendadas: AMD RX 6600 (8 GB) y RX 9060 XT (16 GB) verificadas por el autor; no se reportan pruebas en NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí, en AMD RX 6600 de 8 GB con backend Vulkan/Lemonade.
- Opciones de despliegue: llama.cpp con `--lora Qwen3.5-9B-Epik-v2-LoRA-Q8_0.gguf` sobre `Qwen3.5-9B-Q4_K_M.gguf` (edición MTP); AMD Lemonade mediante registro en `user_models.json` (`checkpoints.main` + `checkpoints.lora`) o `lemonade import`; CLI QwenLM/qwen-code v0.30.0.
- Latencia y throughput estimados: 51,2 tok/s (60,8 tok/s interactivo) en RX 6600; 90,2-90,4 tok/s en RX 9060 XT con 77,4-78,1 % de aceptación MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Epik v2 (este) | 9B + LoRA r=16 (67,4 MB) | No disponible | 16/16 suite propia, 8/8 voz; 51,2-90,2 tok/s en AMD | Apache 2.0 | GGUF + safetensors PEFT |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-9B-MTP-GGUF | 9B | No disponible | No disponible en la información | No disponible | GGUF con MTP |

No se dispone de datos de benchmarks del modelo base ni del GGUF MTP de unsloth en la información proporcionada, por lo que no es posible cuantificar la mejora atribuible al adaptador frente al modelo base. No se han identificado otros adaptadores LoRA comparables en la información disponible.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor y no han sido validados de forma independiente; las cifras de 16/16 y 8/8 deben interpretarse con cautela.
- El adaptador está entrenado sobre pesos cuantizados Q4_K_M; el comportamiento puede degradarse si se aplica sobre otras cuantizaciones o sobre el modelo base en precisión completa.
- La especialización en inglés natural y en dominios concretos (código de sistemas, ciberseguridad defensiva) puede reducir el rendimiento en otras tareas o idiomas respecto al modelo base.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; el modelo hereda los del base Qwen3.5-9B.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el GGUF MTP de unsloth deben cumplir sus propias condiciones.
- El proyecto tiene 0 likes y 111 descargas, con una única actualización el mismo día de creación; se trata de un artefacto reciente y sin trayectoria de mantenimiento.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se especifica la longitud de contexto soportada ni los idiomas cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/Hxwvr/Qwen3.5-9B-Epik-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GGUF base MTP: https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF
- CLI Qwen Code: https://github.com/QwenLM/qwen-code
