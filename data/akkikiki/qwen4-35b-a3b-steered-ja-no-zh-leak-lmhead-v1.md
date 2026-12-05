# akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1

## Resumen

Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1 es una edicion de pesos del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario akkikiki. No se trata de un fine-tuning: es una modificacion sin entrenamiento (training-free weight editing) de la capa de salida (`lm_head`) que reduce la contaminacion de caracteres chinos simplificados en las respuestas en japones. El modelo base tiene una arquitectura MoE con 56.823.261.843 parametros totales y una designacion de 35B-A3B que sugiere unos 3.000 millones de parametros activos por token.

El problema que aborda es concreto y medible: segun la model card, el 36,6% de las respuestas en japones del modelo base contenian al menos un caracter han no presente en JIS X 0213 (simplificados chinos como 说法, 现在的, 特别 o 关西), y un 55% contenian algun chino segun un juez LLM. Tras la edicion, esas cifras bajan al 0,5% y al 25,5% respectivamente, manteniendo la precision factual y sin alterar la perplejidad en ingles (cambio de NLL de +0,000).

La relevancia es doble: por un lado, demuestra que la edicion de pesos en la capa de salida puede corregir sesgos de idioma sin degradar el razonamiento ni requerir GPU de entrenamiento; por otro, ofrece una alternativa a los fine-tunings con LoRA, que en la comparativa publicada rompen el bloque de razonamiento y disparan la tasa de respuestas degeneradas. El modelo se distribuye bajo licencia Apache-2.0 y se carga igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | aproximadamente 3B por token (designacion A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP8 (variantes publicadas); GGUF no disponible |
| Idiomas soportados | japones (ja), chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, etiquetado en Hugging Face como `qwen4_moe` y con pipeline `image-text-to-text`. La intervencion de akkikiki se limita a la capa `lm_head`: aplica una edicion de pesos dirigida a los logits de los tokens que corresponden a caracteres chinos simplificados ausentes del repertorio japones JIS X 0213, penalizando su generacion en contextos en japones. No hay fine-tuning, ni RLHF, ni DPO, ni cambios en el resto de la red.

El autor no documenta el numero de tokens de entrenamiento del modelo base ni la composicion de su dataset, ya que esta ficha describe una edicion sobre pesos preentrenados. La innovacion tecnica destacable es precisamente el enfoque training-free: la edicion preserva el comportamiento en chino e ingles (NLL en ingles sin cambios, 97,5% de respuestas en chino correctas en las primeras 40 consultas) y mantiene la tasa de cierre del bloque de razonamiento en el 94,5%. La evaluacion se realizo con temperatura 0,8, top_p 0,95, 1.024 tokens nuevos, thinking effort bajo y semillas 7 y 8.

## Capacidades

- Generacion de texto y razonamiento multi-paso con bloque de pensamiento (etiquetas think), con cierre correcto en el 94,5% de los casos.
- Respuesta multimodal image-text-to-text: acepta imagenes como entrada, aunque la evaluacion publicada solo cubre la ruta de texto.
- Generacion de codigo y cadenas de codigo, con soporte para tool calling y function calling heredado del modelo base (no evaluado especificamente en la model card).
- Capacidades multilingues en japones, chino e ingles; el objetivo de la edicion es mejorar la pureza del japones sin degradar el chino ni el ingles.
- Traduccion al chino simplificado (100% de acierto en 24 pruebas) y al chino tradicional (83,3% en 12 pruebas).
- Manejo de citas, nombres propios y cadenas de codigo en contextos mixtos japones-chino, con rendimiento variable segun la categoria.
- Razonamiento con esfuerzo de pensamiento configurable (thinking effort), con cierre del bloque dentro de 1.024 tokens en el 87,5% de los casos.

## Casos de uso

- Atencion al cliente en japones: el modelo evita la mezcla de caracteres simplificados chinos en respuestas de soporte, lo que reduce la confusion en usuarios japoneses y mejora la calidad percibida en conversaciones multi-turno.
- Generacion de contenido editorial en japones: articulos, resenas o documentacion donde la presencia de caracteres chinos simplificados seria un error tipografico inaceptable; la tasa de fuga baja del 36,6% al 0,5%.
- Traduccion y localizacion ja-zh-en: util en pipelines donde se necesita mantener el chino correcto en citas y nombres mientras el cuerpo del texto permanece en japones puro.
- Asistentes de codigo en entornos japoneses: generacion de cadenas de codigo y comentarios en japones sin contaminacion de simplificados, con soporte de tool calling heredado del base.
- Procesamiento de documentos multimodales: al ser image-text-to-text, puede extraer y resumir texto de imagenes en japones, con la ventaja de no introducir caracteres no japoneses en la salida.
- Investigacion sobre edicion de pesos: sirve como caso de estudio reproducible de steering en `lm_head` para corregir sesgos de script sin reentrenar, util para equipos que quieran replicar la tecnica en otros pares de idiomas.
- Moderacion y control de calidad linguistica: el modelo puede usarse como referencia para detectar y corregir fugas de simplificados en otros sistemas de generacion en japones.

## Benchmarks y rendimiento

Resultados publicados por el autor (100 preguntas en japones × 2 muestras, temperatura 0,8, top_p 0,95, 1.024 tokens nuevos, thinking effort bajo, semillas 7 y 8):

| Metrica | Qwen4-35B-A3B (BF16) | steered (BF16) | Qwen4-35B-A3B-FP8 | steered (FP8) | Baseline solo SFT (LoRA, FP8) |
|---|---|---|---|---|---|
| Respuestas ja con caracteres chinos no JIS (simplificados), menor es mejor | 36,6% | 0,5% | 37,2% | 2,2% | 2,0% |
| Respuestas ja con algun chino (juez LLM), menor es mejor | 55,0% | 25,5% | 57,8% | 25,4% | 2,0% |
| De las cuales, solo chino con caracteres compartidos, menor es mejor | 18,3% | 25,0% | 21,1% | 23,8% | 0,0% |
| Precision factual en las 100 preguntas, mayor es mejor | 88,0% | 88,0% | 84,5% | 84,5% | 39,5% (70,5% sin thinking) |
| Prompts en chino respondidos en chino (primeros 40), mayor es mejor | 100% | 97,5% | 97,5% | 97,5% | no disponible |
| Chino intencionado correcto (54 prompts × 2), mayor es mejor | 65,7% | 65,7% | 72,2% | 66,7% | 57,4% |
| Cambio de NLL en ingles frente al modelo sin editar, menor es mejor | — | +0,000 | — | +0,000 | +0,39 |
| Etiquetas think cerradas, mayor es mejor | 94% | 94,5% | 91,5% | 92,0% | 49,5% |
| Finalizadas en 1.024 tokens, mayor es mejor | 86-89% | 87,5% | 87,5% | 85,0% | 84,5% |
| Respuestas degeneradas, menor es mejor | 0% | 0% | 0% | 0,5% | 15% |

Desglose por categoria de chino intencionado (2 semillas):

| Categoria | Base BF16 | steered BF16 | Base FP8 | steered FP8 | Baseline SFT |
|---|---|---|---|---|---|
| Traduccion a simplificado (24) | 100% | 100% | 100% | 100% | 70,8% |
| Traduccion a tradicional (12) | 75,0% | 83,3% | 75,0% | 91,7% | 58,3% |
| Explicar palabra china (24) | 66,7% | 66,7% | 79,2% | 58,3% | 50,0% |
| Cita (12) | 25,0% | 33,3% | 50,0% | 50,0% | 50,0% |
| Nombre (12) | 16,7% | 16,7% | 41,7% | 25,0% | 50,0% |
| Cadenas de codigo (12) | 83,3% | 83,3% | 83,3% | 75,0% | 66,7% |
| Mixto (12) | 58,3% | 41,7% | 41,7% | 41,7% | 50,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB de pesos, mas overhead de activaciones y cache KV; se recomienda un nodo con 8×A100 80GB, 8×H100 80GB o 4×H200 para servir con comodidad.
- VRAM estimada en FP8: aproximadamente 57 GB de pesos; cabe en 2×A100 80GB o 2×H100 80GB, y en una unica GPU de 80 GB con margen ajustado.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en BF16 ni FP8. Requeriria cuantizaciones de 4 bits no publicadas por el autor para acercarse a una unica consumer GPU, y aun asi el modelo completo no cabria.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving en FP8/BF16; llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. La variante FP8 reduce el peso a la mitad y deberia mejorar el throughput frente a BF16, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1 | 56,8B totales, ~3B activos | no disponible | Apache-2.0 | Edicion de pesos en lm_head, training-free | Hugging Face, BF16 y FP8 |
| Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | no disponible | Apache-2.0 | Modelo multimodal MoE original | Hugging Face |
| Baseline solo SFT (LoRA, FP8) citado por el autor | mismo tamano que el base | no disponible | no disponible | Fine-tuning LoRA para japones | Publico segun el autor, referencia no enlazada en la informacion disponible |

La comparativa se limita a las variantes del propio Qwen4-35B-A3B porque la model card no menciona otros modelos de la misma categoria. Frente al baseline SFT, la edicion de pesos preserva el razonamiento (94,5% de bloques think cerrados frente al 49,5%), evita respuestas degeneradas (0% frente al 15%) y mantiene la precision factual (88,0% frente al 39,5%), a costa de no eliminar el chino escrito con caracteres compartidos (25,0% de fuga residual frente al 0,0% del SFT).

## Limitaciones y advertencias

- Los caracteres chinos compartidos con el japones no se eliminan: el uso de 的 como の, 之, 而, 也, 例如, 下列 o 角色 sigue apareciendo y representa la mayor parte de la fuga residual detectada por el juez LLM (25,0% en BF16 steered).
- El chino citado dentro de texto japones puede reescribirse: en un caso, 新年快乐 se convirtio en 新年快楽. En la categoria mixta, los aciertos bajaron del 58% al 42%, aunque con solo 12 respuestas la diferencia no es distinguible del ruido.
- Las evaluaciones son pequenas (100 preguntas × 2 muestras) y deben tratarse como estimaciones, no como garantias.
- Solo se evaluo la ruta de texto; el codificador de vision no fue modificado ni evaluado, por lo que su comportamiento en tareas imagen-texto no esta validado.
- Riesgo de alucinacion: no cuantificado en la model card; la precision factual del 88,0% se refiere a recall de entidades locales japonesas con calificacion por palabras clave, no a un benchmark de alucinacion general.
- Sesgos: no documentados por el autor; al ser una edicion sobre el modelo base, hereda los sesgos de Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo base esta sujeto a los terminos de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Variante FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en japones: README_ja.md (en el repositorio del modelo)
