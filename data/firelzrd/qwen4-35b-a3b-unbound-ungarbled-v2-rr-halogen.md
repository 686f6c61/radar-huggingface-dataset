# firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-Halogen

## Resumen

Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-Halogen es un checkpoint cuantizado en formato `.hgn` (halogen, ht4) del modelo Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR, publicado por el usuario firelzrd. El modelo parte del Qwen4-35B-A3B de Alibaba Cloud (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos) y le aplica dos modificaciones: la fusion de la LoRA Ungarbled-v2 de Cold-Serve Labs, orientada a reducir caracteres en escrituras erroneas en idiomas no ingleses, y la edicion RR (Repetition-Reduced), que desactiva las cabezas de atencion 9 y 12 de la ultima capa para mitigar bucles de repeticion durante el razonamiento.

El checkpoint esta disenado especificamente para ejecutarse en AMD Strix Halo mediante el servidor halogen-flash-server, con el formato `.hgn` y una tabla n-gram de decodificacion especulativa. El autor lo marca explicitamente como candidato: pasa la verificacion estatica y una prueba de humo, pero no se han medido benchmarks de calidad (KL frente a BF16, precision) y persisten casos de repeticion en generaciones largas. Su relevancia radica en ser un ejemplo de cuantizacion y edicion post-cuantizacion orientada a hardware de consumo AMD, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; no es una arquitectura de capas en bucle |
| Parametros totales | 35B (segun el nombre del modelo; no detallado en la model card) |
| Parametros activos | 3B (segun el nombre del modelo; no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ht4 (formato halogen `.hgn`, cuantizacion de 4 bits) |
| Idiomas soportados | Multilingue (etiqueta `multilingual`); lista concreta no disponible |
| Licencia | Apache-2.0 (con atribucion obligatoria a "Qwen4-35B-A3B-Unbound by nokeep" en servicios alojados, API o productos) |
| Formato de pesos | `.hgn` (halogen); tabla n-gram `.hgn` separada; tokenizer y chat template en `tokenizer/` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura MoE de 35B parametros totales y 3B activos. Sobre el se aplica la variante Unbound de nokeep (version v1.4, commit `51d1db6`), que a su vez incorpora la LoRA Ungarbled-v2 de Cold-Serve Labs (Apache-2.0) para reducir caracteres de escritura incorrecta en salidas no inglesas. La edicion RR desactiva las cabezas de atencion 9 y 12 de la ultima capa (capa 39), lo que en el archivo `.hgn` se implementa poniendo a cero las 512 entradas correspondientes de `layers.39.self_attn.o_proj.suh` (indices 2304-2559 y 3072-3327) y actualizando el checksum de la tabla. El autor aclara que RR no implica una arquitectura de capas en bucle.

La cuantizacion se realizo con `halogen quant` (halogen 0.23.1, gfx1151) usando un texto de calibracion de 706 ejemplos de fuentes publicas: biblioteca estandar de Python, glaive-function-calling-v2, Wikipedia en japones e ingles, GSM8K y databricks-dolly-15k-ja. 422 tensores difieren del modelo halogen estandar. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en multiples idiomas, con especial atencion a la reduccion de caracteres de escritura incorrecta en salidas no inglesas gracias a la LoRA Ungarbled-v2.
- Razonamiento con modo de pensamiento (la model card menciona bucles de repeticion "while thinking" y etiquetas think).
- Reduccion de bucles de repeticion mediante la edicion RR, aunque con resultados mixtos segun las mediciones del autor.
- Decodificacion especulativa mediante tabla n-gram (`-ngram.hgn`) y un drafter externo (`qwen4-35b-a3b-drafter-v2.hgn`, no incluido en el repositorio).
- Soporte multilingue, con evidencia de pruebas en japones y chino.
- Capacidades de tool calling y function calling inferidas del dataset de calibracion (glaive-function-calling-v2), aunque no se documentan explicitamente en la model card.
- No se documentan capacidades de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en AMD Strix Halo: el checkpoint esta empaquetado en formato `.hgn` para servirse con halogen-flash-server en GPUs integradas Strix Halo, lo que permite ejecutar un MoE de 35B en hardware de consumo AMD sin GPU dedicada.
- Generacion de texto multilingue con calidad ortografica mejorada: la LoRA Ungarbled-v2 reduce caracteres de escritura incorrecta en idiomas no ingleses (medido en japones: 4 de 64 respuestas con caracteres de forma china frente a 19 de 64 en la variante Unbound-RR v1.4), adecuado para aplicaciones de contenido en japones u otros idiomas no latinos.
- Razonamiento con modo de pensamiento en entornos con memoria limitada: al ser un MoE con 3B parametros activos y cuantizacion ht4 (17,1 GiB el checkpoint), permite razonamiento multi-paso en equipos con menos VRAM que un modelo denso de 35B.
- Prototipado de pipelines de decodificacion especulativa: la tabla n-gram y el drafter externo permiten experimentar con aceleracion de inferencia en el servidor halogen.
- Evaluacion de tecnicas de ablacion de cabezas de atencion: la edicion RR documentada (cabezas 9 y 12 de la capa 39) sirve como caso de estudio reproducible para investigar la reduccion de bucles de repeticion en modelos MoE.
- Despliegue en contenedores Podman: el comando de ejemplo de la model card permite levantar el servidor en un contenedor con acceso a `/dev/kfd` y `/dev/dri`, util para entornos de desarrollo reproducibles en Linux con ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones cualitativas y de comportamiento:

| Medicion | Resultado |
|---|---|
| `halogen verify` (estatico) | PASS |
| Prueba de humo (aritmetica corta) | Correcta en Strix Halo con halogen-flash-server 0.23.4 |
| Cuentos de hadas en japones (8 prompts x 8 muestras, T=1.0 / top_p 0.95 / top_k 20, max 6000 tokens) | 5 de 64 generaciones alcanzaron el limite de 6000 tokens repitiendo texto al final |
| Caracteres de forma china (no codificables en EUC-JP) | 4 de 64 respuestas (formas variantes tambien vistas en japones: 每, 噓, 吞); Unbound-RR v1.4: 19 de 64 |
| Calidad (KL frente a BF16, precision) | No medida en este archivo |
| Efecto de reduccion de bucles de RR | No re-medido para la version v1.4 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 17,1 GiB y la tabla n-gram 19,1 GiB; el total del repositorio es de 77,8 GB. Se requiere ademas el drafter externo (`qwen4-35b-a3b-drafter-v2.hgn`) para decodificacion especulativa.
- GPU recomendadas: AMD Strix Halo (gfx1151), unica plataforma documentada por el autor para este formato `.hgn`.
- Cabe en GPU de consumo: si, en AMD Strix Halo con memoria unificada; no se documenta compatibilidad con GPUs NVIDIA ni con CUDA.
- Opciones de despliegue: halogen-flash-server 0.23.4 en contenedor Podman (`ghcr.io/peonist-ai/halogen-flash-server:0.23.4`), con montaje de `/models` y `/tokenizer` y acceso a `/dev/kfd` y `/dev/dri`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-Halogen (este) | 35B totales / 3B activos | no disponible | `.hgn` (ht4) | Apache-2.0 | Cuantizado para Strix Halo; edicion RR; estado candidato |
| Qwen4-35B-A3B-Unbound-RR-Halogen (v1.4) | 35B totales / 3B activos | no disponible | `.hgn` (ht4) | Apache-2.0 | Version anterior; 0 de 64 bucles en la prueba de japones, pero 19 de 64 respuestas con caracteres de forma china |
| Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR (BF16) | 35B totales / 3B activos | no disponible | BF16 (safetensors presumiblemente) | Apache-2.0 | Modelo base del que deriva este checkpoint; no cuantizado |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Modelo original de Alibaba Cloud |

## Limitaciones y advertencias

- Estado candidato: el autor indica que no se han medido benchmarks de calidad (KL frente a BF16, precision) en este archivo.
- Bucles de repeticion: 5 de 64 generaciones largas en japones alcanzaron el limite de 6000 tokens repitiendo texto, frente a 0 de 64 en la version Unbound-RR v1.4 bajo las mismas condiciones.
- El efecto de reduccion de bucles de la edicion RR no se ha re-medido para la version v1.4.
- Caracteres de escritura incorrecta: persisten 4 de 64 respuestas con caracteres de forma china en la prueba en japones.
- Licencia con atribucion obligatoria: aunque el codigo de licencia es Apache-2.0, el NOTICE de nokeep exige que cualquier servicio alojado, API o producto que ofrezca este modelo o un derivado acredite "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- EULA de halogen: los pesos se rigen por la licencia del modelo base, no por el EULA de halogen, que solo cubre el software.
- Dependencia de hardware: el formato `.hgn` y el servidor halogen estan orientados a AMD Strix Halo; no se documenta soporte para otras plataformas.
- Dependencia externa: el drafter `qwen4-35b-a3b-drafter-v2.hgn` no esta incluido en el repositorio y debe obtenerse de `peonist-ai/halogen-qwen4-35b-a3b-ht4`.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; las pruebas de idioma se limitan a japones y chino.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-Halogen
- Revision anterior (Unbound v1.4): https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-Halogen/tree/63a5d69835cc598929b4636e9205ae6342273994
- Modelo base (BF16): https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR
- Version Unbound-RR v1.4: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-Halogen
- Drafter externo: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Servidor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- nokeep: https://nokeep.ai
- Discusion sobre ablacion de cabezas: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/130
