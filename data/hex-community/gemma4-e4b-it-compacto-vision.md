# hex-community/gemma4-e4b-it-compacto-vision

## Resumen

Gemma 4 E4B it Compacto Vision es una conversión del modelo Google DeepMind Gemma 4 E4B it al formato HNF v10, un contenedor optimizado para el motor de inferencia local Héctor (C++/CUDA). El modelo mantiene la capacidad de entrada mixta texto-imagen con salida de texto, y está pensado para ejecutarse en GPUs de consumo con 12 GB de VRAM. La conversión elimina la torre de audio y cuantiza los pesos de texto en HQ44/HQ8 mientras mantiene la torre de visión en FP16.

El paquete ocupa 5,47 GB (5,5 GB en el repositorio) e incluye tokenizer, plantilla de chat y marcas de chat embebidas en el propio archivo. Según el autor, en una RTX 4070 Ti (12 GB) alcanza aproximadamente 90 tokens por segundo. La licencia es Apache 2.0, heredada de Gemma 4.

Esta ficha se basa en la información pública disponible del repositorio; no hay datos de benchmarks ni de idiomas publicados por el autor de la conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), derivada de Gemma 4 E4B it; no se detalla la arquitectura interna en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible (el runtime acepta `--ctx auto`, pero no se especifica el máximo) |
| Tipos de cuantización | HQ44 (MLP y tabla de embeddings por capa, `mlp.down` calibrado por columna), HQ8 (atención, embedding y resto de matrices), FP16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor propietario del motor Héctor); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión de `google/gemma-4-E4B-it` de Google DeepMind, no un entrenamiento nuevo. La conversión renombra y reempaqueta los tensores en el contenedor HNF v10, cuantiza los pesos de texto en HQ44 y HQ8, mantiene la torre de visión en FP16 y descarta la torre de audio. El tokenizer, la plantilla de chat y las marcas de chat se almacenan dentro del archivo.

La conversión se realizó el 2026-12-09 a partir del checkpoint upstream vigente e incluye la corrección del tokenizer de Google del 2026-11-03, que elimina 219 tokens defectuosos. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si Gemma 4 E4B it usó RLHF o DPO; esos detalles corresponden a la model card original de Google, no incluida en la información disponible.

## Capacidades

- Generación de texto a partir de entrada de texto e imagen (pipeline `image-text-to-text`).
- Comprensión de imágenes combinada con instrucciones en lenguaje natural.
- Conversación multi-turno mediante plantilla de chat embebida en el archivo.
- Ejecución local en GPU de consumo gracias al formato HNF v10 y al motor Héctor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking, audio ni otras modalidades en la información disponible.

## Casos de uso

- Descripción y etiquetado automático de imágenes en local: el modelo acepta imagen y texto y devuelve texto, lo que permite generar descripciones o metadatos sin enviar datos a la nube, usando 12 GB de VRAM.
- Asistente visual en escritorio: integrado mediante el runtime `helios_runtime`, puede responder preguntas sobre capturas de pantalla o fotos en un flujo conversacional con plantilla de chat incluida.
- Extracción de información de documentos escaneados: al combinar entrada de imagen con instrucciones de texto, es adecuado para tareas de lectura de recibos, formularios o etiquetas en entornos con requisitos de privacidad.
- Prototipado de aplicaciones multimodal en C++/CUDA: al ser un contenedor HNF v10 con tokenizer y marcas de chat embebidas, simplifica la integración en pipelines nativos sin dependencias de Python.
- Evaluación de cuantización HQ44/HQ8 en visión: sirve como referencia para medir el impacto de cuantizar el backbone de texto manteniendo la torre de visión en FP16 en tareas de imagen.
- Despliegue en estaciones de trabajo con RTX 4070 Ti o similar: con ~90 tokens/s en 12 GB, es viable para aplicaciones interactivas de visión y texto en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el reportado por el autor: aproximadamente 90 tokens/s en una RTX 4070 Ti (12 GB).

## Requisitos de hardware

- VRAM estimada: el archivo pesa 5,47 GB; con overhead del runtime y contexto, encaja en GPUs de 12 GB según el autor.
- GPU recomendadas: RTX 4070 Ti (12 GB) verificada por el autor; no se documentan otras.
- Cabe en GPU de consumo: sí, al menos en RTX 4070 Ti (12 GB).
- Opciones de despliegue: exclusivamente el motor Héctor (`Hector-engine-v1.1`, commit `efece74` o posterior) mediante `helios_runtime --model gemma4-e4b-it-compacto-vision.v10.hnf --ctx auto`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~90 tokens/s en RTX 4070 Ti; no se proporcionan datos de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B it Compacto Vision (esta ficha) | no disponible | no disponible | HNF v10 | Apache 2.0 | Hugging Face, requiere motor Héctor |
| google/gemma-4-E4B-it (original) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas; la única diferencia documentada frente al modelo base es el formato (HNF v10), la cuantización HQ44/HQ8 y la eliminación de la torre de audio.

## Limitaciones y advertencias

- No hay soporte de audio: la torre de audio fue eliminada en la conversión.
- Dependencia estricta del motor Héctor: requiere `Hector-engine-v1.1` en commit `efece74` o posterior; conversiones antiguas no cargan en motores actuales.
- Formato propietario HNF v10: no es compatible con ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI).
- Sin datos publicados de benchmarks, idiomas ni evaluación de sesgos; no se puede verificar el impacto de la cuantización HQ44/HQ8 en calidad.
- La licencia Apache 2.0 se hereda de Gemma 4, pero el autor enlaza la página de licencia de Gemma 4 de Google; conviene revisar los términos aplicables antes de uso comercial.
- Riesgo de alucinación y sesgos propios del modelo base: no documentados en esta ficha; se remite a la model card original de Google.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hex-community/gemma4-e4b-it-compacto-vision
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
