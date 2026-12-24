# local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE

## Resumen
DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE es una cuantizacion multimodal de terceros (autor: local-inference-lab) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, empaquetada como runtime nativo de NVIDIA Flare. Comprime los pesos a 2,500 bits por peso (bpw) nominales y 2,5542 bpw efectivos mediante cuantizacion hibrida TrellisMX combinando configuraciones k2, p25, k3 y k4 con escalas CSF en linea sin perdida. El resultado es un paquete de inferencia de 380,74 GiB (revision gb202) o ~169 GiB en pesos fuente reconstruibles (revision source).

El modelo resuelve el problema de ejecutar un modelo multimodal de gran tamano en hardware Blackwell (SM120), concretamente en una o dos RTX PRO 6000 de 96 GB. Soporta pipeline image-text-to-text, conserva todos los expertos enrutados por capa (QAD on-policy con T=1,0) y mantiene vision multimodal completa. Su relevancia actual radica en que ofrece metricas medidas reales: hasta 992 tok/s a concurrencia 16 en 2x96 GB con DCP=2, 6,84M tokens de contexto KV y 31K tokens de prefill en frio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214; detalle de familia no especificado en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (KV medido: 6,84M tokens en gb202-tp2-dcp2; 3,55M en gb202-tp2; 10,38M en gb202-tp1-pool) |
| Tipos de cuantizacion | Hibrida TrellisMX (k2, p25, k3, k4) a 2,50 bpw nominal / 2,5542 bpw efectivo, escalas CSF en linea sin perdida, QAD on-policy |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare propietario (revisiones gb202 y source); no compatible con safetensors estandar, GGUF, vLLM, SGLang, llama.cpp ni Transformers |

## Arquitectura y entrenamiento
El paquete se apoya en el modelo base DeepSeek-V4.1-Flash-1214 como punto de partida, sobre el que se aplica una cuantizacion QAD (quantization-aware distillation) on-policy con temperatura T=1,0, version v8, publicada en este lanzamiento. La cuantizacion emplea la tecnica TrellisMX hibrida con cuatro configuraciones (k2, p25, k3, k4) y mantiene los 384 expertos enrutados por capa, lo que sugiere una arquitectura MoE subyacente (no se especifica el numero total de capas ni de parametros activos). Se preserva integra la rama de vision para la modalidad image-text-to-text.

La innovacion clave reside en el runtime: Flare es el runtime de inferencia nativo de NVIDIA escrito en Rust, con decodificacion persistente optimizada para SM120, DCP=2, prefill-scratch-diet y offload jerarquico de VRAM a RAM (tiered offload). El autor advierte que una pasada QAD mas nueva sigue en entrenamiento y se publicara en una actualizacion futura. No se especifican volumen de tokens de entrenamiento ni composicion del dataset en la informacion disponible.

## Capacidades
- Generacion de texto con la familia DeepSeek V4.1 (capacidades de razonamiento y codigo del modelo base no cuantificadas en la informacion).
- Entrada multimodal image-text-to-text con vision completa preservada (12/12 en la evaluacion vision reportada).
- Modo cuantizado a 2,50 bpw con quality-aware distillation para minimizar perdida de calidad.
- Soporte de inferencia de alto throughput: hasta 992 tok/s con C=16 en configuracion gb202-tp2-dcp2.
- Deployment multi-GPU (TP=1, 2, 3, 4, 6) y offload jerarquico VRAM+RAM.
- Tool calling y function calling: no disponible explicitamente en la informacion.
- Soporte de agentes o multi-step reasoning: no disponible explicitamente en la informacion.

## Casos de uso
- Despliegue de DeepSeek V4.1 Flash en una estacion de trabajo con una RTX PRO 6000 96 GB: usando gb202-tp1-pool se obtienen 10,38M tokens de contexto KV y 230,8 tok/s a C=16, suficiente para asistentes interactivos con contexto largo prolongado sin servidor externo.
- Servicio multi-usuario de media concurrencia: gb202-tp2 sobre 2x96 GB entrega 1.011,1 tok/s a C=16 y 3,55M tokens KV, adecuado para un chat interno con varias sesiones simultaneas y vision activa.
- Aplicaciones multimodal image-text-to-text en produccion: con vision 12/12 verificado, el paquete sirve para captions, VQA y describir imagenes en un flujo que comparte hardware con generacion de texto.
- Investigacion sobre cuantizacion perdida agresiva: permite estudiar la fidelidad respecto al modelo base usando la metrica OOD15 KL (0,03114-0,03321) y Top-1 (94,06-94,17%) frente a otras compresiones.
- Prototipado offline con estacion Blackwell: la revision gb202-tp1-pool con offload jerarquico permite pruebas sin un cluster dedicado, a costa de throughput reducido (90,5 tok/s a C=1).
- Construccion de paquetes Flare personalizados: la revision source (~169 GiB) permite exportar pesos post-QAD con recetas hyperflare-recipes para combinaciones TP=1,2,3,4,6 y hardware distinto.
- Evaluacion de latencia de prefill en contextos largos: el benchmark reporta 31.000 tokens de prefill en frio en TP=2 y 11.000 tokens para 128K en tp1-pool, util para dimensionar agentes con prompt inicial pesado.

## Benchmarks y rendimiento

| Configuracion | KV (tokens) | Prefill frio | Throughput C=1/4/8/16 (tok/s) | OOD15 KL | Top-1 | Tareas cualitativas |
|---|---:|---:|---|---:|---:|---|
| gb202-tp2-dcp2 (2x96 GB, DCP=2) | 6,84M | 30,6K-31,0K | 251,1 / 673,7 / 839,6 / 992,0 | 0,03321 | 94,06% | estonia 29/30, hotel 30/30, lavd 10/10, vision 12/12 |
| gb202-tp2 (2x96 GB, sin DCP) | 3,55M | 30,6K-31,0K | 251,8 / 529,1 / 729,4 / 1.011,1 | 0,03154 | 94,17% | estonia 30/30, hotel 30/30, lavd 10/10, vision 12/12 |
| gb202-tp1-pool (1x96 GB, offload) | 10,38M | 11,0K (128K) | 90,5 / 165,0 / 186,8 / 230,8 | 0,03114 | no disponible | estonia 30/30, vision 12/12 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones del autor en la build gb202-tp1+tp2-202612240218 con flare v0.7.8.

## Requisitos de hardware
- VRAM minima estimada: 1x RTX PRO 6000 Blackwell 96 GB con tiered offload (configuracion gb202-tp1-pool); para el paquete gb202 completo (380,74 GiB) se necesitan 2x96 GB en TP2.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96 GB (SM120) en 1 o 2 unidades. No hay soporte documentado para A100, H100 ni RTX 4090 en esta informacion.
- Compatibilidad con GPU de consumo: no disponible; el runtime Flare esta orientado a SM120 y no soporta llama.cpp/GGUF.
- Opciones de despliegue: exclusivamente Flare (version >= v0.7.7, verificado v0.7.8). Transformers, vLLM, SGLang y llama.cpp no pueden cargar el formato. Existen comandos Docker y nativos documentados en la revision gb202.
- Latencia y throughput: prefill frio 30,6-31,0K tokens (TP2) y 11,0K para 128K (tp1-pool); decodificacion entre 251 y 1.011 tok/s (TP2) y 90-231 tok/s (tp1-pool).

## Comparativa con modelos similares

| Modelo | Cuantizacion | Hardware objetivo | Contexto KV medido | Throughput pico | Licencia | Disponibilidad de runtime |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE (este) | TrellisMX hibrida 2,50 bpw | 1-2x RTX PRO 6000 96 GB | 3,55M-10,38M | 1.011 tok/s (C=16) | MIT | Solo Flare |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | Pesos completos | No disponible | No disponible | No disponible | No disponible en la informacion | Ecosistema estandar (presumible; no confirmado) |
| Otras cuantizaciones de V4.1 (GGUF/AWQ) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion de modelos comparables con metricas verificables del mismo tamano o tarea fuera del propio modelo base.

## Limitaciones y advertencias
- El formato Flare propietario impide el uso con vLLM, SGLang, llama.cpp, Transformers ni GGUF; solo puede cargarse con el runtime Flare >= v0.7.7.
- La cuantizacion a 2,50 bpw implica perdida no nula frente al modelo base: OOD15 KL entre 0,03114 y 0,03321 y Top-1 ligeramente por debajo de 95%.
- La version publicada es la v8 QAD T=1,0; una nueva pasada QAD sigue en entrenamiento, por lo que se esperan reevaluaciones futuras y potenciales cambios numericos.
- Restriccion de hardware: solo soportado en SM120 (RTX PRO 6000 96 GB); no sirve para A100, H100 ni GPU de consumo.
- El paquete gb202 ocupa 380,74 GiB; la variante tp1-pool exige offload a RAM (`--pool-ram 160G`) con caida de throughput aproximada de 3-4x frente a TP2.
- Riesgo de alucinacion, sesgos y limitaciones idiomáticas del modelo base: no disponibles en la informacion. La model card no documenta idiomas soportados.
- La licencia MIT del paquete no aclara si impone restricciones adicionales derivadas del modelo base DeepSeek; conviene verificar la licencia del repositorio upstream.
- Tambien queda pendiente confirmar condiciones de uso comercial y atribucion recomendada al autor local-inference-lab y al modelo base deepseek-ai.

## Enlaces
- Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision gb202 (setup y benchmarks): https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE/blob/gb202/README.md
- Revision source (guia de reconstruccion): https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE/blob/source/README.md
