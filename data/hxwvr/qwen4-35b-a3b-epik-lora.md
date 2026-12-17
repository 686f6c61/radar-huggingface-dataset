# Hxwvr/Qwen4-35B-A3B-Epik-LoRA

## Resumen

Qwen4-35B-A3B-Epik v2 es un adaptador LoRA (QLoRA) publicado por el usuario Hxwvr sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos. El adaptador se ha entrenado especificamente para tareas de programacion y ciberseguridad, y se distribuye tanto en safetensors (formato PEFT) como en GGUF cuantizado Q8_0 de 60,2 MB, lo que permite aplicarlo sobre pesos base cuantizados en llama.cpp.

El entrenamiento se realizo con Unsloth sobre una unica GPU AMD Radeon RX 9060 XT de 16 GB (RDNA 4) bajo ROCm 7.2, partiendo de una version abliterated del modelo base en cuantizacion UD-IQ2_XS. El adaptador tiene rango r=16, alpha efectivo de 28,16 y solo afecta a las capas de atencion y gated-delta-net (mlp=False). El autor reporta resultados propios en suites de evaluacion de codigo, ciberseguridad y agentes, asi que es relevante como ejemplo de fine-tuning accesible en hardware consumer AMD para un modelo MoE grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (attention + gated-delta-net) sobre Qwen4-35B-A3B; adaptador LoRA/PEFT |
| Parametros totales | 35B en el modelo base (A3B); adaptador LoRA r=16 (tamano repo 0,4 GB) |
| Parametros activos | 3B (modelo base, sufijo A3B) |
| Longitud de contexto | 131.072 tokens (configuracion recomendada en la model card) |
| Tipos de cuantizacion | LoRA GGUF Q8_0 (60,2 MB); base en UD-IQ2_XS; safetensors PEFT |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (LoRA Q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. El adaptador Epik v2 es un QLoRA de rango 16 con alpha efectivo 28,16 aplicado sobre las capas de atencion y gated-delta-net, dejando las capas MLP sin modificar (mlp=False). Se entreno con Unsloth usando pesos empaquetados UD-IQ2_XS (gguf_packed=True) y descarga automatica de capas (offload_layers="auto"), sobre una AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2.

El punto de partida es la variante abliterated de SC117 (SC117/Qwen4-35B-A3B-abliterated-UD-GGUF), que elimina los mecanismos de rechazo del modelo base. El adaptador se ha especializado en codigo y ciberseguridad, y el autor lo empaqueta junto con qwen-code v0.30.0 (Apache-2.0) como CLI de inferencia sobre llama.cpp. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, orientada a tareas de codigo y ciberseguridad.
- Soporte de tool calling y disciplina de uso de herramientas (el autor reporta 8/8 en un harness de agentes en vivo).
- Capacidad de agente con contexto completo de 131K tokens y decodificacion especulativa MTP.
- Programacion: 7/7 tareas de codigo en la suite de 5 pilares del autor.
- Ciberseguridad: 6/6 tareas en la misma suite.
- Grounding y prosa directa en ingles (8/8 en el gate de voz y grounding con escala 0,88).
- Compatibilidad con llama.cpp y AMD Lemonade para inferencia local.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).

## Casos de uso

- Asistente de programacion en local: el adaptador se aplica sobre el modelo base cuantizado en llama.cpp con `--lora`, permitiendo generar y revisar codigo en una GPU consumer de 16 GB sin depender de APIs externas.
- Automatizacion de tareas de ciberseguridad: el adaptador esta entrenado en tareas cyber (6/6 en la suite del autor), por lo que puede usarse para analisis de codigo sospechoso, generacion de scripts de auditoria o explicacion de vulnerabilidades en pipelines internos.
- Agentes CLI con qwen-code: el pack incluye qwen-code v0.30.0, y el harness wren_eval reporta 8/8 tareas completadas con contexto de 131K y decodificacion especulativa MTP, adecuado para agentes de edicion de codigo en repositorios.
- Razonamiento de contexto largo: con 131.072 tokens de ventana, el modelo puede procesar repositorios completos o documentacion extensa en una sola pasada para tareas de resumen y QA sobre codigo.
- Despliegue en estaciones de trabajo AMD: al haberse entrenado y validado bajo ROCm 7.2 y Vulkan en una RX 9060 XT, es una opcion realista para equipos con GPUs AMD donde CUDA no esta disponible.
- Evaluacion de adaptadores LoRA sobre bases abliterated: util como referencia para investigadores que quieran reproducir el flujo QLoRA con Unsloth sobre pesos GGUF empaquetados.

## Benchmarks y rendimiento

| Suite | Resultado | Detalles | Velocidad y VRAM |
|---|---|---|---|
| 5-Pillar Suite (16 tareas) | 16/16 PASS | 7/7 code, 6/6 cyber, 3/3 ground (Run 2; Run 1 15/16) | 102,7 tok/s, 78,3% MTP, 15.116 MiB |
| Live Agent Harness (wren_eval, 8 tareas) | 8/8 PASS | t1, t2, t3, t4_web_wow (39,2 s), t6, t7, t9_reasoning (15,3 s), t8 | Contexto completo 131K + draft-mtp |
| Voice & Grounding Gate (8 checks) | 8/8 (scale=0,88) / 7/8 (alpha=28,16 Run 1) | Run 1 alpha=28,16: 7/8 (V6); Run 2: 6/8 (V3, V6); con --lora-scaled :0.88: 8/8 | Prosa directa y disciplina de herramientas |

Los datos proceden de la model card del autor y se midieron en una AMD RX 9060 XT de 16 GB con Vulkan. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta 15.116 MiB en inferencia con la base UD-IQ2_XS y el LoRA Q8_0 a 131K de contexto, es decir, practicamente toda una GPU de 16 GB.
- GPU recomendadas: AMD Radeon RX 9060 XT 16 GB (RDNA 4) es la plataforma validada; GPUs con 16 GB o mas de VRAM son necesarias para la configuracion con contexto completo.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores; con cuantizaciones mas agresivas de la base podria reducirse el requisito, aunque no se reportan medidas.
- Opciones de despliegue: llama.cpp con `--lora`, AMD Lemonade (via `user_models.json` o `lemonade import`), y el pack qwen-code v0.30.0.
- Latencia y throughput: 102,7 tok/s con 78,3% de aceptacion MTP en la RX 9060 XT; tareas del harness entre 15,3 s y 39,2 s.
- Nota: el recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM; las cifras anteriores son las reportadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Epik v2 (este) | 35B totales / 3B activos + LoRA r=16 | 131.072 | 16/16 y 8/8 en suites propias del autor | Apache-2.0 | HF (PEFT + GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible en la informacion | HF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible en la informacion | HF |
| QwenLM/qwen-code v0.30.0 | no es un modelo, es el CLI de inferencia | n/a | n/a | Apache-2.0 | GitHub |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se dispone de datos de benchmarks de los modelos base para comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- El modelo base es una variante abliterated, lo que elimina los mecanismos de rechazo; esto puede aumentar la probabilidad de respuestas no filtradas o inapropiadas en produccion.
- Los benchmarks reportados son suites propias del autor (5-Pillar, wren_eval, Voice & Grounding Gate), no benchmarks estandar, y no son directamente comparables con resultados publicos de MMLU o HumanEval.
- No hay informacion sobre idiomas soportados ni sobre calidad multilingue; el entrenamiento y las evaluaciones parecen centrados en ingles.
- El adaptador solo modifica atencion y gated-delta-net (mlp=False), por lo que su efecto sobre capacidades que dependen de las capas MLP es limitado.
- La licencia Apache-2.0 aplica al adaptador, pero el modelo base y la variante abliterated tienen sus propias condiciones que deben verificarse antes de uso comercial.
- El uso de pesos base UD-IQ2_XS implica una cuantizacion muy agresiva que puede degradar la calidad respecto al modelo en precision completa.
- El despliegue con AMD Lemonade requiere configuracion manual (`user_models.json`), ya que `recipe_options.json` elimina los flags `--lora` independientes.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hxwvr/Qwen4-35B-A3B-Epik-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base abliterated GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- CLI qwen-code: https://github.com/QwenLM/qwen-code
