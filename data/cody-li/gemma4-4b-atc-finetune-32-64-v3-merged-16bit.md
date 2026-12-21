# cody-li/gemma4-4b-atc-finetune-32-64-v3-merged-16bit

## Resumen

`cody-li/gemma4-4b-atc-finetune-32-64-v3-merged-16bit` es un ajuste fino (fine-tuning) del modelo Gemma 4 E4B instructivo de Google, publicado por el usuario cody-li (la model card indica "Developed by: xl-24"). Se trata de un modelo multimodal de tipo image-text-to-text derivado de `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` y entrenado con Unsloth y la librería TRL de Hugging Face, según declara el autor.

El modelo se distribuye en precisión de 16 bits tras fusionar los pesos del adaptador (merged-16bit), con un total de 7.996.156.490 parámetros según los metadatos del Hub y un repositorio de 16,0 GB. Su relevancia es limitada: es un experimento comunitario con 0 descargas y 0 likes en el momento de la consulta, orientado a un caso de uso concreto (el sufijo "atc-finetune" sugiere ajuste para control de tráfico aéreo, aunque no se documenta en la model card) y sin benchmarks publicados.

La información disponible es escasa: la model card es una plantilla mínima generada por Unsloth que no detalla datos de entrenamiento, hiperparámetros, composición del dataset ni evaluaciones. Todo lo que no aparece en los metadatos del Hub o en la model card se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.996.156.490 (aprox. 8B) según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; el modelo base se entrenó desde una versión bnb-4bit y este repo se publica en 16 bits |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Gemma 4 de Google en su variante E4B (aproximadamente 8.000 millones de parámetros totales según los metadatos). Es un modelo multimodal que acepta imagen y texto como entrada y genera texto (pipeline `image-text-to-text`). No se dispone de información sobre el número de capas, dimensión del modelo, mecanismo de atención, longitud de contexto nativa ni si incorpora innovaciones específicas de la familia Gemma 4.

El proceso de ajuste consistió en un fine-tuning supervisado sobre el checkpoint cuantizado en 4 bits `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, realizado con Unsloth y TRL, y posteriormente fusionado a 16 bits. La model card no indica el número de tokens de entrenamiento, la composición del dataset, la duración del entrenamiento, si hubo RLHF/DPO adicional ni los hiperparámetros empleados. El nombre del repositorio ("atc-finetune-32-64-v3") sugiere un ajuste orientado a un dominio concreto y posiblemente a longitudes de secuencia de 32-64, pero esto es una inferencia a partir del nombre y no está confirmado en la documentación.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instructivo Gemma 4 E4B-it.
- Procesamiento de entradas multimodal image-text-to-text: el pipeline declarado acepta imágenes junto con texto.
- Razonamiento y generación de código: capacidades esperables del modelo base Gemma 4, aunque no verificadas con benchmarks en esta ficha.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Modo de razonamiento extendido (etiquetas think): no disponible (no documentado).
- Capacidades de audio: no disponible.

## Casos de uso

- Prototipado de asistentes multimodales en inglés: el pipeline image-text-to-text permite construir demos que reciben una imagen y una pregunta textual, útil para validar flujos de visión-lenguaje antes de pasar a modelos mayores.
- Experimentación académica con fine-tuning eficiente: al haberse entrenado con Unsloth y TRL desde un checkpoint 4-bit, sirve como referencia reproducible de un pipeline de ajuste y fusión a 16 bits.
- Evaluación de dominios especializados: el sufijo "atc" sugiere un ajuste para un dominio técnico concreto (posiblemente control de tráfico aéreo); podría emplearse como base para comparar el efecto del fine-tuning frente al modelo original en ese dominio, siempre que se validen resultados.
- Clasificación y extracción de información a partir de imágenes con instrucciones en inglés: por ejemplo, extraer campos estructurados de capturas o documentos visuales en un entorno controlado.
- Generación de descripciones y respuestas sobre contenido visual en inglés: descripción de imágenes, resúmenes de figuras o preguntas y respuestas visuales básicas.
- Base para nuevos ajustes comunitarios: al estar en 16 bits y con licencia Apache 2.0, puede reutilizarse como punto de partida para fine-tunings posteriores sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 16 GB solo para pesos (8B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada con cuantización a 8 bits: alrededor de 8-9 GB de pesos; con 4 bits (GGUF Q4), alrededor de 5-6 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para inferencia en 16 bits con contexto largo; RTX 4090 (24 GB) es suficiente para 16 bits con contexto moderado o para versiones cuantizadas.
- GPU de consumo: cabe en RTX 4090/3090 en 16 bits con gestión cuidadosa de contexto; en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) solo en cuantización 4/8 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (etiqueta `text-generation-inference`), vLLM y llama.cpp/Ollama si se generan conversiones GGUF (no se proporcionan en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cody-li/gemma4-4b-atc-finetune-32-64-v3-merged-16bit | ~8B | no disponible | Si (image-text-to-text) | Apache 2.0 | Hub, 0 descargas |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit (modelo base) | ~8B (4-bit) | no disponible | Si | Apache 2.0 (heredada) | Hub, checkpoint base |
| Gemma 4 E4B-it (modelo original de Google) | ~8B | no disponible | Si | Apache 2.0 | Hub de Google |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada. La diferencia principal del modelo de cody-li frente al base es el fine-tuning adicional y la fusión a 16 bits, sin métricas publicadas que cuantifiquen la mejora.

## Limitaciones y advertencias

- Modelo comunitario sin benchmarks ni evaluación publicada: no hay evidencia de rendimiento frente al modelo base.
- La model card es una plantilla mínima de Unsloth; no documenta dataset, hiperparámetros ni propósito del ajuste.
- Idioma limitado al inglés (`language: en`); el rendimiento en castellano no está garantizado.
- Riesgo de alucinación y de degradación por sobreajuste al dominio del fine-tuning ("atc"), especialmente fuera de ese dominio.
- El entrenamiento partió de un checkpoint cuantizado en 4 bits y se fusionó a 16 bits; pueden persistir efectos de la cuantización previa.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia de Gemma 4 aplicables al modelo base.
- 0 descargas y 0 likes en el Hub: no hay evidencia de uso en producción ni de validación por la comunidad.
- No se proporcionan pesos en GGUF ni cuantizaciones listas para llama.cpp/Ollama; habría que generarlas.
- Longitud de contexto no documentada: no asumir ventanas largas sin verificarlo empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-4b-atc-finetune-32-64-v3-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
