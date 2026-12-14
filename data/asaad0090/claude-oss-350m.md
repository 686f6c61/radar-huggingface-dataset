# Asaad0090/claude-oss-350m

## Resumen

Claude OSS 350M es un ajuste fino (fine-tune) del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario independiente Asaad0090. A pesar del nombre, no guarda ninguna relación con Anthropic ni con los modelos Claude oficiales; se trata de un proyecto personal que busca reproducir el tono conversacional y el patrón de interacción característico de los asistentes tipo Claude en un modelo de tan solo 354 millones de parámetros. El modelo está pensado para entornos con recursos limitados (edge, dispositivos de baja memoria, inferencia local rápida).

El ajuste se realizó sobre aproximadamente 200.000 filas de datasets de código abierto recopilados de Hugging Face, con énfasis en comportamiento de asistente, tono conversacional, seguimiento de instrucciones e identidad consistente. La arquitectura subyacente es LFM2 (Liquid Foundation Model 2) de LiquidAI, una arquitectura híbrida de tipo convolucional/atención optimizada para eficiencia en dispositivos. El contexto y las capacidades exactas del modelo base no se detallan en la información disponible.

Su relevancia es limitada y experimental: se publica como una prueba de concepto de asistente compacto con estética Claude, sin benchmarks publicados, sin descargas ni validación comunitaria en el momento de la ficha. Es útil para quien quiera experimentar con asistentes conversacionales de muy bajo coste computacional, no como sustituto de un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (Liquid Foundation Model 2), heredada del modelo base LiquidAI/LFM2.5-350M |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible (tag gguf); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | other (licencia no estándar, ver limitaciones) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un modelo de la familia LFM2 de LiquidAI. La información proporcionada no detalla la arquitectura interna exacta del modelo base (combinación de capas convolucionales y de atención), por lo que los detalles técnicos de la misma deben consultarse en la model card del modelo original. El ajuste fino se realizó sobre unos 200.000 registros de datasets abiertos de Hugging Face, orientados a comportamiento de asistente, tono conversacional, seguimiento de instrucciones e identidad consistente.

No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones técnicas propias más allá del ajuste de estilo. El resultado es un modelo de 354 millones de parámetros con pesos en safetensors y una versión GGUF para inferencia local.

## Capacidades

- Generación de texto conversacional con tono de asistente estilo Claude.
- Seguimiento de instrucciones básicas en inglés.
- Conversación multi-turno de complejidad baja a moderada.
- Identidad de asistente consistente (según la model card).
- Interacción multilingüe compacta (aunque el idioma declarado es únicamente inglés).
- Inferencia rápida en entornos locales y de bajos recursos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: el reducido tamaño (354M parámetros) permite ejecutarlo en CPU o GPU de gama baja para tareas de chat simple sin conexión.
- Prototipado rápido de interfaces de chat: útil para validar flujos de conversación y UX de asistente antes de migrar a un modelo mayor.
- Experimentación educativa: sirve para estudiar cómo el ajuste fino sobre datasets abiertos modifica el tono y el comportamiento de un modelo base pequeño.
- Filtrado y reformulación de texto breve: generación de respuestas cortas, resúmenes de una línea o reescrituras en inglés con baja latencia.
- Pruebas de cuantización y despliegue: la disponibilidad de GGUF permite probar pipelines de llama.cpp u Ollama con un modelo mínimo.
- Generación de respuestas en entornos con memoria muy restringida: adecuado cuando no es posible cargar modelos de 7B o superiores.
- Evaluación de estilo conversacional: comparar el "sabor" Claude reproducido por el ajuste frente al modelo base LFM2.5-350M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,7 GB solo para pesos (354M parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 4 bits (GGUF): del orden de 0,2-0,3 GB para los pesos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU.
- Despliegue posible con transformers, llama.cpp, Ollama (formato GGUF) y otras herramientas compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, se espera inferencia muy rápida en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Claude OSS 350M | 354M | no disponible | other | Hugging Face (0 descargas) | Fine-tune de estilo sobre LFM2.5-350M |
| LiquidAI/LFM2.5-350M | 350M aprox. | no disponible | no disponible | Hugging Face | Modelo base original de LiquidAI |
| Qwen2.5-0.5B | 0,5B | 32K (según versión) | Apache 2.0 (según versión) | Hugging Face, ampliamente usado | Alternativa compacta con licencia permisiva |
| SmolLM2-360M | 360M | 8K aprox. | Apache 2.0 | Hugging Face | Modelo pequeño orientado a eficiencia |

Los datos de contexto y licencia de los modelos comparados deben verificarse en sus respectivas model cards; la comparación de rendimiento no es posible al no haber benchmarks publicados para Claude OSS 350M.

## Limitaciones y advertencias

- No es un modelo oficial de Anthropic; el nombre puede inducir a confusión y no debe presentarse como un Claude real.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está validado.
- Riesgo elevado de alucinación y de respuestas incoherentes por su reducido tamaño (354M parámetros).
- Sin benchmarks publicados ni validación comunitaria (0 descargas, 0 likes en el momento de la ficha).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines de producción complejos.
- El contexto máximo no está especificado; asumir ventanas cortas salvo verificación en el modelo base.
- La fecha de creación indicada (2026-12-13) es futura respecto a la información habitual de publicación; conviene verificar la ficha en el Hub.
- No apto como sustituto de un asistente de producción sin evaluación previa y sin datos de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asaad0090/claude-oss-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Organización LiquidAI en Hugging Face: https://huggingface.co/LiquidAI
