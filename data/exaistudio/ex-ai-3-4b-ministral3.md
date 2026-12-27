# EXAiStudio/EX-AI-3.4B-Ministral3

## Resumen

EX-AI-3.4B-Ministral3 es un ajuste fino en persa del modelo Ministral-3-3B-Instruct-2512-BF16 de Mistral AI, desarrollado por EXAiStudio. El modelo está orientado a conversación en persa coloquial, con respuestas directas, resumen y seguimiento de instrucciones, y se distribuye en formato GGUF cuantizado Q4_K_M para su uso con llama.cpp.

La variante se obtiene fusionando un checkpoint V4 (checkpoint-300) con un LoRA a escala 0.65 y cuantizando el resultado a GGUF Q4_K_M. El repositorio ocupa 3,0 GB e incluye también un proyector de visión experimental en F16, aunque el pipeline declarado es text-generation y el idioma oficial del modelo es únicamente persa (fa).

Es relevante porque demuestra el patrón de adaptación de un modelo base pequeño (3B) a un idioma concreto mediante LoRA y cuantización para despliegue en local, con licencia Apache 2.0 y compatibilidad con endpoints y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral-3-3B-Instruct-2512-BF16) |
| Parametros totales | 3.429.006.336 (3,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea --ctx-size 4096 |
| Tipos de cuantizacion | GGUF Q4_K_M (modelo principal); proyector de vision en F16 |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Mistral AI Ministral-3-3B-Instruct-2512-BF16 en BF16 y se adapta al persa mediante un LoRA fusionado con escala 0.65 sobre el checkpoint-300 de la iteración V4. Posteriormente, el modelo fusionado se cuantiza a GGUF con el método Q4_K_M, lo que explica que el repositorio ocupe 3,0 GB y que el número de parámetros reportado por los metadatos del Hub sea de 3,4B.

La model card no detalla el dataset de entrenamiento (composición, número de tokens ni proporción de persa formal frente a coloquial), ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica específica del ajuste más allá de la fusión LoRA y la cuantización. Existe un proyector de visión experimental en formato F16, pero la model card lo señala como inestable en algunas builds de llama.cpp por un problema de tensor `img_break` ausente.

## Capacidades

- Generación de texto conversacional en persa, con énfasis en registro coloquial.
- Respuestas directas y seguimiento de instrucciones.
- Resumen de textos.
- Conversación multi-turno.
- Conocimiento general dentro de la cobertura del modelo base.
- Capacidades de visión experimentales mediante el archivo mmproj F16, no recomendadas para producción.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Asistente conversacional en persa coloquial: el modelo está construido para mantener diálogos naturales en persa, lo que lo hace adecuado para chatbots de atención en ese idioma, con un manejo directo de turnos según la model card.
- Resumen de documentos en persa: permite condensar noticias, informes o hilos de conversación sin traducción intermedia, aprovechando el ajuste específico al idioma.
- Despliegue local en estaciones de trabajo modestas: al estar en GGUF Q4_K_M y ocupar 3,0 GB en disco, puede ejecutarse con llama.cpp en portátiles con CPU o GPU de gama media, útil para prototipos sin servicio en la nube.
- Integración en pipelines de chat fuera de línea: el formato de uso documentado (`llama-cli` con `--single-turn` y `--ctx-size 4096`) encaja en scripts batch de generación de respuestas a partir de mensajes de usuario.
- Evaluación de adaptación lingüística: sirve como punto de partida para experimentos con LoRA y cuantización sobre modelos Mistral pequeños en idiomas de bajos recursos.
- Base para ajustes adicionales: al ser un modelo Apache 2.0, puede reutilizarse como checkpoint inicial para nuevas fusiones LoRA o ajustes en persa, dado el tamaño contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: el archivo GGUF del modelo principal ocupa alrededor de 3,0 GB en disco, por lo que la inferencia requiere del orden de 3-4 GB de memoria en RAM/VRAM más el espacio de contexto elegido.
- GPU recomendadas: no hay una recomendación formal del autor; por tamaño, GPUs con 6 GB o más de VRAM pueden alojar el modelo en Q4_K_M con contexto moderado (4096 tokens según el ejemplo).
- Cabida en GPU de consumo: sí, es plausible en GPUs consumer como RTX 3060 con 6 GB o superior, siempre que se límite el contexto; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp es el runtime documentado; los tags del Hub incluyen `gguf`, `llama.cpp` y `endpoints_compatible`, lo que indica compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EX-AI-3.4B-Ministral3 | 3,4B | no disponible (ejemplo 4096) | Persa | Apache 2.0 | GGUF en Hugging Face (0 descargas, 0 likes) |
| Mistral-3-3B-Instruct-2512-BF16 (base) | ~3B | no disponible | Multilingüe (según base) | Apache 2.0 (según base) | BF16 en Hugging Face |
| Otros ajustes persas de modelos ~3B | no disponible | no disponible | Persa | no disponible | no disponible |

La comparación más directa es con el modelo base del que deriva; este ajuste no añade parámetros, sino que restringe el foco idiomático al persa. No se han identificado otras alternativas concretas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Alucinaciones documentadas por el autor: puede inventar datos o quedarse atascado en detalles incorrectos.
- Generación ocasional de frases rotas o poco naturales en conversación cotidiana en persa.
- El proyector de visión (mmproj) es experimental y puede fallar al cargarse en algunas builds de llama.cpp por un tensor `img_break` ausente.
- Idiomas soportados: únicamente persa, según la model card; no se documenta rendimiento en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero no se han especificado restricciones adicionales por parte del autor.
- Repositorio con 0 descargas y 0 likes: no existe validación comunitaria ni informes de calidad externos.
- Longitud de contexto máxima no declarada oficialmente; debe asumirse la del ejemplo (4096) hasta verificar con el modelo base.
- Sampling recomendado por el autor: temperatura 0,55-0,7, top_p 0,9 y repeat_penalty en torno a 1,05.

## Enlaces

- Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-3.4B-Ministral3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Repositorio llama.cpp (runtime soportado): https://github.com/ggerganov/llama.cpp
