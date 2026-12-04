# mseo3/qwen35-9b-base-nemoterm-sft-s3000

## Resumen

qwen35-9b-base-nemoterm-sft-s3000 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, desarrollado por el usuario mseo3. El modelo se ha entrenado específicamente sobre el corpus Nemotron-Terminal-Corpus de NVIDIA (licencia CC-BY-4.0), orientado a tareas de terminal, línea de comandos y automatización de sistemas. Esta ficha corresponde al checkpoint del paso 3000 de un entrenamiento planificado de 28.580 pasos (10 épocas).

El modelo conserva la arquitectura híbrida del Qwen3.5-9B-Base, que combina capas de atención completa con capas Gated DeltaNet (atención lineal), e incorpora 9.409.813.744 parámetros totales. Con una longitud de contexto de hasta 65.536 tokens durante el entrenamiento, está pensado para gestionar sesiones multi-turno con historiales largos de comandos y salidas de terminal.

Su relevancia radica en ser un ejemplo de especialización de un modelo base de propósito general hacia un dominio concreto (operación de terminal y agentes de sistemas), con receta de entrenamiento totalmente documentada y licencia Apache 2.0, lo que facilita su inspección y reutilización. No obstante, al ser un checkpoint intermedio (paso 3000 de 28.580), no debe considerarse un modelo final pulido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet (atención lineal) + capas de atención completa; sin cabecera MTP (mtp_num_hidden_layers = 0) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con 48 tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, con 48 tensores en F32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit @68c46c4b) y conserva su arquitectura híbrida: 24 capas Gated DeltaNet con atención lineal, combinadas con capas de atención completa que utilizaron FlashAttention-3 durante el entrenamiento. Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, salvo 48 tensores que el modelo base también almacena en F32 (linear_attn.A_log y linear_attn.norm.weight de las 24 capas Gated DeltaNet), que se mantienen en F32. La cabecera MTP (multi-token prediction) no está incluida.

El entrenamiento consistió en un SFT completo sobre el dataset mseo3/nemotron-terminal-sft-qwen35-le64k (construido a partir de nvidia/Nemotron-Terminal-Corpus), con 365.856 filas multi-turno y 6.450 millones de tokens, con longitud máxima de 65.536 tokens y las etiquetas think conservadas en cada turno del asistente. La receta usó verl sft_trainer_ray: 10 épocas (28.580 pasos planificados), batch de 128, learning rate 2e-5 con decaimiento coseno (ratio mínimo 0,1), warmup de 100 pasos, weight decay 0,01, clipping de 1,0, batch dinámico de 65.536 tokens por GPU, 4 GPU H200 con FSDP (DP4), gradient checkpointing, Liger RMSNorm/SwiGLU y linear-CE fusionado en Triton. El tokenizador de SFT es sfttok-preserve, con overlay mseo3/qwen35-9b-base-opd-overlay (@76383896).

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-9B-Base.
- Especialización en tareas de terminal: interpretación de comandos, salidas de shell, gestión de ficheros y flujos de línea de comandos.
- Razonamiento multi-turno con historiales largos, gracias a la ventana de 65.536 tokens y al entrenamiento con filas multi-turno.
- Modo de razonamiento explícito: el entrenamiento conservó las etiquetas think en cada turno del asistente, por lo que el modelo está acostumbrado a producir cadenas de razonamiento.
- Capacidad de operar como agente de sistemas en pasos múltiples (ejecutar comando, leer salida, decidir siguiente acción), derivada del corpus de terminal.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agente de operación de terminal: el modelo puede recibir el estado de una shell (comandos previos y sus salidas) y proponer el siguiente comando, aprovechando su entrenamiento sobre Nemotron-Terminal-Corpus y su contexto de 65.536 tokens para mantener sesiones largas.
- Automatización de tareas de administración de sistemas: generar secuencias de comandos para gestión de ficheros, permisos, procesos o paquetes, con razonamiento intermedio sobre el resultado esperado.
- Asistente de depuración en línea de comandos: interpretar mensajes de error de compiladores, scripts o herramientas CLI y proponer correcciones, apoyándose en el modo de razonamiento con etiquetas think.
- Generación de scripts de shell y automatizaciones: producir scripts bash o similares a partir de una descripción en lenguaje natural, con pasos verificables.
- Entrenamiento e investigación en SFT: al publicarse la receta completa (dataset, hiperparámetros, framework verl, configuración FSDP), sirve como referencia reproducible para estudiar el ajuste de modelos híbridos sobre dominios de terminal.
- Base para posteriores ajustes o RL: el checkpoint puede emplearse como punto de partida para etapas adicionales de preferencia (DPO/RLHF) o para especializaciones más concretas, dado que la licencia Apache 2.0 lo permite.
- Evaluación de modelos híbridos de atención lineal: útil para comparar el comportamiento de las capas Gated DeltaNet frente a atención completa en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos (9,41 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 24 GB para contexto corto y más para contextos largos.
- Cuantización a 8 bits: en torno a 10-11 GB de pesos; a 4 bits: en torno a 5-6 GB, aunque no se han publicado ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: H200 (usadas en entrenamiento), H100, A100 80 GB para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto moderado, y GPUs de 16 GB requerirían cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto limitado; en GPUs de 16 GB solo con cuantización, que no está publicada.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama (estos últimos requerirían conversión a GGUF, no disponible). El config no fija attn_implementation; el entrenamiento usó flash_attention_3, por lo que conviene configurar explícitamente el backend de atención.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s3000 | 9,41 B | 65.536 | Terminal / CLI (SFT, paso 3000) | Apache 2.0 | Hugging Face (21 descargas) |
| Qwen/Qwen3.5-9B-Base | no disponible en la informacion | no disponible en la informacion | Propósito general (base) | no disponible en la informacion | Hugging Face |
| nvidia/Nemotron-Terminal-Corpus (dataset, no modelo) | no aplica | no aplica | Corpus de terminal | CC-BY-4.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3000 de 28.580 planificados (aproximadamente el 10,5 % del entrenamiento), por lo que su calidad no representa la de un modelo final.
- Especialización estrecha: el SFT sobre Nemotron-Terminal-Corpus puede degradar capacidades generales del modelo base fuera del dominio de terminal.
- Riesgo de alucinación en comandos: puede generar comandos plausibles pero incorrectos o peligrosos; requiere validación y sandboxing antes de ejecutarlos en producción.
- Idiomas soportados no documentados: no hay información sobre el rendimiento multilingüe tras el ajuste.
- Sin cabecera MTP: no se puede aprovechar la decodificación multi-token prediction del modelo base.
- Configuración de atención no fijada: el config no especifica attn_implementation, lo que puede provocar comportamientos distintos según el backend elegido.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el corpus de entrenamiento es CC-BY-4.0, por lo que conviene revisar las obligaciones de atribución del dataset.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas oficiales, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-nemoterm-sft-s3000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset de SFT: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Corpus original: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Overlay de tokenizador/plantilla: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
