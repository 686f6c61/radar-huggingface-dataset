# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo DeepSeek-V4.1-Flash-1214, realizada por el usuario hletrd y publicada en Hugging Face. Se trata de un checkpoint "abliterated" (con las direcciones de rechazo ortogonalizadas) pensado para ejecutarse en Apple Silicon mediante la librería oMLX, con un tamaño de 381,07 GB y 112.073.615.154 parámetros totales según los metadatos del Hub.

El modelo base, DeepSeek-V4.1-Flash-1214, es un modelo multimodal de DeepSeek AI (pipeline image-text-to-text) que según su model card alcanza un rendimiento comparable a modelos open source de varios tamaños mayores en benchmarks de agentes de código y tareas de horizonte largo (Terminal-Bench 4.1, SWE-sweep, OSWorld V2.1, THU-ResearchMath), aunque aún por detrás de los modelos propietarios líderes. La versión aquí descrita aplica cuantización agresiva (3 bits afines en expertos enrutados, 4 bits en tablas Engram, precisión original en proyecciones densas, capas MTP y encoder de visión) para entornos con memoria limitada.

Es relevante ahora porque demuestra que es viable desplegar un modelo de más de 100.000 millones de parámetros en hardware Apple Silicon con una pérdida de calidad medida (KL medio de 0,093342 frente al checkpoint sin cuantizar), además de ofrecer una variante sin mecanismos de rechazo para investigación en seguridad y alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE), capas Engram y capas MTP; layout `omlx_deepseek_v41` v1 |
| Parametros totales | 112.073.615.154 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afines en expertos enrutados; 4 bits afines en tablas Engram; precisión original en proyecciones densas, capas MTP y encoder de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora capas Engram y capas MTP (multi-token prediction), según se desprende de la descripción del checkpoint cuantizado. La model card del base menciona además "hyper-connection layout" y un encoder de visión, lo que confirma su naturaleza multimodal (image-text-to-text). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada.

La innovación técnica destacable de esta versión es el proceso de abliteración: ortogonalización direccional en las capas L8 a L39 (rango 10, 12.352 tensores en la salida de atención, down-projection del experto compartido y down-projections de expertos enrutados), dejando intactos embeddings, encoder de visión, capas MTP y tablas Engram. Según la model card, esto reduce la tasa de rechazo en HarmBench del 85,5 % al 0,5 %, con un KL medio de 0,0384 respecto al modelo original y una sanity check de 5/5. La cuantización MLX 3-bit introduce un KL medio adicional de 0,093342 frente al checkpoint sin cuantizar, con un Top-1 de 89,59 % en WikiText-2 y 90,40 % en chat.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de visión intacto en la cuantización.
- Razonamiento de nivel investigación en matemáticas (evaluado en THU-ResearchMath).
- Agentes de código y tareas de horizonte largo (Terminal-Bench 4.1, SWE-sweep).
- Uso de herramientas en paralelo (parallel tool calling), que según la model card reduce los viajes de ida y vuelta de llamadas a herramientas y el tiempo de espera.
- Modo de razonamiento con etiquetas think (mencionado en la model card como "Think").
- Capacidades de agente de escritorio y sistema operativo (OSWorld V2.1).
- Multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código autónomos: el modelo base obtiene 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, por lo que puede integrarse en pipelines de resolución de incidencias y tareas de ingeniería de software de varios pasos con llamadas a herramientas en paralelo.
- Automatización de tareas de escritorio: con 83,3 en OSWorld V2.1, es adecuado para agentes que operan interfaces gráficas y flujos de trabajo de sistema operativo.
- Investigación matemática asistida: el resultado de 65,7 en THU-ResearchMath lo hace útil para exploración de problemas de nivel investigación, siempre con verificación humana.
- Investigación en seguridad y alineación: la variante abliterated (0,5 % de rechazo en HarmBench) permite estudiar comportamientos sin mecanismos de rechazo en entornos controlados.
- Despliegue local en Apple Silicon: con 381,07 GB (240,16 GiB sin Engram) y cuantización de 3 bits, está pensado para equipos Mac con memoria unificada muy alta, no para servidores GPU convencionales.
- Evaluación de cuantización: el checkpoint incluye métricas de divergencia KL y Top-1 que permiten comparar el impacto de la cuantización de 3 bits frente a versiones de mayor precisión en tareas de chat y texto.
- Asistentes conversacionales multimodales: al conservar el encoder de visión a precisión original, puede emplearse en diálogos que combinan imagen y texto.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 según su model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Métricas de la cuantización y abliteración (checkpoint MLX 3-bit):

| Variante | Tamano | KL medio | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| MLX 3-bit | 381,07 GB | 0,093342 | 0,127392 / 89,59 % | 0,057734 / 90,40 % | 0,094901 / 87,52 % |

Tasas de rechazo tras abliteración: HarmBench 0,5 % (1/200) en el checkpoint sin cuantizar y 0,0 % (0/200) tras cuantizar; Think 0,0 % (12/30 y 13/30 cerrados). Sanity check: 5/5 en ambas variantes.

## Requisitos de hardware

- VRAM/memoria: 381,07 GB de pesos (240,16 GiB sin Engram); requiere memoria unificada de Apple Silicon de al menos ese orden, por lo que solo es viable en configuraciones Mac de gama más alta (Mac Studio o Mac Pro con memoria unificada muy grande).
- GPU recomendadas: no está pensado para GPUs NVIDIA; el formato MLX y la librería oMLX apuntan exclusivamente a Apple Silicon. No disponible para A100, H100 o RTX 4090.
- Cabe en GPU consumer: no, ni en RTX 4090 ni en GPUs de consumo convencionales.
- Opciones de despliegue: oMLX (0.8.6rc2+ o HEAD con soporte `deepseek_v41` y MTP activado). No es compatible con mlx-lm estándar (sin capas Engram) ni con mlx-vlm (layout de hyper-connection distinto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit | 112.073.615.154 | no disponible | KL 0,093342; HarmBench 0,0 % | MIT | Hugging Face (hletrd) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3 | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1: 39,2; OSWorld V2.1: 74,9 | MIT | Hugging Face (deepseek-ai) |
| Minimax M4 | no disponible | no disponible | Terminal-Bench 4.1: 56,6; OSWorld V2.1: 80,0 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | Terminal-Bench 4.1: 68,2; OSWorld V2.1: 79,6 | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo (HarmBench 0,5 % en el checkpoint sin cuantizar, 0,0 % tras cuantizar), lo que implica riesgo de generar contenido dañino o inapropiado; no es apto para producción sin filtros externos.
- La cuantización de 3 bits introduce una divergencia medible (KL medio de 0,093342, Top-1 de 87,52 % en held-out), por lo que puede degradar tareas sensibles a precisión.
- El despliegue está restringido a oMLX en Apple Silicon; no funciona con mlx-lm estándar ni mlx-vlm, lo que limita la portabilidad.
- El tamaño de 381,07 GB exige hardware de memoria unificada muy alta; no es desplegable en GPUs convencionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas específicas para esta variante.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Aunque la licencia es MIT, el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- Los benchmarks del modelo base corresponden a la versión sin cuantizar; el rendimiento real de esta variante de 3 bits puede ser inferior.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
