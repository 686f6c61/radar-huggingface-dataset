# geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-MXFP8-basalt

## Resumen

Este repositorio contiene un empaquetado cuantizado en MXFP8 de 8 bits del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (v1.2), un fine-tune del base `Qwen/Qwen4-35B-A3B`. El pack lo ha construido el usuario `geoffsym` usando Basalt, el motor de inferencia de jesdga95, siguiendo la misma receta de 8 bits que el pack de referencia `jesdga/Qwen4-35B-A3B-Basalt`. El modelo base es un transformer de mezcla de expertos (MoE) con capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), 35B parametros totales y 3B activos por token.

La relevancia de este artefacto es fundamentalmente practica: permite ejecutar un modelo MoE de 35B con ventana de contexto de hasta 1.048.576 tokens en una unica GPU Blackwell de gama consumer (16 GB), gracias a la combinacion de cuantizacion MXFP8 para los expertos enrutados, Q8_0 para las proyecciones densas, decodificacion especulativa con drafter MTP + DFlash 2 y streaming de expertos desde RAM del sistema. El repo pesa 57,62 GiB y esta pensado exclusivamente para el motor Basalt 0.7.2 o superior sobre NVIDIA Blackwell (`sm_120`).

No es un modelo nuevo ni un fine-tune original: es un artefacto de despliegue. Su valor esta en la receta de cuantizacion verificada byte a byte contra el pack de referencia y en los benchmarks de rendimiento publicados sobre hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion/GDN, hyper-connections y capa MTP; empaquetado para el motor Basalt |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurado en el ejemplo de serving con `--max-context 1048576`) |
| Tipos de cuantizacion | MXFP8 (expertos enrutados, tipo 46), Q8_0 (proyecciones de atencion, GDN y shared-expert), int8 (hyper-connections con escala fp16 cada 32 valores, output head, tabla n-gram en Q8_0), BF16 (vision tower) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, con torre de vision (pipeline `image-text-to-text`), capas GDN (gated delta network) y hyper-connections. El fine-tune `nokeepai/Qwen4-35B-A3B-Unbound` (v1.2) es la variante sobre la que se construye este pack. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de este artefacto es la receta de cuantizacion de Basalt: los expertos enrutados se redondean una sola vez desde BF16 a MXFP8 sin calibracion, las proyecciones densas usan bloques Q8_0, las hyper-connections se codifican en int8 con escala fp16 por cada 32 valores y la cabeza de salida en int8 por filas. Se incluye decodificacion especulativa mediante la capa MTP del checkpoint (pesos MTP actualizados de Qwen, publicados el 2026-12-07 y verificados byte a byte contra el pack de referencia) mas el drafter `RadixArk/Qwen4-35B-A3B-Dflash2`. El pack esta restringido a una sola GPU Blackwell: los modos multi-GPU peer y layer-split se rechazan al arrancar. En tarjetas de 16 GB, los expertos se transmiten desde RAM del sistema sin spill a SSD con 64 GB de RAM de host.

## Capacidades

- Generacion de texto y razonamiento con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision en BF16 y modo `--vision dynamic`.
- Mezcla de expertos con 3B parametros activos por token, lo que reduce el coste computacional por token frente a un denso de 35B.
- Decodificacion especulativa integrada (MTP + DFlash 2) con tasas de aceptacion de draft del 67,8-69,1 % segun configuracion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos en una sola pasada: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin troceado, lo que simplifica pipelines de RAG y evita perdida de contexto entre fragmentos.
- Procesamiento de imagenes con descripcion textual: la torre de vision en BF16 y el modo `--vision dynamic` permiten tareas de image-to-text como transcripcion de capturas, descripcion de diagramas o extraccion de datos de formularios escaneados.
- Despliegue en estaciones de trabajo con una sola GPU consumer: en una RTX 5060 Ti de 16 GB con 64 GB de RAM, el pack funciona con streaming de expertos desde RAM, lo que habilita prototipado local de un MoE de 35B sin cluster.
- Generacion de codigo asistida en local: el modelo base Qwen4 esta orientado a tareas de codigo; el pack permite ejecutarlo en una workstation Blackwell para autocompletado, refactorizacion o generacion de tests sin enviar codigo a la nube.
- Evaluacion e investigacion de tecnicas de cuantizacion: al ser un pack reproducible con receta documentada (comando `convert.py` incluido), sirve para comparar MXFP8 frente a otras cuantizaciones sobre el mismo checkpoint base.
- Serving de baja latencia en una sola GPU: con 84,5-86,0 t/s de decode y 690-752 t/s de prefill medidos, es adecuado para asistentes interactivos con un unico usuario o pocos concurrentes donde la latencia importa mas que el throughput agregado.
- Fine-tuning posterior sobre el pack: la licencia Apache 2.0 y la disponibilidad del checkpoint base permiten adaptar el modelo a dominios concretos, aunque el formato `.basalt` exige reconvertir a safetensors para entrenamiento.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.2.47.g7792b906c`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | `fp16` | 2.048 | 690,8 | 86,0 | 69,1 % | 13,88 | 33,89 | `--vision dynamic` |
| 1.048.576 | `int8` | 2.048 | 752,1 | 84,5 | 67,8 % | 13,88 | 35,94 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,88 GiB medidos en el benchmark del autor, tanto con KV en fp16 como en int8.
- GPU recomendadas: exclusivamente NVIDIA Blackwell (`sm_120`), es decir, RTX 50xx, B100/B200 o equivalentes. Los modos multi-GPU estan deshabilitados por diseno.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 16 GB como la RTX 5060 Ti, con streaming de expertos desde RAM del sistema. Requiere al menos 64 GB de RAM de host para evitar spill a SSD.
- Opciones de despliegue: unicamente el motor Basalt 0.7.2 o superior mediante `basalt-inference serve`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al usar un formato de pesos propietario (`.basalt`).
- Latencia y throughput: prefill de 690,8-752,1 t/s y decode de 84,5-86,0 t/s en la configuracion medida; reserva de VRAM configurable con `--vram-reserve-mib`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Este pack (Unbound MXFP8) | 35B totales / 3B activos | 1.048.576 | `.basalt` (MXFP8/Q8_0/int8) | Apache 2.0 | 1 GPU Blackwell, 16 GB VRAM + 64 GB RAM |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | `.basalt` | Apache 2.0 | 1 GPU Blackwell |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Multi-GPU o GPU de gran VRAM |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Multi-GPU o GPU de gran VRAM |

Los tres packs Basalt comparten la misma receta de cuantizacion y el mismo motor; la diferencia entre este pack y `jesdga/Qwen4-35B-A3B-Basalt` es el checkpoint de origen (Unbound v1.2 frente al base). No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor Basalt: el formato `.basalt` no es portable a otros motores de inferencia; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- Restriccion de hardware estricta: solo funciona en NVIDIA Blackwell (`sm_120`) y solo en una unica GPU; los modos multi-GPU se rechazan al arrancar.
- Rendimiento dependiente del host: en tarjetas de 16 GB los expertos se transmiten desde RAM del sistema, por lo que un host con menos de 64 GB de RAM provocara spill a SSD y caidas severas de throughput.
- Riesgo de alucinacion: no se dispone de datos especificos del fine-tune Unbound en la informacion proporcionada; aplican los riesgos habituales de los modelos generativos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: no se especifican los idiomas soportados; no se puede asumir cobertura multilingue sin verificar.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el archivo NOTICE del upstream.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.
- Trazabilidad de la cuantizacion: la receta esta documentada y verificada contra el pack de referencia, pero el redondeo de expertos a MXFP8 sin calibracion puede introducir degradacion de calidad no cuantificada en los benchmarks publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-MXFP8-basalt
- Modelo base del pack: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
