# agencyprotocol/Qwen2.5-0.5B-Instruct-AgencyRegistry-v2-q4f16_1-MLC

## Resumen

Qwen2.5-0.5B-Instruct-AgencyRegistry-v2-q4f16_1-MLC es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct de Alibaba, publicado por el usuario agencyprotocol. Se trata de un modelo especializado en responder preguntas sobre un "registro de agencias" (Agency Registry), es decir, un catálogo de protocolos de agentes, categorías, niveles de madurez y preguntas básicas sobre el sitio web de la organización. No es un modelo de propósito general, sino un artefacto de despliegue concreto para un asistente embebido en navegador mediante WebLLM.

La versión v2 parte del modelo v1 ya fusionado (merged) y añade una época adicional de entrenamiento LoRA (r16, lr 1e-4) sobre los mismos datos, reescribiendo las respuestas de rechazo para que comiencen con la frase "I couldn't find that in the catalog." y ofrezcan enlaces a los protocolos más cercanos extraídos del contexto. Además, se incorporaron unas 600 preguntas básicas generadas con GLM sobre el sitio, protocolos, categorías, madurez, comparaciones, saludos y agradecimientos.

El modelo se distribuye en formato MLC (MLC LLM / WebLLM), cuantizado a q4f16_1, con un tamaño de pesos de aproximadamente 265 MiB repartidos en 8 shards, y reutiliza el binario wasm precompilado de WebLLM para Qwen2 0.5B con contexto de 4096 tokens. Su relevancia radica en que permite ejecutar un asistente especializado íntegramente en el navegador del cliente, sin backend, con un consumo de VRAM estimado de unos 945 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con LoRA y fusionado; empaquetado para MLC/WebLLM |
| Parametros totales | ~0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (override en WebLLM) |
| Tipos de cuantizacion | q4f16_1 (pesos 4 bits, activaciones fp16) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero el ajuste fino esta orientado a ingles) |
| Licencia | no disponible |
| Formato de pesos | MLC (shards binarios + wasm WebGPU), ~265 MiB en 8 shards |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 500 millones de parametros con atención causal estándar. Sobre él se aplicó un ajuste fino con LoRA de rango 16 y tasa de aprendizaje 1e-4. La versión v2 continúa desde el modelo v1 ya fusionado y aplica una época adicional de LoRA sobre los mismos datos, con dos cambios principales: las respuestas de rechazo se reescribieron para comenzar con la frase "I couldn't find that in the catalog." y para incluir enlaces a los protocolos más cercanos presentes en el contexto; además se añadieron unas 600 preguntas básicas generadas con GLM (sobre el sitio, protocolos de agentes, categorías, madurez, comparaciones, saludos y agradecimientos).

Un detalle técnico relevante es que el 30% de los prompts de entrenamiento utilizan una regla de system prompt que coincide con la nueva frase de rechazo, de modo que para reproducir el comportamiento en producción hay que actualizar la regla de rechazo en `site/ask.js` para que empiece por "I couldn't find that in the catalog." y ofrezca los protocolos más cercanos del CONTEXT. Los pesos se generaron con el script `~/regft/mlcq.py`, que reproduce byte a byte la conversión `q4f16_1` de `mlc_llm convert_weight` (verificado contra los pesos publicados por mlc-ai para el modelo base). No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de lo mencionado.

## Capacidades

- Generación de texto y respuesta a preguntas sobre un dominio concreto: catálogo de protocolos de agentes, categorías, niveles de madurez y comparaciones entre protocolos.
- Respuestas de rechazo controladas: cuando la información no está en el contexto, el modelo responde comenzando por "I couldn't find that in the catalog." y sugiere los protocolos más cercanos.
- Manejo de saludos, agradecimientos y preguntas básicas del sitio (incluidas en el dataset de ~600 preguntas generadas con GLM).
- Ejecución en navegador mediante WebLLM/WebGPU, sin backend.
- Capacidades multilingües: no confirmadas para este ajuste; el modelo base Qwen2.5 es multilingüe, pero el fine-tuning está orientado a inglés.
- Tool calling / function calling: no disponible para este ajuste.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente embebido en el sitio web de Agency Protocol: el modelo responde en el navegador del usuario a preguntas sobre protocolos, categorías y madurez, sin necesidad de servidor, gracias a su ejecución vía WebLLM con ~945 MB de VRAM.
- Búsqueda guiada dentro de un catálogo: ante una consulta no encontrada, el modelo devuelve la frase de rechazo estándar y enlaces a los protocolos más cercanos del CONTEXT, lo que facilita la navegación.
- Atención al cliente de bajo coste: al ejecutarse en el cliente, elimina costes de inferencia en servidor y reduce la latencia de red para consultas frecuentes sobre el sitio.
- Onboarding de usuarios: responde a preguntas básicas (qué es el sitio, qué categorías existen, cómo comparar protocolos) mediante las ~600 preguntas de entrenamiento.
- Demos y prototipos de asistentes de dominio: sirve como plantilla para adaptar Qwen2.5-0.5B a otros catálogos mediante LoRA y empaquetado MLC.
- Despliegue con requisitos de privacidad: al no enviar datos a un backend, es adecuado para entornos donde las consultas no deben salir del navegador.
- Pruebas de integración WebLLM: permite validar pipelines de modelos cuantizados q4f16_1 en WebGPU con un consumo de memoria moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~945 MB según `vram_required_MB` de WebLLM para el wasm q4f16_1 a contexto 4096 (el modelo base Qwen2.5-1.5B q4f16_1 requiere ~1.630 MB).
- GPU recomendadas: cualquier GPU con soporte WebGPU (el modelo está pensado para ejecutarse en navegador); en servidor, GPU compatibles con MLC LLM.
- Cabe en GPU de consumo: sí, con ~1 GB de VRAM; apto para portátiles y equipos de gama media con WebGPU.
- Opciones de despliegue: WebLLM (navegador, WebGPU), MLC LLM; se reutiliza el wasm precompilado `Qwen2-0.5B-Instruct-q4f16_1_cs1k-webgpu.wasm` de mlc-ai.
- Latencia y throughput: no disponibles; el autor indica que aún no se ha probado en un navegador real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-AgencyRegistry-v2 (este) | ~0,5B | 4096 | q4f16_1 (MLC) | no disponible | Hugging Face, WebLLM |
| Qwen2.5-0.5B-Instruct (base) | ~0,5B | 32.768 (según modelo base) | multiples | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct q4f16_1 (WebLLM) | ~1,5B | 4096 | q4f16_1 (MLC) | Apache 2.0 (modelo base) | WebLLM |

Nota: los datos del modelo base y de la variante 1.5B provienen de la información pública de Qwen y WebLLM; la licencia y el contexto exactos de este ajuste no están confirmados en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: está entrenado para el catálogo de Agency Protocol; fuera de ese ámbito su utilidad es limitada.
- Riesgo de alucinación: aunque se entrenó para rechazar consultas no encontradas, puede generar enlaces o protocolos inexistentes si el CONTEXT no está bien delimitado.
- Dependencia del system prompt: el 30% de los prompts de entrenamiento usan una regla de system prompt concreta; si no se replica en producción, el comportamiento de rechazo puede degradarse.
- Idiomas: no confirmados; el ajuste está orientado a inglés, por lo que el rendimiento en castellano no está garantizado.
- Licencia no disponible: no se puede confirmar el uso comercial; además, la licencia del modelo base Qwen2.5 debe verificarse por separado.
- No probado en navegador real: el autor indica explícitamente que aún no se ha testeado en un navegador.
- Contexto limitado a 4096 tokens: insuficiente para catálogos grandes o conversaciones muy largas.
- Requiere CORS habilitado en el servidor que aloja los pesos y el wasm.
- Tamaño reducido (0,5B): menor calidad de razonamiento y generación que modelos mayores; adecuado solo para tareas acotadas.

## Enlaces

- Hugging Face: https://huggingface.co/agencyprotocol/Qwen2.5-0.5B-Instruct-AgencyRegistry-v2-q4f16_1-MLC
- Wasm precompilado de WebLLM: https://raw.githubusercontent.com/mlc-ai/binary-mlc-llm-libs/main/web-llm-models/v0_2_87/base/Qwen2-0.5B-Instruct-q4f16_1_cs1k-webgpu.wasm
- Repositorio MLC LLM: https://github.com/mlc-ai/mlc-llm
- WebLLM: https://github.com/mlc-ai/web-llm
