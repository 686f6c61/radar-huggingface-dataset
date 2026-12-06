# moconnor/qwen4-35b-a3b-qb2-regen

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo imagen-texto desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto, `moconnor/qwen4-35b-a3b-qb2-regen`, no es una versión nueva del modelo en sí, sino un paquete de despliegue ("bundle" v6) creado por el usuario moconnor para ejecutar el modelo sobre hardware Tenstorrent Blackhole QuietBox 2 mediante un motor de inferencia bare-metal en C++20 llamado `tt-lab`. El repositorio contiene el bundle de gestión, el árbol de código fuente C++20 y el firmware embebido, pero no los pesos del modelo, que se distribuyen por separado en `moconnor/Qwen4-35B-A3B-QB2-ttq` (unos 42 GB en formato pre-cuantizado).

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), con capacidades de visión (pipeline image-text-to-text). Según la model card, la arquitectura combina Gated DeltaNet y atención dispersa QSA, e incorpora decodificación especulativa mediante DFlash2 + SAM y MTP adaptativo (Multi-Token Prediction).

La relevancia de este repositorio es fundamentalmente de infraestructura: demuestra la ejecución del modelo sobre aceleradores Tenstorrent con un motor sin Python, sin PyTorch y sin TT-Metal, con cifras de rendimiento competitivas frente a una NVIDIA RTX PRO 6000 Blackwell con SGLang. Está pensado para quienes despliegan Qwen4-35B-A3B en hardware Blackhole QuietBox 2 y necesitan una ruta de serving compatible con la API de OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet y atención dispersa QSA; multimodal (visión + texto) |
| Parámetros totales | 35B (según nombre del modelo) |
| Parámetros activos | ~3B (sufijo A3B) |
| Longitud de contexto | Hasta 262.144 tokens (256K) en el servidor; evaluado hasta 128K en benchmarks |
| Tipos de cuantización | Pesos pre-cuantizados en formato TTQ (bundle separado); tabla PLE en BFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TTQ (pesos pre-cuantizados para Tenstorrent); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La model card menciona explícitamente la combinación de Gated DeltaNet (una variante de atención lineal con estado recurrente) y atención dispersa QSA (Query Sparse Attention), lo que sugiere una arquitectura híbrida orientada a eficiencia en contextos largos. Incluye una torre de visión para entrada de imágenes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO en la información proporcionada.

Este repositorio concreto no reentrena el modelo: empaqueta un motor de inferencia bare-metal en C++20 (`tt-lab`) con firmware Blackhole (BRISC/TRISC/ERISC1) embebido, distribuido como bundle v6 de `tt-model-manager`. El motor implementa decodificación especulativa en dispositivo con TP=4 DFlash2 + SAM (por defecto) o MTP-2/1 adaptativo (opcional), precarga compartida de pesos en GDDR6 (30,81 GiB por chip, carga en frío de 8,96 s), DVFS con prefill a 1.100 MHz y decode a 1.350 MHz, y caché de prefijos paginada con copy-on-write de 128 tokens. No requiere Python, PyTorch, TT-Metal, Docker ni toolchain SFPI en el host.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" (etiquetas think) activable.
- Comprensión de imágenes (pipeline image-text-to-text): torre de visión sobre 480 núcleos con soporte multi-imagen y caché de imágenes repetidas.
- Tool calling / function calling en XML estilo `qwen4`, con validación estricta de JSON Schema (Draft 2020-12) en dispositivo.
- Soporte de agentes y razonamiento multi-paso a través de la API compatible con OpenAI/OpenRouter.
- Salida de `logprobs` y `top_logprobs` sobre el vocabulario completo (248.320 tokens) tanto a temperatura 0 como mayor que 0.
- Batching continuo de B=1 a B=8 con contexto de hasta 256K y caché de prefijos (1,65M tokens KV en caché).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Serving compatible con OpenAI en hardware Tenstorrent: desplegar el modelo con `tt-model serve` expone un endpoint en `http://127.0.0.1:20000` compatible con clientes OpenAI, útil para integrar en aplicaciones existentes sin reescribir el cliente.
- Atención al cliente multi-turno: el contexto de hasta 256K tokens y la caché de prefijos paginada permiten mantener conversaciones largas con historial extenso sin recargar el contexto en cada turno.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, formularios o diagramas dentro de un pipeline image-text-to-text.
- Agentes con tool calling: el soporte de function calling XML con validación de JSON Schema en dispositivo facilita la construcción de agentes que invocan APIs externas de forma fiable.
- Razonamiento matemático y analítico: el modo thinking y los resultados reportados en AIME 2025 (83,3%) lo hacen adecuado para tareas de resolución de problemas paso a paso.
- Despliegue en entornos con restricciones de suministro de GPU: al ejecutarse sobre Blackhole QuietBox 2 sin dependencias de CUDA, PyTorch ni Docker, encaja en infraestructuras que priorizan eficiencia energética y coste por token.
- Evaluación comparativa de hardware: el bundle incluye utilidades de verificación (`tt-model check`) para validar texto, herramientas y visión, útil en laboratorios que comparan aceleradores.

## Benchmarks y rendimiento

Los datos de la model card corresponden a serving (SPEED-Bench low_entropy, caché en frío, thinking ON, T=1.0, top_p=0.95, top_k=20, max_tokens=1024).

Rendimiento 8K ISL, B=1..8 (tok/s E2E / decode):

| Configuración | B=1 E2E / Dec | B=4 Agg | B=8 Agg | Potencia (placa) |
|---|---:|---:|---:|---:|
| QuietBox 2 · DFlash2 + SAM | 304,0 / 376,8 | 510,0 | 605,9 | 640–714 W |
| QuietBox 2 · MTP-2/1 | 293,5 / 353,9 | 550,2 | 668,8 | 692–709 W |
| RTX PRO 6000 · NVFP4 + DF2 | 271,1 / 299,8 | 571,4 | 731,4 | 291–399 W |
| RTX PRO 6000 · FP8 + DF2 | 202,4 / 238,1 | 471,6 | 659,6 | 287–386 W |

Decode a B=1 por longitud de contexto (tok/s, TTFT p50):

| Configuración | 1K | 8K | 32K | 128K |
|---|---:|---:|---:|---:|
| QuietBox 2 · DFlash2 + SAM | 439,1 (0,12 s) | 357,0 (0,56 s) | 381,0 (2,23 s) | 392,0 (10,29 s) |
| RTX PRO 6000 · NVFP4 + DF2 | 404,8 (0,06 s) | 296,1 (0,36 s) | 312,2 (1,39 s) | 329,2 (5,68 s) |

Evaluaciones de calidad: AIME 2025 (30 problemas) 83,3% (25/30), con 100% (25/25) en los no truncados. Tool calling: 61/61 en OpenRouter AutoExacto (100%). JSON Schema: 16/16. Visión: PCC 0,999780. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole QuietBox 2 (4× p300c), con KMD >= 2.11.0.
- Memoria: 30,81 GiB por chip de GDDR6 para los pesos (límite 31,0 GiB); >= 32 GiB de RAM de host para la tabla PLE en BFP8 mapeada en memoria.
- Pesos: descarga separada de ~42 GB desde `moconnor/Qwen4-35B-A3B-QB2-ttq`; el bundle de gestión ocupa unos 20 MB.
- No cabe en GPU de consumo: no es un modelo para RTX 4090 ni similares; requiere el acelerador Tenstorrent.
- Despliegue: `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`). No usa vLLM, llama.cpp, Ollama ni TGI en el host, aunque la API expuesta es compatible con OpenAI.
- Potencia: <= 356,1 W por tarjeta a 1 s (<= 704,0 W con dos tarjetas), temperatura ASIC <= 49,8 °C.
- Latencia: TTFT p50 de 0,12 s a 1K y 10,29 s a 128K; prefill de 0,56 s a 8K y 10,29 s a 128K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Rendimiento B=1 (8K) |
|---|---|---|---:|---|---:|
| Qwen4-35B-A3B (este bundle, QuietBox 2) | 35B totales / ~3B activos | 256K | Apache 2.0 | Blackhole QuietBox 2 | 304,0 E2E / 376,8 dec |
| Qwen4-35B-A3B + DFlash2 (RTX PRO 6000 NVFP4) | 35B / ~3B | no disponible | Apache 2.0 | RTX PRO 6000 | 271,1 E2E / 299,8 dec |
| Qwen4-35B-A3B + DFlash2 (RTX PRO 6000 FP8) | 35B / ~3B | no disponible | Apache 2.0 | RTX PRO 6000 | 202,4 E2E / 238,1 dec |

La comparativa disponible se limita a distintas configuraciones del mismo modelo sobre hardware diferente; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un bundle de despliegue, no un modelo entrenado: no contiene pesos y solo funciona sobre hardware Tenstorrent Blackhole QuietBox 2.
- Dependencia de hardware muy específica (4× p300c, KMD >= 2.11.0) y de un gestor concreto (`tt-model-manager` v6); no es portable a GPU convencional.
- Los pesos se distribuyen en un repositorio separado en formato TTQ pre-cuantizado; no hay versiones safetensors ni GGUF publicadas en este bundle.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; conviene validar el comportamiento multilingüe antes de producción.
- Las cifras de rendimiento de la model card son del autor y corresponden a condiciones concretas (SPEED-Bench, caché en frío, thinking ON); pueden no reproducirse en otros entornos.
- Algunas mediciones de contexto largo aparecen marcadas con asterisco (64K*, 128K*) en la model card; verificar su significado exacto antes de asumir el contexto completo.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento debe verificarse también para los pesos base y las dependencias del motor.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moconnor/qwen4-35b-a3b-qb2-regen
- Pesos pre-cuantizados: https://huggingface.co/moconnor/Qwen4-35B-A3B-QB2-ttq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
