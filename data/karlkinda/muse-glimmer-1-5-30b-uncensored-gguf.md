# KarlKinda/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una conversión a formato GGUF (cuantización Q8_0) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, a su vez derivado mediante ablación direccional de meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario KarlKinda en Hugging Face y está pensado para su ejecución con llama.cpp, incluyendo un proyector de visión opcional para entrada de imagen y vídeo.

El modelo tiene 27.854.794.240 parámetros en los pesos completos (etiquetado comercialmente como 30B) y se distribuye bajo licencia Apache 2.0. Su principal rasgo diferencial es el proceso de "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones), que busca reducir las negativas del modelo a peticiones sensibles. La conversión Q8_0 ocupa 31,7 GB en el repositorio y permite ejecución local en GPUs de gama alta o en configuraciones con memoria unificada.

Es relevante ahora porque combina tres tendencias: modelos multimodales de tamaño medio-grande, versiones "uncensored" para investigación sobre alineamiento y seguridad, y cuantizaciones GGUF listas para desplegar con llama.cpp sin infraestructura de servidor propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Muse-Glimmer, multimodal image-text-to-text; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | 27.854.794.240 (~27,9B; etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso con llama.cpp emplea `-c 32768` (32K) |
| Tipos de cuantizacion | Q8_0 (texto y proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text, con un proyector de visión separado (`mmproj-...-Q8_0.gguf`) que se carga junto al modelo de texto mediante la opción `--mmproj` de llama.cpp. El pipeline declarado en el Hub es `image-text-to-text`, lo que confirma soporte de entrada de imagen (y, según la model card, también vídeo).

El proceso de entrenamiento del modelo original no está documentado en la información proporcionada. Lo que sí se especifica es la técnica de modificación: una ablación direccional (abliteration) aplicada sobre meta-models/Muse-Glimmer-1.5-30B para producir la variante "Uncensored". Esta técnica identifica la dirección en el espacio de activaciones asociada al comportamiento de rechazo y la elimina o atenúa, reduciendo la tasa de negativas del modelo. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp en cuantización Q8_0.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en el Hub).
- Entrada multimodal de imagen y vídeo mediante el proyector de visión opcional.
- Razonamiento y generación de texto general (capacidades heredadas del modelo base, sin detalle publicado).
- Ejecución local con llama.cpp y compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Comportamiento "uncensored": menor tasa de rechazo ante peticiones sensibles gracias a la ablación direccional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la ablación direccional sobre la tasa de rechazo comparando con el modelo base sin modificar, en entornos controlados de laboratorio.
- Procesamiento local de documentos con imágenes: con el proyector `mmproj`, se pueden analizar capturas, diagramas o páginas escaneadas en un flujo offline con llama-server.
- Análisis de vídeo en pipelines de investigación: la entrada de vídeo permite extraer descripciones o resúmenes de clips en entornos sin conexión a APIs externas.
- Generación de texto creativo sin filtros editoriales: útil para escritura de ficción o guiones donde las restricciones de contenido del modelo base resultan limitantes, siempre con revisión humana.
- Asistente conversacional local en estación de trabajo: con 32K de contexto y Q8_0, se puede desplegar un chatbot de uso personal con llama-server en una GPU de 24-48 GB o en un Mac con memoria unificada amplia.
- Evaluación comparativa de cuantizaciones: la versión Q8_0 sirve como referencia de calidad casi sin pérdida para comparar con cuantizaciones menores (Q4, Q5) en estudios de degradación.
- Prototipado de aplicaciones multimodales con endpoints compatibles: la etiqueta `endpoints_compatible` facilita integrarlo en servidores compatibles con la API de OpenAI para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 30-32 GB para los pesos del modelo de texto, más 1-2 GB adicionales si se carga el proyector de visión.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB), RTX 6000 Ada; en consumer, dos RTX 4090 (24 GB cada una) en configuración multi-GPU o una RTX 5090 (32 GB) al límite.
- Cabe en consumer GPU: sí, en GPUs de 32 GB o mediante reparto entre dos GPUs de 24 GB; no cabe en una RTX 4090 individual a Q8_0 (habría que usar cuantizaciones menores no incluidas en este repo).
- Mac con memoria unificada: viable en equipos con 48 GB o más (M2/M3/M4 Max o Ultra).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y cualquier frontend compatible con GGUF (Ollama, LM Studio, KoboldCpp) si se importa el archivo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | ~27,9B | no disponible (ejemplo a 32K) | Apache 2.0 | GGUF Q8_0 | Variante abliterada, multimodal con mmproj |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~27,9B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar del que deriva este repo |
| meta-models/Muse-Glimmer-1.5-30B | ~27,9B | no disponible | no disponible | no disponible | Modelo original antes de la ablación |
| Otras variantes GGUF de modelos 30B abliterados | ~30B | variable | variable | GGUF | No se dispone de datos concretos en la información proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- La ablación direccional puede degradar capacidades generales del modelo (razonamiento, coherencia, seguimiento de instrucciones) además de reducir los rechazos; no hay benchmarks publicados que cuantifiquen este efecto.
- Riesgo de alucinación no evaluado: no se han publicado métricas de fidelidad ni de tasas de alucinación.
- El modelo puede generar contenido sensible, ofensivo o inapropiado con mayor facilidad que el base; el despliegue en producción requiere filtros externos y políticas de uso claras.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Longitud de contexto real no confirmada: el ejemplo usa 32K, pero no se especifica el máximo entrenado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en entornos regulados.
- El repositorio solo incluye Q8_0; para GPUs consumer de 24 GB hará falta generar cuantizaciones menores (no incluidas).
- El proyector de visión es opcional y debe cargarse explícitamente con `--mmproj`; sin él, el modelo funciona solo con texto.
- Fecha de creación del repositorio en el Hub: 2026-12-18; verificar la vigencia y posibles actualizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KarlKinda/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original antes de la ablación: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- llama.cpp (herramienta de conversión y ejecución): https://github.com/ggerganov/llama.cpp
