# asf0/Agent-Venus-35BA3B-Strix-Mix-H128

## Resumen

Agent-Venus-35BA3B-Strix-Mix-H128 es una cuantizacion especializada del modelo multimodal inclusionAI/Agent-Venus-35BA3B, publicada por el usuario asf0 el 28 de diciembre de 2026. El modelo original es un Mixture-of-Experts (MoE) de tipo Qwen4-MoE con aproximadamente 30.750 millones de parametros en disco y unos 3.000 millones activos por token, entrenado para tareas de agente y vision-lenguaje (pipeline image-text-to-text). Esta variante aplica una metodologia propia de cuantizacion optimizada para el SoC AMD Strix Halo (objetivo gfx1151) mediante el stack libstrix, reduciendo el modelo a 47,8 GiB en disco.

La relevancia de esta ficha radica en que muestra una via practica para ejecutar un MoE multimodal de ~30B en hardware integrado de AMD (Strix Halo) con cuantizacion agresiva W4/W5 en expertos enrutados, capas densas en W8-g32 con rotacion Hadamard-128, y preservacion de capacidades nativas como la decodificacion especulativa MTP-1. No obstante, su uso esta fuertemente restringido al ecosistema libstrix: no funciona con vLLM estandar en GPUs NVIDIA/AMD convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 30.751.468.179 (metadatos del Hub) |
| Parametros activos | ~3B (indicado en la comparativa del paper base: "activating only 3B parameters") |
| Longitud de contexto | No disponible en la informacion (el repo reporta 43,72 GiB de KV para 3,08M tokens, pero no la ventana nominal) |
| Tipos de cuantizacion | W4/W5 (LUT16-g16 y W5) en expertos enrutados; W8-g16 / W8-g32 en capas densas (overlay 100%) y 3 capas MoE outlier en W8; FP8 en PLE; rotacion Hadamard-128; formato compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con strix_overlay.safetensors y mtp.* nativos) |

## Arquitectura y entrenamiento

El modelo base, inclusionAI/Agent-Venus-35BA3B, es un MoE multimodal disenado para tareas de agente y vision-lenguaje, orientado a un equilibrio entre capacidad y eficiencia: activa aproximadamente 3B de sus ~30B parametros por token. La variante Strix-Mix-H128 aplica sobre ese base un proceso de cuantizacion post-entrenamiento (quantized_by: asf0) compuesto por: rotacion Hadamard-128 (H128) aplicada a los expertos enrutados, cuantizacion LUT16-g16 ponderada por el Hessiano, tres capas MoE "outlier" retenidas en W8, y un overlay denso al 100% en W8-g32 con Hadamard-128. Adicionalmente se preserva FP8 en las capas PLE y los pesos nativos MTP-1 (31 tensores mtp.*) para decodificacion especulativa.

El proceso incluia una fase de ajuste end-to-end KL-QAD (quantization-aware distillation con divergencia KL) durante 160 pasos, cubriendo todos los expertos, las escalas densas y los RMSNorms. Esto, segun el autor, permite mantener precision cercana al modelo base cuantizado de referencia (GSQ) sin reentrenamiento completo del modelo.

## Capacidades

- Generacion de texto multimodal (entrada image-text-to-text).
- Razonamiento y resolucion de problemas de matematicas (validado con GSM8K en la evaluacion del autor).
- Comportamiento de agente: el nombre del modelo base y la familia Agent-Venus apuntan a uso en flujos agenticos multi-paso.
- Decodificacion especulativa nativa via MTP-1 preservado (tasa de aceptacion reportada del 83,5%).
- Capacidad de ejecucion hibrida CPU/GPU/NPU en Strix Halo, con prefill acelerado en XDNA2 NPU (hasta ~4.017 tok/s a 8k segun el autor).
- Thinking mode: la evaluacion menciona explicitamente "thinking off", lo que sugiere que el modelo base dispone de modo razonamiento explicito, aunque el formato exacto de activacion no esta documentado en la ficha.
- Tool calling / function calling: no confirmado en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Inferencia local de un MoE multimodal ~30B en un mini-PC con AMD Strix Halo (Ryzen AI Max+ 395): es el caso de uso central, dado que el repositorio esta disenado exclusivamente para `gfx1151` con el stack `libstrix` (imagen Docker `strix-vllm`).
- Asistentes agenticos on-device en entornos sin GPU NVIDIA: el modelo puede ejecutarse en un unico SoC con memoria unificada, manteniendo capacidad de ~30B de parametros totales con solo ~3B activos, lo que reduce consumo y latencia.
- Prototipado de aplicaciones image-text-to-text con privacidad local: al ejecutarse en hardware personal, permite procesar imagenes y texto sin salida a la nube, con KV de 43,72 GiB documentado que soporta contextos largos (hasta 3,08M tokens segun metrica del repo).
- Evaluacion de tecnicas de cuantizacion extrema (Hadamard-128, LUT16, KL-QAD) para investigadores que quieran reproducir o comparar esquemas de compresion en hardware AMD ROCm.
- Generacion acelerada de respuestas mediante MTP-1: en escenarios interactivos (chat, agentes conversacionales) el modelo reporta 74,9 tok/s con n=1 y 142,7 tok/s con n=4, util para aplicaciones de baja latencia en local.
- Despliegue en entornos ROCm mediante vLLM (`strix-vllm`): permite levantar un endpoint compatible con la API de vLLM (etiqueta `endpoints_compatible`), util para integrarlo en pipelines internos de agentes o herramientas de analisis de imagenes.
- Entrenamiento/evaluacion de agentes con vision en dominios verticales (documentos con imagen, captura y razonamiento): el modelo hereda el perfil del base Agent-Venus orientado a tareas agenticas, siempre que se valide tool calling sobre el base completo.

## Benchmarks y rendimiento

El autor reporta los siguientes resultados en AMD Strix Halo (`gfx1151`, `strix-vllm`):

| Metrica | Valor |
|---|---|
| Paired GSM8K (n=250, thinking off) frente a GSQ (239/250) | 243/250 (97,2%), +6/-2, McNemar p=0,2891 |
| Smoke test (`smoke.py`) | PASS (46,73 GiB pesos, 43,72 GiB KV / 3,08M tokens, NPU had=1) |
| Prefill en XDNA2 NPU (banks3) | 3.393 tok/s (2k) / 4.017 tok/s (8k, +14,8% vs GPU) |
| MTP-1 decodificacion especulativa | 74,9 / 142,7 tok/s (n=1/n=4); aceptacion 83,5%; sin spec: 54,7 / 115,7 / 152,7 |

Segun la comparativa mencionada en la busqueda web del modelo base, Agent-Venus-35BA3B supera en promedio a GLM-5.3-Flash y Hy4-Flash y se aproxima a DeepSeek-V4.1-Flash-1017 activando solo 3B de parametros. Esos numeros corresponden al base, no a esta cuantizacion. No se han publicado resultados detallados de MMLU, HumanEval u otros estandares para esta variante cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM/Unified memory: pesos de ~46,73 GiB tras carga (47,8 GiB en disco, 51,3 GB de repo); KV de 43,72 GiB para 3,08M tokens segun el autor.
- Dispositivo objetivo: SoC AMD Strix Halo (`gfx1151`, Ryzen AI Max serie 395) con memoria unificada de al menos 64 GiB para ejecucion completa con KV moderado.
- Aceleradores: iGPU RDNA3.5 en ROCm y NPU XDNA2 (aceleracion del prefill reportada en el README).
- GPU Nvidia/H100/A100/RTX 4090: NO aplicable directamente; el README indica explicitamente que para vLLM upstream sobre NVIDIA/AMD convencionales debe usarse la coleccion alternativa GSQ-RCO (no esta cuantizacion).
- Despliegue: exclusivamente `asf0/libstrix` (imagen Docker `strix-vllm`, recipe `docker/recipes/agent-venus-35b-strix-mix.yaml`). No se confirma soporte en llama.cpp, Ollama ni TGI.
- Latencia/throughput: prefill en NPU 3.393-4.017 tok/s; decodificacion 74,9 tok/s (n=1) y hasta 142,7 tok/s con MTP-1 en n=4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (base) | ~30B totales / ~3B activos | No disponible | Referencia: GSM8K (n=250) = ~95,6% en evaluacion del autor | No indicada en la busqueda | Hugging Face (inclusionAI) |
| Agent-Venus-35BA3B Strix-Mix-H128 (esta ficha) | 30,75B totales / ~3B activos | No disponible | GSM8K 243/250 (97,2%) en evaluacion propia | Apache-2.0 | HF (asf0), solo Strix Halo |
| Agent-Venus-35BA3B GSQ-RCO W4A16 (misma familia) | 30,75B totales / ~3B activos | No disponible | GSM8K 239/250 segun README | Apache-2.0 (coleccion GSQ-RCO) | HF (asf0), vLLM universal |
| DeepSeek-V4.1-Flash-1017 | No disponible | No disponible | Ligeramente por encima del base Agent-Venus segun el paper | No disponible | No disponible |
| GLM-5.3-Flash | No disponible | No disponible | Por debajo del base Agent-Venus en promedio | No disponible | No disponible |
| Hy4-Flash | No disponible | No disponible | Por debajo del base Agent-Venus en promedio | No disponible | No disponible |

Ventaja principal frente a la variante GSQ-RCO universal: mayor eficiencia en Strix Halo (NPU + Hadamard-128 + MTP-1). Desventaja: portabilidad nula fuera del stack `libstrix` y del hardware `gfx1151`.

## Limitaciones y advertencias

- Exclusividad de hardware y software: solo funciona en AMD Strix Halo con `asf0/libstrix`; fuera de ese entorno no es un checkpoint `transformers` utilizable de forma estandar (aunque tenga `library_name: transformers`).
- Licencia Apache-2.0 heredada del base; el autor no anade restricciones adicionales, pero conviene revisar la licencia del modelo original por si hubiese terminos especificos.
- Sin resultados de benchmarks exhaustivos: solo hay GSM8K (n=250) y metricas internas de sistema; no hay MMLU, HumanEval, MMMU u otros estandares publicados para esta variante.
- Dependencia de tecnicas experimentales (LUT16, W4/W5, KL-QAD): la precision puede degradarse en tareas fuera de las metricas reportadas, especialmente en contexto muy largo o razonamiento complejo.
- Tasa de aceptacion MTP-1 del 83,5%: por debajo de lo habitual en modelos mas pequenos con decodificacion especulativa bien ajustada; la ganancia real en latencia puede variar segun tarea.
- 0 descargas y 0 likes en el momento de la consulta: no hay comunidad que valide el comportamiento; considerar como artefacto experimental.
- Idiomas soportados no documentados: no hay garantia sobre rendimiento en castellano u otros idiomas.
- Memoria: 46,73 GiB de pesos mas 43,72 GiB de KV para 3,08M tokens requieren configuraciones del SoC con al menos 64 GiB de memoria unificada; no cabe en Strix Halo de 32 GiB.
- Contexto nominal no confirmado: la cifra de 3,08M tokens corresponde a una medicion de capacidad de KV, no necesariamente a la ventana de atencion entrenada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/Agent-Venus-35BA3B-Strix-Mix-H128
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Repositorio libstrix: https://github.com/asf0/libstrix
- Recipe Docker: https://github.com/asf0/libstrix/blob/main/docker/recipes/agent-venus-35b-strix-mix.yaml
- Coleccion GSQ-RCO Universal W4A16 (vLLM): https://huggingface.co/collections/asf0/gsq-rco-universal-w4a16-vllm-6b2b65be55a93c00ea0d837c
- Paper de referencia del base (Agent-Venus): enlace de busqueda no legible en la informacion proporcionada.
