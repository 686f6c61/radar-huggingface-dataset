# 1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF

## Resumen

`1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF` no es un modelo entrenado desde cero, sino un espejo (mirror) de la cuantización GGUF Q4_K_M de `swiss-ai/Apertus-8B-Instruct-2509`, publicada originalmente por Unsloth en `unsloth/Apertus-8B-Instruct-2509-GGUF`. El autor, 1bit-MONSTER, re-aloja los bytes sin modificar en la revisión `61c32783830424ac7a6d0fd80d4166e29dbaee06` y añade métricas medidas de rendimiento para su propio motor de inferencia (1bit engine) sobre hardware Strix Halo.

El modelo base Apertus es un transformer de 8.053.338.176 parámetros (aproximadamente 8B) desarrollado por Swiss AI, con datos de entrenamiento completamente abiertos y licencia Apache 2.0, orientado a instrucciones conversacionales. El repositorio ocupa 5,1 GB y contiene únicamente el archivo `Apertus-8B-Instruct-2509-Q4_K_M.gguf`.

Su relevancia es doble: por un lado, ofrece una vía de ejecución local del modelo Apertus en cuantización de 4 bits; por otro, el propio autor advierte explícitamente que la calidad de esta cuantización queda por debajo de su umbral interno (84,3 % de coincidencia top-1 frente a BF16), por lo que recomienda usar Q8_0 o superior si la calidad es prioritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base `swiss-ai/Apertus-8B-Instruct-2509`; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 8.053.338.176 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (quantización realizada por Unsloth, no por 1bit-MONSTER) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `swiss-ai/Apertus-8B-Instruct-2509`, un transformer de ~8B parámetros con ajuste de instrucciones (Instruct) desarrollado por Swiss AI. La model card del repositorio no detalla la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; únicamente se indica que Apertus es un modelo con datos de entrenamiento completamente abiertos.

El trabajo específico de este repositorio es la cuantización a Q4_K_M en formato GGUF, realizada por Unsloth y re-alojada sin cambios por 1bit-MONSTER. La cuantización se validó con `llama-perplexity --kl-divergence` sobre 8 ventanas de 512 tokens de wikitext-2 en CPU (2026-12-16), obteniendo un 84,3 % de coincidencia top-1 y una KLD media de 0,1964 frente al BF16 de referencia. El autor fija su umbral de calidad para cuantizaciones anunciadas en el 95 %, por lo que esta Q4_K_M queda por debajo de su estándar.

## Capacidades

- Generación de texto conversacional en modo instrucciones (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de responder preguntas conocidas correctamente, verificado en la ejecución de benchmark del autor.
- Razonamiento, código, matemáticas, multilingüismo, tool calling, agentes y modo thinking: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Ejecución local en hardware de consumo o semi-profesional: el archivo Q4_K_M (5,1 GB) permite cargar el modelo de 8B en GPUs con 6-8 GB de VRAM o en APUs como el AMD Ryzen AI Max+ 395 con Radeon 8060S, donde el autor midió 28 tok/s de generación.
- Prototipado de asistentes conversacionales en local: la naturaleza Instruct del modelo base y el formato GGUF permiten desplegar un chatbot en llama.cpp u Ollama sin depender de servicios en la nube, con licencia Apache 2.0 para uso comercial.
- Evaluación comparativa de cuantizaciones: el repositorio documenta métricas de KLD y coincidencia top-1 frente a BF16, lo que lo convierte en una referencia útil para estudiar el impacto de Q4_K_M en un modelo de 8B.
- Integración en pipelines con endpoints compatibles: el tag `endpoints_compatible` sugiere que puede servirse mediante APIs compatibles con OpenAI, útil para pruebas de integración en aplicaciones existentes.
- Investigación sobre modelos de datos abiertos: al derivar de Apertus (entrenamiento con datos completamente abiertos), sirve para experimentos de reproducibilidad y auditoría de modelos en entornos académicos.
- Despliegue en equipos con APU Strix Halo: el autor proporciona el comando `1bit serve -m Apertus-8B-Instruct-2509-Q4_K_M.gguf --device hrx` y métricas específicas para ese hardware, lo que facilita su uso en ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se documentan métricas de cuantización y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 84,3 % | 8 × 512 tokens wikitext-2, CPU, 2026-12-16 |
| KLD media vs BF16 | 0,1964 | `llama-perplexity --kl-divergence` |
| Umbral de calidad del autor | 95 % | No alcanzado por esta Q4_K_M |
| pp512 (prompt processing) | 888 ± 201 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build `5776842df`, `--device HRX0 -ngl 99` |
| tg128 (generación) | 28 ± 0,4 tok/s | Mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (backend Vulkan, retirado) | 1152 tok/s | Medición de 2026-09 |
| tg128 (backend Vulkan, retirado) | 39,7 tok/s | Medición de 2026-09 |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M pesa 5,1 GB; se estima un consumo de 5,5-6,5 GB de VRAM incluyendo overhead de contexto (estimación propia, no publicada).
- GPU recomendadas: el autor valida el modelo en AMD Ryzen AI Max+ 395 con Radeon 8060S (APU Strix Halo). No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, etc.), aunque no hay mediciones publicadas para esas tarjetas.
- Opciones de despliegue: llama.cpp (ruta GGUF), 1bit engine (`1bit serve -m Apertus-8B-Instruct-2509-Q4_K_M.gguf --device hrx`), y previsiblemente cualquier runtime compatible con GGUF (Ollama, LM Studio); vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: 28 ± 0,4 tok/s de generación y 888 ± 201 tok/s de procesamiento de prompt en Strix Halo con el backend HRX; 39,7 tok/s y 1152 tok/s respectivamente con el antiguo backend Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF (Q4_K_M) | 8,05B | No disponible | 84,3 % top-1 vs BF16; 28 tok/s en Strix Halo | Apache 2.0 | Hugging Face, 566 descargas |
| unsloth/Apertus-8B-Instruct-2509-GGUF | 8,05B | No disponible | Referencia BF16 y otras cuantizaciones (Q8_0 recomendada) | Apache 2.0 | Hugging Face (origen del espejo) |
| swiss-ai/Apertus-8B-Instruct-2509 | 8,05B | No disponible | Modelo base en BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del estándar del autor: 84,3 % de coincidencia top-1 frente al umbral del 95 %; se recomienda Q8_0 o superior para uso con requisitos de calidad.
- Es un espejo, no una cuantización propia: cualquier problema del archivo de Unsloth se hereda sin cambios.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a modelos de 8B en modo instruct.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de la cuantización original.
- Caveat de producción: las métricas de rendimiento proceden de una única ventana en una máquina compartida (Strix Halo) y no son extrapolables a otros hardware.
- El backend Vulkan que dio mejores cifras (39,7 tok/s) fue retirado del motor; las cifras vigentes son las del backend HRX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF
- Modelo base: https://huggingface.co/swiss-ai/Apertus-8B-Instruct-2509
- Cuantización original de Unsloth: https://huggingface.co/unsloth/Apertus-8B-Instruct-2509-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias de modelos del autor: https://huggingface.co/1bit-MONSTER#families
