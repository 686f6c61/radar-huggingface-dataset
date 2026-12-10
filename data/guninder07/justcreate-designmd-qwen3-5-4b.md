# guninder07/justcreate-designmd-qwen3.5-4b

## Resumen

justcreate-designmd-qwen3.5-4b es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario guninder07 en Hugging Face. El modelo conserva la arquitectura y el pipeline multimodal del original (image-text-to-text), con 4.659.865.088 parámetros totales según los pesos en safetensors, y está orientado a tareas de generación de texto y descripción de imágenes. El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card.

La relevancia de esta ficha es limitada: se trata de un modelo derivado de un base reciente (Qwen3.5-4B) con licencia Apache 2.0, lo que permite uso comercial, pero el autor no documenta el dataset de ajuste, los hiperparámetros, los benchmarks ni los casos de uso previstos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 9,3 GB, coherente con pesos en precisión alta (probablemente bf16) más posibles artefactos de entrenamiento.

Al no existir información técnica publicada por el autor más allá de la model card mínima, esta ficha distingue explícitamente entre los datos verificables del repositorio y los aspectos que quedan como "no disponible". Cualquier evaluación en producción debería partir de una validación empírica propia antes de adoptar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; al ser compatible con transformers y safetensors, admite cuantización estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | en (inglés), según la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del base Qwen3.5-4B, que pertenece a la familia Qwen3.5 de Alibaba. La model card no detalla la arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención, si incorpora atención lineal o híbrida), por lo que estos datos quedan como no disponibles en la información proporcionada. El pipeline declarado (image-text-to-text) confirma que el base es multimodal, con capacidad de procesar imágenes junto a texto.

El entrenamiento se realizó con Unsloth y TRL, según la model card, lo que sugiere un ajuste supervisado (SFT) o posiblemente DPO/ORPO con las utilidades de TRL. No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, ni los hiperparámetros empleados. El nombre del modelo ("designmd") sugiere un ajuste orientado a descripción de diseños o generación de markdown a partir de imágenes, pero esta interpretación no está confirmada por el autor.

## Capacidades

- Generación de texto conversacional en inglés, heredada del base Qwen3.5-4B.
- Procesamiento de imágenes y texto (image-text-to-text): descripción de imágenes y posible generación de texto condicionada por imagen.
- Razonamiento multi-paso y matemáticas: capacidades del base, no verificadas tras el ajuste.
- Generación de código: capacidad del base, no verificada tras el ajuste.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el base Qwen3.5 probablemente soporta más idiomas; no confirmado.
- Modo thinking: no documentado.

## Casos de uso

- Descripción automática de imágenes en inglés: el modelo puede recibir una imagen y generar una descripción textual, aprovechando su pipeline image-text-to-text. Adecuado para prototipos de accesibilidad o catalogación de imágenes.
- Generación de documentación markdown a partir de capturas de diseño: el nombre del modelo sugiere este uso, aunque no está confirmado por el autor; requeriría validación empírica.
- Prototipado rápido de asistentes conversacionales en inglés: al ser un modelo de 4,6B parámetros, cabe en GPUs de consumo y permite iterar con bajo coste.
- Extracción de información de documentos escaneados: combinando OCR externo con el modelo para estructurar el contenido en texto.
- Base para nuevos fine-tunings: al tener licencia Apache 2.0 y pesos safetensors, sirve como punto de partida para ajustes específicos con Unsloth o TRL.
- Evaluación comparativa de fine-tunings de Qwen3.5-4B: útil en entornos de investigación para medir el impacto de ajustes comunitarios frente al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 16 GB de VRAM.
- VRAM estimada en cuantización 8 bits: en torno a 5-6 GB.
- VRAM estimada en cuantización 4 bits (GGUF Q4): en torno a 3-4 GB.
- GPU recomendadas: RTX 4090 (24 GB) para bf16 sin problemas; A100 40/80 GB para despliegues concurrentes; RTX 3090/4080 (16-24 GB) para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), vLLM (compatible con safetensors), llama.cpp/Ollama (requiere conversión a GGUF).
- Latencia y throughput: no disponibles; dependen del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| justcreate-designmd-qwen3.5-4b | 4,66B | no disponible | Apache 2.0 | Sí (image-text-to-text) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible en esta ficha | Apache 2.0 (según base) | Sí | Hugging Face, oficial |
| Qwen2.5-VL-3B | ~3B | hasta 128K en variantes oficiales | Apache 2.0 | Sí | Hugging Face, oficial |
| Llama 3.2 3B Vision | ~3B | 128K | Llama 3.2 Community License | Sí | Hugging Face, oficial |

La comparativa se limita a parámetros y licencia porque no hay benchmarks publicados del modelo ajustado. Frente al base Qwen3.5-4B, este fine-tuning no documenta mejoras medibles; frente a alternativas oficiales como Qwen2.5-VL-3B o Llama 3.2 3B Vision, carece de documentación técnica y de tracción comunitaria.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de ajuste: riesgo de sesgos desconocidos y de comportamientos no alineados con el base.
- Riesgo de alucinación: no evaluado; el ajuste puede haber degradado capacidades del base sin que el autor lo documente.
- Idiomas: la model card solo declara inglés; el uso en castellano no está soportado oficialmente.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad recae en el integrador.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria, sin issues ni discusión pública.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo en producción.
- No hay información sobre tool calling ni soporte de agentes, por lo que no debe asumirse en pipelines que dependan de ello.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guninder07/justcreate-designmd-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
