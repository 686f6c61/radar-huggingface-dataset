# ggufvault/caption_grounding_2B-i1-GGUF

## Resumen

`ggufvault/caption_grounding_2B-i1-GGUF` es una cuantización GGUF en formato `IQ4_XS` del modelo `ostris/caption_grounding_2B`, publicada por el usuario ggufvault. El modelo base es un modelo multimodal de imagen y texto orientado a la generación de descripciones (captioning) y el anclaje de objetos (grounding), derivado de la arquitectura `Qwen3_5ForConditionalGeneration` (linaje Qwen/Qwen3.5-2B). Esta variante concreta está pensada para ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El repositorio contiene pesos cuantizados con la técnica `IQ4_XS` (cuantización no lineal compacta con protección de tensores de salida y embeddings en `Q8_0`), calibrados con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, razonamiento matemático y código). El tamaño del repositorio es de 1,4 GB y el número de parámetros de los pesos completos registrados en los metadatos del Hub es de 1.942.653.248 (la model card indica 2,27B, probablemente contando componentes adicionales del modelo multimodal).

Es relevante porque permite desplegar un modelo multimodal de ~2B parámetros para captioning y grounding en hardware de consumo, con soporte de plantilla ChatML y tool calling, y licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 1.942.653.248 segun metadatos del Hub; la model card indica 2,27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF, iMatrix); la model card remite a Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo ggufvault/caption_grounding_2B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con plantilla Jinja2 ChatML embebida en `tokenizer.chat_template`) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de tipo imagen-texto con linaje Qwen/Qwen3.5-2B. La plantilla de chat Jinja2 embebida incluye marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de vídeo (`<|video_pad|>`), lo que confirma soporte de entradas visuales además de texto. La plantilla usa formato ChatML con etiquetas think listas para modo razonamiento.

Esta variante no es un modelo entrenado desde cero, sino una cuantización del modelo base `ostris/caption_grounding_2B`. El proceso de cuantización emplea `IQ4_XS` con protección de tensores de salida y embeddings en `Q8_0`, calibrado con el corpus `bartowski_v6` (mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en formato conversacional con plantilla ChatML.
- Captioning de imágenes: generación de descripciones textuales a partir de entradas visuales.
- Grounding de objetos: localización y anclaje de objetos mencionados en texto sobre imágenes (etiquetas `grounding` y `object-detection`).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con parámetros JSON.
- Modo razonamiento (etiquetas think) compatible con la plantilla Qwen.
- Procesamiento de entradas de imagen y vídeo segun la plantilla Jinja2 embebida.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Etiquetado automático de datasets de imágenes: el modelo puede generar descripciones y anclajes de objetos para construir datasets de visión por computador a bajo coste, ejecutándose en local con llama.cpp u Ollama.
- Accesibilidad: generación automática de descripciones de imágenes para lectores de pantalla en aplicaciones de escritorio, aprovechando el tamaño reducido (~2B) para ejecución en CPU o GPU de consumo.
- Moderación y análisis de contenido visual: anclaje de objetos detectados en imágenes para pipelines de revisión de contenido, con salida estructurada que puede integrarse en sistemas de alertas.
- Asistentes conversacionales con contexto visual: integración en chats multi-turno que reciben imágenes del usuario y responden con descripciones o localizaciones, gracias a la plantilla ChatML y al soporte de tool calling.
- Automatización de inventario y comercio electrónico: generación de descripciones de producto y localización de artículos en fotografías para catálogos, ejecutándose en servidores modestos.
- Pipelines de agentes con visión: el soporte de `<tool_call>` permite encadenar el modelo con herramientas externas (búsqueda, bases de datos) en flujos multi-paso que requieren interpretar imágenes.
- Prototipado en estaciones de trabajo sin GPU dedicada: la cuantización IQ4_XS de 1,4 GB permite pruebas rápidas en LM Studio, Jan u Open WebUI en portátiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB con la cuantización IQ4_XS de 1,4 GB, más overhead de contexto y del codificador visual (no cuantificado en detalle en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/caption_grounding_2B-i1-GGUF | ~1,94B (metadatos) / 2,27B (card) | no disponible | apache-2.0 | GGUF (IQ4_XS) | Cuantización de ostris/caption_grounding_2B, multimodal captioning/grounding |
| ostris/caption_grounding_2B | 2,27B | no disponible | apache-2.0 | safetensors (transformers) | Modelo base original, sin cuantizar |
| ggufvault/caption_grounding_2B-GGUF | 2,27B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante con cuantizaciones K-quants estáticas del mismo modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-2B, es previsible que herede sesgos del dataset de entrenamiento original, pero no se documentan.
- Riesgo de alucinación: no cuantificado; los modelos de captioning y grounding de ~2B pueden generar descripciones o localizaciones inexactas, especialmente en escenas complejas o con objetos poco representados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; la plantilla ChatML sugiere soporte multilingüe pero no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `ostris/caption_grounding_2B` y de su linaje Qwen3.5-2B.
- Caveats para producción: la cuantización IQ4_XS puede degradar ligeramente la precisión respecto a los pesos originales; el pipeline declarado es `text-generation` aunque el modelo es multimodal, por lo que la integración con frameworks de visión puede requerir configuración adicional. El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria. La fecha de creación indicada (2026-12-20) es futura respecto a la información habitual, lo que conviene contrastar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/caption_grounding_2B-i1-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Variante K-quants: https://huggingface.co/ggufvault/caption_grounding_2B-GGUF
- Linaje Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
