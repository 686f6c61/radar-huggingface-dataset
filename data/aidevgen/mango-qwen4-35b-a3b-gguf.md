# aidevgen/Mango-Qwen4-35B-A3B-GGUF

## Resumen

Mango-Qwen4-35B-A3B-GGUF es una cuantización GGUF en dos shards del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen. El modelo subyacente es un mixture-of-experts de 35B parámetros totales con aproximadamente 3B activos por token, pensado para inferencia local en CPU. La cuantización emplea precisión mixta: solo se recuantizan los tensores "densos" que se leen en cada token independientemente del enrutado de expertos, de modo que los expertos mantienen su precisión original.

La ficha destaca por su enfoque en despliegue CPU-only con llama.cpp e ik_llama.cpp, e incluye un cabezal drafter (MTP) opcional para decodificación especulativa que acelera la generación sin alterar la salida final. El repositorio ocupa 35,8 GB y se distribuye bajo la licencia propia aidevgen-community-license-1.0. Es relevante ahora porque demuestra una vía práctica de ejecutar un MoE de 35B en hardware sin GPU, con ganancias medidas de rendimiento y un ecosistema de motor propio (aidevgen engine).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas en 10 bloques de 3 capas Gated DeltaNet + 1 capa Qwen Sparse Attention; 256 expertos con enrutado top-8 + 1 experto compartido; 4 flujos de hyper-connection |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | ~3B (según descripción del modelo base) |
| Longitud de contexto | 8192 en la configuración de ejemplo del autor (no se especifica el máximo del modelo base) |
| Tipos de cuantizacion | GGUF con precisión mixta (tensores densos recuantizados; expertos en su precisión original); cabezal drafter en Q5_K |
| Idiomas soportados | en |
| Licencia | aidevgen-community-license-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (2 shards) + cabezal MTP GGUF (`mtphead-Qwen4-35B-A3B-Q5_K.gguf`, 1,61 GB) + `draft_vocab_65536.txt` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido de tipo mixture-of-experts. Su arquitectura combina capas Gated DeltaNet (un mecanismo de atención lineal/recurrente) con capas de Qwen Sparse Attention, organizadas en 10 bloques de 3 capas DeltaNet seguidas de 1 capa de atención dispersa. El bloque MoE emplea 256 expertos con enrutado top-8 más un experto compartido, y el modelo usa 4 flujos de hyper-connection. En total son 40 capas.

La cuantización Mango no es uniforme: recuantiza únicamente los tensores densos que cada token lee siempre (embeddings de DeltaNet, entre otros), mientras que los expertos conservan su precisión original. El autor denomina a este build `dense_mixB`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Como innovación de despliegue, el repositorio incluye un cabezal MTP (multi-token prediction) para decodificación especulativa con `--spec-type draft-mtp`, con un vocabulario de borrador de 65536 entradas.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y código heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la información disponible).
- Decodificación especulativa mediante cabezal MTP opcional, con ganancia de velocidad sin cambio en la salida final.
- Inferencia en CPU sin GPU (`-dev none`, `-ngl 0`), con soporte de precisión mixta.
- Compatibilidad con endpoints (`endpoints_compatible`) y servidor HTTP vía `llama-server` con plantilla Jinja (`--jinja`).
- Comportamiento de seguridad estándar (versión "standard/censored"); existe una variante sin censura, Durian, construida del mismo modo.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local en CPU sin GPU: el modelo está optimizado para ejecutarse con `-ngl 0` y `-dev none` en equipos sin acelerador gráfico, con configuración de 8 hilos y contexto de 8192 tokens; es adecuado para estaciones de trabajo o portátiles con CPU de escritorio (el autor cita pruebas en Ryzen 9 5900X y guías para CPUs de 4-6 núcleos).
- Asistente conversacional privado en inglés: al ejecutarse íntegramente en local mediante `llama-server`, permite conversaciones multi-turno sin enviar datos a servicios externos, con contexto de 8192 tokens.
- Aceleración de generación con decodificación especulativa: el cabezal MTP (`mtphead-Qwen4-35B-A3B-Q5_K.gguf`) con `--spec-draft-n-max 3` reduce el coste por token en CPU; el autor midió 24,4 → 28,6 tok/s (+16,9%) en Ryzen 9 5900X con 12 hilos al pasar de la versión 1.2.1 a la 1.2.2 del motor.
- Despliegue en entornos con restricciones de memoria: al ser un MoE con ~3B parámetros activos, el coste de cómputo por token es mucho menor que el de un modelo denso de 35B, lo que lo hace viable en máquinas con poca RAM frente a alternativas densas del mismo tamaño.
- Integración como backend compatible con API: el servidor expone un endpoint HTTP local (`http://127.0.0.1:8080`) con CORS configurable, apto para conectarse a clientes o interfaces web locales.
- Evaluación de cuantizaciones de precisión mixta: el repositorio sirve como referencia reproducible para comparar el impacto de recuantizar solo tensores densos frente a cuantizaciones uniformes en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una medición de rendimiento de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput (v1.2.1 → v1.2.2) | 24,4 → 28,6 tok/s (+16,9%) | Ryzen 9 5900X, 12 hilos, CPU-only, ejecución corta pareada de 2 ciclos alternos |
| Contexto de ejemplo | 8192 tokens | Configuración `-c 8192 -np 1` |
| Cabezal drafter | 1,61 GB (Q5_K) | `mtphead-Qwen4-35B-A3B-Q5_K.gguf` |

La ganancia de +16,9% es el efecto combinado de todos los valores por defecto de la v1.2.2 (autoactivación de flags `AIDEV_*`, `--dld-profile balanced` y `--mtp-override`), no de un solo ajuste aislado.

## Requisitos de hardware

- Tamaño del repositorio: 35,8 GB en dos shards GGUF; el cabezal drafter añade 1,61 GB. El autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros.
- VRAM: el modelo está diseñado para CPU-only (`-dev none`, `-ngl 0`), por lo que no requiere VRAM. No se proporcionan cifras de VRAM para despliegue en GPU.
- GPU recomendadas: no disponible para esta variante; el autor remite a la variante GPU Cherry-Qwen4-35B-A3B-GPU-GGUF para cifras con GPU.
- CPU: probado en Ryzen 9 5900X con 12 hilos; existe guía para CPUs de 4-6 núcleos Intel/Ryzen.
- Opciones de despliegue: aidevgen engine v1.2.1+ (recomendado, con flags `AIDEV_*` y `--mtp-override`), llama.cpp y ik_llama.cpp (el GGUF es estándar y carga en ambos, pero ignoran los flags específicos del motor aidevgen).
- Latencia y throughput: 24,4 → 28,6 tok/s en CPU Ryzen 9 5900X con 12 hilos (medición del autor, v1.2.1 → v1.2.2).
- Requisito de versión: el cabezal drafter actualizado requiere aidevgen engine v1.2.1 o superior; las builds anteriores rechazan `--mtp-override`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mango-Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | 8192 (ejemplo) | aidevgen-community-license-1.0 | Hugging Face, 3453 descargas | Cuantización GGUF de precisión mixta, CPU-only, con cabezal MTP |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | aidevgen-community-license-1.0 | Hugging Face | Variante sin censura construida del mismo modo |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | 35B totales / ~3B activos | no disponible | aidevgen-community-license-1.0 | Hugging Face | Variante orientada a GPU |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face | Modelo base sin cuantizar |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Idioma: solo inglés (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: aidevgen-community-license-1.0, una licencia propia distinta de las licencias estándar de código abierto; es necesario revisar sus términos antes de uso comercial.
- Riesgo de alucinación: no se documenta una evaluación específica; como modelo de lenguaje generativo, el riesgo existe y debe mitigarse en producción.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Dependencia del motor: las ganancias de velocidad dependen de aidevgen engine v1.2.1+; en llama.cpp o ik_llama.cpp el modelo carga, pero sin los flags `AIDEV_*` ni `--mtp-override`.
- Problema conocido: el nombre antiguo del drafter (`mtp-Qwen4-35B-A3B-Q5_K.gguf`) colisionaba con la autodetección de sidecars de llama.cpp y podía provocar cierres al arrancar; se corrigió renombrándolo a `mtphead-Qwen4-35B-A3B-Q5_K.gguf` y en aidevgen engine v1.2.2+. Si se usa v1.2.1 y hay cierres, hay que borrar el archivo antiguo de la caché de Hugging Face o actualizar.
- El repositorio ocupa 35,8 GB; el espacio en disco y la RAM disponible son un requisito práctico importante para CPU-only.
- El autor advierte de que el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos.
- Contexto de ejemplo limitado a 8192 tokens; no se especifica el máximo soportado por el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura (Durian): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante GPU (Cherry): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Motor aidevgen (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guía de uso del motor: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md
- Sección de CPUs de pocos núcleos: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#low-core-count-pcs-4-6-cores-intel-or-amdryzen
- Sección de defaults `AIDEV_*` para modelos qwen4exp: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#aidev_-defaults-for-qwen4exp-models-v122
- Sitio del autor: https://aidevgen.org
