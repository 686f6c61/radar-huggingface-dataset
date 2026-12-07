# johnlockejrr/MiniCPM5-15B-A2.5B-loom

## Resumen

MiniCPM5-15B-A2.5B-loom es un paquete de despliegue publicado por el usuario johnlockejrr para ejecutar el modelo MiniCPM5-15B-A2.5B de OpenBMB sobre el runtime Loom (hrx-loom 0.3.0) en hardware AMD Strix Halo. No se trata de un modelo entrenado desde cero, sino de una empaquetación del GGUF oficial (cuantización Q4_K_M sin modificar) junto con los programas Loom generados para su ejecución en la GPU integrada Radeon 8060S (arquitectura gfx1151).

El modelo subyacente es un transformer de tipo Mixture of Experts con 28 capas, 15.000 millones de parámetros totales y 2.500 millones activos por token (top-16 más un experto compartido), con atención con compuertas. Soporta una longitud de contexto nativa de 524.288 tokens, aunque este paquete concreto sirve 65.536 tokens por petición en Strix Halo. Es un modelo solo de texto.

La relevancia de este paquete radica en que demuestra la viabilidad de servir un MoE de 15B en hardware de consumo AMD mediante un runtime alternativo a llama.cpp, con métricas de rendimiento publicadas y un conjunto de pruebas de corrección (aunque varias de ellas sin evidencia registrada). Es útil para desarrolladores que quieran evaluar Loom como alternativa de despliegue en GPUs integradas AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas, top-16 + experto compartido, atención con compuertas) |
| Parametros totales | 15B (aproximado según nombre del modelo) |
| Parametros activos | 2,5B (aproximado según nombre del modelo) |
| Longitud de contexto | 524.288 tokens nativos; 65.536 tokens por petición en este paquete |
| Tipos de cuantizacion | Q4_K_M (GGUF sin modificar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arch `minicpm5_moe`); programas Loom generados (`program/*.loom`, `weights.loom`) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con arquitectura Mixture of Experts de 28 capas. Cada token activa los 16 expertos principales más un experto compartido, lo que resulta en aproximadamente 2,5B parámetros activos sobre un total de 15B. La atención incorpora compuertas (gated attention). El GGUF utiliza el identificador de arquitectura `minicpm5_moe`, soportado por llama.cpp a partir de la versión b12847.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada: no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. El paquete Loom en sí no implica reentrenamiento; se limita a generar programas de ejecución para el runtime hrx-loom a partir del GGUF oficial, con comprobación de integridad sha256 de los ficheros fuente mediante `loom-fetch`.

## Capacidades

- Generación de texto: modelo solo de texto, sin soporte de imagen ni audio (marcado como "not applicable" en la model card).
- Razonamiento con modo thinking: activado por defecto; se desactiva mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling: utiliza el formato XML nativo de MiniCPM5 (`<function name=...><param name=...>`), con `call_format=minicpm5`; las pruebas de humo de `tool_calls` al estilo OpenAI pasan.
- API compatible con OpenAI: expone `/v1/chat/completions`.
- Concurrencia: soporta 4 peticiones concurrentes.
- Salida máxima: 4.096 tokens por petición (preset `max_tokens`).
- Capacidades multilingües: no disponible (los idiomas no están documentados).
- Sin decodificación especulativa, sin razonamiento por esfuerzo configurable y sin muestreo verificado (marcado como "not determined").

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el paquete permite servir un MoE de 15B en una GPU integrada Radeon 8060S con 65.536 tokens de contexto por petición, adecuado para conversaciones multi-turno largas sin depender de la nube.
- Automatización con tool calling: el soporte de XML nativo de MiniCPM5 permite construir agentes que invoquen funciones externas (APIs, bases de datos) mediante el endpoint compatible con OpenAI, integrándose en flujos existentes.
- Procesamiento de documentos largos: con 65.536 tokens servidos por petición, se pueden resumir o analizar informes extensos en una sola pasada, con velocidades de prefill de 1.519 a 3.231 tok/s según el tamaño del documento.
- Evaluación de runtimes alternativos: sirve como banco de pruebas para comparar Loom frente a llama.cpp en GPUs AMD, gracias a las métricas de decode y prefill publicadas y a las puertas de corrección.
- Prototipado de agentes multi-paso: el modo thinking activado por defecto y el bucle de tool calling permiten construir razonamiento encadenado con llamadas a herramientas, aunque la puerta `agent` no tiene golden de llama.cpp re-ejecutado.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre hardware de consumo, es apto para procesar datos sensibles sin salida a servicios externos.
- Servicio de baja concurrencia: con 4 peticiones concurrentes y un rendimiento agregado de 172 tok/s en 4 streams, encaja en escenarios de equipo pequeño o uso personal más que en producción de alta carga.

## Benchmarks y rendimiento

Rendimiento medido en Loom sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Pop!_OS 24.04, hrx-loom 0.3.0, thinking desactivado, espera activa y sin drafting. Roofline calculado a 228 GB/s y 44 TFLOP/s sostenidos a 85 W. Contexto servido: 65.536.

| Metrica | Loom | Roofline | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 105,3 | 144,8 | 73 % |
| Decode tok/s, contexto 2k | 90,7 | 139,7 | 65 % |
| Decode tok/s, contexto 32k | 43,4 | 91,5 | 47 % |
| Prefill tok/s, documento 1k | 3.227,4 | 9.312,2 | 35 % |
| Prefill tok/s, documento 2k | 3.231,8 | 8.879,2 | 36 % |
| Prefill tok/s, documento 8k | 2.779,2 | 6.942,3 | 40 % |
| Prefill tok/s, documento 16k | 2.179,7 | 5.378,1 | 41 % |
| Prefill tok/s, documento 32k | 1.519,1 | 3.707,4 | 41 % |
| 4 streams, decode agregado tok/s | 172,0 | 569,7 | 30 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección registradas muestran: `kernel_tests` pasa 65/65; `agent` y `agent_think_off` con `chat_verify` exacto pero sin golden de llama.cpp re-ejecutado; el resto de puertas (`golden`, `compare`, `consistency`, `sampling`, `logits`) sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete está diseñado para Strix Halo con memoria unificada y `--pool_backing=fixed` (pool de memoria comprometido por adelantado).
- GPU objetivo: AMD Radeon 8060S (gfx1151) en Ryzen AI Max+ 395. No se documenta soporte para otras GPU.
- GPU de consumo: el hardware de referencia es una GPU integrada AMD de consumo; no se indican requisitos para NVIDIA ni otras GPU.
- Despliegue: exclusivamente mediante hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` y `loom-serve`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en este paquete.
- Latencia y throughput: decode de 105,3 tok/s con prompt corto y 43,4 tok/s a 32k de contexto; prefill de 3.231,8 tok/s a 2k y 1.519,1 tok/s a 32k; 172 tok/s agregados con 4 streams.
- Restricción de concurrencia: 4 peticiones simultáneas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-loom (este paquete) | 15B | 2,5B | 524.288 nativo / 65.536 servido | Apache 2.0 | Loom (AMD Strix Halo) |
| openbmb/MiniCPM5-15B-A2.5B-GGUF (base) | 15B | 2,5B | 524.288 nativo | Apache 2.0 | llama.cpp (≥ b12847) |
| openbmb/MiniCPM5-15B-A2.5B | 15B | 2,5B | 524.288 nativo | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo frente a alternativas de la misma categoría. La comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo solo de texto: sin visión ni audio.
- Varias puertas de corrección no tienen evidencia registrada (`golden`, `compare`, `consistency`, `sampling`, `logits`), por lo que la equivalencia con llama.cpp no está verificada en esos aspectos.
- El muestreo está marcado como "not determined" en la model card.
- Sin decodificación especulativa ni razonamiento por esfuerzo configurable.
- Concurrencia limitada a 4 peticiones y salida máxima de 4.096 tokens por petición.
- El paquete está atado a hrx-loom 0.3.0 y a hardware AMD Strix Halo (gfx1151); no se documenta portabilidad a otras GPU o runtimes.
- Idiomas soportados no documentados; riesgo de comportamiento irregular en lenguas distintas del inglés o chino.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime Loom por separado.
- El autor del paquete es un usuario individual (johnlockejrr), no el equipo de OpenBMB; la calidad del empaquetado no está respaldada por el desarrollador original.

## Enlaces

- Paquete Loom: https://huggingface.co/johnlockejrr/MiniCPM5-15B-A2.5B-loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Runtime hrx-loom: https://github.com/ROCm/hrx-system
