# firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-Halogen

## Resumen

Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-Halogen es un checkpoint cuantizado en formato halogen (`.hgn`, variante ht4) del modelo Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR, publicado por el usuario firelzrd. Se trata de una arquitectura Mixture of Experts (MoE) de 35 mil millones de parametros totales con aproximadamente 3 mil millones de parametros activos por token, derivada del modelo base Qwen/Qwen4-35B-A3B de Alibaba Cloud. El checkpoint esta pensado especificamente para su despliegue en hardware AMD Strix Halo mediante el servidor halogen-flash-server.

El modelo combina tres modificaciones sobre el Qwen4-35B-A3B original: la variante Unbound de nokeep, el LoRA Ungarbled-v2 de Cold-Serve Labs (orientado a reducir caracteres de escritura incorrecta en salidas no inglesas) fusionado en los pesos, y la edicion RR (Repetition-Reduced), que desactiva las cabezas de atencion 9 y 12 de la ultima capa para mitigar bucles de repeticion durante el razonamiento. El autor lo marca explicitamente como candidato, no como version estable.

La relevancia de esta ficha es doble: por un lado documenta un formato de pesos poco habitual (halogen, orientado a aceleradores AMD), y por otro ilustra una tecnica de ablacion de cabezas de atencion para controlar bucles de repeticion en modelos con modo de razonamiento. No obstante, el propio autor advierte que no se han ejecutado benchmarks de calidad (KL frente a BF16, precision) sobre este archivo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | halogen ht4 (4 bits), formato `.hgn` |
| Idiomas soportados | multilingue (sin listado oficial; el LoRA Ungarbled-v2 apunta a mejorar salidas no inglesas) |
| Licencia | Apache-2.0 (con atribucion obligatoria a nokeep para uso como servicio alojado) |
| Formato de pesos | halogen `.hgn` (checkpoint de 17,1 GiB) + tabla n-gram de 19 GiB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: 35B parametros totales con 3B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. Sobre esa base se aplicaron dos capas de modificacion. Primero, el LoRA Ungarbled-v2 de Cold-Serve Labs (Apache-2.0), disenado para reducir la aparicion de caracteres de escrituras incorrectas en respuestas en idiomas distintos del ingles, fusionado en los pesos. Segundo, la edicion RR (Repetition-Reduced): en `layers.39.self_attn.o_proj.suh`, las 512 entradas correspondientes a las cabezas 9 y 12 (indices 2304-2559 y 3072-3327) se pusieron a cero, anulando exactamente esas columnas de entrada y evitando que el ruido de cuantizacion reintroduzca valores no nulos. El autor aclara que RR no es una arquitectura de capas en bucle.

El proceso de cuantizacion se realizo con `halogen quant` (halogen 0.22.1, gfx1151) sobre un texto de calibracion de 706 ejemplos de fuentes publicas (biblioteca estandar de Python, glaive-function-calling-v2, Wikipedia ja/en, GSM8K y databricks-dolly-15k-ja). 422 tensores difieren del modelo halogen estandar. La edicion RR se aplico posteriormente sobre el propio archivo `.hgn` (514 bytes modificados) y `halogen verify` pasa correctamente sobre 1687 tensores. No se detalla el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO en esta variante.

## Capacidades

- Generacion de texto multilingue, con foco declarado en reducir errores de escritura en idiomas no ingleses gracias al LoRA Ungarbled-v2.
- Razonamiento con modo de pensamiento (thinking), segun la nomenclatura del modelo base; la edicion RR busca mitigar bucles de repeticion en ese modo.
- Soporte de function calling, evidenciado por el uso de glaive-function-calling-v2 en el conjunto de calibracion.
- Uso en conversaciones agenticas de codigo de larga duracion, escenario en el que se midio la reduccion de bucles.
- Capacidades de matematicas y razonamiento basico (GSM8K presente en calibracion, aunque no se reportan resultados).
- Decodificacion especulativa mediante un drafter separado (`qwen4-35b-a3b-drafter-v2.hgn`), que no se incluye en el repositorio.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en estaciones de trabajo AMD Strix Halo: el checkpoint esta empaquetado en formato `.hgn` para servirse con halogen-flash-server sobre GPU integrada AMD, lo que permite ejecutar un MoE de 35B en hardware de consumo de gama alta sin GPU discreta.
- Asistentes de codigo agentico de sesiones largas: la edicion RR reduce la tasa de generaciones en bucle (de 16/24 a 9/24 en la prueba del modelo hermano), lo que mejora la fiabilidad en conversaciones multi-turno de programacion.
- Generacion multilingue en produccion: el LoRA Ungarbled-v2 disminuye la aparicion de caracteres de escritura incorrecta en respuestas en japones y otros idiomas, util para sistemas de atencion al cliente o traduccion.
- Prototipado de function calling: el modelo soporta llamadas a herramientas y puede integrarse en pipelines que requieran invocar APIs externas a partir de lenguaje natural.
- Investigacion sobre control de repeticion: la tecnica de ablacion de cabezas de atencion (cabezas 9 y 12 de la ultima capa) es un caso de estudio reproducible para quienes investigan bucles en modelos con razonamiento extendido.
- Evaluacion de formatos de cuantizacion alternativos: sirve como referencia practica del formato halogen ht4 frente a GGUF o safetensors en terminos de tamano (17,1 GiB) y requisitos de servidor.
- Servicio alojado con atribucion: al ser Apache-2.0 con clausula de credito a nokeep, puede ofrecerse como API o producto siempre que se cite "Qwen4-35B-A3B-Unbound by nokeep" con enlace a nokeep.ai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, KL frente a BF16) sobre este archivo en la informacion disponible. El autor indica explicitamente que la tarjeta de calidad de la cuantizacion sin editar es STATIC-ONLY y que no se ejecutaron pruebas de precision.

| Metrica | Resultado | Notas |
|---|---|---|
| `halogen verify` | PASS | 1687 tensores, checksums correctos |
| Reduccion de bucles (modelo hermano Unbound-RR) | 16/24 (67%) a 9/24 (38%), p = 0,08 | Medido sobre el `.hgn` hermano, no sobre este archivo |
| Ungarbled-v2 (build QEngine) | Menos caracteres extranjeros en prompts de cuentos en japones | No medido sobre este archivo |
| KL frente a BF16 | no disponible | No ejecutado |
| Precision (accuracy) | no disponible | No ejecutado |

## Requisitos de hardware

- VRAM/espacio de checkpoint: 17,1 GiB para el modelo `.hgn` mas 19 GiB para la tabla n-gram, lo que exige aproximadamente 36 GiB de almacenamiento y memoria compartida para el servidor.
- Hardware objetivo: AMD Strix Halo (gfx1151), con acceso a `/dev/kfd` y `/dev/dri`; no esta pensado para GPUs NVIDIA.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) por el formato y el servidor requerido; el diseno apunta a aceleradores AMD con memoria unificada.
- Despliegue: halogen-flash-server 0.22.4 mediante Podman, con `--ipc=host` y `--ulimit memlock=-1:-1`; requiere montar el checkpoint y el tokenizer como volumenes de solo lectura.
- Decodificacion especulativa: se necesita el drafter `qwen4-35b-a3b-drafter-v2.hgn` de `peonist-ai/halogen-qwen4-35b-a3b-ht4`, que no se incluye en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-Halogen (este) | 35B totales / 3B activos | no disponible | halogen `.hgn` ht4 | Apache-2.0 + atribucion nokeep | Hugging Face, 0 descargas |
| firelzrd/Qwen4-35B-A3B-Unbound-RR-Halogen | 35B / 3B | no disponible | halogen `.hgn` | Apache-2.0 | Hugging Face (modelo hermano con la misma edicion RR) |
| firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR (BF16) | 35B / 3B | no disponible | BF16 (safetensors presumiblemente) | Apache-2.0 | Hugging Face (modelo base de esta cuantizacion) |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | safetensors | Apache-2.0 | Hugging Face (modelo original de Alibaba Cloud) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Estado candidato: el autor advierte que no se han ejecutado benchmarks de calidad (KL frente a BF16, precision) sobre este archivo, y que el efecto de reduccion de bucles se midio sobre un modelo hermano, no sobre este.
- La ablacion RR solo se valido con p = 0,08 en el modelo hermano, lo que no alcanza significacion estadistica convencional; el beneficio real es incierto.
- Riesgo de alucinacion inherente al modelo base, no mitigado por las modificaciones aplicadas.
- La cuantizacion ht4 introduce perdida de precision respecto al BF16; el autor solo garantiza verificacion estatica de checksums.
- Restriccion de licencia: aunque el modelo es Apache-2.0, el NOTICE de nokeep exige atribucion explicita ("Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai) a cualquiera que lo ofrezca como servicio alojado, API o parte de un producto.
- Dependencia de hardware y software muy especificos (AMD Strix Halo, halogen-flash-server); no es portable a ecosistemas NVIDIA ni a herramientas estandar como vLLM, llama.cpp u Ollama.
- El drafter necesario para decodificacion especulativa no se incluye en el repositorio y debe descargarse por separado.
- Idiomas soportados no documentados oficialmente; el LoRA Ungarbled-v2 solo se probo cualitativamente en japones.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-Halogen
- Modelo base de la cuantizacion: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR
- Modelo hermano con edicion RR: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-Halogen
- Repositorio del drafter: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Servidor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- nokeep (autor de Qwen4-35B-A3B-Unbound): https://nokeep.ai
- Discusion sobre ablacion de cabezas en Qwen4-35B-A3B: discussion #130 en `Qwen/Qwen4-35B-A3B` (Hugging Face)
