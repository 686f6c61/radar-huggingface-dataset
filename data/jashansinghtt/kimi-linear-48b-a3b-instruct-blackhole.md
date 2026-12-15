# jashansinghTT/kimi-linear-48b-a3b-instruct-blackhole

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue de `moonshotai/Kimi-Linear-48B-A3B-Instruct` (Moonshot AI) preparado por el usuario `jashansinghTT` para hardware Tenstorrent Blackhole (placas p300 y p300x2). Los pesos son los originales sin modificar; lo que aporta el paquete es la integración con el stack `tt-metal`, `vllm-tt-plugin` y `tt-model-manager` 0.1.0 para servir el modelo mediante una API compatible con OpenAI.

El modelo base es un decoder híbrido de tipo Kimi Delta Attention (KDA) más Multi-head Latent Attention (MLA) con mezcla de expertos: 48.000 millones de parámetros totales, 3.000 millones activos y 256 expertos. Soporta una ventana de contexto de 131.072 tokens y está orientado a chat general y asistencia con tool calling en formato Kimi-K2.

Su relevancia radica en que permite ejecutar un MoE de 48B en aceleradores Tenstorrent en lugar de GPU NVIDIA, con perfiles de servicio documentados (p300x2 validado, p300 no validado) y métricas de latencia publicadas para distintos tamaños de prompt y niveles de concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder híbrido Kimi Delta Attention (KDA) + MLA, mezcla de expertos (MoE) |
| Parametros totales | 48B |
| Parametros activos | 3B |
| Longitud de contexto | 131.072 tokens (perfil p300x2); 65.536 tokens en perfil p300 (no validado) |
| Tipos de cuantizacion | Precisión bfp8_kvbfp8 en el perfil validado; no se documentan otras |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pesos de `moonshotai/Kimi-Linear-48B-A3B-Instruct` descargados aparte (repo de 7,7 GB con código y manifiesto del contenedor) |

## Arquitectura y entrenamiento

El modelo base combina Kimi Delta Attention (una variante de atención lineal con estado recurrente) con Multi-head Latent Attention y una capa de mezcla de expertos de 256 expertos, de los que se activan 3B parámetros por token. Esta combinación busca reducir el coste de atención en contextos largos manteniendo capacidad de razonamiento. El paquete distribuido aquí no modifica pesos ni añade entrenamiento: es un empaquetado de inferencia.

El paquete se construyó con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1) sobre `vllm` v0.26.0, `vllm-tt-plugin` y `tt-metal` (checkout local con cambios sin commitear, commit no publicado). El servidor expone chat completions, completions y `/v1/models` en el puerto 20000, con parser de tool calling `kimi_k2`. La primera ejecución compila kernels para el dispositivo, lo que tarda varios minutos.

## Capacidades

- Generación de texto y chat multi-turno con contexto de hasta 131.072 tokens en p300x2.
- Razonamiento con cadena de pensamiento (chain-of-thought), con respuestas largas que en evaluación superaron a menudo el límite de tokens de salida.
- Tool calling / function calling en formato Kimi-K2: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- API compatible con OpenAI (chat completions, completions, listado de modelos).
- Capacidades multilingües: no documentadas en la información disponible.
- Solo texto; no hay entrada de imagen.
- Despliegue en Tenstorrent p300x2 (4 chips, TP4) y p300 (2 chips, TP2, no validado).

## Casos de uso

- Asistencia de chat general vía API compatible con OpenAI: se levanta el servidor con `tt serve` y se consume desde cualquier cliente OpenAI, con 32 usuarios concurrentes en el perfil p300x2.
- Agentes con tool calling: el parser `kimi_k2` permite que el modelo emita llamadas a herramientas y encadene pasos en flujos de automatización.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite analizar contratos, informes o bases de código extensas en una sola petición (medido hasta 65.536 tokens de entrada).
- Evaluación de modelos en hardware no-NVIDIA: útil para equipos que quieren comparar rendimiento de un MoE de 48B en Tenstorrent frente a GPU.
- Prototipado de aplicaciones de razonamiento: el modo chain-of-thought sirve para tareas de análisis y preguntas de dominio, siempre con `max_tokens` amplio.
- Servicio interno de generación de texto en entornos con QuietBox 2: el perfil por defecto está pensado para este hardware con 32 secuencias simultáneas.

## Benchmarks y rendimiento

| Eval | Este paquete (p300x2) | Solo respuestas completadas | Referencia (model card original) | Prompts |
|---|---|---|---|---|
| MMLU-Pro (5-shot CoT) | 49,0 | 69,2 | 51,0 | 294 |
| GPQA Diamond (0-shot CoT) | 61,7 | 78,7 | No publicado | 149 |

| Perfil | ISL | OSL | Concurrencia | N | TTFT (ms) | Prefill tok/s/u | Decode tok/s/u | E2EL (s) |
|---|---|---|---|---|---|---|---|---|
| p300x2 | 128 | 128 | 1 | 4 | 713 | 180 | 21,4 | 6,66 |
| p300x2 | 128 | 128 | 32 | 128 | 21.969 | 6 | 12,8 | 31,88 |
| p300x2 | 1.024 | 256 | 1 | 4 | 1.833 | 559 | 21,3 | 13,81 |
| p300x2 | 16.384 | 256 | 1 | 2 | 35.438 | 462 | 21,0 | 47,55 |
| p300x2 | 65.536 | 256 | 1 | 1 | 152.416 | 430 | 20,3 | 164,96 |

Evaluado con lm-evaluation-harness 0.4.10 a través del endpoint de chat, una muestra por pregunta, semilla 42, salida limitada a 2.048 tokens en MMLU-Pro y 4.096 en GPQA. Las respuestas que alcanzaron el límite cuentan como incorrectas en la primera columna. Velocidades medidas en un QuietBox 2 en septiembre de 2026.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300x2 (dos placas, 4 chips, TP4) o p300 (una placa, 2 chips, TP2).
- Perfil p300x2 (por defecto): `max_num_seqs` 32, `max_model_len` 131.072, precisión bfp8_kvbfp8, validado.
- Perfil p300: `max_num_seqs` 16, `max_model_len` 65.536; declarado para hosts físicos p300, no arranca en QuietBox 2 y no completó ninguna petición en pruebas.
- No hay datos de despliegue en GPU NVIDIA, llama.cpp, Ollama ni TGI: el paquete está atado a Tenstorrent.
- Requisitos de software: Docker, CLI `tt` (`uv tool install tenstorrent`) o `tt-model`, y descarga de pesos de `moonshotai/Kimi-Linear-48B-A3B-Instruct` en la caché de Hugging Face (no incluidos en la imagen).
- Latencia: TTFT de 713 ms con prompt de 128 tokens y un usuario; sube a unos 22 s con 32 usuarios concurrentes. Decode de 20-21 tok/s por usuario en baja concurrencia, 12,8 tok/s a 32 usuarios.
- Arranque: la primera ejecución compila kernels y tarda varios minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Instruct (paquete p300x2) | 48B totales / 3B activos | 131.072 | MIT | Tenstorrent p300x2 (validado), p300 (no validado) |
| moonshotai/Kimi-Linear-48B-A3B-Instruct (original) | 48B / 3B activos | 131.072 | MIT | Pesos en Hugging Face, despliegue en GPU con vLLM |
| Otros MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría no está documentada en la información disponible; el único punto de referencia es la model card original, que publica 51,0 en MMLU-Pro frente a 49,0 de este paquete.

## Limitaciones y advertencias

- Solo el perfil p300x2 está validado; el perfil p300 no completó ninguna petición y no debe usarse.
- Las respuestas de cadena de pensamiento son largas: 86 de 294 en MMLU-Pro y 55 de 149 en GPQA superaron el límite de salida. Hay que configurar `max_tokens` con holgura.
- El TTFT crece rápido con la concurrencia: unos 22 s para un prompt de 128 tokens con 32 usuarios.
- Los prompts de más de 1.000 tokens solo se midieron con un usuario, y no se midieron contextos por encima de 65.536 tokens.
- Solo texto; sin entrada de imagen.
- El paquete depende de un checkout local de `tt-metal` y `vllm-tt-plugin` con cambios sin commitear, lo que reduce la reproducibilidad.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base.
- Licencia MIT, permisiva para uso comercial, pero el paquete está restringido de facto al hardware Tenstorrent.

## Enlaces

- Repositorio del paquete: https://huggingface.co/jashansinghTT/kimi-linear-48b-a3b-instruct-blackhole
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- vLLM v0.26.0: https://github.com/vllm-project/vllm/releases/tag/v0.26.0
- Discusiones del paquete: https://huggingface.co/jashansinghTT/kimi-linear-48b-a3b-instruct-blackhole/discussions
