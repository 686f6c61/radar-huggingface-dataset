# FlagRelease/MiniCPM5-15B-A2.5B-BF16-mthreads-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo base de tipo agente para despliegue en el borde (edge), desarrollado por ModelBest. Emplea una arquitectura MoE dispersa con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, lo que permite un equilibrio entre capacidad de razonamiento y coste computacional en inferencia. Esta pensado para ejecutarse en dispositivos como smartphones y PCs, asi como en aceleradores de centro de datos.

La variante aqui descrita, publicada por la comunidad FlagRelease, es una adaptacion del modelo al stack de software FlagOS para chips Moore Threads (MTT S5000), con pesos en BF16. FlagOS es un stack open source que unifica las capas de modelo, sistema y chip, permitiendo un flujo de "desarrollar una vez, ejecutar en cualquier lugar" sobre aceleradores de distintos fabricantes. La model card indica adaptacion Day 0 a diez plataformas, incluyendo T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac (M5) y CIX P1.

El modelo es relevante por su enfoque en agentes locales con soporte de tool calling e integracion con frameworks como Codex y Claude Code, y por su rendimiento declarado en razonamiento matematico y general. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (tag `minicpm5_moe`, `custom_code`) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B |
| Longitud de contexto | 65.536 tokens (configurado en el servidor de inferencia de la model card) |
| Tipos de cuantizacion | BF16 (esta variante); W4A8 disponible para plataformas CPU (Mac M5 y CIX P1) segun la model card |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`) |
| Tamano del repo | 30.0 GB |
| Hardware de referencia | Moore Threads MTT S5000 x1 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) dispersa: de los 15B parametros totales, solo aproximadamente 2.5B se activan por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se distribuye con codigo personalizado (`custom_code`), por lo que requiere `trust_remote_code` en la carga.

La model card menciona el uso de un enfoque de test-time scaling denominado "generate–verify–refine" para tareas de razonamiento matematico, que combina generacion, verificacion y refinamiento iterativo. Tambien se describe la integracion con frameworks de agentes y la capacidad de realizar tareas multipaso mediante inferencia local y tool calling. Esta variante concreta ha sido adaptada al stack FlagOS, que incluye FlagScale (entrenamiento e inferencia distribuidos), FlagGems (libreria de operadores), FlagCX (comunicacion) y FlagTree (compilador unificado).

## Capacidades

- Generacion de texto y razonamiento general.
- Razonamiento matematico avanzado, con soporte de test-time scaling ("generate–verify–refine").
- Capacidades de agente: ejecucion de tareas multipaso como desarrollo de codigo y analisis de documentos.
- Tool calling / function calling para integracion con frameworks de agentes (Codex, Claude Code).
- Soporte multilingue limitado a chino e ingles.
- Despliegue local en dispositivos de borde y en aceleradores de centro de datos.
- Compatibilidad con servidores de inferencia tipo SGLang y vLLM (segun la configuracion de la model card).

## Casos de uso

- Agentes de codigo locales: el modelo puede integrarse con frameworks como Codex o Claude Code para tareas de desarrollo multipaso, aprovechando su soporte de tool calling y su ejecucion en hardware local.
- Analisis de documentos en el dispositivo: con 65.536 tokens de contexto, puede procesar documentos extensos y resumirlos o extraer informacion sin enviar datos a la nube.
- Asistentes personales en smartphones y PCs: su naturaleza de modelo edge y sus 2.5B parametros activos permiten inferencia local con requisitos de computo moderados.
- Razonamiento matematico asistido: el enfoque "generate–verify–refine" lo hace adecuado para resolver problemas matematicos complejos con verificacion iterativa.
- Despliegue en infraestructura no NVIDIA: la adaptacion FlagOS permite ejecutarlo en aceleradores Moore Threads, Huawei Ascend, Hygon, Kunlun, Metax, Iluvatar y plataformas ARM como CIX P1, util en entornos con hardware heterogeneo.
- Servicio de chat via API compatible con OpenAI: la model card incluye un endpoint `/v1/chat/completions`, lo que facilita integrarlo en aplicaciones existentes y en interfaces como AnythingLLM.
- Automatizacion de tareas de oficina: analisis de documentos y generacion de codigo en flujos locales, sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

La model card proporciona resultados comparativos entre la variante nativa NVIDIA y la variante Moore Threads con FlagOS:

| Metrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-Mthreads-FlagOS |
|---|---|---|
| Math_500 | 96.40 | 95.00 |
| GPQA_Diamond | 86.9 | 83.43 |

Ademas, la model card cita los siguientes resultados publicados por ModelBest:

| Metrica | Resultado |
|---|---|
| Artificial Analysis Intelligence Index (AA-Index) | 11 (primero entre modelos de menos de 20B parametros, segun ModelBest) |
| CMO 2026 (final) | 123 de 126 puntos, medalla de oro oficial |
| IMO 2026 (autoevaluacion) | 32 puntos (umbral de oro: 29) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB para los pesos (tamano del repo), mas overhead de KV cache y activaciones; con contexto de 65.536 tokens y `--mem-fraction-static 0.85`, la model card configura `--max-total-tokens 1300000`.
- GPU de referencia en la model card: Moore Threads MTT S5000 (1 tarjeta).
- GPU NVIDIA: la model card menciona una variante nativa NVIDIA, aunque no detalla modelos concretos.
- No se especifica si cabe en GPU de consumo; por el tamano en BF16 (~30 GB) quedaria fuera de tarjetas con menos de 32 GB de VRAM en esa precision.
- Opciones de despliegue: SGLang (configuracion incluida en la model card), vLLM (mencionado en el stack FlagOS), contenedor Docker FlagOS-Mthreads, y descarga via ModelScope.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha) | ~15B | ~2.5B | 65.536 | Apache 2.0 | MoE edge, adaptado a FlagOS |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables en la documentacion facilitada.

## Limitaciones y advertencias

- Idiomas soportados limitados a chino e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los resultados en tareas de agente y matematicas deben verificarse en produccion.
- La model card no detalla sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- El modelo requiere `trust_remote_code` por el uso de codigo personalizado, lo que implica ejecutar codigo del autor.
- Los benchmarks de CMO 2026 e IMO 2026 son autoevaluaciones o resultados declarados por ModelBest; no se han verificado de forma independiente en la informacion disponible.
- El rendimiento en la variante Moore Threads es ligeramente inferior al de la variante NVIDIA nativa (Math_500: 95.00 frente a 96.40; GPQA_Diamond: 83.43 frente a 86.9).
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los frameworks de agentes integrados (Codex, Claude Code) para uso comercial.
- La informacion sobre cuantizacion se limita a BF16 y W4A8 para plataformas CPU concretas; no se detallan otros formatos como GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-mthreads-FlagOS
- AnythingLLM: https://anythingllm.com/
- ModelScope (descarga del modelo): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o repositorio de FlagOS: no disponible en la informacion proporcionada
- Demo: no disponible
