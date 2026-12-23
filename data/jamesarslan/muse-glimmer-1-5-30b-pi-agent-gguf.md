# jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Pi-Agent-GGUF es una cuantización GGUF en formato Q4_K_M (15,77 GiB) del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por el desarrollador independiente James Arslan. Se trata de un modelo de texto conversacional orientado a agentes de programación (coding agents), con especial énfasis en tool calling, function calling y flujos de trabajo multi-paso tipo SWE-agent. La cuantización incorpora, fusionada en los pesos antes de cuantizar, una actualización LoRA (Pi-Agent v4, r=16, α=32) entrenada mediante DPOP con consenso QR-SVD de tres semillas.

El modelo está pensado para inferencia local en Apple Silicon (Metal) y en GPUs de consumo como la RTX 5090, con soporte declarado de decodificación especulativa DFlash y de proyector de visión BF16 (multimodal). Su relevancia actual radica en que ofrece un agente de programación de ~27,9 mil millones de parámetros ejecutable en un MacBook con 48 GB de memoria unificada, con un rendimiento medido de 20-35 tok/s en decodificación y una tasa de acierto del 100% en 20 sondas de flujo de trabajo de agente.

La ficha se centra en la versión GGUF publicada por jamesarslan; los datos de arquitectura interna del modelo base no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles; el modelo base es de tipo multimodal con proyector de visión) |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuración recomendada con caché KV Q8_0) |
| Tipos de cuantizacion | Q4_K_M (única incluida en este repo, 15,77 GiB); el modelo base ofrece otras cuantizaciones en repos de terceros (p. ej. UD-Q4_K_XL) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión BF16 en repo separado |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B (número de capas, atención, tipo de normalización, etc.). Se sabe que es un modelo multimodal con capacidad de visión, ya que la receta de despliegue utiliza un proyector de visión BF16 (`mmproj-Muse-Glimmer-1.5-30B-BF16.gguf`) y el pipeline se etiqueta como text-generation con soporte de visión.

El proceso de entrenamiento de esta variante concreta consiste en la fusión de un adaptador LoRA (Pi-Agent v4, rango r=16, α=32) sobre los pesos BF16 completos del modelo base antes de cuantizar una sola vez a Q4_K_M. El adaptador se entrenó con DPOP (Dual-Gate OC-MC-DPOP) usando consenso QR-SVD de tres semillas, y abarca 416 módulos de texto (832 tensores). La model card menciona además el uso de decodificación especulativa DFlash (DFlash 2) como técnica de aceleración en inferencia, con un modelo borrador específico (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales más allá del DPOP del adaptador.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento configurable (`--reasoning-effort` con niveles low, high y xhigh).
- Tool calling y function calling, con soporte explícito de MCP (Model Context Protocol).
- Comportamiento de agente de programación (coding agent, SWE-agent) con razonamiento multi-paso y adaptador de harness (Pi coding agent, Oh-My-Pi/OMP).
- Capacidad multimodal de visión mediante proyector BF16 (según la receta de despliegue y las etiquetas del repo).
- Flujos de trabajo de agente recurrentes: fan-out paralelo, búsqueda de investigación, abstención por guardrail y auditoría de código (los cuatro tipos de sonda evaluados).
- Decodificación especulativa DFlash para acelerar la generación en Apple Silicon.
- No se declara soporte de audio ni de otros idiomas distintos del inglés.

## Casos de uso

- Agente de programación local en Mac: el modelo puede ejecutarse en un M3 Max de 48 GB con `llama-server` y gestionar tareas de edición de código, auditoría y ejecución de herramientas mediante MCP, con un arranque en frío de 4,1 s y un consumo de 23,13 GiB de RSS. Es adecuado porque el adaptador Pi-Agent v4 está entrenado específicamente para harness de agentes de código.
- Asistente de investigación con búsqueda y abstención: las sondas `research_search` y `guardrail_abstain` verifican que el modelo busca información y se abstiene cuando corresponde; puede integrarse en pipelines que requieran citar fuentes o rechazar peticiones fuera de alcance.
- Atención al cliente técnica multi-turno: con 131.072 tokens de contexto y caché KV Q8_0, el modelo mantiene conversaciones largas con historial de tickets y documentación técnica, aunque limitado al inglés.
- Automatización de auditoría de código en CI/CD: el modelo puede revisar diffs y señalar problemas mediante tool calling, integrándose como paso de revisión en pipelines de integración continua con llama.cpp o vLLM.
- Orquestación de agentes en paralelo: con `-np 2` el modelo mantiene 18,37 tok/s agregados en effort high, lo que permite atender dos flujos de agente concurrentes en un único equipo Apple Silicon.
- Análisis de capturas y documentación visual: gracias al proyector de visión BF16, puede describir diagramas o pantallas dentro de un flujo de agente de programación (por ejemplo, interpretar un error mostrado en una captura).
- Evaluación de modelos en local sin conexión: al ser un GGUF autocontenido con licencia Apache 2.0, sirve para probar agentes en entornos aislados o con requisitos de privacidad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en Apple M3 Max 48 GB con Metal, DFlash, proyector de visión BF16, contexto de 131.072 y caché KV Q8_0:

| Slots (-np) | Effort | Sondas superadas | Decode mediano (tok/s) | Prompt mediano (tok/s) | Salida agregada (tok/s) | Tiempo total |
|---:|---|---:|---:|---:|---:|---:|
| 1 | low | 4/4 | 34,74 | 174,75 | 19,43 | 51,9 s |
| 1 | high | 4/4 | 27,17 | 131,50 | 18,75 | 146,7 s |
| 1 | xhigh | 4/4 | 20,42 | 136,20 | 13,48 | 205,8 s |
| 2 | low | 4/4 | 13,28 | 77,72 | 15,16 | 67,2 s |
| 2 | high | 4/4 | 13,66 | 63,92 | 18,37 | 134,9 s |

Resumen agregado: 20/20 sondas superadas (100%) en las cinco configuraciones. Arranque en frío de 4,1 s y 23,13 GiB de RSS con `-np 1`; 3,0 s y 23,07 GiB con `-np 2`.

El autor aclara que el benchmark de precisión completo de 488 ítems (411/488, +3,69 pp, p_Holm = 0,00333, +10 pp en BFCL) se evaluó en RTX 5090 con UD-Q4_K_XL y LoRA en tiempo de ejecución, no sobre esta versión GGUF fusionada; la reevaluación completa tras la fusión queda como trabajo pendiente.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo Q4_K_M ocupa 15,77 GiB; en la receta de M3 Max el proceso consume 23,13 GiB de RSS incluyendo contexto de 131.072 tokens y caché KV Q8_0.
- GPU recomendadas: Apple M3 Max de 48 GB (medido), NVIDIA RTX 5090 (mencionada para la edición LoRA en tiempo de ejecución).
- GPU de consumo: cabe en GPUs con 24 GB o más de VRAM en cuantización Q4_K_M; el autor no publica mediciones en RTX 4090 ni en GPUs de 16 GB.
- Despliegue: llama.cpp (`llama-server`), con soporte de `--jinja`, `-ngl 999`, `-fa on`, caché KV `q8_0` y `--cache-reuse 256`; también etiquetado como compatible con endpoints. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 34,74 tok/s (low), 27,17 tok/s (high) y 20,42 tok/s (xhigh) en decodificación de un solo slot en M3 Max 48 GB con DFlash; 18,37 tok/s agregados con dos slots en high.
- Nota de despliegue: cargar el GGUF directamente sin `--lora`, ya que el adaptador está fusionado en los pesos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Los únicos puntos de referencia son las variantes del propio autor: la edición LoRA en tiempo de ejecución (`jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA`, UD-Q4_K_XL + PEFT BF16 para RTX 5090) y las cuantizaciones de terceros del modelo base (`unsloth/Muse-Glimmer-1.5-30B-GGUF`). No se dispone de datos de otros modelos de ~30 B orientados a agentes de programación para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Idioma: solo inglés; no se declara soporte multilingüe, lo que limita su uso en castellano.
- Benchmark de precisión incompleto: el resultado de 488 ítems (411/488) corresponde a otra variante (RTX 5090 con LoRA en tiempo de ejecución), no a este GGUF fusionado; la verificación completa tras la fusión está pendiente.
- Riesgo de alucinación: no se documentan tasas de alucinación; como agente de código, los errores en tool calling pueden propagarse a acciones reales.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero los pesos base son de meta-models/Muse-Glimmer-1.5-30B y conviene verificar sus términos; el autor no detalla restricciones adicionales.
- Configuración delicada: aplicar `--lora` sobre este GGUF duplicaría la actualización de pesos; además, el rendimiento medido depende de DFlash y de la caché KV Q8_0, por lo que sin esas optimizaciones el throughput será menor.
- Contexto: los 131.072 tokens se logran con caché KV Q8_0; con caché en BF16 el consumo de memoria crecería y podría no caber en 48 GB.
- Datos de arquitectura del modelo base ausentes: no se dispone de número de capas, cabezas ni detalles de entrenamiento, lo que dificulta evaluar su comportamiento fuera de los casos medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edición LoRA en tiempo de ejecución: https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA
- Cuantizaciones de terceros (DFlash y proyector de visión): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Artículo de investigación: https://jamesarslan.com/rtx-5090-local-agents
- PDF del estudio: https://jamesarslan.com/research/muse/study.pdf
- Receta para Mac: https://github.com/jamesarslan/local-ai-coding-setup/blob/master/recipe/muse-glimmer-1.5/mac.md
- Resultados de velocidad: https://github.com/jamesarslan/local-ai-coding-setup/blob/master/results/rtx5090-2026-study/audit/speed.json
