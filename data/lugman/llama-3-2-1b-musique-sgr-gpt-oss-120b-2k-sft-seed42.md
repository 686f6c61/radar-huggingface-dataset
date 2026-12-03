# lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42

## Resumen

El modelo `lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42` es un ajuste fino (fine-tuning supervisado, SFT) del modelo base `unsloth/Llama-3.2-1B-Instruct`, desarrollado por el usuario lugman. Se trata de un modelo de generación de texto de 1.235.814.400 parámetros (aproximadamente 1,24 mil millones), construido sobre la arquitectura Llama 3.2 de Meta, y entrenado con la librería Unsloth junto con TRL de Hugging Face, lo que según el autor permitió un entrenamiento "2x más rápido".

El nombre del repositorio sugiere un proceso de destilación o ajuste sobre datos generados por un modelo mayor (GPT-OSS-120B) mediante la técnica MuSiQue (razonamiento multi-salto sobre múltiples documentos) con una ventana de 2K tokens y una semilla fija (Seed42). No obstante, la model card publicada no documenta el dataset, la metodología ni los hiperparámetros empleados, por lo que estas inferencias no están confirmadas por el autor.

Su relevancia es limitada en el ecosistema actual: se trata de un modelo pequeño, sin descargas ni interacciones, con documentación mínima y entrenado exclusivamente en inglés. Resulta útil como ejemplo de pipeline de fine-tuning ligero con Unsloth sobre Llama 3.2 1B, pero no como modelo de producción sin una evaluación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 1B soporta 128K; el sufijo "2K" del nombre podría referirse a la longitud de entrenamiento, no confirmado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar vía GGUF/AWQ/GPTQ, no publicada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 1B: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm con pre-norm y embeddings rotatorios (RoPE). El modelo base `unsloth/Llama-3.2-1B-Instruct` fue entrenado por Meta con un pipeline de preentrenamiento masivo seguido de SFT y RLHF/DPO para alineamiento conversacional.

El ajuste fino realizado por lugman emplea SFT (supervised fine-tuning) con Unsloth y TRL. El nombre del repositorio indica el uso de datos MuSiQue (razonamiento multi-salto) y posiblemente generación sintética a partir de GPT-OSS-120B, con ventana de 2K tokens y semilla 42. Sin embargo, la model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset, la configuración de hiperparámetros ni si se aplicaron técnicas como LoRA o QLoRA. No se documenta ninguna innovación técnica adicional más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento multi-salto potencialmente mejorado por el ajuste con datos MuSiQue (no verificado).
- Soporte de instrucciones y formato de chat de Llama 3.2 (roles system/user/assistant).
- Capacidad de tool calling y function calling: no documentada en este ajuste; el modelo base Llama 3.2 1B Instruct soporta un formato básico de tool use, pero no se garantiza que se conserve tras el fine-tuning.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: el modelo cabe en cualquier GPU consumer y permite iterar sobre prompts y flujos de chat con latencia mínima, adecuado para demos y pruebas de concepto.
- Experimentación académica con fine-tuning ligero: sirve como punto de partida para reproducir pipelines de SFT con Unsloth y TRL sobre Llama 3.2 1B, comparando semillas y datasets.
- Generación de respuestas sobre documentos cortos: con contexto de hasta 2K tokens (si el entrenamiento se realizó a esa longitud), puede emplearse para responder preguntas sobre fragmentos de texto acotados.
- Evaluación de técnicas de destilación: útil para investigadores que quieran medir cuánto conocimiento de un modelo mayor (GPT-OSS-120B) se transfiere a un modelo de 1B mediante SFT.
- Clasificación y extracción de información en inglés: tareas de etiquetado, resumen corto o extracción de entidades en pipelines de bajo coste.
- Despliegue en entornos con recursos muy limitados: al ser un modelo de 1,24B parámetros, puede ejecutarse en CPU o en GPUs integradas para tareas de generación de texto no críticas.
- Base para ajustes posteriores (continued pretraining o DPO): su licencia Apache 2.0 permite modificarlo y redistribuirlo sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, más overhead de KV cache y activaciones (3-4 GB en total).
- VRAM estimada en cuantización 8-bit: ~1,3 GB; en 4-bit (GGUF Q4_K_M): ~0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, GTX 1660, T4); para cuantización 4-bit basta con 2 GB (GTX 1050 Ti, Jetson Nano, Raspberry Pi 5 con GPU integrada).
- Cabe en GPU consumer: sí, en todas las GPU modernas de NVIDIA, AMD e Intel con al menos 4 GB de VRAM; también en Apple Silicon (M1 en adelante) vía MLX o llama.cpp.
- Opciones de despliegue: transformers (nativo), vLLM, llama.cpp, Ollama, TGI (text-generation-inference), Unsloth para inferencia acelerada.
- Latencia y throughput estimados: no disponibles; en una RTX 4090 se espera un throughput de cientos a miles de tokens por segundo, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42 | 1,24B | no disponible (posible 2K) | Apache 2.0 | Hugging Face | Fine-tuning no documentado, 0 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128K | Llama 3.2 Community License | Hugging Face, Meta | Modelo base oficial, alineado con RLHF, multilingüe (8 idiomas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache 2.0 | Hugging Face, Alibaba | Multilingüe (29 idiomas), benchmarks públicos, tool calling |
| google/gemma-2-2b-it | 2,61B | 8K | Gemma Terms of Use | Hugging Face, Google | Buen rendimiento en razonamiento, licencia restrictiva para uso comercial |

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset, los hiperparámetros ni la metodología, lo que impide reproducir el entrenamiento o evaluar su calidad.
- Riesgo elevado de alucinación: al ser un modelo de 1,24B parámetros, su capacidad de razonamiento y factualidad es limitada, especialmente en tareas de conocimiento.
- Sesgos: hereda los sesgos del modelo base Llama 3.2 1B Instruct y de los datos sintéticos empleados (si se usó GPT-OSS-120B como generador), sin que el autor documente mitigaciones.
- Limitación idiomática: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Contexto limitado: si el entrenamiento se realizó a 2K tokens, el modelo puede degradarse con prompts más largos, aunque el modelo base soporte 128K.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo y posibles violaciones de derechos derivadas de los datos de entrenamiento no documentados.
- Sin validación externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de que el modelo funcione correctamente en producción.
- Fecha de creación futura (2026-12-03): el repositorio podría ser un artefacto de pruebas o un error de metadatos, lo que añade incertidumbre sobre su fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Dataset MuSiQue (referencia): https://github.com/StonyBrookNLP/musique
