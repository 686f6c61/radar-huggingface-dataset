# Chungulus/Qwen4-35B-A3B-JANG_4S

## Resumen

Qwen4-35B-A3B-JANG_4S es una conversión cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Chungulus. Se trata de una versión optimizada para MLX, el framework de Apple para ejecución de modelos en silicio de la compañía (chips M-series), mediante el cuantizador JANG MSE con un tamaño de grupo base de 64. El modelo base es un Mixture of Experts (MoE) de Qwen con capacidad image-text-to-text, lo que implica que acepta tanto texto como imágenes como entrada.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware Apple consumer mediante cuantización agresiva, manteniendo el pipeline multimodal. El repositorio ocupa 32,9 GB y contiene 56.823.261.843 parámetros totales según el inventario de safetensors, aunque al ser un MoE solo una fracción está activa por token (el sufijo A3B sugiere aproximadamente 3.000 millones de parámetros activos, aunque este dato no se confirma en la información disponible).

La licencia es Apache 2.0, lo que facilita su uso comercial. No obstante, la información publicada por el autor es muy escasa: no se detallan composición del dataset, resultados de benchmarks ni idiomas soportados. Esta ficha se limita a los datos verificables del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANG_4S (JANG MSE quantizer, group size 64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts y capacidad multimodal image-text-to-text, según el pipeline_tag del repositorio. La conversión JANG_4S aplica el cuantizador JANG MSE con un tamaño de grupo de 64, una técnica de cuantización post-entrenamiento orientada a MLX que busca minimizar el error cuadrático medio durante la cuantización. El autor indica que se verificaron la configuración del modelo, el inventario de tensores y las sumas de comprobación de la subida.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones técnicas específicas del modelo base más allá de su naturaleza MoE y multimodal. La model card se limita a describir el proceso de conversión y el comando de uso con MLX-VLM.

## Capacidades

- Generación de texto conversacional, según el tag `conversational`.
- Procesamiento multimodal image-text-to-text: acepta imágenes y texto como entrada.
- Arquitectura MoE, lo que permite activar solo una fracción de los parámetros por token (eficiencia computacional).
- Ejecución en MLX, optimizada para hardware Apple.
- No se documentan capacidades de tool calling, function calling, agentes ni multi-step reasoning en la información disponible.
- No se documentan capacidades multilingües específicas.
- No se documenta un modo thinking explícito.

## Casos de uso

- Inferencia local en Mac con chip Apple Silicon: el formato MLX y la cuantización JANG_4S permiten ejecutar un MoE de ~57B parámetros totales en equipos con memoria unificada, usando MLX-VLM como runtime.
- Prototipado de aplicaciones multimodales: al aceptar image-text-to-text, sirve para experimentar con descripción de imágenes, VQA (visual question answering) y diálogo sobre imágenes en local.
- Investigación en cuantización: el repositorio es útil para estudiar el impacto del cuantizador JANG MSE con group size 64 frente a otras técnicas, comparando calidad y tamaño.
- Desarrollo de asistentes conversacionales offline: el tag `conversational` y la licencia Apache 2.0 permiten integrarlo en productos sin conexión y sin restricciones comerciales.
- Evaluación de modelos MoE en hardware consumer: permite medir latencia y throughput de un MoE multimodal en Mac frente a alternativas en GPU.
- Reproducción de pipelines MLX-VLM: el comando documentado (`python -m mlx_vlm.generate`) facilita la integración en scripts de generación y pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 32,9 GB, por lo que se requiere al menos esa cantidad de memoria unificada disponible para cargar los pesos cuantizados.
- Hardware objetivo: chips Apple Silicon (M-series) con memoria unificada suficiente; el formato MLX no está pensado para GPU NVIDIA de forma nativa.
- No cabe en GPUs consumer con 8-16 GB de VRAM en este formato; requeriría al menos ~33 GB de memoria.
- Opciones de despliegue: MLX-VLM (runtime principal documentado). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-JANG_4S | 56.823.261.843 | no disponible | Apache 2.0 | safetensors (MLX) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | Apache 2.0 (segun tag) | safetensors | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras conversiones comparables en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: la model card no detalla dataset, idiomas, contexto ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas de mitigación.
- Sesgos desconocidos: al no documentarse la composición del entrenamiento, no se pueden anticipar sesgos.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el archivo LICENSE del repositorio y la licencia del modelo base.
- Dependencia de MLX: el formato no es portable a otros runtimes sin reconversión; limita su uso a hardware Apple.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validación comunitaria.
- El número de parámetros activos (~3B) es una inferencia del nombre, no un dato confirmado.

## Enlaces

- [Hugging Face: Chungulus/Qwen4-35B-A3B-JANG_4S](https://huggingface.co/Chungulus/Qwen4-35B-A3B-JANG_4S)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Revision del modelo base referenciada](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
