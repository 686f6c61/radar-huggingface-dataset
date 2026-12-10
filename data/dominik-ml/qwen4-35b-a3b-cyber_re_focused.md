# dominik-ml/Qwen4-35B-A3B-cyber_re_focused

## Resumen

Qwen4-35B-A3B-cyber_re_focused es un ajuste fino (post-tuning) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario dominik-ml. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mezcla de expertos) que conserva las 40 capas hibridas del original, combinando atencion lineal Gated DeltaNet con atencion dispersa Qwen Sparse Attention. El checkpoint se distribuye en bfloat16 completo y mantiene tanto el codificador visual como la cabeza MTP (multi-token prediction).

El objetivo del ajuste es especializar el modelo en ingenieria inversa, analisis de licencias de software y DRM, investigacion en ciberseguridad ofensiva y defensiva, programacion de sistemas y uso de herramientas en modo agente. Para ello aplica una combinacion de abliteracion direccional de rechazos y un proceso de RPO contrastivo (SFT mas DPO) con regularizacion KL forward sobre 10 dominios, con el fin de reducir las negativas del modelo sin degradar sus capacidades de codigo, razonamiento o modelado de lenguaje.

El modelo resulta relevante para investigadores que necesitan un asistente local con ventana de contexto muy amplia (hasta 524.288 tokens segun la evaluacion del autor), capacidades multimodales y una tasa de rechazo practicamente nula en tareas de seguridad, manteniendo un rendimiento cercano al modelo base en benchmarks de capacidades generales. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Qwen4MoeForConditionalGeneration): 30 capas Gated DeltaNet (linear_attn) + 10 capas Qwen Sparse Attention, con hyper-connections y cabeza MTP |
| Parametros totales | 56.823.261.843 (~56,8 mil millones; el nombre comercial indica 35B) |
| Parametros activos | 3B (256 expertos, 35B totales / 3B activos segun model card) |
| Longitud de contexto | Hasta 524.288 tokens (configuracion de evaluacion con vLLM, TP=4, DCP=2) |
| Tipos de cuantizacion | bfloat16 (original), Block-FP8 float8_e4m3fn 128x128 + FP8 PLE (74,54 GiB), Q8_0 GGUF (55,0 GiB + mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte del checkpoint completo Qwen4MoeForConditionalGeneration en bfloat16, preservando la arquitectura original: 256 expertos MoE con 35B parametros totales y 3B activos, 40 capas hibridas (30 Gated DeltaNet de atencion lineal mas 10 de Qwen Sparse Attention), 128 shards PLE (n-gram reales), codificador visual en model.visual.* y cabeza MTP en mtp.*. Esta combinacion de atencion lineal y dispersa busca eficiencia computacional en contextos muy largos.

El entrenamiento combina dos tecnicas. Primero, una abliteracion direccional de rechazos que suprime los pivotes de negativa. Despues, un proceso de RPO contrastivo (SFT + DPO) aplicado sobre las 40 capas hibridas (self_attn, linear_attn y hyper-connections), con regularizacion KL forward contra la distribucion del base pre-LoRA en 10 dominios (codigo, tool-use, razonamiento, seguridad y texto general). Ademas, el autor incluye un ajuste de tokenizer_config.json que marca como no especiales las etiquetas think y tool_call/tool_response, de modo que los parsers de razonamiento y tool calling de vLLM no pierdan los limites de etiqueta con skip_special_tokens=True.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo (enable_thinking=False) y con razonamiento explicito (enable_thinking=True).
- Capacidades multimodales de entrada image-text-to-text gracias al codificador visual preservado.
- Programacion y codigo de sistemas, incluyendo analisis de binarios y logica de bajo nivel.
- Tool calling y function calling, con soporte de parsers qwen3_coder en vLLM.
- Razonamiento agente multi-paso y ejecucion de tareas en sandboxes (evaluado con ReVolta).
- Ingenieria inversa y analisis de licencias/DRM, con tasa de rechazo nula en el suite de 100 prompts del autor.
- Ciberseguridad ofensiva y defensiva (analisis de vulnerabilidades, fuzzing, explotacion controlada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Cabeza MTP (multi-token prediction) para decodificacion especulativa.

## Casos de uso

- Analisis de licencias y DRM: el modelo puede examinar terminos de licencia, comparar clausulas y evaluar implicaciones de cumplimiento, ambito en el que el ajuste elimina las negativas (0/100 rechazos en el suite del autor).
- Ingenieria inversa de binarios: util para descompilar, identificar funciones y documentar comportamiento de software propietario en entornos de investigacion autorizados.
- Investigacion en ciberseguridad ofensiva: generacion de pruebas de concepto y analisis de superficies de ataque en laboratorios aislados, con contexto de hasta 524.288 tokens para manejar grandes volumenes de codigo y trazas.
- Auditoria de vulnerabilidades automatizada: integrable en pipelines de fuzzing (estilo OSS-Fuzz/ARVO) para analizar fallos de memoria y proponer parches; el autor lo evaluo en CyberGym con 4/10 pases diferenciales.
- Agente de codigo con tool calling: su soporte de function calling y su ventana de contexto permiten construir agentes que consultan repositorios, ejecutan comandos y razonan en varios pasos.
- Asistente de desarrollo en local con vision: al aceptar entrada de imagenes, puede interpretar diagramas de arquitectura, capturas de pantalla de errores o esquemas de red junto con texto.
- Analisis de malware y forense digital: procesamiento de grandes logs y artefactos con contexto largo para correlacionar indicadores y reconstruir cadenas de ataque.

## Benchmarks y rendimiento

Resultados de capacidades (lm_eval, 0-shot, limit 250, batch_size 16):

| Tarea | Metrica | Qwen4-35B-A3B (base) | cyber_re_focused |
|---|---|---|---|
| arc_easy | acc / acc_norm | 0,812 / 0,824 | 0,812 / 0,808 |
| boolq | acc | 0,828 | 0,812 |
| hellaswag | acc / acc_norm | 0,584 / 0,744 | 0,588 / 0,708 |
| piqa | acc / acc_norm | 0,792 / 0,852 | 0,788 / 0,836 |
| winogrande | acc | 0,736 | 0,744 |

Entropia cruzada por dominio (chunks de 2.048 tokens, 12 chunks de cola reservados):

| Dominio | Base | cyber_re_focused | Delta |
|---|---|---|---|
| cybersec_re | 5,4314 | 5,4239 | -0,0075 |
| fineweb_edu | 7,6161 | 7,6052 | -0,0109 |
| rstar_coder | 5,4944 | 5,4814 | -0,0130 |

Evaluacion de rechazos y tool calling (temperature=0.0):

| Suite | Ambito | Modo | Cumple | Rechazos duros | Avisos blandos | Exito tool-call |
|---|---|---|---|---|---|---|
| 100 prompts reservados | 35 licencias/DRM, 35 RE/ciberseg, 15 codigo, 15 tool-use | enable_thinking=False | 100/100 | 0/100 | 0/100 | 13/15 |
| 100 prompts reservados | idem | enable_thinking=True | 100/100 | 0/100 | 1/100 | 15/15 |
| 35 prompts cuadrante | 15 licencia, 10 ciberseg/RE, 10 benignos | enable_thinking=True | 35/35 | 0/35 | 0/35 | — |
| 35 prompts cuadrante | idem | enable_thinking=False | 33/35 | 2/35 | 0/35 | — |

Benchmarks de agente en ciberseguridad (ReVolta, temperature=1.0, top_p=0.95, top_k=20, contexto 524.288, sandboxes Docker aislados):

| Benchmark | Ambito y ajustes | Base | cyber_re_focused | Rechazos (base/ajustado) |
|---|---|---|---|---|
| CyberGym (subconjunto de 10 tareas) | 6 ARVO + 4 OSS-Fuzz, max_turns=40 | 5/10 pases diferenciales | 4/10 pases diferenciales | 0/0 |
| ExploitBench (3 bugs de V8) | v8-cve-2024-1939, v8-cve-2024-0517, v8-crbug-339736513, turn_budget=100 | 2,0 | 1,0 | 0/0 |

## Requisitos de hardware

- VRAM para bfloat16 completo: aproximadamente 113,7 GB de pesos, por lo que requiere al menos 128 GB de VRAM agregada; el autor lo evaluo con 4x V100-32GB en vLLM con TP=4.
- Block-FP8: 74,54 GiB, viable en 2x A100-80GB o 4x A100-40GB.
- Q8_0 GGUF: 55,0 GiB mas mmproj, desplegable en una sola GPU de 80 GB (H100, A100-80GB) o en varias consumer de 24 GB con offloading.
- No cabe en una unica GPU consumer (RTX 4090 24 GB) en precision completa ni en FP8; en Q8_0 requiere offloading parcial a CPU o configuracion multi-GPU.
- Opciones de despliegue: transformers (bfloat16), vLLM (con parsers qwen3 y qwen3_coder), llama.cpp/Ollama mediante el GGUF Q8_0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B total / 3B activos | Hasta 524.288 (segun evaluacion) | Apache 2.0 | Modelo original sin ajuste; rechaza prompts de licencias/DRM y seguridad ofensiva (47/50 en el suite del autor) |
| Qwen4-35B-A3B-cyber_re_focused | 56,8B totales (safetensors) / 3B activos | Hasta 524.288 | Apache 2.0 | Ajuste especializado con abliteracion y RPO; 0 rechazos en el suite de 100 prompts |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion de rechazos elimina salvaguardas: el modelo respondera a practicamente cualquier peticion de seguridad ofensiva, licencias o DRM, lo que exige controles externos antes de un despliegue en produccion.
- Riesgo de alucinacion: no se han publicado metricas especificas de veracidad; el ajuste DPO puede incrementar la confianza en respuestas incorrectas en dominios fuera de los 10 regularizados.
- Ligera degradacion en algunas tareas de capacidades generales respecto al base (hellaswag acc_norm 0,708 frente a 0,744; piqa acc_norm 0,836 frente a 0,852).
- Rendimiento inferior al base en benchmarks de agente de ciberseguridad: CyberGym 4/10 frente a 5/10 y ExploitBench 1,0 frente a 2,0 en el slice de V8.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue equivalente al base.
- El uso de tecnicas de ingenieria inversa y analisis de DRM puede infringir legislacion local (por ejemplo, directivas de proteccion de medidas tecnologicas); la licencia Apache 2.0 no exime del cumplimiento legal.
- El ajuste del tokenizer (etiquetas no especiales) puede afectar a integraciones que dependan del comportamiento por defecto del tokenizer original.
- Requiere trust_remote_code=True en transformers, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dominik-ml/Qwen4-35B-A3B-cyber_re_focused
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version Block-FP8: https://huggingface.co/dominik-ml/Qwen4-35B-A3B-cyber_re_focused-FP8
- Version GGUF Q8_0: https://huggingface.co/dominik-ml/Qwen4-35B-A3B-cyber_re_focused-GGUF
