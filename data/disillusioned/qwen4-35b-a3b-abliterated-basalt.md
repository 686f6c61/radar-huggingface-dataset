# disillusioned/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es una build cuantizada en NVFP4 (4 bits) del modelo Qwen4-35B-A3B-abliterated de OrcaRouter, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token. El autor, disillusioned, empaqueta los pesos en un unico archivo `.basalt` que incluye tokenizer, plantilla de chat, torre de vision y dos drafters especulativos (MTP y DFlash 2), pensado para ejecutarse en GPU NVIDIA Blackwell con el runtime Basalt 0.8.0.

El modelo es una variante "abliterated", es decir, con el comportamiento de rechazo reducido mediante edicion de pesos, lo que lo orienta a red teaming de IA y a escenarios donde se requiere baja censura. La build combina el cabezal MTP abliterated actualizado de OrcaRouter con el modelo principal calibrado original, y esta disponible bajo licencia Apache 2.0 para uso comercial.

Su relevancia radica en que demuestra inferencia local de un MoE de 35B en 4 bits con decodificacion especulativa sobre una unica RTX 5090 de 32 GB, alcanzando cientos de tokens por segundo en decodificacion en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de vision y cabezal MTP |
| Parametros totales | 35.000 millones (segun denominacion 35B) |
| Parametros activos | 3.000 millones (segun denominacion A3B) |
| Longitud de contexto | 32.768 tokens en los benchmarks; configuracion de contenedor hasta 262.144 tokens |
| Tipos de cuantizacion | NVFP4 / FP4 (4 bits), KV cache int8 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (single-file, runtime Basalt 0.8.0) |
| Tamano del repo | 137,5 GB |
| Pipeline | image-text-to-text |
| Modelo base | orcarouter/Qwen4-35B-A3B-abliterated |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con mezcla de expertos (MoE), con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incluye una torre de vision (pipeline image-text-to-text) y un cabezal MTP (multi-token prediction) que actua como drafter especulativo, ademas de un segundo drafter denominado DFlash 2.

La variante "abliterated" proviene de OrcaRouter, que aplico edicion de pesos para reducir el comportamiento de rechazo del modelo original. Esta build concreta combina el cabezal MTP abliterated actualizado de OrcaRouter con el modelo principal calibrado original, y restaura los pesos de expertos originales para preservar el comportamiento previo. El autor no proporciona detalles sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO. La cuantizacion NVFP4 se realiza para GPUs Blackwell, con KV cache en int8.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y modo de razonamiento configurable (reasoning effort).
- Generacion de codigo.
- Capacidades agenticas y de razonamiento multi-paso.
- Tool calling / function calling, con pruebas locales de llamadas a herramientas y recuperacion de errores.
- Entrada de imagen y texto (image-text-to-text) mediante torre de vision.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa mediante drafter MTP o DFlash 2.
- Comportamiento de rechazo reducido (abliterated), orientado a red teaming.
- Salida estructurada JSON y cumplimiento de esquemas (verificado en pruebas locales).

## Casos de uso

- Red teaming de IA: el modelo, al tener el rechazo reducido, sirve para generar casos adversariales y evaluar la robustez de otros sistemas de seguridad.
- Inferencia local en estacion de trabajo: con 32 GB de VRAM en una RTX 5090 se puede servir el modelo en 4 bits con contexto de 32.768 tokens, adecuado para desarrollo y pruebas sin depender de la nube.
- Generacion de codigo asistida: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo y generacion de parches.
- Agentes multi-paso: el soporte de tool calling y razonamiento multi-paso permite construir flujos de agentes con coordinador y workers, aunque las pruebas locales muestran solo 1 de 20 rondas coordinadas exitosas.
- Atencion al cliente automatizada: la ventana de contexto de 32.768 tokens (hasta 262.144 en configuracion de contenedor) permite conversaciones multi-turno con historial largo.
- Analisis de imagenes y documentos: la torre de vision permite tareas image-text-to-text, como descripcion de imagenes o extraccion de informacion de capturas.
- Serving de alto rendimiento en una sola GPU: con decodificacion especulativa alcanza cientos de tokens por segundo en streaming y mas de 2.700 tokens/s agregados con 8 clientes concurrentes.

## Benchmarks y rendimiento

El autor publica resultados locales en una RTX 5090 (32 GB VRAM, 64 GB RAM, SSD NVMe PCIe 5.0), con KV int8, 8 slots, contexto de 32.768 tokens y decodificacion greedy.

Decodificacion en streaming (mediana de 20 streams, 256 tokens de salida):

| Basalt | Drafter | Prosa tok/s | TTFT prosa (ms) | Codigo tok/s | TTFT codigo (ms) |
|---|---|---:|---:|---:|---:|
| 0.7.3 | MTP | 381,4 | 54,5 | 545,5 | 61,9 |
| 0.8.0 | MTP | 400,4 | 51,9 | 580,9 | 59,2 |
| 0.8.0 | DFlash 2 | 332,0 | 56,2 | 605,0 | 59,5 |

Throughput agregado (mediana de 20 oleadas, 256 tokens por peticion):

| Clientes | 0.7.3 MTP | 0.8.0 MTP | 0.8.0 DFlash 2 |
|---:|---:|---:|---:|
| 1 | 885,4 | 907,2 | 989,9 |
| 2 | 1.139,7 | 1.139,5 | 1.428,7 |
| 4 | 1.429,8 | 1.431,2 | 2.006,2 |
| 8 | 1.696,5 | 1.710,0 | 2.717,2 |

Pruebas funcionales locales (0.7.3 MTP / 0.8.0 MTP / 0.8.0 DFlash 2): precision de respuesta 5/6 en las tres; instrucciones 0/2; JSON 2/2; esquema 1/1; llamadas a herramientas 5/5; recuperacion de herramientas 2/2; retornos de worker 78/80; rondas coordinadas 1/20.

En 1.319 preguntas de GSM8K con decodificacion greedy, esta build obtuvo 1.273 aciertos frente a 1.268 de la build de recalibracion (diferencia no concluyente, test de signos bilateral p = 0,47). El autor indica que la replicacion directa de las evaluaciones BF16 de OrcaRouter (13 datasets) esta pendiente y que las diferencias impiden atribuir cambios de puntuacion a la cuantizacion.

## Requisitos de hardware

- VRAM estimada: la build NVFP4 esta pensada para una RTX 5090 de 32 GB; el repo ocupa 137,5 GB en disco pero el runtime usa `--mmap-experts` para mapear expertos desde disco.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090); requiere driver compatible y cuBLAS 13.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB; no se indican otras consumer.
- Despliegue: runtime Basalt 0.8.0 (comandos `basalt doctor` y `basalt serve`), con opciones `--drafter mtp` o `--drafter dflash2`, `--kv int8`, `--max-context 32768`, `--max-running 8`, `--mmap-experts`; hay configuracion de contenedor con contexto de 262.144 tokens en el puerto 8080.
- Latencia y throughput: TTFT mediano de 51,9 a 61,9 ms; decodificacion en streaming de 332 a 605 tokens/s; throughput agregado de hasta 2.717,2 tokens/s con 8 clientes y DFlash 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Basalt | 35B totales / 3B activos | 32.768 (hasta 262.144 en contenedor) | NVFP4 4 bits | Apache 2.0 | Hugging Face, runtime Basalt |
| orcarouter/Qwen4-35B-A3B-abliterated (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face, vLLM |
| Build de recalibracion de funcion-call (mismo autor) | 35B totales / 3B activos | no disponible | NVFP4 4 bits | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce sustancialmente el comportamiento de rechazo; el modelo puede producir respuestas daninas o inexactas. Revisar las salidas antes de actuar sobre ellas, especialmente las llamadas a herramientas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterated puede implicar riesgos de cumplimiento en entornos regulados.
- Las pruebas funcionales locales muestran 0/2 en instrucciones y 1/20 en rondas coordinadas, lo que sugiere fragilidad en tareas agenticas complejas.
- La replicacion de las evaluaciones BF16 de OrcaRouter esta pendiente; las diferencias de prompts y clasificadores impiden atribuir cambios de puntuacion a la cuantizacion.
- Requiere hardware Blackwell y cuBLAS 13; no es portable a GPUs anteriores sin recompilacion o conversion.
- El repo de 137,5 GB exige almacenamiento NVMe y mapeo de expertos desde disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Release de Basalt 0.8.0: https://github.com/jesdga95/basalt/releases/tag/v0.8.0
- Requisitos de Basalt: https://github.com/jesdga95/basalt/blob/v0.8.0/docs/platforms.md#release-archives
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
- Checksum SHA-256: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt/blob/main/Qwen4-35B-A3B-abliterated-NVFP4.basalt.sha256
- Configuracion de contenedor: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt/blob/main/basalt_config.json
