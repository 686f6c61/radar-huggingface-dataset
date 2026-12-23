# billytesterman/d1-3B-dcide-ONNX

## Resumen

d1-3B-dcide-ONNX es una exportación a ONNX del modelo LiquidAI/d1-3B (revisión `05b80faf55536582ad5ffb2da7456f6a653acf71`), un modelo de decisión construido sobre LFM2.5-VL-3B y publicado por el usuario billytesterman. No es un modelo generativo al uso: responde preguntas tipadas (`noul` sí/no, `choice`, `score`) sobre texto, JSON e imágenes en un único forward pass, sin generar tokens. La respuesta se obtiene mediante un softmax sobre los tokens de opción en la posición de respuesta.

La relevancia de esta ficha radica en que permite ejecutar el modelo en CPU, CUDA y WebGPU a través de la herramienta dcide (`dcide --model d1-3B`), con grafos cuantizados a 4 y 8 bits y un encoder de visión SigLIP2 en 8 bits. El repo ocupa 10,7 GB y la arquitectura subyacente es LFM2-VL (transformer híbrido con atención y convoluciones cortas), orientada a tareas de clasificación y decisión de baja latencia en lugar de generación libre de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2.5-VL-3B (transformer híbrido con atención y convoluciones cortas, según el runner `hybrid.py` de d1-3B); encoder de visión SigLIP2 |
| Parámetros totales | 3B (según el nombre del modelo base d1-3B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q4 (MLP gate/up en 4 bits) y q8 (resto de MatMul, LM head sin atar y embeddings en 8 bits), con MatMulNBits / GatherBlockQuantized y bloque 32; decoder_q4f16 con activaciones float16 para CUDA |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other", con umbral de uso comercial) |
| Formato de pesos | ONNX (decoder_q4.onnx + _data, decoder_q4f16.onnx + _data, vision_encoder_q8.onnx + _data) |

## Arquitectura y entrenamiento

El modelo base d1-3B es un modelo de decisión derivado de LFM2.5-VL-3B. Su arquitectura combina atención con convoluciones cortas (el runner de referencia `hybrid.py` gestiona posiciones y convoluciones cortas por rama del árbol de decisión). El grafo ONNX exportado mantiene esa lógica: el decoder recibe `input_ids`, `attention_mask`, `question_ids`, `image_features` y `slot_positions`, y devuelve `logits` de forma `[S, 128000]` para las posiciones de respuesta. Las posiciones se calculan dentro del grafo y se pueden empaquetar varias preguntas tras un mismo estado en un solo pase, cada una leída como una rama independiente del árbol.

El encoder de visión es SigLIP2 más el proyector, cuantizado a 8 bits a partir de la conversión de onnx-community (`onnx-community/d1-3B-ONNX`). Procesa una tesela de imagen por llamada (`pixel_values [1, P, 768]`, `pixel_attention_mask [1, P]`, `spatial_shapes [1, 2]`), con teselado idéntico al de `Lfm2VlImageProcessor` de transformers. No se ha reentrenado ningún peso: la exportación solo cambia el grafo del decoder, cuantiza y añade claves `d1_` a `config.json`. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Respuesta a preguntas tipadas sobre texto, JSON e imágenes: sí/no (`noul`), elección entre opciones (`choice`) y puntuación (`score`).
- Decisión en un único forward pass sin generación de tokens: el resultado es un softmax sobre los tokens de opción en la posición de respuesta.
- Empaquetado de varias preguntas tras un mismo estado en un solo pase, cada una con sus propias posiciones y convoluciones cortas.
- Procesamiento de imágenes mediante SigLIP2 con teselado (imagen completa, varias teselas y miniatura).
- Preguntas con hasta 30 opciones en JSON (caso de paridad verificado).
- No dispone de generación libre de texto, tool calling, modo thinking ni capacidades de audio según la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación de texto en producción: el modelo evalúa una pregunta `choice` o `noul` sobre un texto de entrada y devuelve la distribución de probabilidad sobre las opciones en un solo pase, lo que permite umbralizar decisiones sin coste de decodificación.
- Validación de JSON estructurado: con hasta 30 opciones verificadas en paridad, se puede usar para elegir la etiqueta o acción correcta sobre un payload JSON en pipelines de enrutamiento.
- Moderación y filtrado de imágenes: el encoder SigLIP2 con teselado permite responder preguntas sí/no sobre imágenes completas o divididas en teselas, adecuado para cribado previo de contenido.
- Enrutamiento de agentes: al responder `choice` sobre un conjunto de herramientas o intenciones, puede actuar como clasificador de siguiente acción en un sistema multi-agente, con latencia de un forward pass.
- Puntuación de relevancia: la salida `score` permite ordenar candidatos (documentos, respuestas, productos) sin generar texto, integrándose en un reranker ligero.
- Despliegue en navegador o edge: los grafos ONNX con backend WebGPU y CPU de dcide permiten ejecutar el modelo en entornos sin GPU dedicada, por ejemplo en una extensión de navegador o en un portátil.
- Evaluación de calidad en CI: el modo `choice`/`score` sobre JSON permite comprobar automáticamente si una salida cumple criterios definidos, como paso de verificación en pipelines de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una tabla de paridad entre el `system_one` de d1-3B en PyTorch float32 y los grafos q4 exportados:

| Caso | Diferencia máxima de probabilidad | Respuestas cambiadas |
|---|---|---|
| Texto y JSON (6 preguntas) | 0,005 | 0 |
| Imagen completa (2) | 0,003 | 0 |
| Imagen en teselas (1) | 0,089 | 0 |

Antes de la exportación, las log-probabilidades del módulo exportado coincidían con el runner de árbol de d1-3B con un error de 6e-6.

## Requisitos de hardware

- VRAM estimada para inferencia: decoder_q4 ocupa 2,6 GB y decoder_q4f16 2,0 GB; el encoder de visión q8 ocupa 0,5 GB. El total en disco del repo es de 10,7 GB.
- GPU recomendadas: no se especifican modelos concretos; el grafo decoder_q4f16 está pensado para CUDA y decoder_q4 para CPU y WebGPU.
- Cabe en GPU de consumo: sí, con los grafos q4 (2,6 GB) y q4f16 (2,0 GB) más el encoder (0,5 GB), el conjunto es inferior a 4 GB de pesos, por lo que cabe en GPUs de consumo con 6-8 GB de VRAM.
- Opciones de despliegue: dcide (`dcide --model d1-3B`) con backends CPU, CUDA y WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-3B-dcide-ONNX | 3B | no disponible | Decisión tipada sobre texto, JSON e imagen | LFM Open License v1.0 | ONNX en Hugging Face, runner dcide |
| LiquidAI/d1-3B | 3B | no disponible | Decisión tipada sobre texto, JSON e imagen | LFM Open License v1.0 | Pesos originales en Hugging Face |
| LiquidAI/d1-2B-ONNX | 2B | no disponible | Decisión tipada, layout de referencia para esta exportación | LFM Open License v1.0 | ONNX en Hugging Face |
| onnx-community/d1-3B-ONNX | 3B | no disponible | Conversión ONNX del mismo modelo base | LFM Open License v1.0 | ONNX en Hugging Face |

La diferencia principal de esta ficha frente a las alternativas es el grafo de decoder propio con cuantización q4/q8 y el empaquetado de preguntas múltiples en un solo pase; el encoder de visión procede de onnx-community/d1-3B-ONNX.

## Limitaciones y advertencias

- El modelo no genera texto: solo produce distribuciones sobre tokens de opción en posiciones de respuesta. No sirve para tareas generativas.
- La paridad con el modelo original empeora en imágenes teseladas (diferencia máxima de 0,089 frente a 0,005 en texto y JSON), aunque no cambió ninguna respuesta en los casos de prueba.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las decisiones softmax pueden ser erróneas si las opciones no cubren la respuesta correcta.
- Limitaciones de contexto e idioma: no disponible.
- La licencia LFM Open License v1.0 incluye un umbral de uso comercial que debe revisarse antes de producción; el repositorio es una obra derivada y no está afiliado a Liquid AI.
- El repo pesa 10,7 GB aunque los grafos activos suman menos de 4 GB; conviene descargar solo los ficheros necesarios.
- Solo 47 descargas y 0 likes en el momento de la consulta: es una exportación reciente con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/billytesterman/d1-3B-dcide-ONNX
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Referencia de layout ONNX: https://huggingface.co/LiquidAI/d1-2B-ONNX
- Conversión ONNX del encoder de visión: https://huggingface.co/onnx-community/d1-3B-ONNX
- Runner dcide: https://github.com/xen0bit/dcide
