# geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt

## Resumen

`geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt` es un empaquetado en formato Basalt de una cuantización IQ3_S del modelo `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF`, que a su vez deriva del modelo multimodal `Qwen/Qwen3.8-Flash-Next`. Se trata, por tanto, de una conversión de terceros orientada a la inferencia eficiente en GPU NVIDIA Blackwell, no de un modelo entrenado desde cero.

El paquete conserva las secciones de proyector de visión, tokenizador y borrador MTP (multi-token prediction drafter) copiadas de `jesdga/Qwen3.8-Flash-Next-Basalt`, lo que permite ejecutar tareas de imagen-texto-a-texto con decodificación especulativa asistida por borrador. El modelo base es una arquitectura MoE (mixture of experts) de la familia Qwen3.8, aunque los detalles de parámetros totales y activos no están disponibles en la información proporcionada.

Su relevancia práctica radica en que permite servir un modelo multimodal de contexto largo (hasta 262.144 tokens) en una GPU de consumo de 16 GB mediante cuantización IQ3_S, compresión de KV cache a int8 y reparto de prefill a CPU. El repositorio acumula 1.411 descargas y 3 likes, con licencia Apache 2.0 para el paquete.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal imagen-texto-a-texto, con borrador MTP |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (según configuración de ejemplo) |
| Tipos de cuantización | IQ3_S (GGUF de origen), KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (paquete); Qwen Community License 1.0 (modelo base) |
| Formato de pesos | `.basalt` (pack de 87.643.882.716 bytes, 81,62 GiB) |
| Librería | basalt |
| Modelo base | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| Requisito de hardware | NVIDIA Blackwell (`sm_120`), Basalt 0.6.0+ |
| SHA-256 | 50c01a3cf10e70e66ad61e8ef6347f87fa40c1948868b5ef3676e2bcc4716253 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal de la familia Qwen3.8, con un proyector de visión para entrada de imagen y un módulo MTP (multi-token prediction) que actúa como drafter para decodificación especulativa. El paquete `.basalt` se construyó a partir de dos ficheros GGUF IQ3_S (`-00001-of-00002.gguf` y `-00002-of-00002.gguf`) y mediante `--sections-from` se le inyectaron las secciones de visión, tokenizador y drafter de `jesdga/Qwen3.8-Flash-Next-Basalt`.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable en este paquete concreto es el soporte de decodificación especulativa con un drafter MTP (con una tasa de aceptación medida del 77,6 %), la compresión de la KV cache a int8 y el reparto del prefill entre GPU y CPU (`--prefill-cpu-share 0.55`).

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (`pipeline_tag: image-text-to-text`).
- Razonamiento y generación de texto de propósito general, heredados del modelo base Qwen3.8-Flash-Next.
- Decodificación especulativa asistida por borrador MTP, con tasa de aceptación medida del 77,6 %.
- Contexto largo de hasta 262.144 tokens con KV cache en int8.
- Gestión dinámica de visión (`--vision dynamic`).
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- **Servicio multimodal en GPU de consumo**: desplegar un modelo imagen-texto-a-texto con contexto de 256K en una RTX 5060 Ti de 16 GB, usando cuantización IQ3_S, KV cache int8 y reparto de prefill a CPU (0,55). Es el escenario validado por los benchmarks del autor.
- **Análisis de documentos largos con imágenes**: procesar informes, contratos o artículos con figuras y tablas en una sola pasada gracias a la ventana de 262.144 tokens, evitando chunking y pérdida de contexto entre secciones.
- **Asistentes de código con capturas de pantalla**: el modelo puede recibir una imagen de un error de compilación o de una interfaz y generar texto de diagnóstico, aprovechando la entrada de visión y el contexto largo para incluir ficheros de código completos.
- **Generación aumentada por recuperación (RAG) multimodal**: indexar documentos con imágenes y pasar varios fragmentos recuperados junto con sus figuras en un único prompt de hasta 256K tokens, con KV cache int8 para reducir el consumo de VRAM.
- **Prototipado e investigación en decodificación especulativa**: el paquete incluye el drafter MTP y permite reproducir los benchmarks de aceptación (77,6 %) para estudiar el impacto de la cuantización IQ3_S en la calidad de la decodificación especulativa.
- **Evaluación de cuantizaciones de bajo bit**: comparar la salida de IQ3_S frente a cuantizaciones superiores del mismo modelo base para medir la degradación en tareas de visión y texto largo antes de adoptar una cuantización en producción.
- **Despliegue con requisitos de memoria estrictos**: escenarios donde no hay GPU de datacenter y se necesita un modelo MoE multimodal con contexto muy largo, aceptando el compromiso de latencia de un prefill parcialmente en CPU.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.1.126.g8935b540a`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | `int8` | 2.048 | 442,3 | 46,9 | 77,6 % | 14,17 | 53,18 | `--vision dynamic --prefill-cpu-share 0.55` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 14,17 GiB medidos en el escenario de contexto 262.144 con KV int8 sobre una RTX 5060 Ti de 16 GB; el pack completo ocupa 81,62 GiB en disco.
- **RAM del sistema**: 53,18 GiB medidos en el mismo escenario, debido al reparto de prefill a CPU (`--prefill-cpu-share 0.55`).
- **GPU recomendadas**: NVIDIA Blackwell (`sm_120`) por requisito del motor Basalt 0.6.0+; el benchmark se realizó en una RTX 5060 Ti de 16 GB. No hay datos para A100, H100 ni RTX 4090.
- **GPU de consumo**: sí cabe en una RTX 5060 Ti de 16 GB con KV int8 y reparto de prefill a CPU; no hay datos para otras GPU de consumo.
- **Opciones de despliegue**: exclusivamente Basalt (`basalt-inference serve`), versión 0.6.0+ y recomendada 0.7.1.126.g8935b540a. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con el formato `.basalt`.
- **Latencia y throughput**: 442,3 t/s de prefill y 46,9 t/s de decode a profundidad de prompt 2.048 y contexto 262.144, con aceptación del drafter del 77,6 %.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Contexto | Licencia | Motor |
|---|---|---|---|---|---|
| geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt | `.basalt` | IQ3_S | 262.144 | Apache 2.0 | Basalt 0.6.0+ |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | GGUF | IQ3_S | no disponible | Apache 2.0 | llama.cpp / GGUF |
| jesdga/Qwen3.8-Flash-Next-Basalt | `.basalt` | no disponible | no disponible | no disponible | Basalt |
| Qwen/Qwen3.8-Flash-Next | safetensors (original) | BF16/FP16 (no confirmado) | no disponible | Qwen Community License 1.0 | Transformers, vLLM, TGI |

Los modelos comparables son principalmente variantes del mismo modelo base en distintos formatos y cuantizaciones; no hay datos de rendimiento de los alternativos en la información proporcionada.

## Limitaciones y advertencias

- **Requisito de hardware restrictivo**: solo funciona en NVIDIA Blackwell (`sm_120`) con Basalt 0.6.0+; no es portable a GPU Ampere, Ada ni a CPU pura.
- **Formato propietario**: el formato `.basalt` no tiene soporte en los motores estándar (llama.cpp, vLLM, TGI, Ollama), lo que limita la integración en infraestructuras existentes.
- **Dependencia de ficheros externos**: las secciones de visión, tokenizador y drafter se copiaron de otro repositorio (`jesdga/Qwen3.8-Flash-Next-Basalt`), por lo que la trazabilidad del paquete depende de ese tercero.
- **Cuantización agresiva**: IQ3_S introduce pérdida de calidad frente al modelo base en BF16; no hay benchmarks de calidad publicados que cuantifiquen esa degradación.
- **Consumo de RAM elevado**: 53,18 GiB de RAM en el escenario medido, lo que exige una máquina con al menos 64 GB de memoria del sistema.
- **Licencia dual**: el paquete es Apache 2.0, pero el modelo base `Qwen/Qwen3.8-Flash-Next` está bajo Qwen Community License 1.0, con posibles restricciones de uso comercial que deben revisarse antes de producción.
- **Idiomas no documentados**: no hay información sobre el soporte multilingüe real del modelo.
- **Riesgo de alucinación**: no hay evaluación publicada de fidelidad ni de tasas de alucinación en tareas multimodales.
- **Fecha de creación futura**: el repositorio figura creado el 2026-12-08, dato a verificar antes de citarlo en documentación.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt
- Modelo GGUF de origen: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Paquete Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
- Licencia Apache 2.0: https://huggingface.co/geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt/blob/main/LICENSE
- Licencia Qwen Community License 1.0: https://huggingface.co/geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt/blob/main/LICENSE-QWEN
