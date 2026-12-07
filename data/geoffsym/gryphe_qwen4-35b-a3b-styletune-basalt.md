# geoffsym/Gryphe_Qwen4-35B-A3B-StyleTune-basalt

## Resumen

Gryphe_Qwen4-35B-A3B-StyleTune-basalt es un empaquetado en formato Basalt del modelo Gryphe/Qwen4-35B-A3B-StyleTune, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. Lo publica el usuario geoffsym en Hugging Face y su funcion es ofrecer una version cuantizada y optimizada para el motor de inferencia Basalt, con el objetivo de reducir el uso de VRAM y acelerar la decodificacion mediante decodificacion especulativa. El modelo es de tipo Mixture of Experts (MoE) con 35B parametros totales y 3B parametros activos por token, segun se deduce de la nomenclatura A3B.

La relevancia de este pack radica en su receta de cuantizacion agresiva pero selectiva: expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hyper-connections en FP8, tabla de n-gramas en IQ4_NL y torre de vision en BF16. Esto permite ejecutar un modelo multimodal de 35B en una GPU consumer de 16 GB (RTX 5060 Ti) con ventanas de contexto de hasta 1.048.576 tokens, algo impensable con los pesos en BF16.

El pack incluye ademas un drafter (RadixArk/Qwen4-35B-A3B-Dflash2) para decodificacion especulativa, lo que eleva el throughput de decodificacion a mas de 160 tokens por segundo en el hardware de referencia. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con torre de vision |
| Parametros totales | 35B (aproximado, segun nomenclatura) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (segun configuracion de servicio) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza), FP8 (hyper-connections), IQ4_NL (tabla de n-gramas), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales con 3B activos, probablemente con atencion estandar y capas de expertos enrutados. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el fine-tune StyleTune. Tampoco se especifica la innovacion arquitectonica concreta del Qwen4-35B-A3B original.

La innovacion principal de este pack es la receta de cuantizacion y el motor Basalt: los expertos enrutados se almacenan en NVFP4 (formato de 4 bits con escala por bloque), las proyecciones densas y la cabeza de salida en int8, las hyper-connections en FP8 y la tabla de n-gramas en IQ4_NL. La torre de vision se mantiene en BF16 para preservar calidad multimodal. Ademas se integra un drafter Dflash2 para decodificacion especulativa, con una tasa de aceptacion del 68-70% segun los benchmarks del autor.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 1M tokens).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision en BF16.
- Decodificacion especulativa mediante drafter integrado, que acelera la generacion.
- Soporte de KV cache en int8 o fp16, configurable en el servicio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo puede procesar hasta 1M tokens de contexto, lo que permite ingerir manuales tecnicos, informes o expedientes completos con figuras intercaladas y responder preguntas sobre ellos en una sola pasada.
- Asistencia en investigacion multimodal: investigadores pueden cargar articulos cientificos con graficos y tablas y pedir resumenes o extraccion de datos, aprovechando la torre de vision y el contexto extendido.
- Generacion de codigo asistida en local: con 3B parametros activos y decodificacion a mas de 160 t/s en una RTX 5060 Ti, es viable integrarlo en un IDE o pipeline de CI/CD para autocompletado y revision de codigo sin depender de la nube.
- Chatbot de atencion al cliente con historial largo: la ventana de 1M tokens permite mantener conversaciones multi-sesion con todo el historial y documentos de referencia sin truncar.
- Procesamiento por lotes de imagenes y texto: el pipeline image-text-to-text permite clasificar, describir o extraer informacion de lotes de imagenes acompanadas de texto en entornos con GPU consumer.
- Despliegue en estaciones de trabajo con GPU Blackwell: al requerir `sm_120` y Basalt 0.7.0+, encaja en equipos con RTX 50xx o GPUs profesionales Blackwell para inferencia local de un modelo de 35B.
- Prototipado de agentes multimodales: la combinacion de vision, contexto largo y decodificacion rapida permite experimentar con flujos de agente que alternan lectura de imagenes y razonamiento textual.

## Benchmarks y rendimiento

Medidos en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.1.126.g8935b540a`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision del draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1711,7 | 162,3 | 70,1% | 14,46 | 22,61 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 1749,7 | 173,7 | 68,8% | 14,15 | 22,59 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,15-14,46 GiB para inferencia con contexto de 262K a 1M tokens, segun los benchmarks del autor.
- RAM del sistema: aproximadamente 22,6 GiB adicionales.
- GPU recomendadas: NVIDIA Blackwell con `sm_120` (RTX 5060 Ti, RTX 5070, RTX 5080, RTX 5090, GPUs profesionales Blackwell). El motor Basalt 0.7.0+ exige esta arquitectura.
- Cabe en GPU consumer: si, en RTX 5060 Ti de 16 GB y superiores de la generacion Blackwell.
- Opciones de despliegue: exclusivamente Basalt (`basalt-inference serve`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `.basalt`.
- Latencia y throughput: prefill de ~1.712-1.750 t/s y decode de ~162-174 t/s en RTX 5060 Ti 16 GB, con precision del drafter del 68,8-70,1%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gryphe_Qwen4-35B-A3B-StyleTune-basalt | 35B (3B activos) | 1.048.576 | Basalt | Apache 2.0 | Hugging Face, requiere Basalt + Blackwell |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B (3B activos) | no disponible | safetensors (probable) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | safetensors (probable) | Apache 2.0 | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt | 35B (3B activos) | no disponible | Basalt | Apache 2.0 | Hugging Face |

Las diferencias entre el pack de geoffsym y el de jesdga radican en el fine-tune de estilo subyacente (StyleTune frente al base), no en la receta de cuantizacion, que es la misma. Los modelos originales en safetensors requieren mucha mas VRAM (del orden de 70 GB en BF16) y no incluyen drafter ni optimizaciones NVFP4.

## Limitaciones y advertencias

- Dependencia de hardware: requiere GPU NVIDIA Blackwell (`sm_120`) y Basalt 0.7.0+. No funciona en GPUs Ampere, Ada ni en hardware no NVIDIA.
- Dependencia de software: el formato `.basalt` solo lo lee el motor Basalt; no es compatible con el ecosistema estandar (transformers, vLLM, llama.cpp).
- Idiomas soportados no documentados: no se puede confirmar cobertura multilingue mas alla de lo que herede del modelo base.
- Sin benchmarks de calidad publicados: no hay datos de MMLU, HumanEval ni similares para este pack concreto.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion NVFP4 en expertos puede incrementar ligeramente la degradacion en tareas de precision.
- Sesgos: no documentados en la model card; se heredan del modelo base y del fine-tune StyleTune.
- El fine-tune StyleTune puede alterar el estilo de respuesta respecto al Qwen4 original, lo que puede no ser deseable en aplicaciones que esperan el comportamiento canonico.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del fine-tune Gryphe por si anaden restricciones adicionales.

## Enlaces

- Hugging Face del pack: https://huggingface.co/geoffsym/Gryphe_Qwen4-35B-A3B-StyleTune-basalt
- Modelo base (fine-tune): https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
