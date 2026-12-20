# karwin7664/Muse-Glimmer-1.5-30B-FITQ-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-5.5bpw es un checkpoint cuantizado del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario karwin7664. Se trata de una conversión automática al formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización portable a nivel de hardware que empaqueta los pesos en un fichero `.fitq` con un presupuesto efectivo de 5,50 bits por peso (bpw) y un tamaño total de 21,95 GB.

El objetivo declarado del checkpoint es caber en una GPU de consumo de 24 GiB de VRAM (referencia: NVIDIA GeForce RTX 3090, arquitectura `sm_86`) manteniendo una ventana de contexto de 32k y KV cache en `q8`. El pipeline declarado es `image-text-to-text`, por lo que el modelo base es multimodal (procesa imagen y texto), aunque la model card no detalla la arquitectura interna ni la composición del entrenamiento.

La relevancia de esta ficha radica en que documenta una técnica de cuantización poco habitual (trellis quantization con portabilidad entre backends CUDA y Metal) aplicada a un modelo de 30B de parámetros y naturaleza multimodal, con licencia Apache 2.0 heredada del modelo base. No obstante, el repositorio no incluye datos de benchmarks, idiomas soportados ni detalles de arquitectura, y presenta cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k (contexto objetivo de la cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization, 5,50 bpw efectivos; KV cache en `q8` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`), hardware-neutral; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Muse-Glimmer-1.5-30B: solo indica que el pipeline es `image-text-to-text` y que tiene 30B de parámetros, lo que sugiere un transformer multimodal con codificador de visión, pero no se confirma el tipo de atención, la composición del dataset ni si hubo RLHF o DPO. Tampoco se especifica el número de tokens de entrenamiento.

La innovación técnica destacable está en la cuantización: FITQ 1.0 (Fewest-Instruction Trellis Quantization) es un formato determinista y hardware-neutral según la especificación enlazada (Morrowmake/fitq, FORMAT.md, Apache 2.0). El mismo fichero `.fitq` se ejecuta sin reconversión en CUDA `sm_70+`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120` y Apple Metal; solo el presupuesto de VRAM (24 GiB), el contexto (32k) y el dtype de KV (`q8`) determinan la asignación de cuantización. La conversión se realizó en EPYC2 (3× Tesla V100 `sm_70`) con el fork público `wjsghk7664/fitq-Volta`, derivado de Morrowmake/fitq, y se verificó con `fitq verify PASS` (SHA-256 `bd3b05516a25fb17eee2ce6f...`).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Procesamiento conjunto de imagen y texto (`image-text-to-text`), es decir, entrada multimodal con salida textual.
- Contexto de hasta 32k tokens según el objetivo de cuantización.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de audio ni de generación de imágenes.
- Capacidades multilingües: no disponibles (no se listan idiomas).

## Casos de uso

- Descripción y etiquetado de imágenes a escala: el modelo puede recibir una imagen y generar descripciones o metadatos textuales, aprovechando el pipeline image-text-to-text y el contexto de 32k para procesar lotes de descripciones en una misma sesión.
- Asistente visual en estación de trabajo local: al caber en 24 GiB de VRAM, se puede desplegar en una RTX 3090 para consultas sobre capturas de pantalla, diagramas o documentos escaneados sin depender de la nube.
- Moderación de contenido multimodal: clasificación y resumen de publicaciones con imagen y texto combinados, usando el contexto de 32k para incluir hilos de conversación completos junto a las imágenes adjuntas.
- Accesibilidad: generación de descripciones alternativas (alt text) para imágenes en catálogos o CMS, con un modelo de 30B que ofrece mayor calidad que modelos pequeños en tareas de comprensión visual.
- Prototipado de asistentes conversacionales con entrada visual: integración en aplicaciones de chat que reciben imágenes del usuario y mantienen historial largo, gracias a la ventana de 32k y al KV cache en `q8` que reduce el consumo de memoria.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para evaluar la pérdida de calidad de FITQ 1.0 a 5,50 bpw frente al modelo base en tareas de visión-lenguaje, dado que el formato es determinista y verificable por SHA-256.
- Despliegue portable entre backends: al ser hardware-neutral, el mismo fichero puede moverse entre una RTX 3090 (`sm_86`), una A100 (`sm_80`) o un Mac con Metal sin reconvertir, útil en equipos heterogéneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB para el presupuesto objetivo declarado, con KV cache en `q8` y contexto de 32k.
- GPU de referencia: NVIDIA GeForce RTX 3090 (24 GB, `sm_86`).
- Compatibilidad declarada: CUDA `sm_70+`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120` y Apple Metal; por tanto, cabe en A100, H100, RTX 40 y RTX 50 con presupuesto equivalente.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB y en tarjetas de 24 GB o más (RTX 4090, RTX 5090).
- Opciones de despliegue: el formato `.fitq` requiere la librería `fitq` (Morrowmake/fitq o el fork `wjsghk7664/fitq-Volta`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-5.5bpw | 30B | 32k | FITQ 1.0, 5,50 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | Sin cuantizar | Apache 2.0 | Hugging Face (meta-models) |
| Alternativas de 30B multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada; la única comparación posible es con el propio modelo base sin cuantizar, del que tampoco se detallan contexto ni benchmarks.

## Limitaciones y advertencias

- No hay benchmarks publicados que cuantifiquen la pérdida de calidad de la cuantización a 5,50 bpw frente al modelo base.
- No se documentan sesgos conocidos ni evaluación de seguridad del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y debe verificarse que el modelo base cumpla efectivamente dicha licencia.
- El formato `.fitq` es propietario y requiere la librería `fitq`; no hay soporte confirmado en los runners estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita la integración en producción.
- El repositorio presenta cero descargas y cero likes, y fue creado y actualizado el mismo día (2026-12-20), por lo que no hay evidencia de uso comunitario ni validación independiente.
- La model card mezcla inglés y coreano y no detalla la arquitectura, los datos de entrenamiento ni el procedimiento de evaluación de calidad.
- El contexto de 32k es el objetivo de la cuantización; no se confirma si el modelo base soporta ventanas mayores.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-5.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
