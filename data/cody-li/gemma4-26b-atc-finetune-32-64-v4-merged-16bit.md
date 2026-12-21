# cody-li/gemma4-26b-atc-finetune-32-64-v4-merged-16bit

## Resumen

`cody-li/gemma4-26b-atc-finetune-32-64-v4-merged-16bit` es un ajuste fino (fine-tuning) del modelo `unsloth/gemma-4-26B-A4B-it`, publicado en Hugging Face por el usuario `cody-li` (la model card atribuye el desarrollo a "xl-24"). Se trata de un modelo multimodal de tipo imagen-texto-a-texto (image-text-to-text) y generación de texto, orientado a conversación, con pesos en precisión de 16 bits fusionados (merged 16bit) tras el proceso de entrenamiento.

El modelo base, `gemma-4-26B-A4B-it`, pertenece a la familia Gemma 4 de Google y presenta una arquitectura de mezcla de expertos (MoE) con aproximadamente 25.800 millones de parámetros totales y unos 4.000 millones de parámetros activos (el sufijo A4B indica parámetros activos). Este ajuste concreto se ha entrenado con Unsloth y la librería TRL de Hugging Face, según indica la propia model card.

El interés de esta ficha radica en documentar un modelo derivado de la familia Gemma 4 con licencia Apache 2.0, orientado a tareas conversacionales multimodales en inglés. La información pública disponible es escasa (0 descargas y 0 likes en el momento de la consulta), por lo que muchos detalles técnicos del ajuste fino no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal (imagen-texto-a-texto) |
| Parametros totales | 25.805.936.206 (~25,8 mil millones) |
| Parametros activos | ~4 mil millones (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits; el modelo base podría admitir GGUF/4-bit vía Unsloth, pero no se documenta) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base `unsloth/gemma-4-26B-A4B-it`, que emplea una arquitectura de mezcla de expertos (MoE) con 25.800 millones de parámetros totales y aproximadamente 4.000 millones activos por token. Al tratarse de un modelo multimodal de tipo image-text-to-text, la arquitectura incorpora un codificador visual junto con el decodificador de lenguaje, aunque los detalles específicos del codificador visual no están documentados en la información disponible.

El ajuste fino se realizó con las herramientas de Unsloth y la librería TRL de Hugging Face, según la model card, que indica que el entrenamiento fue "2x faster" con Unsloth. Los pesos se han fusionado (merged) y exportado en precisión de 16 bits. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO o algún tipo de ajuste por preferencias. Tampoco se detallan innovaciones técnicas específicas del ajuste (por ejemplo, decodificación especulativa o atención lineal). El nombre del repositorio sugiere un ajuste orientado a "atc" con configuraciones 32-64 y versión v4, pero no hay documentación que aclare a qué se refieren esos términos.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de formato de chat (etiqueta `conversational`).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`): descripción de imágenes, preguntas y respuestas sobre contenido visual.
- Razonamiento y generación de código heredados del modelo base Gemma 4, aunque no hay documentación específica del ajuste sobre estas capacidades.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible, aunque el modelo base `-it` de Gemma 4 lo suele incluir.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (modo de pensamiento, audio, etc.): no documentadas.

## Casos de uso

- Asistentes conversacionales multimodales en inglés: el modelo puede gestionar diálogos multi-turno con entrada de imágenes y texto, aprovechando el pipeline `image-text-to-text` para responder preguntas sobre capturas, fotografías o diagramas.
- Descripción y análisis de imágenes en flujos de accesibilidad: generación de texto alternativo o descripciones detalladas de contenido visual para aplicaciones de lectura de pantalla.
- Atención al cliente con soporte visual: gestión de consultas donde el usuario adjunta una imagen (por ejemplo, una captura de error o un producto) y el modelo responde en inglés con contexto conversacional.
- Prototipado de aplicaciones de visión por computador asistida por lenguaje: integración en demos o pruebas de concepto donde se necesita razonamiento sobre imágenes sin entrenar un modelo propio.
- Extracción de información de documentos escaneados o capturas: el modelo puede leer texto en imágenes y responder preguntas sobre su contenido, útil en pipelines de procesamiento documental en inglés.
- Evaluación y experimentación con ajustes finos de Gemma 4: al estar publicado con licencia Apache 2.0 y pesos en safetensors, sirve como base para investigar técnicas de fine-tuning con Unsloth/TRL o para comparar el efecto del ajuste frente al modelo original.
- Despliegue en endpoints compatibles con text-generation-inference: el repositorio incluye la etiqueta `endpoints_compatible`, lo que facilita su uso en infraestructuras de inferencia gestionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en 16 bits y ~25,8 mil millones de parámetros, se requieren aproximadamente 52 GB de VRAM solo para los pesos (el tamaño del repositorio es de 51,6 GB), más overhead de activaciones y KV-cache.
- GPU recomendadas: para inferencia en 16 bits se necesitan GPUs con 80 GB de VRAM (A100 80GB, H100 80GB) o configuraciones multi-GPU. En GPUs consumer (RTX 4090 con 24 GB) no cabe en 16 bits; sería necesario cuantizar a 4 bits (aproximadamente 13-15 GB), opción no documentada en el repositorio.
- Cabe en consumer GPU: no en precisión 16 bits; potencialmente en RTX 4090 o similar solo tras cuantización a 4 bits, no verificada.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`). No se documenta compatibilidad con vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4 mil millones de parámetros activos, el coste computacional por token es inferior al de un modelo denso de 26 mil millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cody-li/gemma4-26b-atc-finetune-32-64-v4-merged-16bit | ~25,8B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste fino multimodal en inglés |
| unsloth/gemma-4-26B-A4B-it | ~25,8B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | Hugging Face | Modelo base del ajuste, multimodal |
| Gemma 4 (familia original de Google) | variable según variante | no disponible | Apache 2.0 (según repositorio) | Hugging Face / Google | Familia base; detalles de la variante 26B-A4B no disponibles en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre el ajuste y el modelo base, ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Gemma 4, hereda los sesgos del modelo base y de los datos de ajuste, que no se describen.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no hay evaluación publicada del ajuste que lo cuantifique.
- Limitaciones de contexto o idioma: el repositorio declara únicamente inglés (`en`); no se documenta la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/gemma-4-26B-A4B-it` y de Gemma 4 de Google, ya que la licencia del ajuste no exime de cumplir las del modelo original.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin documentación de dataset, hiperparámetros ni evaluación; el nombre del ajuste ("atc-finetune-32-64-v4") no está explicado. No se recomienda su uso en producción sin validación previa.
- El tamaño del repositorio (51,6 GB) y la ausencia de versiones cuantizadas publicadas complican el despliegue en infraestructura limitada.
- No se documenta compatibilidad con motores de inferencia populares más allá de transformers y text-generation-inference.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cody-li/gemma4-26b-atc-finetune-32-64-v4-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
