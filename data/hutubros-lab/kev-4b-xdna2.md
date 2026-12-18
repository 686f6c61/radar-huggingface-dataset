# hutubros-lab/Kev-4B-XDNA2

## Resumen

Kev-4B-XDNA2 es un checkpoint pre-cuantizado en formato `.xdna v1` del modelo jaredpalmer/kev-4b, publicado por hutubros-lab para su uso con el runtime TriHelix v1.0.3 o superior. Kev-4B es un modelo de decisión y clasificación especializado de 4.200 millones de parámetros: en lugar de generar texto token a token, puntúa opciones candidatas en un único forward pass (`usage.output_tokens == 0`) mediante una cabeza de decisión `cls.output` de 512 dimensiones con producto punto.

El checkpoint está optimizado para la NPU AMD XDNA 2 presente en los procesadores Ryzen AI (Strix Point), con las matrices de atención y feed-forward pre-divididas en tiles IRON INT4 de 4 bits alineados a 4096 bytes para que la NPU las transmita sin reempaquetado al cargar. Las embeddings y la cabeza de decisión se mantienen en alta precisión.

Su relevancia radica en que ofrece inferencia de clasificación en NPU consumer de forma directa, con tiempos medidos de 3,53 s en prompt frío de 271 tokens y 0,76 s con caché de prefijo, ejecutándose con un 0 % de uso de GPU. También puede ejecutarse en CPU Zen 5 con AVX-512 VNNI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `qwen35` con 32 capas: 24 Gated DeltaNet + 8 Full-Attention, H=2560, FF=9216; cabeza de decisión `cls.output` [512, 2560] + bias [512] |
| Parametros totales | 4.2B (según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IRON INT4 (backbone, calibración MSE), Q8_0 (embeddings), F32 (cabeza de decisión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xdna v1` (`arch=kev_qwen35`, `recipe=iron_int4_mse_v1`), fichero `Kev-4B-mse.xdna` de 2,53 GB |

## Arquitectura y entrenamiento

El backbone sigue la arquitectura `qwen35` con 32 capas, combinando 24 capas Gated DeltaNet con 8 capas de atención completa, dimensión oculta H=2560 y feed-forward FF=9216. El vocabulario de tokens es de 248.320 entradas con tokenizador BPE embebido. La cabeza de decisión es una matriz `cls.output` de [512, 2560] más un bias de [512], que produce puntuaciones sobre opciones candidatas en un único forward pass sin generación de tokens.

La cuantización del backbone es IRON INT4 con calibración MSE, con métricas de fidelidad reportadas: `avg_cos = 0.996115`, `min_cos = 0.995089` y `avg_rmse = 0.000941`. Las embeddings se almacenan en Q8_0 y la cabeza de decisión en F32 exacto con temperatura T = 2.40605. El checkpoint verifica 598 de 598 tensores alineados a 4096 bytes y checksum FNV-1a `0x4a66c4e49883e812`. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre procesos de RLHF o DPO.

## Capacidades

- Clasificación y decisión sobre opciones candidatas en un único forward pass, sin generación de texto (`usage.output_tokens == 0`).
- Puntuación de opciones mediante cabeza `cls.output` de 512 dimensiones con producto punto.
- Modo de preguntas de tipo `choice` con criterios definidos por el usuario, tal como se muestra en el ejemplo de la model card (enrutado de tickets de soporte).
- Ejecución en NPU AMD XDNA 2 (Ryzen AI, Strix Point) y en CPU Zen 5 con AVX-512 VNNI.
- Servicio vía API HTTP con endpoint `POST /v1/systemone` y caché de prefijos.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el estado del ticket y una pregunta de tipo `choice` con criterios (engineering, billing, general) y devuelve la cola de soporte más adecuada en un único forward pass, sin coste de generación de tokens.
- Clasificación de intenciones en asistentes conversacionales: dado un mensaje del usuario y un conjunto de intenciones candidatas, el modelo puntúa cada opción en una pasada y permite seleccionar la intención con menor latencia que un modelo generativo.
- Triaje de incidencias en producción: con un estado estructurado (servicio, severidad, descripción) y opciones de categoría, el modelo decide la categoría de la incidencia; la caché de prefijos reduce la latencia a 0,76 s en prompts repetidos.
- Sistemas de decisión en el borde (edge) con Ryzen AI: al ejecutarse en la NPU XDNA 2 con 0 % de GPU, es adecuado para portátiles y equipos compactos donde no hay GPU dedicada disponible.
- Clasificación de documentos con criterios definidos: el modelo puede puntuar opciones como categorías documentales, etiquetas de sentimiento o niveles de prioridad definidos por el usuario mediante el campo `criteria`.
- Enrutado de consultas en pipelines de atención al cliente: integrado detrás de un endpoint HTTP (`/v1/systemone`), permite clasificar consultas entrantes antes de derivarlas a un modelo generativo o a un humano, reduciendo el coste total de inferencia.
- Servicio en CPU sin NPU: el modo `trihelix serve-decision cpu` permite desplegar el clasificador en servidores Zen 5 con AVX-512 VNNI cuando no hay NPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Datos de rendimiento medidos por el autor en AMD Ryzen AI 9 HX 370 con 0 % de GPU:

| Escenario | Tiempo |
|---|---|
| `POST /v1/systemone` (prompt frío, 271 tokens) | 3,53 s |
| `POST /v1/systemone` (caché de prefijo, hit) | 0,76 s |

## Requisitos de hardware

- VRAM estimada: no aplica en modo NPU; el checkpoint ocupa 2,53 GB en disco (`Kev-4B-mse.xdna`).
- GPU recomendadas: no se requiere GPU; el autor reporta ejecución con 0 % de GPU.
- NPU: AMD XDNA 2 (Ryzen AI, Strix Point); el autor verificó en Ryzen AI 9 HX 370.
- CPU: modo alternativo en Zen 5 con AVX-512 VNNI, sin NPU requerida.
- Despliegue: runtime TriHelix v1.0.3 o superior, con los comandos `trihelix serve-decision <univ_b16_dir> Kev-4B-mse.xdna 8082 127.0.0.1` (NPU) o `trihelix serve-decision cpu Kev-4B-mse.xdna 8082 127.0.0.1` (CPU).
- Latencia: 3,53 s en prompt frío de 271 tokens y 0,76 s con caché de prefijo, según mediciones del autor.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión y clasificación pre-cuantizados para NPU XDNA 2).

## Limitaciones y advertencias

- El modelo no genera texto: está diseñado exclusivamente para puntuar opciones candidatas en un único forward pass. No es adecuado para tareas generativas.
- El formato de pesos `.xdna v1` es específico del runtime TriHelix; no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- La ejecución en NPU requiere hardware AMD XDNA 2 (Ryzen AI, Strix Point); fuera de ese hardware solo está documentado el modo CPU AVX-512 VNNI.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base.
- No se documenta la longitud de contexto soportada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero el checkpoint depende del modelo base jaredpalmer/kev-4b (Apache-2.0 según la model card).
- El checkpoint fue creado el 2026-12-17 y no se ha actualizado desde entonces.

## Enlaces

- Hugging Face: https://huggingface.co/hutubros-lab/Kev-4B-XDNA2
- Modelo base: https://huggingface.co/jaredpalmer/kev-4b
- Repositorio TriHelix: https://github.com/Mikehutu/trihelix
