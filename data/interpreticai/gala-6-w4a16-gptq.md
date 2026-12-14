# InterpreticAI/GALA-6-W4A16-GPTQ

## Resumen

GALA-6-W4A16-GPTQ es una edición de contexto largo del modelo multimodal Inkling 2 Mini, desarrollada por Thinking Machines Lab y reimplementada por INTERPRETIC AI. El modelo original es un transformer de mezcla de expertos (MoE) con capacidad image-text-to-text; esta variante introduce un esquema propio de compresión de la caché KV denominado GALA (Global Amortized Latent Attention), que reduce el coste por token de 18 KiB a 2,75 KiB, un factor de 6,55x. Los expertos enrutados se almacenan en GPTQ W4A16 con tamaño de grupo 128, lo que permite servir el modelo en GPUs de 24 GB.

La relevancia de esta ficha está en que demuestra que es posible mantener una ventana de contexto de 1.048.576 tokens con entrada de imagen sobre una única RTX 3090, algo que el modelo base no permite con atención completa estándar. El repositorio ocupa 17,4 GB e incluye 25 shards de pesos más el modelo borrador DSpark para decodificación especulativa.

Se trata de un artefacto muy especializado: requiere parches propios de vLLM y no es cargable por vLLM estándar, HyperInkling sin parchear, llama.cpp ni MLX. Su licencia es Apache 2.0, heredada del modelo original, con sujeción a la política de uso aceptable de Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención latente comprimida GALA (`pure_mla_512` + INT4) |
| Parametros totales | no disponible (el recuento del Hub está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible (modelo MoE, sin cifra publicada en la información disponible) |
| Longitud de contexto | 1.048.576 tokens (máximo configurado en la demo sobre RTX 3090) |
| Tipos de cuantizacion | W4A16 GPTQ, group size 128 (expertos enrutados); caché KV en INT4; variante alternativa NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la política de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | safetensors (25 shards, 16,72 GB con visión; `mtp.safetensors` de 0,64 GB para DSpark) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos con pipeline image-text-to-text. GALA-6 no reentrena el modelo: reimplementa la capa de atención para sustituir la caché KV de atención completa por una representación latente de 512 dimensiones por visita de atención (1.024 para dos visitas), cuantizada a INT4. El resultado es una caché de 2,75 KiB por token frente a los 18 KiB del esquema completo, una reducción de 6,55x. El diseño sigue la línea de trabajo del paper GALA sobre compresión de caché KV mediante atención latente global amortizada.

Los pesos de los expertos enrutados se cuantizan a W4A16 con GPTQ y grupo de 128 mediante NVIDIA ModelOpt. El paquete incluye además DSpark, un modelo borrador para decodificación especulativa que acelera la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base; la model card de esta variante no las detalla.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto extremadamente largas (hasta 1.048.576 tokens).
- Comprensión de imágenes en pipelines image-text-to-text.
- Recuperación de información en contextos masivos: la model card reporta needle retrieval 3/3 a 57K, 228K y 455K tokens de entrada.
- Razonamiento matemático básico: spot check de GSM8K con 19/20 aciertos.
- Decodificación especulativa mediante el modelo borrador DSpark incluido en el repositorio.
- Servicio mediante API compatible con OpenAI en el puerto 8000 bajo el nombre de modelo `gala-6`.
- Soporte de tool calling, function calling y comportamiento agéntico: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de documentos extensos en una sola pasada: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código sin fragmentación ni recuperación externa, manteniendo coherencia entre secciones distantes.
- Procesamiento de imágenes con contexto textual largo: al ser image-text-to-text, permite combinar capturas, diagramas o páginas escaneadas con historiales extensos, útil en auditoría documental o revisión de contratos con anexos gráficos.
- Asistente de investigación sobre corpus masivos: la recuperación needle demostrada a 455K tokens lo hace adecuado para preguntas de detalle sobre repositorios de artículos o transcripciones.
- Despliegue en hardware de gama alta de consumo: al caber en una RTX 3090 de 24 GB con la cuantización W4A16, permite prototipar cargas de contexto largo sin clústeres multi-GPU.
- Evaluación de modelos de contexto largo: sirve como banco de pruebas reproducible para comparar esquemas de compresión de caché KV frente a atención completa.
- Generación asistida con decodificación especulativa: DSpark permite acelerar la generación en entornos interactivos donde la latencia importa, con velocidades medidas de 146,5 tokens/s a 57K de entrada y 46,6 tokens/s a 455K.
- Extracción de datos estructurados de imágenes y texto combinados: en pipelines de digitalización donde cada página aporta contexto visual y el conjunto supera la ventana de modelos convencionales.

## Benchmarks y rendimiento

Resultados medidos en una RTX 3090 (24 GB, GPU unlock activado, límite de 420 W) con longitud máxima de 1.048.576 tokens y DSpark activo:

| Prueba | Resultado |
|---|---:|
| Pool de KV en GPU | 2.382.484 tokens |
| Needle retrieval a 57K / 228K / 455K tokens | 3/3 |
| GSM8K spot check | 19/20 |

Velocidad con una sola petición y caché fría:

| Tokens de entrada | Procesamiento de prompt | Generación |
|---:|---:|---:|
| 56.967 | 5.724 tokens/s | 146,5 tokens/s |
| 227.607 | 3.853 tokens/s | 72,5 tokens/s |
| 455.175 | 2.739 tokens/s | 46,6 tokens/s |

Los resultados completos de benchmarks de GALA-6 se publican en la model card de la variante NVFP4. No se han publicado en la información disponible resultados de MMLU, HumanEval ni comparativas directas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 17,4 GB (16,72 GB de pesos más 0,64 GB de DSpark); la demo está validada en una RTX 3090 de 24 GB, que deja margen para el pool de KV de 2,38 millones de tokens.
- GPU recomendadas: RTX 3090 (validada oficialmente). Otras GPUs de 24 GB no están confirmadas en la información disponible; el build de vLLM es específico para SM86.
- Cabe en GPU de consumo: sí, en RTX 3090 con los parches de INTERPRETIC.
- Opciones de despliegue: exclusivamente vLLM parcheado (repositorio `gala-6-vllm`), aplicado sobre el build HyperInkling SM86 con vLLM 0.34.0rc1 en el commit `53c1d650c`. La imagen estándar `vllm/vllm-openai`, llama.cpp, MLX y HyperInkling sin parchear no pueden cargar el modelo.
- Latencia y throughput: ver tabla de benchmarks; el procesamiento de prompt cae de 5.724 a 2.739 tokens/s al pasar de 57K a 455K tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GALA-6-W4A16-GPTQ | no disponible (MoE) | 1.048.576 | W4A16 GPTQ + KV INT4 | Apache 2.0 | vLLM parcheado |
| Inkling-2-Mini (base) | no disponible (MoE) | no disponible | pesos originales | Apache 2.0 | ecosistema estándar |
| GALA-6-NVFP4 | no disponible (MoE) | no disponible | NVFP4 | Apache 2.0 | vLLM parcheado |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia crítica de parches propietarios de vLLM: sin el repositorio `gala-6-vllm` y el build HyperInkling SM86, el modelo no carga. Esto complica el mantenimiento y la actualización del stack.
- Compatibilidad de hardware restringida: la validación oficial es solo para RTX 3090 (SM86); otras arquitecturas no están cubiertas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; los únicos datos de fiabilidad son un needle retrieval 3/3 y un GSM8K de 19/20, insuficientes para caracterizar el comportamiento en producción.
- Idiomas soportados: no disponible, lo que impide garantizar calidad fuera del inglés sin evaluación previa.
- La cuantización W4A16 y la compresión de caché KV a INT4 pueden degradar la precisión frente al modelo base; no se publican métricas de la pérdida asociada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se aplica la política de uso aceptable de Thinking Machines Lab, que debe revisarse antes de desplegar.
- El recuento de parámetros del Hub está sin verificar y no debe usarse para dimensionar hardware.
- El modelo tiene 38 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/GALA-6-W4A16-GPTQ
- Variante NVFP4: https://huggingface.co/InterpreticAI/GALA-6-NVFP4
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de parches vLLM: https://github.com/INTERPRETIC/gala-6-vllm
- Build HyperInkling SM86: https://github.com/Pento95/HyperInkling
- Paper GALA: https://arxiv.org/abs/2612.10105
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Sitio de INTERPRETIC AI: https://interpretic.ai
