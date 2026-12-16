# altslate/hinglish-translator-0.6b

## Resumen

`hinglish-translator-0.6b` es un modelo de traduccion bidireccional entre ingles y hinglish (hindi escrito en alfabeto latino y mezclado con ingles) desarrollado por el usuario altslate. Se trata de un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen3-0.6B, con 596 millones de parametros, orientado a un caso de uso muy concreto: traducir publicaciones, chats y resenas informales de redes sociales indias en ambos sentidos.

El modelo resuelve un problema practico de la industria india: el hinglish es la forma habitual en que millones de personas escriben en movil, pero los sistemas de traduccion clasicos rinden mal con texto code-mixed y romanizado. El modelo acepta instrucciones mediante plantilla de chat con el prompt exacto `Translate to English:` o `Translate to Hinglish:`, sin system prompt y con el modo de razonamiento desactivado (etiquetas think desactivadas via `enable_thinking=False`).

Es relevante por su tamano reducido (0.6B), que permite ejecutarlo en GPU de consumo y en CPU mediante GGUF, y porque publica resultados comparativos frente a modelos de hasta 8B en los conjuntos PHINC y COMI-LINGUA, con evaluacion adicional de fidelidad semantica mediante un modelo juez. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino completo de Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 (0.6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento se hizo con textos de menos de ~350 tokens) |
| Tipos de cuantizacion | GGUF disponible en el repo altslate/hinglish-translator-0.6b-GGUF (niveles de cuantizacion no detallados) |
| Idiomas soportados | Ingles (en) e hindi romanizado / hinglish (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal), GGUF (repo derivado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parametros. No se ha modificado la arquitectura base: se ha especializado el modelo mediante fine-tuning supervisado sobre datos de traduccion en ambos sentidos. No hay informacion disponible sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO.

Los datasets citados en la model card son LingoIITGN/PHINC, LingoIITGN/COMI-LINGUA y allenai/nllb. El entrenamiento se realizo con textos cortos (menos de aproximadamente 350 tokens), lo que limita el rendimiento en entradas largas. La inferencia se plantea con decodificacion greedy y sin modo de razonamiento; la configuracion de generacion del modelo usa greedy por defecto. El autor indica que los conjuntos de test se mantuvieron fuera del entrenamiento y que el umbral de exito se fijo antes de entrenar.

## Capacidades

- Traduccion Hinglish a Ingles: convierte texto romanizado con mezcla de ingles a ingles estandar.
- Traduccion Ingles a Hinglish: genera texto en hindi romanizado con code-switching natural al estilo de chats y redes sociales.
- Instrucciones mediante plantilla de chat con el prompt exacto `Translate to English:` o `Translate to Hinglish:`, seguido de salto de linea y el texto.
- Sin system prompt: el modelo espera un unico mensaje de usuario por peticion.
- Modo de razonamiento desactivado: el uso previsto es `enable_thinking=False` (etiquetas think desactivadas).
- Procesamiento de textos cortos: entrenado para mensajes de menos de ~350 tokens; se recomienda enviar una frase o mensaje cada vez.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Traduccion de resenas y comentarios de usuarios en plataformas de e-commerce indias: el modelo convierte resenas en hinglish a ingles para analisis de sentimiento y clasificacion automatica, gracias a que esta entrenado especificamente con publicaciones de redes sociales de PHINC y COMI-LINGUA.
- Atencion al cliente en chat: normalizacion de mensajes de clientes escritos en hinglish (por ejemplo, consultas sobre pedidos o reembolsos) a ingles para que los agentes o sistemas de ticketing los procesen; el ejemplo de la model card muestra exactamente este escenario.
- Generacion de respuestas localizadas en hinglish: a partir de una respuesta en ingles, producir la version en hinglish para comunicaciones con usuarios indios, manteniendo el registro informal de chat.
- Moderacion de contenido en redes sociales: traduccion de publicaciones en hinglish a ingles para aplicar clasificadores de toxicidad o politicas de contenido entrenados solo en ingles.
- Enriquecimiento de datasets multilingues: generacion de pares ingles-hinglish sinteticos para ampliar corpus de entrenamiento de otros modelos o para construir glosarios y datasets paralelos.
- Traduccion en dispositivos con recursos limitados: al ser un modelo de 0.6B con version GGUF, puede desplegarse en portatiles o moviles mediante llama.cpp, Ollama o LM Studio para traduccion offline de mensajes.
- Procesamiento de encuestas y formularios abiertos: conversion de respuestas libres en hinglish a ingles para agregacion y analisis estadistico en estudios de mercado o investigacion social en India.

## Benchmarks y rendimiento

Metrica principal: chrF++ (0-100, mayor es mejor), en minusculas, con BLEU entre parentesis. Decodificacion greedy en todos los modelos, cada uno con el prompt de su model card (para MihaiPopa y el base de Qwen3-0.6B se uso un prompt generico de traduccion).

Hinglish a Ingles:

| Modelo | Tamano | PHINC test | COMI-LINGUA test |
|---|---|---|---|
| Este modelo | 0.6B | 51.2 (31.2) | 61.4 (41.1) |
| adityamangal98/hinglish2english-qwen2.5-1.5b | 1.5B | 49.4 (31.7) | 49.3 (26.6) |
| altslate/indic-chat-mt-small (solo Hinglish a Ingles) | 418M | 57.0 (36.1) | 72.5 (54.7) |

Ingles a Hinglish:

| Modelo | Tamano | PHINC test | COMI-LINGUA test |
|---|---|---|---|
| Este modelo | 0.6B | 43.8 (23.6) | 57.6 (33.6) |
| MihaiPopa-1/Qwen3-0.6B-English-Hinglish | 0.6B | 36.2 (19.4) | 38.3 (16.0) |
| Qwen/Qwen3-0.6B (base, sin fine-tune) | 0.6B | 37.4 (22.7) | 33.7 (12.6) |
| Hinglish-Project/llama-3-8b-English-to-Hinglish | 8B | 45.4 (27.1) | 47.2 (24.8) |

Evaluacion de fidelidad semantica por modelo juez (Qwen3.8-27B en GGUF 4-bit, escala 1-5, 300 filas de PHINC test, sin referencia):

| Direccion y modelo | Media (1-5) | Porcentaje con 4 o 5 |
|---|---|---|
| Hinglish a Ingles: este modelo | 2.81 | 34% |
| Hinglish a Ingles: hinglish2english-qwen2.5-1.5b | 2.73 | 33% |
| Hinglish a Ingles: indic-chat-mt-small | 3.37 | 48% |
| Ingles a Hinglish: este modelo | 2.97 | 35% |
| Ingles a Hinglish: llama-3-8b-English-to-Hinglish | 3.65 | 55% |
| Ingles a Hinglish: MihaiPopa Qwen3-0.6B | 2.12 | 8% |
| Ingles a Hinglish: Qwen3-0.6B base | 2.36 | 18% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.2 GB en fp16/bf16 para los pesos (tamano del repo: 1.2 GB); en cuantizaciones GGUF de 4 bits el modelo deberia ocupar del orden de 350-400 MB, aunque los niveles exactos no estan detallados.
- GPU recomendadas: cualquier GPU de consumo moderna con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU por su tamano reducido.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp, Ollama y LM Studio mediante los GGUF del repo altslate/hinglish-translator-0.6b-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PHINC Hinglish a Ingles (chrF++) | PHINC Ingles a Hinglish (chrF++) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 0.6B | No disponible | 51.2 | 43.8 | Apache 2.0 | HF + GGUF |
| altslate/indic-chat-mt-small | 418M | No disponible | 57.0 | No soporta | No disponible | HF (sin GGUF) |
| adityamangal98/hinglish2english-qwen2.5-1.5b | 1.5B | No disponible | 49.4 | No soporta | No disponible | HF |
| MihaiPopa-1/Qwen3-0.6B-English-Hinglish | 0.6B | No disponible | No soporta | 36.2 | No disponible | HF |
| Hinglish-Project/llama-3-8b-English-to-Hinglish | 8B | No disponible | No soporta | 45.4 | No disponible | HF |

La ventaja diferencial de este modelo es la bidireccionalidad en un unico checkpoint de 0.6B: supera a los modelos de 0.6B y 1.5B comparables en ambas direcciones segun chrF++, aunque queda por debajo de indic-chat-mt-small en Hinglish a Ingles y del modelo de 8B en Ingles a Hinglish segun la evaluacion con juez.

## Limitaciones y advertencias

- En Hinglish a Ingles, el propio modelo de 418M del mismo autor (indic-chat-mt-small) obtiene mejores puntuaciones en ambos test sets; este checkpoint solo es preferible si se necesita la direccion inversa en un unico modelo.
- En Ingles a Hinglish, el modelo de 8B de Hinglish-Project obtiene mejor fidelidad semantica (3.65 frente a 2.97 de media con juez), a costa de 13 veces mas parametros.
- Aproximadamente dos de cada tres salidas del modelo pierden parte del significado segun la evaluacion con juez en PHINC; los posts de PHINC son cortos, con jerga y sin contexto, lo que agrava el problema.
- Entrenado con textos de menos de ~350 tokens: no se recomienda para documentos largos ni parrafos extensos; enviar una frase o mensaje cada vez.
- Requiere usar el prompt exacto (`Translate to English:` o `Translate to Hinglish:` seguido de salto de linea) y sin system prompt; desviarse de este formato puede degradar la calidad.
- El modo de razonamiento debe permanecer desactivado (`enable_thinking=False`).
- El juez utilizado (Qwen3.8-27B) es de la misma familia que el modelo base, lo que podria favorecer a las salidas basadas en Qwen; el autor lo advierte explicitamente.
- La evaluacion con juez es solo informativa y no forma parte del criterio de seleccion del modelo.
- No hay datos sobre sesgos, comportamiento fuera de dominio (texto formal, hindi en devanagari, otros idiomas) ni sobre latencia en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar el cumplimiento de la licencia del modelo base Qwen3-0.6B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/hinglish-translator-0.6b
- GGUF para llama.cpp, Ollama y LM Studio: https://huggingface.co/altslate/hinglish-translator-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo alternativo del mismo autor (solo Hinglish a Ingles, 418M): https://huggingface.co/altslate/indic-chat-mt-small
- Comparativa Hinglish a Ingles (1.5B): https://huggingface.co/adityamangal98/hinglish2english-qwen2.5-1.5b
- Comparativa Ingles a Hinglish (0.6B): https://huggingface.co/MihaiPopa-1/Qwen3-0.6B-English-Hinglish
- Comparativa Ingles a Hinglish (8B): https://huggingface.co/Hinglish-Project/llama-3-8b-English-to-Hinglish
- Dataset PHINC: https://huggingface.co/datasets/LingoIITGN/PHINC
- Dataset COMI-LINGUA: https://huggingface.co/datasets/LingoIITGN/COMI-LINGUA
- Dataset NLLB: https://huggingface.co/datasets/allenai/nllb
