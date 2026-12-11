# JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-EXL3-4.0bpw-MTP-48GB

## Resumen

ThinkingCap-Qwen4-35B-A3B-EXL3-4.0bpw-MTP-48GB es una cuantizacion EXL3 no oficial, de caracter experimental, del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune Apache-2.0 de Qwen/Qwen4-35B-A3B. La publica el usuario JRamirez-UAB y su objetivo es empaquetar un modelo MoE multimodal de 35B de parametros (A3B, con aproximadamente 3B activos) en un formato que quepa y funcione en una unica GPU de 48 GB, en concreto una NVIDIA A40 Ampere, sirviendo sesiones de hasta 524.288 tokens con vision y decodificacion especulativa MTP.

La relevancia practica del artefacto es que demuestra una receta concreta de cuantizacion mixta: expertos enrutados a 4 bits por peso, atencion lineal, atencion completa y experto compartido a 8 bits, cabeza a 8 bits, vision a 6 bits y cabeza MTP a 4 bits, con 4,17 bpw de media sobre el checkpoint. El autor lo calibra con trazas reales de administracion de sistemas y agentes en castellano, orientado a un caso de uso muy especifico: un agente local de sysadmin Linux con opencode y tool calling para un departamento de TI universitario.

El modelo base es una arquitectura Qwen4 MoE con capacidades de imagen-texto, etiquetas think y modo de razonamiento configurable mediante reasoning_effort. Esta ficha describe la cuantizacion EXL3 publicada, no el modelo original, y todos los datos de rendimiento proceden de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal y atencion completa, vision y cabeza MTP |
| Parametros totales | 10.501.480.096 (segun safetensors del repo); el modelo base se denomina 35B-A3B |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | 524.288 tokens por sesion (probado en A40) |
| Tipos de cuantizacion | EXL3 mixta: expertos enrutados 4 bpw, atencion lineal/completa y experto compartido 8 bpw, cabeza 8 bits, vision 6 bits, MTP 4 bits (4,17 bpw medio) |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3), 3 shards, 20,0 GiB; index JSON con y sin tabla PLE local |

## Arquitectura y entrenamiento

La cuantizacion se aplica sobre un transformer MoE de la familia Qwen4 con dos tipos de atencion (lineal y completa), un experto compartido, torre de vision y cabeza MTP (multi-token prediction) para decodificacion especulativa. El esquema EXL3 reparte precision de forma asimetrica: los expertos enrutados, que concentran la mayor parte de los parametros, van a 4 bits por peso, mientras que las capas de atencion y el experto compartido se mantienen a 8 bits para preservar calidad. La calibracion se realizo con trazas propias de conversaciones de sysadmin y agentes en castellano, lo que sesga la calidad hacia ese dominio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base. La model card indica que ThinkingCap expone un parametro reasoning_effort con niveles xhigh, high (por defecto), low y off, y que el muestreo recomendado es temperature 1.0, top_p 0.95 y top_k 20. La tabla PLE (41 GB, BF16) no esta incluida en el repo y debe servirse desde el repositorio complementario o colocarse junto a los pesos.

## Capacidades

- Generacion de texto y razonamiento con modo thinking y control de esfuerzo mediante reasoning_effort.
- Tool calling y function calling, validado con peticiones reales de opencode (30/30 en la bateria de herramientas).
- Tareas de agente multi-paso, con 10/10 en tareas de agente y generacion funcional de un juego de snake (3/3).
- Vision imagen-texto, con 14/15 en la bateria de vision del autor.
- Contexto largo extremo: recuperacion tipo needle a 64k, 128k y 482k tokens (8/8 en cada nivel).
- Multilingue en es y en, con ausencia de fugas de CJK en las pruebas del autor.
- Decodificacion especulativa MTP con 1 token de anticipacion.

## Casos de uso

- Agente local de administracion de sistemas Linux: el modelo se sirve en una A40 y se conecta a opencode con tool calling para ejecutar diagnosticos, leer logs y aplicar cambios en servidores, aprovechando las trazas de calibracion en castellano del propio autor.
- Analisis de documentos y codigo de gran extension: con 524.288 tokens por sesion se pueden cargar repositorios completos o manuales tecnicos y hacer preguntas sobre ellos sin trocear el contexto.
- Asistencia tecnica en castellano para mesas de ayuda de TI: conversaciones multi-turno con contexto largo y capacidad de razonamiento configurable para alternar respuestas rapidas (off/low) y analisis profundos (high/xhigh).
- Procesamiento de capturas de pantalla y diagramas de infraestructura: la torre de vision permite interpretar imagenes de consolas, paneles de monitorizacion o esquemas de red dentro del mismo flujo de agente.
- Generacion y revision de codigo en pipelines de CI/CD: el soporte de tool calling y la cabeza MTP permiten integrarlo en flujos automatizados de revision de parches o generacion de scripts de despliegue.
- Despliegue en hardware de gama profesional con una sola GPU: al ocupar 21 GB de pesos y 41 GB de VRAM en pico, encaja en estaciones con A40 o tarjetas de 48 GB sin necesidad de multi-GPU.
- Investigacion sobre cuantizacion: sirve como referencia reproducible para estudiar el impacto de esquemas EXL3 mixtos con KLD medido frente a BF16.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD medio frente a BF16 (top-256, 417 conversaciones, 204.170 tokens) | 0,058009 ± 0,003065 |
| KLD mediana / p90 / p95 / p99 | 0,000313 / 0,132985 / 0,293501 / 0,968976 |
| Mismo token top-1 | 94,16 % |
| Ratio de perplejidad Q/base | 1,0324 |
| Prompt de 438.434 tokens | respondido en 112 s (finish=stop) |
| Needle a 425.926 tokens | encontrado en 108 s |
| Decodificacion 8.192 tokens, 1/2/4/8 peticiones | 129 / 199 / 339 / 504 tok/s agregados |
| Bateria de herramientas | 30/30 |
| Bateria de razonamiento | 18/18 (mediana 189 tokens de razonamiento) |
| Bateria de vision | 14/15 |
| Needles 64k / 128k / 482k | 8/8, 8/8, 8/8 |
| 8 sesiones x 30k | 8/8 (4.281 tok/s agregados en prefill) |
| Tareas de agente / snake | 10/10 en 127 s / 3/3 ejecutado |
| VRAM pico | 41,0 GB |

## Requisitos de hardware

- VRAM estimada: 41,0 GB en pico con contexto de 524.288 tokens, KV k8v4_per_token_head, MTP 1 y vision; los pesos ocupan unos 21 GB.
- GPU probada: NVIDIA A40 48 GB (Ampere). Existe un pack Basalt equivalente para Blackwell de 48 GB con MTP DFlash2 8.
- No se han probado configuraciones por debajo de 48 GB; el autor las marca como no testeadas.
- Despliegue mediante vLLM nightly con soporte Qwen4-MoE (la version estable 0.35.0 no lo incluye), vllm-quantpack 0.1.19, exllamav3 1.7.2 y service-ple-connector-vllm 0.4.0.
- La tabla PLE de 41 GB debe servirse desde el repositorio complementario o colocarse en disco junto a los pesos.
- Throughput medido: hasta 504 tok/s agregados con 8 peticiones concurrentes de 8.192 tokens en la A40.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Esta cuantizacion (EXL3 4.0 bpw) | 10,5B en safetensors (base 35B-A3B) | 524.288 | EXL3 safetensors para vLLM | Apache-2.0 | Experimental, comunidad |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (BF16) | 35B-A3B | No disponible en la informacion | BF16 | Apache-2.0 | Base oficial del fine-tune |
| ThinkingCap-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-48GB | 35B-A3B | 524.288 | EXL3 para Blackwell | Apache-2.0 | Experimental, misma receta para Blackwell |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial y experimental: no es un lanzamiento de Qwen ni de BottleCap AI.
- Calibrada exclusivamente con trazas de sysadmin en castellano; el rendimiento en otros dominios o idiomas puede diferir.
- Solo se han validado es y en; no hay garantia para otros idiomas.
- Requiere una build nightly de vLLM con soporte Qwen4-MoE y dependencias muy especificas; las versiones estables no funcionan.
- Necesita la tabla PLE de 41 GB desde un repositorio externo, lo que complica el despliegue.
- No se ha medido el test de bucles de repeticion de 30 ejecuciones; el autor recomienda mantener max_tokens en 32.768 para respuestas largas.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero al ser una cuantizacion de comunidad conviene verificar los terminos del modelo base antes de produccion.
- No probada en GPUs de menos de 48 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-EXL3-4.0bpw-MTP-48GB
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE complementaria: https://huggingface.co/datasets/JRamirez-UAB/Qwen4-35B-A3B-PLE-BF16
- Pack Basalt para Blackwell: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-48GB
- vllm-quantpack: https://pypi.org/project/vllm-quantpack/
