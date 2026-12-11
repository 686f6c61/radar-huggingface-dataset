# cbrigance/Qwen3.8-27b-heretic

## Resumen

Qwen3.8-27b-heretic es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B, publicado por el usuario cbrigance en Hugging Face. Se trata de una variante "abliterated" (también etiquetada como "heretic"), una técnica de modificación de pesos que elimina o atenúa los mecanismos de rechazo del modelo original, de modo que el modelo responde a peticiones que el modelo base declinaría. El repositorio está marcado como `not-for-all-audiences` y su acceso es restringido (gated), requiriendo aceptar condiciones en Hugging Face.

El modelo conserva la arquitectura y el tamaño del base: 27.356.728.560 parámetros (unos 27,36 mil millones) en precisión bf16, con un repositorio de 54,7 GB. La pipeline declarada es `image-text-to-text`, lo que indica que mantiene capacidades de visión-lenguaje (multimodal), y la etiqueta `qwen3_5` sugiere que el base pertenece a la familia Qwen3.5. La licencia declarada es Apache 2.0, heredada del modelo original.

Es relevante ahora porque ejemplifica una práctica creciente en la comunidad open source: la publicación de variantes "sin censura" de modelos grandes con capacidades multimodales, orientadas a investigación sobre alineamiento, seguridad y comportamiento de modelos. No obstante, su adopción en producción requiere cautela por la ausencia de benchmarks publicados, el número muy bajo de descargas (5) y el carácter restringido del acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun etiqueta `qwen3_5`); detalles exactos no disponibles |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text (multimodal vision-lenguaje) |
| Precisión de pesos | bf16 |
| Modelo base | Qwen/Qwen3.8-27B |
| Acceso | restringido (gated) |
| Tamano del repo | 54,7 GB |
| Descargas / likes | 5 / 0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio: `qwen3_5` (familia Qwen3.5), `image-text-to-text` (modelo multimodal que acepta imagen y texto como entrada) y `transformers` como libreria. El recuento real de parametros en safetensors confirma ~27,36 B en bf16. No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea atención lineal u otras innovaciones.

Respecto al entrenamiento, el modelo es un finetune del base Qwen/Qwen3.8-27B mediante una tecnica de "abliteration" (etiquetas `abliterated` y `heretic`). Esta tecnica consiste tipicamente en identificar las direcciones de activacion asociadas al rechazo y proyectarlas fuera de los pesos, reduciendo la tendencia del modelo a declinar peticiones. No se proporcionan datos sobre el dataset de ajuste, el numero de tokens utilizados, ni si hubo RLHF, DPO u otra etapa de alineamiento posterior. Tampoco se documenta el proceso exacto de abliteracion aplicado.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Procesamiento multimodal imagen-texto: acepta imagenes junto con texto (pipeline `image-text-to-text`).
- Respuestas a peticiones que el modelo base rechazaria, por efecto de la abliteracion (comportamiento "heretic").
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue mediante la infraestructura de Hugging Face.
- Capacidades de razonamiento y codigo heredadas del base Qwen3.8-27B: no documentadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteracion afecta a la tasa de rechazo y a la calidad de las respuestas, comparandolo con el base Qwen3.8-27B en experimentos controlados.
- Analisis de robustez de filtros de contenido: util para evaluar si los sistemas de moderacion externos detectan respuestas de un modelo abliterated, midiendo la eficacia de capas de seguridad independientes del modelo.
- Evaluacion de modelos multimodales en entornos de laboratorio: al conservar la pipeline image-text-to-text, sirve para probar tareas de descripcion de imagenes o VQA en condiciones donde el base rechazaria ciertas entradas.
- Red teaming interno: equipos de seguridad pueden emplearlo para generar casos adversarios y probar defensas en pipelines de produccion antes de desplegar modelos alineados.
- Experimentacion academica con modelos de ~27 B en bf16: su tamano permite ejecutarlo en una sola GPU de 80 GB (A100/H100) para estudios de interpretabilidad y mecanistica.
- Pruebas de despliegue con endpoints compatibles: dado el tag `endpoints_compatible`, se puede usar para validar integraciones con la infraestructura de inferencia de Hugging Face en fases de prototipado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,36 B x 2 bytes), mas overhead de activaciones y KV cache; en la practica requiere GPUs de 80 GB.
- GPU recomendadas en bf16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2 x RTX 4090 de 24 GB con sharding).
- Cabe en consumer GPU: no en bf16 con una sola tarjeta; seria necesario cuantizar (GGUF/AWQ/GPTQ), aunque no se documentan cuantizaciones oficiales en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles de Hugging Face; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| cbrigance/Qwen3.8-27b-heretic | ~27,36 B | no disponible | imagen-texto | apache-2.0 | restringido (gated) |
| Qwen/Qwen3.8-27B (base) | ~27,36 B | no disponible | imagen-texto | apache-2.0 | segun el autor original |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | texto/multimodal | variable | variable |

La comparacion con alternativas de la misma categoria (modelos abliterated de ~27 B) no puede completarse con los datos disponibles; se indica "no disponible" para contexto y rendimiento comparado.

## Limitaciones y advertencias

- La abliteracion elimina o reduce los rechazos del modelo base, lo que incrementa el riesgo de generar contenido danino, ofensivo o inseguro; el repositorio esta marcado como `not-for-all-audiences`.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la falta de benchmarks publicados.
- Solo se declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su integracion en pipelines.
- Licencia Apache 2.0 declarada, pero el uso comercial de una variante abliterated conlleva riesgos reputacionales y de cumplimiento que deben evaluarse con asesoria legal.
- Numero muy bajo de descargas (5) y ausencia de validacion comunitaria: no hay evidencia de calidad ni de estabilidad en produccion.
- No se documentan cuantizaciones oficiales, lo que dificulta el despliegue en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cbrigance/Qwen3.8-27b-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2406.11717
