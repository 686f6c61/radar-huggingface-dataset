# B-ostrov/PreCogKV-Qwen3.8-Next-Flash-Decider-Flash-1.2

## Resumen

PreCogKV-Qwen3.8-Next-Flash-Decider-Flash-1.2 es un paquete de pesos complementarios (no un LLM autonomo) desarrollado por B-ostrov que anade transferencia de KV cache entre modelos y pesos de enrutamiento de herramientas sobre el modelo congelado Qwen/Qwen3.8-Flash-Next (122B) y el modelo emisor perplexity-ai/pplx-decider-flash-v1.2 (4B). Resuelve el coste de prefill en contexto largo: un modelo pequeno "Decider" precomputa la KV cache y un mapeador la teleporta al modelo principal congelado sin reentrenarlo.

El repositorio incluye tres componentes: un KV Mapper NativeMapperV3-6L de 158,2M de parametros (316,7 MB en BF16), un Steering Projector v2.0 (523,3 MB) y constantes de normalizacion (118,0 MB), con un total de repositorio de 1,0 GB. El autor reporta una mejora de precision en tareas de recuperacion exacta de IDs en contexto largo del 52,3% al 93,2% (41/44), una reduccion del 88,4% del tiempo de GPU del modelo principal y una aceleracion extremo a extremo de 2,67x (3,44x sobre 100GbE).

Es relevante porque ataca el cuello de botella del prefill en despliegues agenticos con ventanas de contexto largas manteniendo el modelo principal intacto, compatible con llama.cpp (KV Hadamard Q8_0) y TensorFold (splice BF16 puro en Metal, PR #12032), ademas de una via de ejecucion del Gatekeeper y el Steering Projector en Apple Neural Engine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de adaptadores sobre transformer congelado: KV Mapper de 6 capas (NativeMapperV3-6L), Steering Projector v2.0 y Gatekeeper de 32 capas; esquema de teleportacion de KV cache (PCKV v1) |
| Parametros totales | Mapper: 158,2M parametros; Steering Projector: 523,3 MB; constantes de normalizacion: 118,0 MB. Totales del paquete: no disponible |
| Parametros activos | No aplica (no es un modelo MoE en si; el paquete depende de Qwen3.8-Flash-Next de 122B y del emisor de 4B) |
| Longitud de contexto | No disponible en el repositorio; los benchmarks reportados cubren 3,1K-12,6K tokens |
| Tipos de cuantizacion | BF16 (TensorFold, PCKV v1); Q8_0 (KV Hadamard en llama.cpp); Q8 y BF16 en el paquete hermano v3.2 |
| Idiomas soportados | Ingles y ruso (segun la model card); el tag de la ficha de Hugging Face indica en, ru y las tareas de evaluacion incluyen RU, UUID, CSV, MD, YAML y logfmt |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria safetensors); compatibilidad con GGUF via llama.cpp y con MLX-oQ4-MTP para TensorFold |

## Arquitectura y entrenamiento

El modelo principal y el emisor no se reentrenan: Qwen3.8-Flash-Next (122B) permanece congelado y pplx-decider-flash-v1.2 (4B) actua como modelo emisor que genera la KV cache en un prefill mas barato. El paquete PreCogKV aplica un KV Mapper de 6 capas (NativeMapperV3-6L, 158,2M de parametros, 316,7 MB en BF16) que sustituye al mapeador legacy de 4 ficheros y 1,05 GB de la version v2, ganando 18,2 puntos porcentuales de precision en datos no vistos. Un Steering Projector v2.0 (523,3 MB) decide si una herramienta debe invocarse y guia el enrutamiento, y un Gatekeeper de 32 capas ejecuta la comprobacion de acceso.

La innovacion principal es la teleportacion de KV cache entre modelos ("cache-to-cache", "speculative-prefill") implementada en dos modos: PCKV v1 con splice BF16 puro sobre Metal en TensorFold y KV Hadamard en Q8_0 con llama.cpp. El Gatekeeper (21.047 operaciones en Apple Neural Engine, p50 de 273 ms) y el Steering Projector (99 operaciones ANE, p50 de 0,881 ms) pueden ejecutarse integramente en la Neural Engine de Apple Silicon sin consumir GPU. La regla estricta de emparejamiento es usar exclusivamente Decider v1.2 con este paquete; no se han publicado detalles sobre el dataset de entrenamiento ni sobre el uso de RLHF o DPO para el mapeador.

## Capacidades

- Teleportacion de KV cache entre un modelo emisor de 4B y un modelo principal congelado de 122B, reduciendo el trabajo de prefill del modelo principal.
- Prefill especulativo con reutilizacion de KV cache en contextos largos (evaluado en el rango de 3,1K a 12,6K tokens).
- Recuperacion exacta de identificadores en tablas largas en formatos CSV, Markdown, YAML, logfmt, UUID y texto en ruso.
- Enrutamiento de herramientas (tool routing) sin fuga de frases: 72/72 (100%) en tareas OOD con 0/35 casos de leakage, segun el autor.
- Soporte de razonamiento agentico en varios pasos, orientado a flujos MCP con ahorro de tiempo de pared.
- Ejecucion sidecar del Gatekeeper y del Steering Projector en Apple Neural Engine, sin operaciones en GPU.
- Compatibilidad con llama.cpp mediante proxy compatible con OpenAI, y con TensorFold en modo de dos maquinas o de un solo Mac.
- Generacion de texto mediante el modelo principal Qwen3.8-Flash-Next; no es un modelo standalone.

## Casos de uso

- **Recuperacion exacta de IDs en contexto largo:** en pipelines de auditoria o compliance sobre registros CSV, YAML o logfmt extensos, el mapeador evita el prefill completo y permite consultar identificadores concretos con una precision del 93,2% en datos no vistos, frente al 52,3% del modelo principal sin el paquete.
- **Atencion al cliente con historial extenso:** con ventanas de 3K a 12K tokens el ahorro del 88,4% en tiempo de GPU del modelo principal reduce el coste por conversacion multi-turno y mantiene la paridad de precision (13/13 en las tareas medidas).
- **Enrutamiento agentico de herramientas en servidores MCP:** el Steering Projector decide que herramienta invocar con una tasa de acierto del 100% en 72 consultas fuera de distribucion y sin fuga de frases; encaja en flujos de agentes con muchas herramientas donde la seleccion erronea degrada la cadena.
- **Despliegue en Mac de un solo equipo:** el Gatekeeper completo de 32 capas y el Steering Projector corren en el Apple Neural Engine (273 ms p50 y 0,881 ms p50), reduciendo el tiempo de pared de MCP de 110,9 s a 45,8 s sin necesitar host CUDA externo.
- **Aceleracion de inferencia en centro de datos de dos maquinas:** el modo de dos maquinas con TensorFold sobre Metal sirve un proxy compatible con OpenAI y logra hasta 3,44x de aceleracion sobre 100GbE en las 13 tareas evaluadas.
- **Generacion de codigo asistida con contexto de documentacion larga:** al evitar re-preprocesar documentacion extensa en cada turno, el paquete permite servir sesiones de autocompletado o refactorizacion sobre ficheros y logs grandes en llama.cpp con KV Hadamard Q8_0.
- **Evaluacion de agentes sobre texto en ruso:** el paquete esta validado con tareas en ruso ademas de ingles, lo que lo hace util para pruebas de recuperacion de entidades en corpora multilingues.

## Benchmarks y rendimiento

Datos reportados por el autor del repositorio:

| Metrica | PreCogKV | Nativo Qwen3.8-122B | Mejora |
|---|---|---|---|
| Precision en recuperacion exacta de IDs en datos no vistos (blind, PRECOG_EXACT_ID_GUARD=0) | 41/44 (93,2%) | 23/44 (52,3%) | +40,9 pp |
| Tiempo de GPU del modelo principal (13 tareas, 3,1K-12,6K tokens) | 31,7 s | 273,9 s | -88,4% |
| Tiempo por tarea en TensorFold Metal | 1,68-2,96 s | 6-44 s | - |
| Paridad de precision en las 13 tareas | 13/13 (100%) | 13/13 (100%) | - |
| Aceleracion extremo a extremo en LAN | 2,67x | 1x | 2,67x |
| Aceleracion extremo a extremo en 100GbE | 3,44x | 1x | 3,44x |
| Enrutamiento de herramientas OOD | 72/72 (100%) | - | 0/35 de leakage |
| Gatekeeper en Apple Neural Engine | 21.047 ops ANE, p50 273 ms | - | 0 ops GPU |
| Steering Projector en Apple Neural Engine | 99 ops ANE, p50 0,881 ms | - | - |
| Tiempo de pared MCP | 45,8 s | 110,9 s | 2,42x |
| Mapper v3 frente a v2 en precision no vista | 158,2M parametros / 316,7 MB | 4 ficheros / 1,05 GB | 3,3x mas pequeno, +18,2 pp |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete en si ocupa 1,0 GB en disco; el mapeador de 158,2M de parametros en BF16 son 316,7 MB. El consumo total de VRAM depende del modelo principal Qwen3.8-Flash-Next (122B), para el que no se detalla configuracion de memoria en el repositorio.
- GPU recomendadas: el autor valida TensorFold Metal sobre Apple Silicon; no indica modelos concretos de NVIDIA, aunque el modo de dos maquinas asume un host CUDA externo para el Decider.
- Consumer GPU: el paquete cabe en cualquier GPU con 1-2 GB libres; el modelo principal no se especifica. El Gatekeeper y el Steering Projector pueden ejecutarse en Apple Neural Engine sin GPU.
- Opciones de despliegue: llama.cpp (KV Hadamard Q8_0, con proxy compatible con OpenAI y extraccion de token_embd en F16 desde un GGUF), TensorFold (PCKV v1 en Metal, sea en dos maquinas o en un solo Mac), MLX-oQ4-MTP como directorio de modelo principal, y configuracion DGX Spark mediante el flag --decider-mode spark.
- Latencia y throughput: p50 de 273 ms para el Gatekeeper de 32 capas (21.047 ops ANE) y 0,881 ms p50 para el Steering Projector (99 ops ANE); 1,68-2,96 s por tarea en TensorFold Metal frente a 6-44 s nativos; reduccion del tiempo de pared MCP de 110,9 s a 45,8 s.

## Comparativa con modelos similares

| Paquete | Modelo principal congelado | Emisor | Tamano del mapeador | Precision blind | Aceleracion E2E | Runtimes |
|---|---|---|---|---|---|---|
| PreCogKV-Qwen3.8-Next-Flash-Decider-Flash-1.2 | Qwen3.8-Flash-Next (122B) | pplx-decider-flash-v1.2 (4B) | 316,7 MB | 41/44 (93,2%) | 2,67x (3,44x en 100GbE) | TensorFold, llama.cpp, Mac ANE |
| PreCogKV-Qwen4-35B-A3B-Decider-Flash-1.3 | Qwen4-35B-A3B | pplx-decider-flash-v1.3 | 328,1 MiB | 114/120 (95,0%) en Q8 / 113/120 en BF16 | 1,94x (hasta 3,1x) | TensorFold, llama.cpp, Mac ANE |
| PreCogKV v2 (mapper legacy) | Qwen3.8-Flash-Next (122B) | no disponible | 1,05 GB en 4 ficheros | 18,2 pp por debajo de v3 en datos no vistos | no disponible | llama.cpp |

No se han encontrado en la informacion disponible alternativas de codigo abierto equivalentes a este esquema de teleportacion de KV cache entre modelos con modelo principal congelado.

## Limitaciones y advertencias

- No es un LLM autonomo: requiere descargar y servir Qwen/Qwen3.8-Flash-Next y perplexity-ai/pplx-decider-flash-v1.2 por separado, con sus requisitos de hardware propios.
- Regla estricta de emparejamiento: solo es compatible con Decider v1.2; usarlo con otras versiones no esta validado y puede degradar la precision.
- La model card marca `inference: false` en el repositorio, lo que indica que no debe usarse de forma aislada como modelo de inferencia.
- La longitud de contexto nativa del paquete no esta documentada; los benchmarks solo cubren 3,1K-12,6K tokens.
- Los benchmarks reportados son del autor (53 descargas, 1 like en Hugging Face) y no han sido reproducidos por terceros; la precision del 93,2% se mide con PRECOG_EXACT_ID_GUARD=0, un guard desactivado en modo blind.
- Riesgo de alucinacion propio del modelo principal; el paquete no elimina este comportamiento, solo reduce coste de prefill y guia el enrutamiento.
- El soporte de idiomas se limita a ingles y ruso en los datos publicados; para otros idiomas no hay evaluacion.
- El uso comercial esta permitido bajo licencia Apache 2.0, pero el modelo principal y el emisor tienen sus propias licencias que deben revisarse por separado.
- El enrutamiento sin fuga de frases se ha medido con un conjunto pequeno (72 consultas OOD, 35 comprobaciones de leakage); puede no generalizar a dominios muy alejados.
- El sidecar ANE solo esta disponible en Apple Silicon; el modo de un solo Mac no funciona en Linux ni en hosts CUDA.
- La integracion con TensorFold depende de un PR abierto (PR #12032) no fusionado en el momento de la consulta, lo que puede implicar inestabilidad de API.

## Enlaces

- Hugging Face: https://huggingface.co/B-ostrov/PreCogKV-Qwen3.8-Next-Flash-Decider-Flash-1.2
- Repositorio GitHub del proyecto: https://github.com/b-ostrov/PreCog-kv
- Modelo principal: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo emisor: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Paquete hermano v3.2: https://huggingface.co/B-ostrov/PreCogKV-Qwen4-35B-A3B-Decider-Flash-1.3
- Pull request de TensorFold (PCKV v1): https://github.com/ashhart/TensorFold/pull/12032
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Articulos referenciados en los tags: arxiv:2510.03215, arxiv:2610.15095, arxiv:2606.13594, arxiv:2609.00891
