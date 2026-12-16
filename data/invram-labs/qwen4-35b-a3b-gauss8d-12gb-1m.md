# InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M

## Resumen

`Qwen4-35B-A3B-Gauss8D-12GB-1M` es una cuantizacion de 2 bits del modelo MoE `Qwen/Qwen4-35B-A3B` publicada por InVRAM-Labs. Su proposito es reducir el peso en GPU de los 35B totales del modelo base (3B activos por token, arquitectura Mixture-of-Experts) a unos 11,98 GB, de modo que el modelo completo y una ventana de contexto de 1M tokens entren en una unica GPU de 12 GB sin descargar capas MoE a CPU.

La ficha se apoya en un formato propietario, `invram-gauss8d` (`.g8d`), y en un runtime propio, `invram-run v0.2.2` (marcado como patent pending), que no es compatible con llama.cpp, vLLM ni Ollama. El autor distribuye dos ediciones: Full-Engram (con un "engram" en RAM de host de 10,56 GB que no consume VRAM) y Zero-Engram (sin ese componente, para equipos con 4-32 GB de RAM).

Es relevante porque propone ejecutar un MoE de 35B con contexto de 1M en hardware de consumo, un escenario que las cuantizaciones GGUF de 2 bits de la misma familia no alcanzan: segun la model card, `UD-IQ2_XXS` ocupa 12,97 GiB y `IQ2_S` 13,76 GiB, ambos por encima de los 12 GB. La contrapartida es la dependencia de un runtime cerrado y de una licencia binaria restrictiva para servir en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de `Qwen/Qwen4-35B-A3B`); cuantizacion 2-bit en formato `invram-gauss8d` (`.g8d`) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base, sufijo A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) declarados |
| Tipos de cuantizacion | 2-bit (formato Gauss8D); el componente Engram usa `engram_int4_*` (4-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los pesos; runtime `invram-run` bajo licencia binaria propia no libre para multi-tenant y multi-GPU |
| Formato de pesos | `.g8d` (invram-gauss8d), con ficheros `*-full-engram.g8d` y `*-zero-engram.g8d`; no es GGUF ni safetensors |
| Tamano del repo | 58,6 GB (incluye ambas ediciones y checksums) |
| Peso en GPU (Full-Engram) | 11,98 GB (10,76 GiB en arranque) + 10,56 GB de Engram en RAM de host |
| Peso en GPU (Zero-Engram) | 11,97 GB (10,75 GiB en arranque), sin componente en RAM |
| Libreria | `invram-gauss8d` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `Qwen/Qwen4-35B-A3B`, un Mixture-of-Experts de 35B parametros totales con 3B activos por token. InVRAM-Labs no modifica la arquitectura del modelo base: comprime los pesos a 2 bits mediante su esquema Gauss8D y anade, en la edicion Full-Engram, un modulo auxiliar cuantizado a 4 bits (`engram_int4_*`) que reside en RAM de host y ocupa 10,56 GB sin consumir VRAM.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; todo ello corresponde al modelo base y no se detalla en la informacion disponible. La innovacion tecnica destacable esta en el runtime, no en el modelo: `invram-run v0.2.2` (patent pending) incluye un wizard de configuracion con deteccion de VRAM y RAM, verificacion SHA-256 de pesos, prefill entre 6,5x y 17,4x mas rapido y decode entre 1,37x y 1,46x mas rapido dentro del sobre de 12 GB de VRAM y 1M de contexto, hibernacion de GPU (`--park ram`), rollback de bucles (`--loop-escape rollback`, con 0 truncamientos en GPQA-198) y vision con 0 MiB en reposo. El runtime expone API compatible con OpenAI (`/v1`) y con el endpoint Anthropic `/v1/messages` en SSE.

## Capacidades

- Generacion de texto autoregresiva en modo MoE con 3B parametros activos por token.
- Razonamiento de multiples pasos y uso como agente de programacion, segun los tags `coding-agent` y el soporte nativo para Claude Code, Cline/Roo, Aider, Cursor, Hermes y Open WebUI.
- Contexto largo de hasta 1M tokens, con el componente Engram en RAM de host como apoyo en la edicion Full-Engram.
- Compatibilidad con clientes basados en API OpenAI y con el protocolo Anthropic `/v1/messages`.
- Vision en reposo sin consumo de VRAM (0 MiB idle) segun la model card; no se detalla el codificador visual.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no se documenta explicitamente; el soporte de agentes se afirma a traves de los clientes compatibles.
- Modo de razonamiento extendido ("thinking"): no disponible en la informacion.

## Casos de uso

- Agente de programacion local: con `ANTHROPIC_BASE_URL` apuntando a `http://127.0.0.1:8088` y el modelo `invram-g8d-local`, el modelo funciona como backend de Claude Code en una workstation con GPU de 12 GB, sin coste por token y con el codigo sin salir de la maquina.
- Analisis de repositorios completos: la ventana de 1M tokens permite cargar arboles de codigo y ficheros de configuracion en una sola pasada, util para revisiones de seguridad, generacion de documentacion o migraciones de API a nivel de proyecto.
- Evaluacion interna de modelos en I+D: la licencia binaria permite uso libre local, personal, de investigacion y de evaluacion interna en una sola GPU, lo que encaja en laboratorios que quieren probar un MoE de 35B sin comprar H100.
- Asistentes de escritorio con Open WebUI o Hermes: el servidor local expone `/v1` con clave `invram-local`, de modo que se puede conectar una interfaz conversacional sin infraestructura en la nube.
- Procesado de documentos largos (contratos, expedientes, logs): 1M de contexto permite resumir o extraer entidades de un corpus extenso en una sola llamada, con el Engram en RAM absorbiendo parte del estado si el host tiene 32 GB o mas.
- Prototipado de pipelines de agentes multi-paso: el rollback de bucles de `invram-run` evita truncamientos en cadenas de razonamiento largas, util para pruebas de agentes antes de pasar a un modelo mayor en produccion.
- Inferencia aislada en equipos sin conexion: al ser pesos locales verificados por SHA-256, encaja en entornos air-gapped donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparativa de pesos en GPU, sin offload de capas MoE a CPU):

| Metrica | Full-Engram | Zero-Engram | Unsloth UD-IQ2_XXS (GGUF) | ISTA-DASLab IQ2_S (GGUF) |
|---|---|---|---|---|
| Peso en GPU | 11,98 GB | 11,97 GB | 12,97 GiB | 13,76 GiB |
| Cabe en 12 GB + 1M | Si | Si | No | No |
| WT2-8K PPL (menor es mejor) | 9,52 | 10,07 | no disponible | no disponible |
| AgentSmoke-50 (estricto) | 50/50 (100,0%, 0 loops) | 45/50 (90,0%); 96% en recuento | no disponible | no disponible |
| GPQA-Diamond (198/198) | 58,1% (115/198, 0 trunc) | 50,5% (100/198, 0 trunc) | 55,0% (n=40) | no disponible |
| TriviaQA-100 | 57-59% | 35% | no disponible | no disponible |

Nota: los resultados de AgentSmoke-50, GPQA-Diamond y TriviaQA-100 corresponden al modelo cuantizado evaluado con `invram-run`, no a una comparacion contra el modelo base en BF16. No se publican resultados de MMLU, HumanEval ni GSM8K para este checkpoint. La model card incluye ademas una tabla de su producto Crusher Pro sobre `Qwen2.5-32B-Instruct` (MMLU-200 74,5% frente a 73,5% en BF16; GSM8K-100 93,0% frente a 92,0%), que no corresponde a este modelo.

## Requisitos de hardware

- VRAM de inferencia: 11,98 GB en la edicion Full-Engram (10,76 GiB en arranque) y 11,97 GB en Zero-Engram, con contexto de hasta 1M tokens.
- RAM de host: 32 GB o mas recomendados para Full-Engram (10,56 GB de Engram); 4-32 GB para Zero-Engram.
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM; el runtime publica wheels nativas para NVIDIA `sm_70` a `sm_120` (manylinux_2_28, Python 3.10-3.12). No se detallan modelos concretos como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB como la RTX 3060 12 GB o la RTX 4070, siempre que se use `invram-run`; no cabe con GGUF de 2 bits de la misma familia segun la tabla del autor.
- Opciones de despliegue: exclusivamente `invram-run v0.2.2` o superior (`pip install -U invram-run && invram-run setup`), con servidor local en `127.0.0.1:8088`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican tok/s para este modelo. El autor indica mejoras relativas de prefill de 6,5x-17,4x y decode de 1,37x-1,46x frente a versiones anteriores del runtime dentro del sobre de 12 GB y 1M de contexto.
- Disco: el repo completo ocupa 58,6 GB; el wizard recomienda la edicion segun VRAM, RAM y disco libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en GPU | Licencia | Runtime |
|---|---|---|---|---|---|
| `InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M` (Full-Engram) | 35B MoE, 3B activos | 1M | 11,98 GB + 10,56 GB RAM | Apache-2.0 (pesos) + licencia binaria propia | `invram-run` |
| `InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M` (Zero-Engram) | 35B MoE, 3B activos | 1M | 11,97 GB | Apache-2.0 (pesos) + licencia binaria propia | `invram-run` |
| `Unsloth` UD-IQ2_XXS (GGUF de Qwen4-35B-A3B) | 35B MoE, 3B activos | no disponible | 12,97 GiB | Apache-2.0 (modelo base) | llama.cpp y derivados |
| `ISTA-DASLab` IQ2_S (GGUF de Qwen4-35B-A3B) | 35B MoE, 3B activos | no disponible | 13,76 GiB | Apache-2.0 (modelo base) | llama.cpp y derivados |
| `Qwen/Qwen4-35B-A3B` (base, sin cuantizar) | 35B MoE, 3B activos | no disponible en esta ficha | no disponible | Apache-2.0 | vLLM, TGI, SGLang, etc. |

La ventaja diferencial de Gauss8D es el peso (unos 1 GB menos que UD-IQ2_XXS y casi 1,8 GB menos que IQ2_S) y el contexto de 1M dentro de 12 GB. La desventaja es el ecosistema: los GGUF funcionan en llama.cpp, Ollama y LM Studio, mientras que Gauss8D exige el runtime del autor.

## Limitaciones y advertencias

- Dependencia total de `invram-run`: los pesos `.g8d` no se cargan en llama.cpp, vLLM, Ollama ni TGI. Si el proyecto de runtime se abandona, los pesos quedan inutilizables.
- Licencia del runtime: la licencia binaria de `invram-run v0.2.2+` es "Patent Pending" y no incluye concesion de patentes Apache/MIT. Las APIs multi-tenant alojadas, el servicio en cluster multi-GPU y la redistribucion comercial requieren licencia comercial via `enterprise@invram.ai`.
- Cuantizacion agresiva a 2 bits: la propia model card muestra una caida de GPQA-Diamond de 58,1% (Full-Engram) a 50,5% (Zero-Engram) y de TriviaQA-100 de 57-59% a 35% al eliminar el Engram. La perdida de precision frente al modelo base en BF16 no se cuantifica.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de calibracion; en tareas de conocimiento abierto, el modelo de 2 bits debe tratarse con cautela.
- Idiomas: no se documenta el soporte multilingue de este checkpoint; no hay garantia de comportamiento fuera del ingles.
- Contexto de 1M: la afirmacion se refiere a que el modelo cabe en 12 GB con esa ventana, no a que la calidad se mantenga en 1M tokens; no hay benchmarks de agujas en pajar ni de recuperacion a esa longitud.
- Benchmarks del autor: AgentSmoke-50 es un benchmark propio del fabricante (Apache-2.0, repo `invram-labs/agent-smoke-50`), con 50 tareas; los resultados de GPQA-Diamond y TriviaQA-100 no estan verificados por terceros.
- Vision: se menciona "0 MiB-idle Vision" pero no se especifica el codificador visual ni su calidad.
- Fecha de publicacion: el repositorio figura creado el 2026-12-12, con 244 descargas y 6 likes en el momento de la consulta; es un modelo muy reciente y poco validado por la comunidad.
- Uso en produccion: para servir a varios usuarios o en cluster, la combinacion de licencia binaria y ausencia de soporte en motores estandar complica la integracion en infraestructura existente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://invram.ai
- Runtime `invram-run`: https://github.com/invram-labs/invram-run
- Benchmark `agent-smoke-50`: https://github.com/invram-labs/agent-smoke-50
- Especificacion del formato `invram-gauss8d`: https://github.com/invram-labs/invram-gauss8d
- Contacto comercial: enterprise@invram.ai
