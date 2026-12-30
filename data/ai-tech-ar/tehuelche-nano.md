# AI-Tech-AR/Tehuelche-nano

## Resumen

Tehuelche-nano es un modelo de lenguaje de 101 millones de parámetros desarrollado por AI-Tech (AR.T.L.A.S., Argentina), entrenado desde cero en español y especializado en responder preguntas a partir de documentos recuperados (RAG). Su propósito principal es recibir fragmentos de contexto y generar respuestas que citen explícitamente el fragmento utilizado, reconociendo cuándo la información solicitada no está presente en los documentos proporcionados.

Arquitectura transformer solo-decodificador de 12 capas y dimensión 768, con tokenizador BPE byte-level propio de 16.384 tokens entrenado sobre texto en español y una ventana de contexto de 2048 tokens. Se distribuye en formatos Transformers (safetensors) y GGUF para su uso con llama.cpp y Ollama, con una arquitectura exportada compatible con Qwen3.

Su relevancia radica en ofrecer una alternativa ligera y de código abierto (CC-BY-SA-4.0) para pipelines RAG en español, con un enfoque específico en la atribución de fuentes y la abstención ante información ausente, capacidades poco habituales en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo-decodificador (12 capas, dimensión 768), exportada como Qwen3 |
| Parametros totales | 101.078.016 (~101 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF (incluye q8_0); otras cuantizaciones no disponibles |
| Idiomas soportados | Español (es) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp/Ollama) |
| Tokenizador | BPE byte-level propio, 16.384 tokens |
| Plantilla de chat | ChatML (`<|im_start|>rol … <|im_end|>`), sin bloques de razonamiento |

## Arquitectura y entrenamiento

Modelo transformer solo-decodificador de 12 capas con dimensión oculta de 768 y 101 M de parámetros totales. El tokenizador es un BPE byte-level propio de 16.384 tokens entrenado específicamente con texto en español. La base de código de entrenamiento es MiniMind (Apache-2.0) y la arquitectura se exporta en formato compatible con Qwen3 para Transformers, llama.cpp/GGUF y Ollama.

El preentrenamiento se realizó sobre aproximadamente 6 GB de texto en español procedente de FineWeb-2, con una proporción de páginas de dominios .ar. El ajuste posterior combinó ejemplos de preguntas sobre documentos con fragmentos distractores (SQAC y RAG_Multilingual filtrado) en los formatos de AR.T.L.A.S. Nexus y AR.T.L.A.S. RAG, junto con conversación general (OASST2, Aya) e identidad Tehuelche. El entrenamiento se llevó a cabo en diciembre de 2026 con una única GPU NVIDIA RTX PRO 4500 durante unas 16 horas. No se especifica el número exacto de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en español con plantilla ChatML.
- Respuesta a preguntas basada en documentos recuperados (RAG): recibe fragmentos y contesta únicamente con la información contenida en ellos.
- Citación explícita del fragmento utilizado en la respuesta (formato `[Fragmento n]`, `[n]`).
- Detección de información ausente: reconoce y avisa cuando el dato solicitado no está en los fragmentos proporcionados.
- Conversación general básica en español (ajustada con OASST2 y Aya).
- Identidad definida como Tehuelche (AR.T.L.A.S.).
- No dispone de bloques de razonamiento (etiquetas think).
- No se indica soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del español.

## Casos de uso

- Atención al cliente sobre base documental: el modelo recibe fragmentos recuperados de manuales o FAQs y genera respuestas citando el fragmento exacto, lo que facilita la verificación por parte del usuario final.
- Sistemas RAG en español con trazabilidad: integrado en un pipeline de recuperación (por ejemplo, búsqueda vectorial) para producir respuestas con cita de fuente, útil en entornos donde la atribución es requisito.
- Asistentes de consulta sobre normativa o documentación interna: al reconocer cuándo el dato no está en los fragmentos (96,6 % en la evaluación del autor), reduce respuestas inventadas en consultas fuera del corpus.
- Despliegue local en entornos con recursos limitados: con 101 M de parámetros y formato GGUF q8_0, puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp u Ollama, sin depender de servicios en la nube.
- Núcleo de asistentes embebidos en aplicaciones de escritorio o móviles: el tamaño reducido (repo de 0,2 GB) permite distribución ligera junto con el modelo en aplicaciones locales.
- Evaluación y prototipado de pipelines RAG: sirve como modelo de referencia rápido y económico para validar formatos de prompts, estrategias de fragmentación y métricas de citación antes de escalar a modelos mayores.
- Filtrado y verificación de respuestas: por su capacidad de abstenerse ante información ausente, puede emplearse como primera capa de control en sistemas que requieren detectar preguntas no cubiertas por el corpus.

## Benchmarks y rendimiento

Evaluación sobre 200 preguntas de SQAC test (no usadas en entrenamiento) con fragmentos distractores, en los cuatro formatos de AR.T.L.A.S. Qwen2.5-0.5B-Instruct se evaluó con las mismas consultas.

| Modelo | Dato correcto | Cita el fragmento correcto | Reconoce que no está | Se niega teniendo el dato |
|---|---|---|---|---|
| Tehuelche-nano (101 M) | 32,7 % | 77,8 % | 96,6 % | 1,8 % |
| Qwen2.5-0.5B-Instruct (494 M) | 43,3 % | 0,6 % | 27,6 % | 0,6 % |

La columna de cita favorece a Tehuelche-nano, entrenado con ese formato exacto (`[Fragmento n]`, `[n]`). Las preguntas provienen de Wikipedia y noticias; con otros tipos de documentos el rendimiento puede variar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en q8_0 (repo de 0,2 GB); en fp32 rondaría los 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA RTX PRO 4500.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: Transformers (repositorio `AI-Tech-AR/Tehuelche-nano`), llama.cpp (`tehuelche-nano-q8_0.gguf`), Ollama (mediante `Modelfile`), AR.T.L.A.S. Nexus y AR.T.L.A.S. RAG.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tehuelche-nano | 101 M | 2048 tokens | CC-BY-SA-4.0 | Hugging Face (Transformers, GGUF) |
| Qwen2.5-0.5B-Instruct | 494 M | No disponible en la información | No disponible en la información | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

En la evaluación del autor sobre SQAC, Tehuelche-nano obtiene menor precisión de dato correcto (32,7 % frente a 43,3 %) pero mucha mayor tasa de citación correcta (77,8 % frente a 0,6 %) y de reconocimiento de información ausente (96,6 % frente a 27,6 %) que Qwen2.5-0.5B-Instruct, con un tamaño cinco veces menor.

## Limitaciones y advertencias

- Modelo muy pequeño (101 M): está pensado para buscar y citar información en documentos, no para razonar, programar ni responder de memoria; fuera de esa tarea comete errores con frecuencia.
- Riesgo de alucinación fuera del dominio RAG; se recomienda verificar las respuestas importantes en el documento citado.
- Ventana de contexto limitada a 2048 tokens, lo que restringe el número y tamaño de fragmentos que pueden incluirse.
- Entrenado únicamente en español; no se garantiza rendimiento en otros idiomas.
- La evaluación se realizó con preguntas de Wikipedia y noticias; el rendimiento puede variar con otros tipos de documentos.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige citar autoría (AI-Tech · AR.T.L.A.S.) y fuentes, y las versiones modificadas distribuidas deben compartirse con la misma licencia.
- No se han publicado datos sobre sesgos conocidos ni sobre latencia/throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AI-Tech-AR/Tehuelche-nano
- Repositorio GGUF: https://huggingface.co/AI-Tech-AR/Tehuelche-nano-GGUF
- Sitio del autor: https://ai-tech.ar
- Base de código MiniMind: https://github.com/jingyaogong/minimind
- llama.cpp: https://github.com/ggml-org/llama.cpp
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- SQAC: https://huggingface.co/datasets/PlanTL-GOB-ES/SQAC
- RAG_Multilingual: https://huggingface.co/datasets/projecte-aina/RAG_Multilingual
- OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Aya Dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Aya Collection: https://huggingface.co/datasets/CohereLabs/aya_collection_language_split
