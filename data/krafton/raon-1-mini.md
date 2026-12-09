# KRAFTON/Raon-1-mini

## Resumen

Raon-1 mini es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado desde cero por KRAFTON AI, la división de inteligencia artificial de la editora surcoreana de videojuegos KRAFTON. Con 28.800 millones de parámetros totales y 4.300 millones activos por token, se posiciona en la categoría de modelos MoE de tamaño medio con activación reducida, pensado para despliegues con requisitos de memoria contenidos sin renunciar a capacidades de razonamiento y uso agéntico.

El modelo destaca por una arquitectura híbrida de atención que combina 18 capas de Raon Delta Attention (RDA, una variante de Kimi Delta Attention con compuertas de borrado y escritura desacopladas) con 7 capas de Gated MLA, lo que reduce drásticamente el coste de caché KV en contextos largos. Soporta de forma nativa hasta 262.144 tokens de contexto y ofrece seis niveles de esfuerzo de razonamiento seleccionables por petición.

Su relevancia actual radica en tres factores: licencia Apache 2.0 sin restricciones para uso comercial, un rendimiento declarado muy alto en tareas de razonamiento (96,7 en AIME 2026, 86,0 en GPQA Diamond) y un enfoque explícito hacia conversación multilingüe y flujos agénticos, con soporte de tool calling y decodificación especulativa mediante un modelo borrador DFlash2. Además, se distribuye en formatos MXFP8 y NVFP4 que permiten inferencia con contexto completo de 256K en tan solo 20 GiB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (18 capas Raon Delta Attention + 7 capas Gated MLA), 25 capas |
| Parametros totales | 28,8B (28.783.231.202) |
| Parametros activos | 4,3B por token (6 de 128 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MXFP8 y NVFP4 (formatos publicados); cuantizaciones GGUF no disponibles |
| Idiomas soportados | Coreano, ingles, japones, chino, espanol, frances y tailandes |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 32,7 GB) |

## Arquitectura y entrenamiento

Raon-1 mini emplea una arquitectura transformer MoE con un layout híbrido de atención: de las 25 capas totales, 18 usan Raon Delta Attention con estado de tamaño fijo y solo 7 capas mantienen caché KV mediante Gated MLA, con un coste aproximado de 8 KiB por token en BF16. La atención RDA desacopla las compuertas de borrado y escritura de Kimi Delta Attention, lo que según el autor mejora el rendimiento en contexto largo respecto a KDA. El modelo incorpora además Raon-mHC, una versión optimizada de las hyper-connections con restricción de variedad (mHC) de DeepSeek, que reduce el coste computacional y acelera el entrenamiento. La conexión residual usa 4 streams y la función de activación es SiTU-GLU. El modelo no utiliza codificación posicional (NoPE).

La capa MoE cuenta con 128 expertos enrutados de tamaño intermedio 1.088, de los que se activan 6 más un experto compartido por token. El vocabulario es de 259.840 tokens y el LM Head está desacoplado (untied). El tamaño oculto es de 2.560 y hay 40 cabezas de atención tanto en RDA como en Gated MLA. La model card indica que el modelo fue entrenado desde cero, aunque no se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Se menciona soporte de decodificación especulativa mediante un modelo borrador DFlash2 publicado aparte.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento integrado y seis niveles de esfuerzo seleccionables por petición: `none`, `low`, `medium`, `high`, `xhigh` y `max`.
- Razonamiento matemático de competición y científico (resultados declarados en AIME 2026, HMMT Feb 2026 y GPQA Diamond).
- Conversación multi-turno de largo recorrido, con resultados destacados en MultiChallenge (64,9) dentro del grupo de modelos MoE comparados.
- Búsqueda y navegación agéntica (BrowseComp Plus, 55,9).
- Tool calling y function calling para flujos agénticos; compatibilidad declarada con Hermes Agent, Pi y OpenCode.
- Capacidades multilingües en coreano, inglés, japonés, chino, español, francés y tailandés, con especial énfasis en coreano.
- Soporte de decodificación especulativa mediante el modelo borrador DFlash2.
- Inferencia de contexto largo nativo (262.144 tokens) con formatos NVFP4 que reducen el requisito de VRAM.

## Casos de uso

- Atención al cliente en coreano e inglés: el modelo puede gestionar conversaciones multi-turno extensas con un contexto de 262.144 tokens, lo que permite mantener historial de cliente, políticas y documentación en la misma ventana sin truncamientos agresivos.
- Asistentes agénticos con tool calling: integrable en frameworks como Hermes Agent u OpenCode para orquestar llamadas a APIs, consultas a bases de datos y ejecución de tareas en varios pasos, aprovechando los 4,3B de parámetros activos para mantener latencia baja.
- Razonamiento matemático y científico asistido: con el nivel de esfuerzo `max` puede emplearse en tutoría de problemas de competición, verificación de demostraciones o generación de ejercicios con solución razonada, apoyándose en sus resultados declarados en AIME y GPQA.
- Análisis de documentación técnica extensa: gracias al contexto de 256K y al bajo coste de caché KV (solo 7 capas con KV cache), es adecuado para resumir o extraer información de manuales, contratos o repositorios de código completos en una sola pasada.
- Agentes de búsqueda web y síntesis: con soporte para BrowseComp Plus y tool calling, puede construir pipelines de investigación que consulten fuentes, sinteticen resultados y citen evidencia en varios idiomas.
- Despliegue en infraestructura limitada: con el formato NVFP4 y 20 GiB de VRAM es posible servir el modelo con contexto completo en GPUs de gama alta de consumo o profesionales, lo que facilita prototipado y entornos de borde.
- Localización y generación de contenido multilingüe: útil para productos que operan en coreano, japonés, chino, español, francés y tailandés, con especial solidez en coreano según la model card.

## Benchmarks y rendimiento

| Benchmark | Raon-1 mini |
|---|---|
| AIME 2026 | 96,7 |
| HMMT Feb 2026 | 87,1 |
| GPQA Diamond | 86,0 |
| MultiChallenge | 64,9 |
| BrowseComp Plus | 55,9 |

La model card menciona comparaciones con Qwen3.6 35B-A3B, Gemma 4 26B-A4B, Flint (40B-A2.5B) e Inkling 2 Mini, pero los valores numéricos de esos modelos no aparecen en la información disponible, por lo que no se incluyen en la tabla. Tampoco se detallan resultados de MMLU, HumanEval, GSM8K ni SWE-Verified en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: en BF16, el modelo completo ocupa aproximadamente 57,6 GB (28,8B × 2 bytes), más caché KV. En MXFP8, alrededor de 28,8 GB. En NVFP4, aproximadamente 14,4 GB de pesos, y la model card indica que permite inferencia con contexto completo de 256K en 20 GiB de VRAM.
- GPU recomendadas: para BF16, A100 80 GB o H100 80 GB. Para MXFP8, A100 80 GB, H100 o L40S. Para NVFP4, GPU con soporte de FP4 como Blackwell (B200, RTX 5090) o GPUs con 24 GB o más mediante cuantización.
- Cabe en GPU de consumo: sí, en formato NVFP4 en tarjetas con al menos 20-24 GB de VRAM; en MXFP8 requiere tarjetas de 32 GB o más.
- Opciones de despliegue: al ser un modelo con `custom_code` y arquitectura propia, requiere transformers con código remoto habilitado; el soporte en vLLM, llama.cpp, Ollama o TGI no está confirmado en la información disponible. La decodificación especulativa con DFlash2 está soportada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Raon-1 mini | 28,8B / 4,3B | 262.144 | Apache 2.0 | MoE híbrida RDA + MLA, multilingüe con foco en coreano |
| Qwen3.6 35B-A3B | 35B / 3B (aproximado) | no disponible | no disponible | Comparado en la model card; sin cifras publicadas en la información disponible |
| Gemma 4 26B-A4B | 26B / 4B (aproximado) | no disponible | no disponible | Comparado en la model card; sin cifras publicadas en la información disponible |
| Flint (40B-A2.5B) | 40B / 2,5B (aproximado) | no disponible | no disponible | Comparado en la model card; sin cifras publicadas en la información disponible |
| Inkling 2 Mini | no disponible | no disponible | no disponible | Comparado en la model card; sin cifras publicadas en la información disponible |

Los datos de parámetros de los modelos comparables se infieren de sus nombres y no están confirmados en la información disponible; los resultados de benchmarks comparativos no se detallan en el texto proporcionado.

## Limitaciones y advertencias

- No se han publicado detalles sobre sesgos conocidos, composición del dataset de entrenamiento ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mecanismos específicos de mitigación ni tasas de error en tareas factuales.
- El rendimiento multilingüe es desigual: la model card destaca coreano como idioma principal y "sólidas" capacidades en inglés, sin garantías equivalentes para español, francés, tailandés, japonés o chino.
- El contexto máximo de 262.144 tokens puede degradar la calidad en los extremos; no se publican resultados de benchmarks de contexto largo específicos.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo requiere `trust_remote_code` por su arquitectura personalizada, lo que implica ejecutar código del repositorio.
- El soporte en frameworks de inferencia populares (vLLM, llama.cpp, Ollama) no está confirmado, lo que puede limitar el despliegue en producción fuera de transformers.
- Los formatos NVFP4 requieren hardware compatible con FP4; en GPUs sin soporte nativo el rendimiento puede degradarse.
- El modelo se publicó en noviembre de 2026 y se actualizó en diciembre de 2026; su ecosistema y herramientas asociadas pueden ser todavía inmaduros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRAFTON/Raon-1-mini
- Organización KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
- Página corporativa de KRAFTON AI: https://krafton.ai/en/
- Playground de Raon-1 mini: https://raon-console.krafton.ai/playground/guest
- Cuenta de X de KRAFTON AI: https://x.com/Krafton_AI
- Comunidad de Discord: https://discord.gg/sDG7mmZPnc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web corporativa de KRAFTON: https://www.krafton.com/en/
