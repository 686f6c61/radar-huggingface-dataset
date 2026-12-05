# JRamirez-UAB/Qwen4-35B-A3B-GPTQ-W4A16-g64-MTP-32-48GB

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen/Alibaba, disenado para tareas multimodales de texto e imagen con un enfoque en eficiencia computacional: activa solo una fraccion de sus parametros por token. Esta ficha describe una cuantizacion no oficial de la comunidad, publicada por JRamirez-UAB, que aplica GPTQ W4A16 en formato `compressed-tensors` para permitir el despliegue en GPUs de 48 GB manteniendo contexto largo y capacidades de vision.

La cuantizacion reduce los pesos del modelo base a INT4 para los 256 expertos enrutados de cada capa (grupo de 64), INT8 por canal para atencion, proyecciones GatedDeltaNet y el experto compartido, e INT8 con grupo de 128 para `lm_head`. La torre de vision, los embeddings, la cabeza MTP y la tabla n-grama PLE permanecen en BF16. El resultado es una porcion en GPU de 23,5 GB que permite servir dos sesiones completas de 524.288 tokens en una unica L40S.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion orientado a produccion para un modelo MoE multimodal con decodificacion especulativa (MTP) y contexto extremadamente largo, con metricas de divergencia KL reportadas frente al modelo BF16 y pruebas de recuperacion en contexto de hasta 965k tokens. Es una receta practica para equipos que necesitan desplegar un agente local de administracion de sistemas en castellano sobre hardware de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (GatedDeltaNet) y torre de vision; cabeza MTP para decodificacion especulativa |
| Parametros totales | 7.229.858.918 (pesos cuantizados en safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 524.288 tokens por sesion en 48 GB; 1.048.576 tokens nativos en 96 GB |
| Tipos de cuantizacion | GPTQ W4A16 (expertos INT4 g64), INT8 per channel (atencion, GatedDeltaNet, experto compartido), INT8 g128 (`lm_head`), BF16 (vision, embeddings, MTP, PLE) |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa y un experto compartido, combinada con proyecciones GatedDeltaNet y una torre de vision para entrada image-text-to-text. Incluye una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa, y una tabla n-grama PLE de 41 GB que actua como memoria externa de n-gramas. La cuantizacion preserva la torre de vision, los embeddings, la cabeza MTP y la tabla PLE en BF16, mientras que el resto del cuerpo del modelo se comprime a INT4/INT8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada. La model card de esta cuantizacion se centra en el proceso de compresion y evaluacion, no en el entrenamiento del modelo base. La innovacion tecnica destacable de esta ficha es la separacion de la tabla PLE fuera de la GPU, servida por `service-ple` o mantenida en RAM del host por vLLM, lo que permite que un unico GPU de 48 GB aloje todos los expertos y el KV cache completo.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento evaluado en 18/18 tareas.
- Capacidades de vision: entrada image-text-to-text, evaluada en 13/15 tareas.
- Tool calling / function calling: 30/30 llamadas correctas con la peticion real de opencode.
- Soporte de agentes: tareas de agente con ejecucion real de comandos, 9/10 completadas.
- Contexto largo: recuperacion tipo needle 8/8 a 64k, 128k, 256k, 512k y 965k tokens.
- Decodificacion especulativa mediante cabeza MTP (MTP 2 configurado en la prueba de 48 GB).
- Capacidades multilingues en espanol e ingles, con respuestas largas en espanol de 11.055-15.125 tokens sin caracteres CJK.
- Sesiones concurrentes: 8/8 sesiones concurrentes evaluadas correctamente.

## Casos de uso

- Agente local de administracion de sistemas Linux: el modelo se integra con opencode y tool calling para ejecutar comandos reales, aprovechando las 30/30 llamadas correctas y las 9/10 tareas de agente completadas en la bateria de pruebas. Es adecuado por su soporte de function calling y su contexto de 524k tokens para mantener el historial de sesion.
- Atencion al cliente automatizada multi-turno: con 524.288 tokens por sesion y un pool KV de 1.534.843 tokens en L40S, puede gestionar conversaciones largas con historial extenso y dos sesiones completas simultaneas.
- Analisis de documentos largos y recuperacion de informacion: la recuperacion needle 8/8 a 965k tokens en la configuracion de 96 GB lo hace apto para preguntas sobre corpus extensos, actas o expedientes.
- Generacion de codigo y scripts de automatizacion: el soporte de tool calling y razonamiento permite integrarlo en pipelines de CI/CD o en asistentes de terminal para generar y validar comandos.
- Procesamiento de imagenes tecnicas: la torre de vision en BF16 y la evaluacion 13/15 en tareas visuales permiten describir capturas de pantalla, diagramas de red o errores en consolas.
- Despliegue en infraestructura de 48 GB: una unica L40S 48 GB sirve el modelo con MTP 2 y vision a 175,6 tok/s por peticion, adecuado para equipos con GPUs Ada de gama media-alta.
- Asistencia en espanol para departamentos de TI: las trazas de calibracion incluyen conversaciones reales de sysadmin en espanol, y las respuestas largas en castellano se completaron sin caracteres CJK, lo que respalda su uso en entornos hispanohablantes.

## Benchmarks y rendimiento

| Metrica | Resultado | Configuracion |
|---|---|---|
| KLD vs BF16 (top-128 logits) | 0,0546 media (mediana 0,0042, p90 0,092) | Traza publica, Max-Q |
| KLD traza sysadmin (tokens de respuesta) | 0,0124 | Traza propia |
| Needle 8/8 | 64k, 128k, 482k | L40S 48 GB |
| Needle 8/8 | 64k, 128k, 256k, 512k, 965k | Max-Q 96 GB |
| Tool calls | 30/30 | Max-Q, peticion real opencode |
| Razonamiento | 18/18 | Max-Q |
| Vision | 13/15 | Max-Q |
| Tareas de agente | 9/10 | Max-Q |
| Sesiones concurrentes | 8/8 | Max-Q |
| Decode (1 peticion, MTP 2) | 175,6 tok/s | L40S 48 GB |
| Decode agregado (2/4/8 peticiones) | 247 / 413 / 745 tok/s | L40S 48 GB |
| Prefill (prompt 16k) | 14.569 tok/s | Max-Q |
| Prefill (prompt 1,04M) | 12.527 tok/s | Max-Q |

## Requisitos de hardware

- VRAM estimada: 23,5 GB para pesos, torre de vision y cabeza MTP en GPU; el KV cache adicional depende de la configuracion (pool de 1.534.843 tokens en L40S con KV fp8).
- GPU recomendadas: NVIDIA L40S 48 GB (Ada) para la configuracion de servicio con 524k tokens y MTP 2; NVIDIA RTX PRO 6000 Blackwell Max-Q 96 GB para contexto nativo de 1.048.576 tokens sin MTP.
- GPU consumer: no cabe en RTX 3090 de 24 GB (23,5 GB de pesos dejan margen insuficiente). No se ha probado en A40 Ampere de 48 GB.
- Opciones de despliegue: vLLM compilado desde `main` (commit `a6e05c408` + PR #71659 y PR #71965), Python 3.12, PyTorch 2.14 / CUDA 13.2, driver 595.58. La tabla PLE se sirve con `service-ple` 0.3.1 desde una maquina separada sin GPU, o se mantiene en RAM del host con vLLM (41 GB de RAM fijada por servidor).
- Latencia y throughput: 175,6 tok/s de decode para una peticion en L40S con MTP 2; 745 tok/s agregados con 8 peticiones; prefill de 14.569 tok/s para 16k y 12.527 tok/s para 1,04M en Max-Q.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| JRamirez-UAB/Qwen4-35B-A3B-GPTQ-W4A16-g64-MTP-32-48GB | 7,23B en safetensors (base 35B-A3B) | 524.288 (48 GB) / 1.048.576 (96 GB) | GPTQ W4A16 + INT8 | Apache-2.0 | Testado en L40S y Max-Q |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B | 1.048.576 nativo | BF16 | Apache-2.0 | Modelo base de referencia |
| Cuantizacion W4A16 externa (no identificada) | no disponible | no disponible | W4A16 | no disponible | KLD comparable segun la model card |
| NVFP4 W4A4 (no identificada) | no disponible | no disponible | W4A4 | no disponible | KLD superior segun la model card |

La model card menciona comparaciones de KLD frente a una cuantizacion W4A16 externa y una NVFP4 W4A4, pero no proporciona sus identificadores ni enlaces, por lo que no se pueden detallar sus especificaciones.

## Limitaciones y advertencias

- Cuantizacion no oficial: no es un lanzamiento de Qwen/Alibaba; la licencia Apache-2.0 se hereda del modelo base, pero el autor de la cuantizacion no ofrece garantias.
- Solo se han probado dos configuraciones concretas (L40S 48 GB y RTX PRO 6000 Max-Q 96 GB); otros hardware, incluida Ampere de 48 GB, no estan validados.
- La tabla PLE de 41 GB no cabe en GPU: requiere `service-ple` en otra maquina o 41 GB de RAM fijada por servidor, lo que anade complejidad operativa.
- Requiere una build de vLLM desde `main` con parches especificos (PR #71659 y PR #71965); no funciona con versiones genericas.
- Riesgo de alucinacion inherente al modelo base; no se reportan evaluaciones de sesgo en la informacion disponible.
- El enfoque de evaluacion esta sesgado hacia un caso de uso concreto (agente sysadmin en espanol); los numeros pueden diferir en otros dominios o idiomas.
- En la configuracion de 96 GB con `--gpu-memory-utilization 0.95` solo quedan 196 MiB libres en pico; se recomienda dimensionar con `--kv-cache-memory` para servicio.
- La decodificacion especulativa MTP solo se probo en la configuracion de 48 GB; en la de 96 GB se ejecuto sin MTP.
- Idiomas limitados a es y en; no se garantiza calidad en otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JRamirez-UAB/Qwen4-35B-A3B-GPTQ-W4A16-g64-MTP-32-48GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Servidor de tabla PLE: https://github.com/jramirez-uab/service-ple
- PR de vLLM #71659: https://github.com/vllm-project/vllm/pull/71659
- PR de vLLM #71965: https://github.com/vllm-project/vllm/pull/71965
