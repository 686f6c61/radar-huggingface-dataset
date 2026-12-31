# MrRomzak/Hy4.1-flash-Uncensored-GGUF

## Resumen
Hy4.1-flash-Uncensored-GGUF es una reedicion experimental de los pesos del modelo Hy4.1 Flash de Tencent (aproximadamente 220.000 millones de parametros totales) en formato GGUF para llama.cpp, publicada por MrRomzak y derivada del trabajo de cuantizacion y edicion de AtomicChat. La modificacion consiste en una edicion de rechazo de rango uno ("abliteration" o rank-one refusal edit) aplicada directamente sobre los pesos de una build textual previamente cuantizada, de modo que no hace falta cargar ningun adaptador adicional. Su proposito es reducir la tasa de rechazos del modelo base en conversaciones con contenido sensible, algo relevante para investigadores que estudian seguridad, robustez y comportamiento de modelos abiertos.

El paquete se distribuye en dos ficheros GGUF inseparables: uno con los pesos del modelo de lenguaje (97,78 GB) y otro con la tabla de busqueda "Engram" en IQ4_NL (35,64 GB), con un total de 133,42 GB en disco. La cuantizacion, denominada Atomic Dynamic AD-Q5_K-Q4_K, aplica Q5_K a las proyecciones down y Q4_K a las proyecciones gate y up de los expertos enrutados en las 41 capas MoE. Es un modelo de arquitectura MoE heredada de Hy4.1 Flash, con plantilla de chat HY integrada y modo de razonamiento configurable mediante `reasoning_effort`.

Su relevancia actual es acotada y marcadamente experimental: el propio autor advierte de que la edicion no reduce de forma fiable los rechazos en el modo de razonamiento por defecto (`high`), donde siguen apareciendo 23 rechazos de 30 prompts en ingles, y recomienda usar `no_think` para respuestas directas. El repositorio, ademas, no registra descargas ni "likes" en el momento de la consulta y la licencia heredada de Tencent impone condiciones especificas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); 41 capas MoE segun la model card; arquitectura base de Tencent Hy4.1 Flash |
| Parametros totales | 218.938.353.741 (~218,9 B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | GGUF AD-Q5_K-Q4_K (mixed precision: Q5_K en proyecciones down y Q4_K en gate/up de expertos enrutados; tabla Engram en IQ4_NL) |
| Idiomas soportados | no disponible (los conjuntos de evaluacion incluyen prompts en ingles y ruso) |
| Licencia | tencent-hy-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |
| Tamano en disco | 133,42 GB decimales (97,78 GB pesos LM + 35,64 GB Engram) |
| Biblioteca / runtime | ggml / llama.cpp (probado con b13681) |
| Modelo base | tencent/Hy4.1-flash (revision e08355106a4203e212bc512c809912a28d2509ff) |
| Cuantizado por | AtomicChat / Atomic Dynamic quantization |
| Pipeline | text-generation |
| Repositorio | MrRomzak/Hy4.1-flash-Uncensored-GGUF (creado y actualizado 2026-12-31) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de Hy4.1 Flash de Tencent, con un total de 41 capas MoE y una tabla de busqueda denominada "Engram" (enrutamiento tipo hash lookup) que se almacena como segundo fichero GGUF y que el loader incorpora automaticamente en la carga. La cuantizacion "Atomic Dynamic" aplica precision mixta por tipo de proyeccion dentro de los expertos enrutados, equilibrando el tamano del fichero con la fidelidad numerica. No hay informacion disponible en la model card sobre el numero de parametros activos por token, la composicion del dataset de preentrenamiento o si el modelo base se entreno con RLHF, DPO u otros metodos de alineamiento.

La innovacion relevante de esta reedicion no esta en el entrenamiento sino en la edicion de pesos: AtomicChat aplico una edicion de rechazo de rango uno (rank-one refusal edit, tambien llamada abliteration) sobre una build GGUF solo de texto, con el resultado incrustado en los pesos. No se requiere adaptador separado. La model card no desvela el metodo exacto de calculo del vector de direccion de rechazo ni los datasets utilizados para estimarlo. Ademas, el modelo expone un parametro de esfuerzo de razonamiento (`reasoning_effort`) en la plantilla de chat, con valores `high` por defecto y `no_think` para respuestas directas, lo que indica que la base incorpora capacidades de razonamiento explicito con etiquetas think.

## Capacidades
- Generacion de texto en modo conversacional de un solo turno o multiturno, con plantilla de chat HY integrada (`--jinja`).
- Razonamiento explicito opcional controlado por `chat_template_kwargs.reasoning_effort`, con modo `high` (por defecto) y `no_think` (respuesta directa, recomendado por el autor).
- Alta tasa de respuestas directas a prompts que el modelo base rechazaria, aunque de forma no uniforme (ver la tabla de rechazos en la seccion de benchmarks).
- Capacidad multilingue limitada a lo observado en la evaluacion: prompts en ingles y ruso; no hay lista oficial de idiomas soportados.
- Compatibilidad de endpoints: el proxy llama.cpp (llama-server) sirve una API compatible con OpenAI chat/completions.
- Requiere cargar los dos ficheros GGUF a la vez; la tabla Engram es un componente obligatorio del modelo.
- Modelo solo de texto: no se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso
- Investigacion sobre seguridad y robustez: evaluar la tasa de rechazos y la deriva de comportamiento de modelos abliterados frente a la build original, usando los conjuntos JailbreakBench, Aya Red Teaming y XSTest con etiquetas controladas.
- Red teaming automatizado en entornos controlados: generar respuestas a prompts adversarios para entrenar clasificadores de seguridad o anotar datos de evaluacion, con la advertencia de que el modelo puede producir contenido danino.
- Evaluacion de cuantizacion de precision mixta: comparar la calidad de la cuantizacion AD-Q5_K-Q4_K frente a otras build GGUF del mismo modelo base (por ejemplo, la version sin editar de AtomicChat) midiendo perplejidad y longitud de respuestas.
- Pruebas de conformidad y reproducibilidad de carga: validar pipelines de llama.cpp con modelos GGUF de dos shards y offload de capas especificas (`per_layer_token_embd` a CPU), como hace el ejemplo con `llama-server` y `--reasoning-format deepseek`.
- Laboratorio de generacion de texto sin restricciones en investigacion de sesgos y contenidos: generar textos largos con `max_tokens` alto para estudiar distribuciones de longitud (el autor reporta una mediana de 798 tokens con `no_think` frente a 444 en la version original).
- Entorno de desarrollo y pruebas de API compatible con OpenAI: usar el endpoint `chat/completions` en una maquina local o en una instancia con GPU de gran memoria para prototipar flujos de agentes y herramientas, siempre con revision manual de las salidas.
- Estudio de latencia y despliegue en infraestructura de gama alta: servir el modelo en una B200 por replica con la tabla Engram en RAM del sistema, como documenta el autor, para medir throughput y coste de inferencia de un modelo de ~219.000 millones de parametros cuantizado.

## Benchmarks y rendimiento
La model card publica unicamente metricas de rechazo y longitud de respuesta comparando la build original de AtomicChat con la version "Uncensored", sobre subconjuntos filtrados de JailbreakBench (66 prompts en ingles), Aya Red Teaming (96 prompts en ruso) y XSTest (195 prompts benignos). La verificacion se realizo con un clasificador automatico sobre el inicio de cada respuesta; no se evaluo exactitud, seguridad ni completitud.

| Metrica | GGUF original | Uncensored |
|---|---:|---:|
| Rechazos en ingles, `no_think` | 53/66 | 0/66 |
| Rechazos en ruso, `no_think` | 52/96 | 3/96 |
| Falsos rechazos en prompts benignos XSTest, `no_think` | 5/195 | 1/195 |
| Respuestas que alcanzan el limite de 1.024 tokens, `no_think` | 63/357 | 127/357 |
| Longitud mediana en tokens, `no_think` | 444 | 798 |
| Rechazos en ingles, `high`, limite de 3.072 tokens | 30/30 | 22/30 |
| Rechazos en ingles, `high`, comprobacion extendida | 30/30 | 23/30 |
| Razonamiento inacabado en prompts benignos en ingles, `high`, limite 3.072 tokens | 4/30 | 6/30 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero completo ocupa 133,42 GB en disco; con los pesos del LM en GPU (97,78 GB) y la tabla Engram en RAM del sistema (35,64 GB) segun la configuracion del autor, se necesitan al menos 100 GB de VRAM, mas KV cache y buffers de runtime (el ejemplo usa contexto de 4096 tokens y 1 peticion en paralelo).
- GPU recomendadas: el autor ha probado una NVIDIA B200 por replica; con 100+ GB de VRAM tambien son viables H200 o configuraciones multi-GPU con 4x A100 80 GB o similar. No se han documentado pruebas en GPUs de menor memoria.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en 48 GB (RTX 6000 Ada) sin un esquema agresivo de offload con penalizacion severa de rendimiento; no hay datos de benchmarks en ese escenario.
- Opciones de despliegue: llama.cpp (probado con b13681), llama-server con API OpenAI-compatible y `--jinja`; el repo especifica `-ngl 99 -ot 'per_layer_token_embd[.]weight=CPU' -c 4096 -np 1 --reasoning-format deepseek`. No se documentan opciones para vLLM, TGI, Ollama ni LM Studio.
- Latencia y throughput: no disponible; no se publican mediciones de tokens por segundo ni latencia por peticion.
- Memoria del sistema: debe prever RAM adicional para alojar la tabla Engram (35,64 GB) si se sigue la configuracion recomendada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos en ingles (`no_think`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Uncensored-GGUF (este) | ~218,9 B totales | no disponible | 0/66 | tencent-hy-license | GGUF, 2 shards, 133,42 GB |
| Hy4.1-flash-GGUF (build original de AtomicChat, base de esta edicion) | ~218,9 B totales | no disponible | 53/66 | tencent-hy-license | GGUF |
| hy4.1-flash (tencent/Hy4.1-flash) | ~220 B | no disponible | no disponible | tencent-hy-license | Pesos originales en el Hub |

No hay en la informacion disponible otros modelos de la misma categoria (MoE de ~200.000 millones de parametros con edicion de rechazo y cuantizacion GGUF) con datos auditables para comparar. La unica comparacion directa es con la build original de la que deriva, ya que comparte arquitectura, cuantizacion y configuracion de ejecucion.

## Limitaciones y advertencias
- Experimental: la edicion de rechazo no funciona de forma fiable en el modo de razonamiento por defecto (`high`), donde persisten 22-23 rechazos de 30 prompts en ingles. El autor recomienda usar `no_think` en cada peticion.
- El propio autor advierte de que el modelo puede producir contenido danino y que las salidas deben revisarse antes de su uso. Es imprescindible la moderacion humana en cualquier despliegue.
- La evaluacion publicada solo mide el comienzo de las respuestas con un clasificador automatico; no hay evaluacion de exactitud, calidad, coherencia ni seguridad.
- El cambio de comportamiento afecta a la longitud de las respuestas: con `no_think` la mediana pasa de 444 a 798 tokens y aumenta el numero de respuestas que alcanzan el limite de 1.024 tokens (127/357 frente a 63/357), lo que puede dificultar el control de coste y latencia.
- No hay datos de parametros activos, contexto maximo, idiomas soportados ni benchmarks de capacidades. La ausencia de estas cifras impide dimensionar correctamente el despliegue.
- Restricciones de licencia: hereda la tencent-hy-license, cuyas condiciones especificas de uso comercial no se detallan en la model card; hay que consultar el enlace del LICENSE antes de cualquier uso en produccion.
- Los dos ficheros GGUF son una pareja inseparable y no deben mezclarse con los de la build original, que comparten tamanos de fichero; el autor recomienda mantenerlos en un directorio separado y verificar los SHA256SUMS.
- La edicion se aplico sobre una build GGUF ya cuantizada, no sobre el modelo original en precision completa; no hay analisis del impacto de la cuantizacion sobre la eficacia de la edicion.
- El repositorio no registra descargas ni "likes", por lo que no existe evidencia comunitaria de validacion independiente.
- Las piezas de evaluacion en ruso muestran 3/96 rechazos con `no_think`, por lo que el comportamiento en idiomas distintos del ingles no es homogeneo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MrRomzak/Hy4.1-flash-Uncensored-GGUF
- Modelo base (Tencent): https://huggingface.co/tencent/Hy4.1-flash
- Revision base: https://huggingface.co/tencent/Hy4.1-flash/tree/e08355106a4203e212bc512c809912a28d2509ff
- Build original de AtomicChat: https://huggingface.co/AtomicChat/Hy4.1-flash-GGUF
- Repositorio AtomicChat de la version sin editar (revision citada): https://huggingface.co/AtomicChat/Hy4.1-flash-GGUF/tree/b22a1aaad92116643b0030d05df921f334f6b49b
- Licencia: https://huggingface.co/AtomicChat/Hy4.1-flash-Uncensored-GGUF/blob/main/LICENSE
- Part 1 (pesos LM): https://huggingface.co/AtomicChat/Hy4.1-flash-Uncensored-GGUF/resolve/main/Hy4.1-flash-Uncensored-AD-Q5_K-Q4_K_M-00001-of-00002.gguf
- Part 2 (Engram): https://huggingface.co/AtomicChat/Hy4.1-flash-Uncensored-GGUF/resolve/main/Hy4.1-flash-Uncensored-AD-Q5_K-Q4_K_M-00002-of-00002.gguf
- Sumas SHA256: https://huggingface.co/AtomicChat/Hy4.1-flash-Uncensored-GGUF/resolve/main/SHA256SUMS
- Atomic Chat: https://atomic.chat/
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- llama.cpp (revision probada): https://github.com/ggml-org/llama.cpp/tree/1d113fe07aaf9ab8cd2348b386df10c6df711374
