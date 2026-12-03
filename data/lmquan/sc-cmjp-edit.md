# lmquan/SC-CMJP-Edit

## Resumen

SC-CMJP-Edit es un modelo de edición de imágenes desarrollado por Minh-Quan Le y colaboradores (entre ellos Dimitris Samaras y Di Qiu), presentado en el artículo *Concurrent Image Understanding and Generation: Self-Correcting Coupled Markov Jump Processes* (NeurIPS 2026). Se trata de un ajuste fino de Lumina-DiMOO, un MLLM de difusión enmascarada de 8.081.805.312 parámetros, sobre el conjunto de datos JEdit-1M (derivado de JFull-1.4M).

El modelo resuelve un problema concreto: dado un par imagen-fuente e instrucción de edición, genera de forma simultánea (en una única trayectoria de denoising) tres salidas acopladas: una traza de razonamiento sobre la edición, grafos de escena SOURCE/TARGET con cajas delimitadoras para cada objeto (grounding) y la imagen editada final. Esta generación concurrente de entendimiento y edición es la innovación central del trabajo.

Es relevante porque unifica tareas habitualmente separadas (razonamiento multimodal, detección/grounding y edición de imagen) en un solo modelo y un solo sampler, el CO₂Jump, con corrección automática (self-correction). La licencia Apache 2.0 y su base Lumina-DiMOO lo hacen desplegable para investigación y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM de difusión enmascarada (masked diffusion) derivado de Lumina-DiMOO; sampler CO₂Jump con enmascarado asimétrico entre modalidades y timestep compartido |
| Parametros totales | 8.081.805.312 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers; incluye carpeta `vqvae/` con el VQ-VAE de Lumina-DiMOO) |

## Arquitectura y entrenamiento

El modelo parte de Lumina-DiMOO, un MLLM de 8B basado en difusión enmascarada que unifica entendimiento y generación. Sobre esa base, SC-CMJP-Edit aplica un ajuste fino con enmascarado asimétrico entre modalidades y timestep compartido, de modo que texto (razonamiento y grafos de escena) e imagen se generan en la misma trayectoria de denoising. El sampler CO₂Jump incorpora un mecanismo de autocorrección con σ = 0,01 en el intervalo t ∈ [0,25, 0,75), y por defecto usa 256 pasos (512 para reproducir las cifras del artículo), schedule coseno, CFG de imagen 4/2 y resolución 512×512.

El entrenamiento se realizó sobre JEdit-1M, un subconjunto del dataset JFull-1.4M publicado por los autores. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; esos datos deben consultarse en el artículo (arXiv:2607.13188).

## Capacidades

- Edición de imágenes guiada por instrucción en lenguaje natural (image-to-image), con salida a 512×512.
- Generación concurrente de una traza de razonamiento (`out.thinking`) sobre la edición solicitada.
- Grounding: producción de grafos de escena SOURCE y TARGET con cajas delimitadoras por objeto (`out.answer`).
- Comprensión multimodal de la imagen de entrada combinada con la instrucción de edición.
- Autocorrección durante el muestreo mediante el sampler CO₂Jump.
- Integración con la librería `diffusers` y pipeline propio `CO2JumpPipeline` del paquete `co2jump`.
- Soporte de salida animada del proceso de denoising (`--save_gif`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo agente o multi-step reasoning más allá de la traza interna: no disponible.

## Casos de uso

- Edición fotográfica asistida: añadir o modificar objetos en una imagen (por ejemplo, insertar un excursionista en un sendero) con una instrucción en lenguaje natural, aprovechando que el modelo devuelve también la justificación de la edición.
- Anotación automática de datasets: generar pares imagen editada + grafos de escena con cajas delimitadoras para construir datos de entrenamiento de tareas de grounding y edición.
- Verificación de consistencia en pipelines de edición: usar las cajas SOURCE/TARGET para comprobar qué objetos se han añadido, eliminado o movido tras una edición.
- Investigación en generación multimodal conjunta: banco de pruebas para comparar samplers (MDM, ReMDM, MMaDA-Parallel, CO₂Jump) sobre el mismo modelo, tal como hace el artículo.
- Prototipado de herramientas creativas: integrar el pipeline `CO2JumpPipeline` en aplicaciones de retoque semiautomático con explicación textual de cada cambio.
- Docencia y divulgación: generar animaciones GIF del proceso de denoising para explicar cómo funcionan los modelos de difusión enmascarada.
- Evaluación de robustez de modelos de edición: analizar la calidad del razonamiento y del grounding en escenarios controlados antes de desplegar sistemas mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ImgEdit-Bench, comparando samplers con el mismo modelo:

| Sampler | ImgEdit ↑ | mAP src ↑ | mAP tgt ↑ | mAP overall ↑ |
|---|:-:|:-:|:-:|:-:|
| MDM | 1,78 | 0,386 | 0,322 | 0,354 |
| ReMDM | 1,73 | 0,388 | 0,318 | 0,353 |
| MMaDA-Parallel | 1,44 | 0,366 | 0,304 | 0,335 |
| CO₂Jump | 1,93 | 0,392 | 0,346 | 0,369 |

No se han publicado en la información disponible resultados frente a otros modelos de edición (solo frente a otros samplers sobre el mismo modelo).

## Requisitos de hardware

- El repositorio ocupa 17,1 GB, con pesos en safetensors de aproximadamente 8,08B parámetros; en precisión de 16 bits se necesita del orden de 16 GB solo para pesos.
- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del modelo, se requiere una GPU con al menos 24 GB para FP16 con margen para activaciones, y más si se usan 512 pasos con CFG.
- GPU recomendadas: no especificadas por el autor; por tamaño, encajan A100, H100, L40S o RTX 4090/A6000 en configuraciones de 24-48 GB.
- Cabida en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) en FP16 con cuidado de memoria; en GPUs de 16 GB requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: pipeline oficial `co2jump` (Python) sobre `diffusers` con PyTorch 2.3.1 y CUDA 12.1; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (son motores orientados a LLM de texto y este es un modelo de difusión multimodal).
- Latencia y throughput: no disponibles; el sampler por defecto usa 256 pasos (512 para las cifras del artículo), lo que implica un coste de inferencia elevado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SC-CMJP-Edit | 8,08B | no disponible | Edición + grounding + razonamiento concurrentes | Apache 2.0 | Hugging Face (`lmquan/SC-CMJP-Edit`) |
| Lumina-DiMOO (base) | no disponible en la información | no disponible | MLLM de difusión enmascarada para entendimiento y generación | Apache 2.0 | Hugging Face (`Alpha-VLLM/Lumina-DiMOO`) |
| MDM (sampler) | mismo modelo base | no disponible | Edición de imagen | Apache 2.0 | Código del proyecto |
| ReMDM (sampler) | mismo modelo base | no disponible | Edición de imagen | Apache 2.0 | Código del proyecto |

No se dispone de datos de benchmarks frente a otros modelos de edición de imagen de la competencia en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de uso malintencionado: como cualquier modelo de edición, puede generar contenido engañoso; el autor pide explícitamente no hacerlo.
- Las cajas delimitadoras son predicciones del propio modelo y pueden ser incorrectas.
- Resolución de salida fija a 512×512, lo que limita su uso en flujos que requieran alta resolución.
- No hay información sobre sesgos, idiomas soportados ni robustez multilingüe.
- Coste computacional alto: 256-512 pasos de denoising por imagen.
- Modelo orientado a investigación en generación multimodal conjunta; no se documenta un proceso de validación para producción.
- Licencia Apache 2.0 permite uso comercial, pero se hereda de Lumina-DiMOO; conviene revisar las condiciones de la VQ-VAE incluida en `vqvae/`.
- No se documentan formatos de cuantización ni soporte en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/lmquan/SC-CMJP-Edit
- Artículo (arXiv): https://arxiv.org/abs/2607.13188
- Página del proyecto: https://coupled-jump.github.io
- Código: https://github.com/coupled-jump/sc-cmjp
- Dataset: https://huggingface.co/datasets/lmquan/JFull-1.4M
- Modelo base: https://huggingface.co/Alpha-VLLM/Lumina-DiMOO
