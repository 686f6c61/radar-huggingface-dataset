# bloodwolfb/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF-BF16

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF-BF16 es una conversión independiente a formato GGUF en precisión BF16 del modelo DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, un fine-tune de la familia Qwen3.8 desarrollado por DavidAU sobre el modelo base Qwen3.8-27B de Qwen Team (Alibaba). La publica el usuario bloodwolfb y su propósito es ofrecer los pesos originales sin cuantización adicional, listos para su uso en runtimes compatibles con GGUF como llama.cpp o LM Studio.

El modelo conserva la arquitectura híbrida de atención con Gated DeltaNet del Qwen3.8 original, incorpora una capa de Multi-Token Prediction (MTP) integrada en el propio archivo GGUF (sin necesidad de modelo drafter separado) y declara una longitud de contexto nativa de 262.144 tokens, ampliable experimentalmente hasta 524.288 mediante YaRN 2.0. La conversión no añade entrenamiento, fusiones ni abliteración: es un cambio de formato sobre el checkpoint safetensors de origen.

Su relevancia actual radica en que permite ejecutar en local un modelo de 27B en precisión completa con decodificación especulativa MTP verificada en cargas agenticas reales (más de 300.000 tokens de contexto activo), algo poco habitual en el ecosistema GGUF. Está orientado a ingeniería de software autónoma, razonamiento, tool calling y generación de código, con un ajuste "uncensored" que reduce los rechazos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención / Gated DeltaNet (familia Qwen3.8) |
| Parametros totales | 27B (según model card; el campo safetensors del repo indica 460.730.096, dato no coherente con la ficha del autor) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens nativos; 524.288 tokens asignados experimentalmente con YaRN 2.0; 300.992 tokens observados en pruebas |
| Tipos de cuantizacion | BF16 sin cuantizar (tensores seleccionados en FP32); no se ofrecen otras cuantizaciones en este repo |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16), 770 tensores, 54,66 GB / 50,90 GiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer híbrido que combina capas de atención con Gated DeltaNet (un mecanismo de estado recurrente lineal que reduce el coste de atención en contextos largos). Sobre esa base, DavidAU aplicó un fine-tune orientado a razonamiento, código y uso agéntico, con un ajuste de estilo "Heretic/Uncensored" que relaja los filtros de rechazo. La conversión de bloodwolfb no modifica los pesos: usa el pipeline oficial `convert_hf_to_gguf.py` de llama.cpp (revisión `e18d1b21505423004e48b85403e3c699407e97c1`) sobre los 12 shards del checkpoint safetensors más el archivo MTP restaurado.

La innovación técnica destacable es la integración de Multi-Token Prediction dentro del propio GGUF: la capa de predicción especulativa va embebida en el archivo, de modo que no hace falta cargar un modelo drafter aparte. El autor verificó su funcionamiento con longitudes de borrador 3 y 5, con una tasa de aceptación de borradores superior al 90 % en los picos. No hay datos públicos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el fine-tune original; la model card remite a los repositorios de DavidAU para esa información.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables: low, medium y xhigh.
- Generación y refactorización de código, con especial énfasis en flujos de ingeniería de software autónoma (el autor lo probó en tareas agénticas reales).
- Tool calling / function calling mediante plantilla de chat específica.
- Razonamiento multi-paso y uso como agente autónomo con contexto muy largo.
- Decodificación especulativa MTP integrada para acelerar la generación.
- Capacidades multilingües limitadas: la model card solo declara inglés.
- Modo "uncensored": menor tasa de rechazos en peticiones que el modelo base filtraría.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Ingeniería de software autónoma en local: el modelo puede mantener sesiones de agente con más de 300.000 tokens de contexto activo, lo que permite cargar repositorios completos y el historial de herramientas sin truncar, algo validado por el autor en tareas reales.
- Asistente de código en IDE con privacidad total: al ejecutarse en GGUF sobre llama.cpp o LM Studio, no envía código a la nube; adecuado para entornos con requisitos de confidencialidad.
- Automatización de pipelines de CI/CD: con tool calling y plantilla de chat dedicada, puede invocarse como paso de revisión, generación de parches o triaje de fallos dentro de un flujo automatizado.
- Análisis de bases de código extensas: la ventana de 262.144 tokens nativos permite razonar sobre múltiples archivos y dependencias en una sola pasada, con extensión YaRN si se necesita más.
- Servicio de inferencia de alto rendimiento en una sola GPU: con MTP y BF16 en una RTX PRO 6000 de 96 GB se observaron más de 2.700 tokens/s de procesamiento de prompt y hasta 52,83 tokens/s de generación, suficiente para uso interactivo o por lotes.
- Investigación sobre decodificación especulativa: al incluir MTP embebido, sirve como banco de pruebas para estudiar tasas de aceptación y ganancias de throughput sin montar un drafter separado.
- Generación de contenido sin filtros en entornos controlados: el ajuste uncensored reduce rechazos en tareas creativas o de red teaming, siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo aporta métricas de runtime medidas por el autor:

| Metrica | Resultado observado |
|---|---|
| Procesamiento de prompt | > 2.700 tokens/s |
| Generacion con MTP 3 (pico) | 47,61 tokens/s |
| Generacion con MTP 5 (pico) | 52,83 tokens/s |
| Aceptacion de borradores (pico) | > 90 % |
| Contexto activo final en prueba agentica | 300.992 tokens |

Entorno de medida: NVIDIA RTX PRO 6000 Blackwell (96 GB VRAM), Intel Core i9-13900K, 48 GB DDR5, Windows 11 Pro, LM Studio con llama.cpp CUDA 12 AVX2 (runtime 2.82.0), contexto asignado de 524.288 tokens con YaRN 2.0.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa 54,66 GB (50,90 GiB) en BF16; se necesita al menos esa cantidad más overhead de contexto KV. Con 262.144 tokens de contexto el consumo de KV es muy elevado, por lo que en la práctica se requieren GPUs de 80-96 GB o descarga parcial a RAM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), H100 80 GB, A100 80 GB. Con 48 GB no cabe en BF16 completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16; requeriría cuantizaciones adicionales (Q4, Q5, Q8) que este repo no ofrece, o descarga de capas a RAM con penalización fuerte de velocidad.
- Opciones de despliegue: llama.cpp (backend CUDA probado), LM Studio (runtime 2.82.0 validado), y en general cualquier runtime compatible con GGUF que soporte la arquitectura Qwen3.8 y MTP.
- Latencia y throughput: según las pruebas del autor, más de 2.700 tokens/s de prompt processing y 47-53 tokens/s de generación con MTP 3/5 en RTX PRO 6000; a mayor contexto la velocidad de generación cae (el dato final de la tabla de la model card está truncado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Este modelo (bloodwolfb BF16 GGUF) | 27B | 262.144 nativos | GGUF BF16, Apache 2.0 | MTP embebido, ajuste uncensored, solo inglés |
| DavidAU/Qwen3.8-27B-...-NM-DAU (origen) | 27B | 262.144 (según ficha) | safetensors, Apache 2.0 | Checkpoint fuente; sin conversión GGUF |
| DavidAU/...-NEO-CODER-MAX-MTP-GGUF | 27B | 262.144 (según ficha) | GGUF (cuantizado), Apache 2.0 | Release GGUF original de DavidAU, con cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible en la información | safetensors, licencia del autor original | Modelo fundacional sin fine-tune ni uncensoring |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- El ajuste "uncensored/Heretic" reduce los filtros de seguridad: puede generar contenido inapropiado, ofensivo o inseguro; requiere supervisión y políticas de uso en producción.
- Riesgo de alucinación inherente a los modelos de 27B, agravado en contextos muy largos donde la recuperación de información puede degradarse.
- El contexto extendido a 524.288 tokens depende de YaRN 2.0 y es experimental; solo se validaron 300.992 tokens activos. El consumo de memoria KV a esa escala es prohibitivo para la mayoría de hardware.
- La model card advierte de que no se ha realizado una comparación de equivalencia numérica completa frente a la implementación original en Transformers: pueden existir diferencias sutiles respecto al checkpoint safetensors.
- La revisión exacta del checkpoint fuente es inferida, no confirmada; la metadata de descarga original no se conservó.
- El dato de parámetros del campo safetensors del repo (460.730.096) no concuerda con los 27B declarados; conviene tratar el tamaño con cautela hasta verificarlo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune original pueden tener condiciones adicionales que deben revisarse en sus repositorios.
- El tamaño en BF16 (54,66 GB) limita el despliegue a hardware de gama alta; no hay cuantizaciones en este repo para GPUs de consumo.
- El autor no está afiliado oficialmente a Qwen ni a DavidAU; el soporte y las actualizaciones no están garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bloodwolfb/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF-BF16
- Checkpoint fuente (DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- GGUF original de DavidAU: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Revisión del conversor llama.cpp: https://github.com/ggml-org/llama.cpp/commit/e18d1b21505423004e48b85403e3c699407e97c1
- Revisión inferida del checkpoint fuente: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU/tree/079b2b268c637b77f2fb4ab6a5ca1edc47d462a5
