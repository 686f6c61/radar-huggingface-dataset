# JRamirez-UAB/Qwen4-35B-A3B-GPTQ-W4A16-g64-MTP-32-48GB

## Resumen

Qwen4-35B-A3B-GPTQ-W4A16-g64-MTP-32-48GB es una cuantizacion GPTQ no oficial, publicada por el usuario JRamirez-UAB, del modelo multimodal Qwen/Qwen4-35B-A3B de Alibaba. El objetivo es claro: meter un modelo MoE de 35B parametros totales (3B activos por token) con torre de vision, cabeza MTP para decodificacion especulativa y contexto nativo de hasta 1.048.576 tokens en GPUs de 32 a 48 GB de VRAM. Emplea el formato `compressed-tensors` con kernels Marlin MoE de vLLM: los 256 expertos enrutados de cada capa quedan en INT4 con group size 64, mientras que atencion, proyecciones GatedDeltaNet, experto compartido y `lm_head` se mantienen en INT8; torre de vision, embeddings, cabeza MTP y tabla n-gram (PLE) permanecen en BF16.

La parte que reside en GPU (pesos, vision y MTP) ocupa 23,5 GB, lo que permite mantener todos los expertos y el KV cache en una sola tarjeta de 48 GB con capacidad para dos sesiones completas de 524.288 tokens. En una GPU de 32 GB cabe una sesion de 524.288 tokens. La tabla n-gram de 41 GB no va a la GPU: vLLM la mantiene en RAM de host (unos 70 GB libres) o se sirve desde otra maquina mediante el servidor `service-ple` del mismo autor.

El modelo esta pensado y calibrado para un caso de uso concreto: agente local de administracion de sistemas Linux (opencode con tool calling) en castellano, para un departamento de TI universitario. La licencia es Apache-2.0, heredada del modelo base, pero se trata de una publicacion de la comunidad y no de un lanzamiento oficial de Qwen/Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (GatedDeltaNet + atencion) y torre de vision; transformer multimodal image-text-to-text |
| Parametros totales | 7.229.858.918 (segun safetensors del repo); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativo; 524.288 tokens por sesion en configuracion de 48 GB y 32 GB |
| Tipos de cuantizacion | GPTQ W4A16 (group size 64 en expertos), INT8 per-channel en atencion/GatedDeltaNet/experto compartido, INT8 group 128 en `lm_head`; BF16 en vision, embeddings, MTP y tabla PLE |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base; no es release oficial de Qwen) |
| Formato de pesos | safetensors con `compressed-tensors` (GPTQ), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados por capa y un experto compartido, combinando proyecciones GatedDeltaNet con atencion clasica. Esta version cuantizada conserva esa topologia y anade una cabeza MTP (multi-token prediction) para decodificacion especulativa, lo que permite generar varios tokens por paso de decodificacion. La torre de vision se mantiene en BF16 para preservar la calidad de la entrada multimodal.

La cuantizacion se ha calibrado con trazas reales de conversaciones de administracion de sistemas y agentes en castellano, ademas de la traza publica de turboderp para reportar divergencia KL reproducible. No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion exacta de su dataset, ni si hubo RLHF/DPO. La innovacion tecnica destacable de esta ficha es la combinacion de cuantizacion selectiva por modulo (INT4 solo en expertos, INT8 en el resto de proyecciones, BF16 en componentes sensibles) con el offload de la tabla n-gram a host RAM o a un servidor externo, lo que hace viable el contexto de 524k-1M en GPUs de gama profesional.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento explicito (etiquetas think) validado en 18/18 pruebas.
- Generacion de codigo y uso de herramientas: 30/30 tool calls correctas con la peticion real de opencode.
- Capacidades de agente: ejecucion de tareas con comandos reales, 9/10 tareas de agente superadas en la bateria de pruebas.
- Vision image-text-to-text: 13/15 pruebas de vision superadas; soporta entrada de imagenes junto con texto.
- Contexto largo extremo: recuperacion tipo needle 8/8 a 64k, 128k, 256k, 512k y 965k tokens.
- Multilingue es/en, con foco especial en castellano (respuestas largas de 11.000-15.000 tokens sin caracteres CJK espurios).
- Decodificacion especulativa mediante cabeza MTP (MTP 2 en configuraciones de 48 GB y 32 GB).
- Compatible con endpoints de vLLM y con el cliente opencode.

## Casos de uso

- Agente de administracion de sistemas Linux: el modelo se ha calibrado y evaluado precisamente para este escenario, con tool calling real sobre opencode y ejecucion de comandos; su ventana de 524k-1M tokens permite arrastrar el historial completo de una sesion de diagnostico sin truncar.
- Atencion al cliente tecnica multi-turno: con dos sesiones completas de 524.288 tokens en una L40S, se pueden mantener conversaciones muy largas con contexto acumulado de incidencias, logs y documentacion.
- Analisis de documentos extensos y codebases: la recuperacion needle 8/8 a 965k tokens lo hace apto para preguntas sobre repositorios o manuales completos en una sola pasada.
- Automatizacion de CI/CD con tool calling: integrable en pipelines que invocan herramientas externas (build, test, deploy) mediante function calling validado con la peticion real de opencode.
- Procesamiento multimodal de capturas y diagramas: la torre de vision permite interpretar pantallas de terminal, diagramas de red o capturas de error junto con instrucciones en texto.
- Asistente de soporte en castellano para equipos de TI: respuestas largas (11.000-15.000 tokens) verificadas sin degradacion a otros idiomas, adecuado para informes tecnicos y runbooks.
- Despliegue en estaciones de trabajo con GPU profesional: con 23,5 GB en GPU cabe en una RTX PRO 6000 o L40S, y en 32 GB (RTX 5090) con una sesion de 524k y `--max-num-batched-tokens 4096`.

## Benchmarks y rendimiento

| Metrica | Resultado | Entorno |
|---|---|---|
| KLD vs BF16 (top-128 logits, traza publica) | 0.0546 media (mediana 0.0042, p90 0.092) | RTX PRO 6000 Max-Q |
| KLD traza sysadmin (tokens de respuesta) | 0.0124 | RTX PRO 6000 Max-Q |
| Needle 64k / 128k / 482k | 8/8 / 8/8 / 8/8 | L40S 48 GB, MTP 2 |
| Needle 64k / 128k / 256k / 512k / 965k | 8/8 en todos | Max-Q 96 GB, contexto 1.048.576, sin MTP |
| Decode 1 peticion | 175,6 tok/s | L40S 48 GB, MTP 2 |
| Decode agregado 2 / 4 / 8 peticiones | 247 / 413 / 745 tok/s | L40S 48 GB, MTP 2 |
| Decode 32 GB simulado | 143 tok/s a 491k | Max-Q limitada a 32.091 MiB |
| Prefill 16k / 1,04M | 14.569 / 12.527 tok/s | Max-Q 96 GB |
| Tool calls (opencode real) | 30/30 | Max-Q 96 GB |
| Razonamiento | 18/18 | Max-Q 96 GB |
| Vision | 13/15 | Max-Q 96 GB |
| Tareas de agente | 9/10 | Max-Q 96 GB |
| Sesiones concurrentes | 8/8 | Max-Q 96 GB |
| Decode sin service-ple | 71-78 tok/s | A40 48 GB (Ampere) |

## Requisitos de hardware

- VRAM en GPU: 23,5 GB para pesos, torre de vision y cabeza MTP. El KV cache adicional depende de la configuracion: pool de 1.534.843 tokens en L40S 48 GB (2,9 sesiones completas) y 528.290 tokens en 32 GB.
- RAM de host: unos 70 GB libres si se mantiene la tabla n-gram en host (modo por defecto de vLLM); alternativa es servirla desde otra maquina con `service-ple` 0.3.1.
- GPUs probadas: NVIDIA L40S 48 GB (Ada), RTX PRO 6000 Blackwell Max-Q 96 GB, A40 48 GB (Ampere). Configuracion de 32 GB simulada sobre la Max-Q (sin tarjeta real de 32 GB probada).
- Cabe en consumer GPU de 32 GB (p. ej. RTX 5090, 32.607 MiB) con una unica sesion de 524.288 tokens y `--max-num-batched-tokens 4096`; con 8192 se agota la memoria.
- Despliegue: vLLM compilado desde `main` (commit `a6e05c408` + PR #71659 y #71965), Python 3.12, PyTorch 2.14 / CUDA 13.2, driver 595.58. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. En Ampere (A40) el decode cae a 71-78 tok/s frente a 175,6 tok/s en Ada con MTP 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16, base) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | Hugging Face oficial | Referencia de calidad; requiere mucha mas VRAM |
| Esta cuantizacion GPTQ W4A16 g64 | 7,23B (safetensors) | 524.288-1.048.576 | Apache-2.0 | Hugging Face (comunidad) | KLD 0.0546; cabe en 32-48 GB |
| Cuantizaciones W4A16 externas | no disponible | no disponible | no disponible | no disponible | El autor indica que su KLD iguala a la mejor W4A16 externa medida y supera a NVFP4 W4A4 |

No se dispone en la informacion proporcionada de datos comparativos detallados de otras alternativas de la misma categoria (mismo tamano o misma tarea) mas alla de las referencias del propio autor a cuantizaciones W4A16 y NVFP4 W4A4 externas.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Qwen/Alibaba; es una cuantizacion de comunidad sin soporte formal del fabricante.
- Requiere una build especifica de vLLM desde `main` con parches concretos (PR #71659 y #71965); las versiones estables pueden no funcionar.
- La tabla n-gram de 41 GB necesita unos 70 GB de RAM de host o un servidor `service-ple` externo; no cabe en la GPU.
- La configuracion de 32 GB solo se ha validado de forma simulada sobre una Max-Q limitada por memoria; no se ha probado en una tarjeta real de 32 GB.
- El modelo esta calibrado y evaluado para administracion de sistemas Linux en castellano; el rendimiento en otros dominios o idiomas puede diferir.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas especificas en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero al derivar de un modelo de comunidad conviene verificar la trazabilidad de los pesos y las condiciones del modelo base.
- En GPUs Ampere el throughput de decode es aproximadamente la mitad que en Ada (71-78 frente a 175,6 tok/s).
- La ventana de contexto efectiva se reduce a 524.288 tokens por sesion en configuraciones de 48 GB y 32 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JRamirez-UAB/Qwen4-35B-A3B-GPTQ-W4A16-g64-MTP-32-48GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Servidor de tabla n-gram service-ple: https://github.com/jramirez-uab/service-ple
- PR de vLLM #71659: https://github.com/vllm-project/vllm/pull/71659
- PR de vLLM #71965: https://github.com/vllm-project/vllm/pull/71965
