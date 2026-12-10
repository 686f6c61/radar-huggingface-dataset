# agilealpha1/Qwen4-35B-A3B-8GB-EN-Only-GGUF

## Resumen

Qwen4-35B-A3B-8GB-EN-Only-GGUF es una cuantizacion y poda de expertos del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario agilealpha1. Se trata de un artefacto GGUF de 6,76 GB disenado para ejecutarse integramente en una GPU consumer de 8 GB de VRAM (RTX 3070 / 3070 Ti), empleando un runtime no estandar llamado llamAmpere en su version 0.8.2.2 o superior. El modelo no carga en llama.cpp estandar segun advierte el propio autor.

La pieza central es una poda selectiva del trunk MoE: se conservan 108 de los 256 expertos por capa (K=108) en 41 capas, seleccionados mediante un ranking reproducible orientado a ingles, codigo y numeros. El resultado reduce el fichero de 12,93 GB (version sin podar, 2,9 bpw) a 6,76 GB, a costa de recortar idiomas no ingleses y de degradar la perplejidad en prosa narrativa en ingles (PPL 8,085 frente a 3,967 del modelo sin podar).

El interes practico es acotado pero claro: demuestra que un MoE de 35B con 3B activos puede servir en una GPU de 8 GB con decodificacion especulativa MTP, alcanzando 108,55 tok/s en un portatil con RTX 3070 Ti Laptop. La contrapartida es una perdida medible en calidad de prosa, contexto reducido a 8K y dependencia de un runtime propietario de facto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con trunk podado a K=108 de 256 expertos por capa; decodificacion especulativa MTP (blk.40) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); el artefacto podado no declara recuento efectivo |
| Parametros activos | 3B (A3B, segun denominacion del modelo base) |
| Longitud de contexto | 8.192 tokens (8K) en la build K108-v3; el modelo sin podar soporta 32.768 |
| Tipos de cuantizacion | GGUF 2,9 bpw de origen (jakeatx ATX-8GB), rebanado sin recuantizar; tabla PLE externa en IQ4_NL; cache KV en sjkvarn4 |
| Idiomas soportados | Ingles (exclusivamente); idiomas CJK y otros fuertemente podados |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (6.762.819.840 bytes) + tabla N-gram PLE externa en GGUF (11,52 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos, 35B parametros totales y 3B activos por token. Sobre esa base, el autor aplica una poda de expertos por capa: de los 256 expertos disponibles en cada una de las 41 capas del trunk, se conservan 108. La seleccion se realizo con un pipeline reproducible documentado en el repositorio del autor, usando un corpus compuesto por codigo, generacion, numeros y prosa en ingles. El fichero `expert_stats_v3.json` (670 KB) contiene los rankings por capa.

La innovacion tecnica principal no esta en el entrenamiento, sino en el empaquetado y el runtime. El artefacto depende de llamAmpere 0.8.2.2+, un fork de llama.cpp que implementa el formato AIF25_V3 para GPUs Ampere (RTX 30-series). Incluye decodificacion especulativa MTP con `d=2` y una tabla N-gram PLE externa de 11,52 GB que se transmite desde SSD NVMe sin consumir VRAM. El autor no documenta datos de entrenamiento adicionales, fine-tuning, RLHF ni DPO; el modelo base se distribuye tal cual, solo recuantizado y podado. El contexto se recorta de 32K a 8K para que el trunk quepa en 8 GB.

## Capacidades

- Generacion de texto en ingles con calidad degradada en prosa narrativa (PPL 8,085 frente a 3,967 sin podar).
- Generacion de codigo con fidelidad alta: Top-1 del 94,2% y PPL 1,386 en el conjunto de evaluacion de 5,4K tokens.
- Aritmetica y manejo de numeros: 12/12 en el subconjunto numerico de la evaluacion de 40 items.
- Copia literal (verbatim copy): 11/12 bloques con CER del 0,14%.
- Razonamiento de sentido comun basico: 6/6 en la categoria "age" de la evaluacion interna.
- Decodificacion especulativa MTP integrada en el runtime, con hasta 108,55 tok/s en single-stream.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue practicamente nula: el autor reconoce que los idiomas no ingleses se podan agresivamente.

## Casos de uso

- Autocompletado y generacion de codigo en local: el modelo mantiene Top-1 del 94,2% y PPL 1,386 en codigo, por lo que puede integrarse en editores o pipelines de CI/CD en estaciones con RTX 3070, sin enviar codigo a la nube.
- Procesamiento de documentos tecnicos en ingles: la copia literal es casi perfecta (11/12 bloques, CER 0,14%), lo que lo hace util para extraccion y reformateo de fragmentos sin parafrasear.
- Tareas aritmeticas y de conteo: el 12/12 en el subconjunto numerico lo hace adecuado para calculos sencillos, validacion de cifras y generacion de tablas de datos en ingles.
- Asistente de terminal o CLI en ingles: con contexto de 8K y 108 tok/s, sirve para explicar comandos, resumir salidas de logs y responder preguntas puntuales en un portatil con GPU de 8 GB.
- Prototipado e investigacion de tecnicas de poda MoE: el repositorio del autor incluye scripts de calibracion y benchmarks Roofline, utiles para reproducir y extender el metodo.
- Demos de inferencia local de bajo consumo: el espacio de Hugging Face del autor (8gb-llm-bench) permite comparar este artefacto con otras alternativas que caben en 8 GB de VRAM.
- Generacion de tests unitarios y comentarios de codigo en ingles: el rendimiento en codigo es el punto mas solido del artefacto y encaja en flujos de desarrollo con GPU consumer.

## Benchmarks y rendimiento

Resultados medidos en un portatil con RTX 3070 Ti Laptop 8 GB, i7-12700H, 16 GB DDR5 y SSD NVMe SK hynix BC711, comparando la build K108-v3 con el modelo sin podar a 2,9 bpw:

| Metrica | Sin podar 2,9 bpw (lossless) | K108-v3 (podado) |
|---|---|---|
| Tamano del trunk | 12,93 GB (expertos en RAM) | 6,76 GB (100% en VRAM) |
| Contexto | 32.768 | 8.192 |
| Velocidad de decodificacion | 62,19 tok/s (42,35 en frio) | 108,55 tok/s (1,75x) |
| Evaluacion de 40 items | 40/40 (12/12 num, 10/10 word, 6/6 age, 12/12 py) | 34/40 (12/12 num, 8/10 word, 6/6 age, 8/12 py) |
| Copia literal (12 bloques) | 12/12 (CER 0,00%) | 11/12 (CER 0,14%) |
| Fidelidad en codigo (5,4K) | PPL 1,319, Top-1 100% | PPL 1,386, Top-1 94,2%, KLD 0,0866 |
| Prosa en ingles (5,4K) | PPL 3,967, Top-1 100% | PPL 8,085, Top-1 60,1%, KLD 0,9765 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,76 GB para el trunk completo en GPU a contexto 8K; se recomienda tener menos de 750 MiB de VRAM ociosa antes de lanzar.
- GPU recomendadas: RTX 3070 y RTX 3070 Ti (Ampere, formato AIF25_V3). El autor no confirma compatibilidad con otras arquitecturas.
- Cabe en GPU consumer de 8 GB; no se documenta funcionamiento en GPUs de 6 GB ni en AMD o Intel.
- Despliegue: exclusivamente mediante llamAmpere 0.8.2.2+ (fork de llama.cpp). No carga en llama.cpp estandar, y no se mencionan vLLM, Ollama ni TGI.
- Almacenamiento: 6,76 GB para el trunk mas 11,52 GB para la tabla PLE externa, que se transmite desde NVMe sin consumir VRAM.
- Rendimiento: 108,55 tok/s en single-stream con MTP `d=2` y Full Top-8; 62,19 tok/s en la version sin podar.
- Flags relevantes: `-c 8192 -ngl 99 --fit off -fitt 500 -np 1 -fa on`, cache KV en `sjkvarn4`, `LLAMA_Q4S_PIPESTOP=0.95` y `LLAMA_Q4S_PIPESTOP_NMAX=2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-8GB-EN-Only (K108-v3) | 35B totales / 3B activos (podado a K=108) | 8.192 | Apache 2.0 | GGUF, requiere llamAmpere |
| Qwen4-35B-A3B-ATX-8GB-2,9bpw (jakeatx, sin podar) | 35B totales / 3B activos | 32.768 | Apache 2.0 | GGUF, mismos requisitos de runtime |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la informacion | Apache 2.0 | Pesos originales, requiere hardware mayor |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion proporcionada; no se dispone de datos de benchmarks frente a modelos de otras familias.

## Limitaciones y advertencias

- Dependencia de un runtime no estandar: el artefacto no carga en llama.cpp oficial y exige llamAmpere 0.8.2.2+ con formato AIF25_V3.
- Solo ingles: los idiomas CJK y otros se podan deliberadamente; el uso multilingue no es viable.
- Calidad de prosa degradada: PPL 8,085 frente a 3,967 del modelo sin podar (aproximadamente el doble), con Top-1 del 60,1% frente al 100%.
- Contexto reducido a 8K, la cuarta parte de los 32K del modelo sin podar.
- Perdida de codigo medible: 8/12 en la categoria py frente a 12/12 sin podar, y Top-1 del 94,2% frente al 100%.
- Riesgo de alucinacion no cuantificado por el autor; la evaluacion se limita a 40 items y conjuntos de 5,4K tokens, sin benchmarks estandar como MMLU o HumanEval.
- Requiere un fichero companion de 11,52 GB (tabla PLE) que debe descargarse aparte y transmitirse desde NVMe.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork concreto del runtime anade riesgo de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agilealpha1/Qwen4-35B-A3B-8GB-EN-Only-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version sin podar del autor original: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-8GB-2.9bpw-GGUF
- Ficheros companion (tabla PLE): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Repositorio de codigo, calibracion y benchmarks: https://github.com/agilealpha1/qwen4-35b-8gb-100tps
- Hub de benchmarks bajo 8 GB VRAM: https://huggingface.co/spaces/agilealpha1/8gb-llm-bench
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
