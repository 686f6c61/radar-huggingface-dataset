# firelzrd/Cyber-Frost-35B-RR-Halogen

## Resumen

Cyber-Frost-35B-RR-Halogen es un checkpoint cuantizado en formato halogen (`.hgn`, ht4) del modelo Cyber-Frost-35B-RR, un derivado afinado de Qwen4-35B-A3B orientado a ciberseguridad y sin censura. Lo publica el usuario firelzrd y está pensado exclusivamente para servir en hardware AMD Strix Halo mediante el servidor halogen-flash-server. La variante RR (Repetition-Reduced) aplica una ablación de cabezas de atención: desactiva las cabezas 9 y 12 de la última capa para reducir bucles de repetición.

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B (35B parámetros totales, aproximadamente 3B activos por token), pero el artefacto publicado no es un modelo entrenado desde cero, sino una cuantización de 4 bits (ht4) del checkpoint original de Blackfrost AI, con una edición posterior aplicada directamente sobre el fichero `.hgn`. El estado es explícitamente experimental: el autor confirma que la verificación de integridad pasa y una prueba de humo funciona, pero no se han medido la calidad (KL frente a BF16), la tasa de bucles ni la fuga de escrituras no latinas.

Su relevancia es acotada pero concreta: es uno de los pocos checkpoints documentados para el stack halogen en GPUs Strix Halo, con decodificación especulativa mediante drafter y una modificación de pesos poco habitual (ablación de cabezas sobre el fichero cuantizado). No es un modelo apto para producción general sin evaluación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) |
| Parámetros totales | 35B (heredados del modelo base) |
| Parámetros activos | aproximadamente 3B (MoE, según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ht4 (halogen 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hgn` (halogen), con tabla n-gram separada y tokenizer en carpeta aparte |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos por token. Sobre esa base, Blackfrost AI produjo Cyber-Frost-35B, un ajuste orientado a ciberseguridad con el comportamiento de rechazo deliberadamente reducido. La variante RR no es una arquitectura de capas en bucle: consiste en poner a cero las columnas de entrada de las cabezas 9 y 12 de la última capa en `layers.39.self_attn.o_proj.suh` (índices 2304-2559 y 3072-3327), es decir, 512 entradas anuladas, y actualizar el checksum de la tabla.

El proceso de creación fue: cuantización del checkpoint original `Blackfrost-AI/Cyber-Frost-35B` (revisión `b29059d`) con `halogen quant` 0.23.1 sobre gfx1151, usando un texto de calibración de 387k tokens; 373 de 1466 tensores difieren del Qwen4-35B-A3B original. La edición RR se aplicó después, directamente sobre el fichero `.hgn`. No se documentan datos de entrenamiento adicionales, RLHF ni DPO para esta variante; el ajuste proviene del modelo fuente de Blackfrost AI. La decodificación especulativa se apoya en un drafter externo (`qwen4-35b-a3b-drafter-v2.hgn`) que no se incluye en el repositorio.

## Capacidades

- Generación de texto en modo chat, con plantilla de conversación incluida en la carpeta `tokenizer/`.
- Razonamiento extenso: el autor indica que en uso informal "pensó durante mucho tiempo" sin romperse, lo que sugiere modo de razonamiento prolongado (etiquetas think).
- Orientación a ciberseguridad: el ajuste de origen está especializado en tareas de seguridad ofensiva y defensiva.
- Comportamiento de rechazo reducido (uncensored): puede responder a solicitudes que otros modelos rechazarían.
- Reducción de repetición mediante ablación de cabezas de atención (variante RR).
- Decodificación especulativa mediante drafter externo para acelerar la inferencia.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidades multilingües: no disponibles; el autor advierte de posible fuga de escrituras no latinas sin medir.

## Casos de uso

- Investigación en seguridad ofensiva autorizada: el modelo puede analizar código vulnerable, proponer vectores de ataque en entornos de laboratorio y redactar informes de pentesting, gracias a su ajuste específico en ciberseguridad.
- Análisis de malware y ingeniería inversa asistida: útil para explicar comportamiento de muestras y generar pseudocódigo, siempre en un entorno aislado y con moderación propia.
- Evaluación de modelos sin censura: sirve como caso de estudio para medir hasta qué punto un ajuste con rechazo reducido mantiene coherencia y utilidad en tareas legítimas.
- Pruebas de infraestructura halogen en Strix Halo: permite validar el servidor halogen-flash-server, la decodificación especulativa con drafter y el rendimiento del formato ht4 en GPUs integradas AMD.
- Generación de documentación técnica de seguridad: redacción de políticas, guías de hardening y checklists a partir de contexto largo, si el contexto del modelo base lo permite.
- Experimentación con ablación de cabezas: el checkpoint es un artefacto reproducible para estudiar el efecto de anular cabezas de atención concretas sobre la tasa de repetición en modelos MoE.
- Red teaming interno: generación de prompts adversarios y escenarios de ataque para entrenar clasificadores de seguridad, con controles de acceso estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la calidad (KL frente a BF16, precisión), la tasa de bucles y la fuga de escrituras no latinas no se han medido.

## Requisitos de hardware

- VRAM estimada: el checkpoint `.hgn` ocupa 17,1 GiB y la tabla n-gram 19 GiB; el total del repositorio es de 38,9 GB. Se requiere memoria unificada suficiente para cargar checkpoint, tabla n-gram, tokenizer y drafter.
- GPU objetivo: AMD Strix Halo (gfx1151), con acceso a `/dev/kfd` y `/dev/dri`.
- No está pensado para GPUs de consumo NVIDIA ni para CUDA; el formato `.hgn` y el servidor son específicos del stack halogen.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.23.1` con Podman, exponiendo el puerto 8731 (mapeado a 8080 en el ejemplo del autor).
- Variables de entorno clave: `HALOGEN_MODEL_ID` y `HALOGEN_CHECKPOINT`; requiere montar el modelo y el tokenizer como volúmenes de solo lectura.
- El drafter `qwen4-35b-a3b-drafter-v2.hgn` debe descargarse aparte desde `peonist-ai/halogen-qwen4-35b-a3b-ht4` y colocarse en la misma carpeta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-RR-Halogen | 35B totales, ~3B activos | no disponible | `.hgn` (ht4) | Apache-2.0 | Hugging Face, 0 descargas |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales, ~3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | safetensors (presumible) | Apache-2.0 | Hugging Face |

La comparación se limita al linaje directo del modelo, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. La diferencia principal frente al modelo fuente es la cuantización ht4, la ablación RR y el formato específico para halogen.

## Limitaciones y advertencias

- Estado experimental: el autor no ha medido calidad, tasa de bucles ni fuga de escrituras no latinas; solo ha verificado integridad y una prueba de humo.
- Comportamiento de rechazo reducido de forma deliberada: puede seguir solicitudes dañinas. Uso restringido a trabajo de seguridad autorizado e investigación, con moderación y control de acceso propios.
- Riesgo de alucinación no cuantificado; la ablación de cabezas puede degradar la coherencia en tareas que dependan de esas cabezas.
- Posible fuga de escrituras no latinas en la generación, sin medir.
- Longitud de contexto e idiomas soportados no documentados.
- Dependencia de hardware muy específica (AMD Strix Halo, gfx1151) y del servidor halogen; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- El drafter necesario para decodificación especulativa no está incluido y debe obtenerse de otro repositorio.
- La licencia Apache-2.0 cubre los pesos heredados del modelo base; el EULA de halogen solo aplica al software, no a estos pesos.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Cyber-Frost-35B-RR-Halogen
- Modelo base (RR): https://huggingface.co/firelzrd/Cyber-Frost-35B-RR
- Modelo fuente: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Servidor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Repositorio del drafter: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Discusión sobre ablación de cabezas: discussion #130 en `Qwen/Qwen4-35B-A3B` (referenciada en la model card)
