# DanielGallagherIRE/boldt-1b-500m-bd3lm

## Resumen

Boldt-1B 500M Block Diffusion es un modelo de lenguaje en alemán que adapta el modelo base `Boldt/Boldt-1B` (un Llama de 1.200 millones de parámetros) a una arquitectura de difusión por bloques discreta (block diffusion). Lo desarrolla el usuario DanielGallagherIRE y se publica bajo licencia Apache 2.0. El modelo genera texto en bloques de 8 tokens con atención bidireccional dentro del bloque activo y caché KV estándar de izquierda a derecha entre bloques ya finalizados.

La relevancia de este modelo radica en que explora una alternativa a la decodificación autorregresiva clásica: la difusión por bloques permite desenmascarar varios tokens en paralelo dentro de cada bloque, lo que en determinadas condiciones de hardware puede reducir la latencia de generación. El modelo fue entrenado sobre 500 millones de tokens de German Commons v1.1 con una pérdida auxiliar autorregresiva de 0,2 sobre la secuencia limpia, con el objetivo de preservar el conocimiento del modelo base en alemán.

El modelo tiene 1.204.885.504 parámetros según los metadatos del Hub y un tamaño de repositorio de 2,4 GB. La longitud de contexto no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion (a2d-llama) sobre base Llama; atención bidireccional dentro del bloque activo de 8 tokens y caché KV autorregresiva entre bloques |
| Parametros totales | 1.204.885.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Boldt/Boldt-1B`, un Llama base en alemán de 1,2B parámetros, y lo convierte en un modelo de lenguaje de difusión por bloques discreta. En lugar de generar token a token de forma estrictamente autorregresiva, el modelo genera en bloques de 8 tokens: dentro del bloque activo emplea atención bidireccional y, una vez cerrado el bloque, mantiene una caché KV estándar de izquierda a derecha para los bloques ya completados. El desenmascaramiento se realiza de forma paralela basándose en confianza (confidence-based parallel unmasking) con un umbral de 0,90.

El entrenamiento se llevó a cabo sobre 500 millones de tokens de German Commons v1.1. Para mitigar la pérdida de conocimiento del modelo base durante la adaptación a difusión, se añadió una pérdida auxiliar autorregresiva de peso 0,2 calculada sobre la secuencia limpia (clean token stream). No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto en alemán mediante difusión por bloques con desenmascaramiento paralelo basado en confianza.
- Evaluación de opciones múltiples en alemán en modo zero-shot, con retención de la mayor parte de la precisión del modelo base.
- Razonamiento de conocimiento general en alemán (evaluado con ARC-DE y HellaSwag-DE).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al alemán según los metadatos del modelo.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de texto en alemán con baja latencia en hardware de consumo: el modelo puede emplearse para completar o redactar texto en alemán aprovechando el desenmascaramiento paralelo por bloques de 8 tokens, que en GPU de portátil (RTX PRO 1000) alcanza 61,1 tok/s, un 1,23x más rápido que la línea base autorregresiva.
- Evaluación de opciones múltiples en alemán: adecuado para tareas de clasificación zero-shot o respuesta a preguntas con opciones, gracias a la retención del 30,2% en ARC-DE y el 39,9% en HellaSwag-DE del modelo base.
- Investigación sobre modelos de difusión para lenguaje: sirve como referencia reproducible para estudiar el compromiso entre velocidad de decodificación y calidad al adaptar un Llama autorregresivo a difusión por bloques.
- Prototipado de pipelines de generación en alemán en entornos con recursos limitados: al tener 1,2B parámetros y pesos en safetensors de 2,4 GB, puede desplegarse en GPU de gama media para experimentación.
- Experimentos de decodificación paralela con umbral de confianza ajustable: el umbral 0,90 permite estudiar el equilibrio entre throughput y fidelidad de la generación en bloques.
- Base para fine-tuning posterior en alemán: al conservar el conocimiento del modelo base mediante la pérdida auxiliar autorregresiva, puede servir como punto de partida para tareas específicas en alemán.
- Comparación de arquitecturas de decodificación: útil para medir el rendimiento relativo de difusión por bloques frente a decodificación autorregresiva en distintos hardware (RTX PRO 1000 frente a RTX 4090).

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| ARC-DE (zero-shot, opción múltiple) | 30,2% |
| HellaSwag-DE (zero-shot, opción múltiple) | 39,9% |
| Throughput en RTX PRO 1000 (laptop) | 61,1 tok/s (1,23x frente a línea base autorregresiva) |
| Throughput en RTX 4090 | 92,6 tok/s (0,90x frente a línea base autorregresiva) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.204.885.504 parámetros y pesos en safetensors de 2,4 GB, la inferencia en precisión completa requeriría aproximadamente 2,4 GB de pesos más la caché KV y el estado de difusión, por lo que cabe en GPU de consumo con al menos 4-6 GB de VRAM (estimación orientativa, no confirmada en la información).
- GPU recomendadas: el autor reporta mediciones en RTX PRO 1000 (laptop) y RTX 4090.
- Cabe en GPU de consumo: sí, según las mediciones del autor en RTX PRO 1000 y RTX 4090.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: 61,1 tok/s en RTX PRO 1000 (1,23x frente a autorregresivo) y 92,6 tok/s en RTX 4090 (0,90x frente a autorregresivo), con desenmascaramiento paralelo basado en confianza a umbral 0,90.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boldt-1B 500M Block Diffusion | 1.204.885.504 | No disponible | ARC-DE 30,2%; HellaSwag-DE 39,9%; 61,1 tok/s en RTX PRO 1000 | Apache 2.0 | Hugging Face (DanielGallagherIRE/boldt-1b-500m-bd3lm) |
| Boldt/Boldt-1B (modelo base) | 1,2B (según model card) | No disponible | Referencia autorregresiva; el modelo de difusión retiene "la mayor parte" de su precisión | No disponible en la información | Hugging Face (Boldt/Boldt-1B) |
| Alternativas de difusión por bloques en alemán | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y orientado exclusivamente al alemán; no se garantiza un rendimiento adecuado en otros idiomas.
- La pérdida auxiliar autorregresiva de 0,2 implica que el modelo no conserva íntegramente el conocimiento del modelo base: la precisión en ARC-DE (30,2%) y HellaSwag-DE (39,9%) es inferior a la del modelo original, aunque el autor indica que retiene "la mayor parte".
- El rendimiento en RTX 4090 es inferior al de la línea base autorregresiva (0,90x), por lo que la ventaja de velocidad de la difusión por bloques depende del hardware y no es universal.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual ni de tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto no especificada, lo que dificulta planificar su uso en tareas de contexto largo.
- No se documentan capacidades de tool calling, agentes ni modo de pensamiento, por lo que no debe asumirse su disponibilidad en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Boldt/Boldt-1B` tiene su propia licencia que no se detalla en la información disponible y conviene verificar antes de un despliegue comercial.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DanielGallagherIRE/boldt-1b-500m-bd3lm
- Modelo base: https://huggingface.co/Boldt/Boldt-1B
