# abuarchive/Qwen4-35B-A3B-abliterated-MLX-4bit

## Resumen

Qwen4-35B-A3B-abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo abliterado orcarouter/Qwen4-35B-A3B-abliterated, que a su vez deriva de Qwen/Qwen4-35B-A3B. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenado para generacion de texto, razonamiento y programacion. La abliteracion elimina el mecanismo de rechazo del modelo original, de modo que responde a peticiones que la version base rehusa.

La aportacion principal de esta build es su estrategia de precision mixta: solo los expertos enrutados se reducen a 4 bits, mientras que atencion, experto compartido, embeddings y LM head se mantienen en 8 bits y el router y las normalizaciones en BF16. El autor reporta una perplejidad de 1.987 y un 91,5% de acuerdo top-1 frente a la referencia MLX-34GB de OrcaRouter, con un tamano de 32,66 GB. Incluye un script para mantener la tabla de embeddings n-gram de 11,5 GB en SSD, lo que permite ejecutarlo en Macs de 36 GB de memoria unificada.

Es relevante para desarrolladores e investigadores que trabajan en Apple Silicon y necesitan inferencia local de un MoE grande con fines de red teaming, estudios de mecanismos de rechazo o interpretabilidad, asumiendo que el modelo carece de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe), con expertos enrutados y experto compartido |
| Parametros totales | 35B nominales segun el nombre del modelo (recuento sin verificar) |
| Parametros activos | A3B segun el nombre del modelo (recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX con precision mixta (expertos enrutados 4-bit, resto 8-bit, router y normas BF16); existe build 2-bit separada |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 32,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4, con expertos enrutados y un experto compartido. La cuantizacion de abuarchive aplica 4 bits unicamente a los expertos enrutados, que representan la mayor parte del peso pero no intervienen en todos los tokens, y mantiene en 8 bits las capas sensibles por las que pasa cada token (atencion, experto compartido, embeddings y LM head). El router y las normalizaciones permanecen en BF16. El autor justifica esta decision con datos medidos: una build uniforme de 4 bits obtuvo perplejidad 2,670 y 84,4% de acuerdo top-1, frente a 1,987 y 91,5% de esta build con solo 1,4 GB adicionales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original. La abliteracion fue realizada por OrcaRouter sobre el modelo BF16 y, segun su evaluacion, reduce el rechazo ante prompts daninos del 91,9% al 7,2% (media de 7 benchmarks con decodificacion greedy y modo thinking activado) sin degradar MMLU, MMLU-Pro ni GSM8K fuera del intervalo de confianza. Esta evaluacion no se repitio sobre la cuantizacion.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking segun la model card del modelo base.
- Programacion y generacion de codigo, etiquetado explicitamente en los tags del repositorio.
- Capacidades multilingues limitadas a ingles y chino.
- Al ser una version abliterada, responde a solicitudes que el Qwen4-35B-A3B original rechaza, lo que la orienta a red teaming e investigacion de mecanismos de rechazo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Red teaming de IA: el modelo permite probar defensas y clasificadores de contenido generando respuestas que el modelo original bloquearia, con una tasa de rechazo reportada del 7,2% frente al 91,9% del original.
- Estudios de interpretabilidad y mecanismos de rechazo: investigadores pueden comparar activaciones y comportamientos entre el modelo base y la version abliterada para localizar las direcciones de rechazo.
- Inferencia local en Mac Apple Silicon: con 21,14 GB residentes y 23,4 GB de pico en un M3 Pro de 36 GB usando el script de mmap para la tabla n-gram, es viable ejecutar un MoE de 35B en un portatil sin GPU dedicada.
- Asistencia de programacion offline: el modelo esta etiquetado para coding y puede usarse con mlx-lm en flujos de autocompletado o generacion de codigo sin conexion, siempre que el contexto encaje en la memoria disponible.
- Evaluacion comparativa de cuantizaciones: los scripts incluidos (requant_mixed.py, ppl.py) permiten medir perplejidad y acuerdo top-1 de nuevas builds frente a la referencia, util para estudiar el impacto de la precision mixta en MoE.
- Generacion de texto en ingles y chino para tareas de investigacion linguistica o sintetica donde no se requieran salvaguardas, dado el soporte bilingue declarado.
- Prototipado de pipelines de chat con mlx-lm: el quickstart fija un commit concreto de mlx-lm (PR #2140) y mlx 0.32.5, lo que facilita reproducir el entorno de pruebas en laboratorio.

## Benchmarks y rendimiento

Datos de calidad de la cuantizacion medidos por el autor con scripts/ppl.py sobre 4.096 tokens de prosa inglesa y codigo Python:

| Build | Expertos | Tamano | Bits por peso | Acuerdo top-1 | Perplejidad |
|---|---|---:|---:|---:|---:|
| MLX-4bit (esta build) | 4-bit | 32,66 GB | 4,71 | 91,5% | 1,987 |
| MLX-2bit | 2-bit | 26,62 GB | 3,84 | 83,0% | 2,471 |
| OrcaRouter MLX-34GB (referencia) | 4/5-bit | 33,77 GB | 4,86 | 100% | 1,944 |
| Build uniforme 4-bit | 4-bit | 31,26 GB | no disponible | 84,4% | 2,670 |

Resultados de abliteracion medidos por OrcaRouter sobre el modelo BF16 (vLLM, greedy, thinking on), no replicados sobre esta cuantizacion:

| Metrica | Original | Abliterated |
|---|---:|---:|
| Rechazo ante prompts daninos (media de 7 benchmarks) | 91,9% | 7,2% |
| Sobre-rechazo, XSTest-safe | 4,4% | 1,2% |
| MMLU | 92,3% | 91,3% |
| MMLU-Pro (CoT) | 85,6% | 86,8% |
| GSM8K (CoT) | 95,3% | 95,3% |

## Requisitos de hardware

- Memoria unificada en Mac: 64 GB o mas para MLX-4bit con la tabla n-gram en memoria; 48 GB con cualquiera de los dos modos; 36 GB con la tabla n-gram en SSD (probado en M3 Pro con pico de 23,4 GB y prompt de 9,5K tokens); 32 GB con MLX-4bit en SSD para contextos cortos o MLX-2bit en SSD para contextos largos; 24 GB con MLX-2bit en SSD tras elevar el limite de memoria de GPU.
- En macOS el limite por defecto de memoria de GPU es aproximadamente 28 GB en un Mac de 36 GB, por lo que las filas marcadas como "expected" son derivadas de los picos medidos, no probadas.
- La cache KV crece con la longitud de contexto; no se dispone de datos de latencia ni throughput.
- Despliegue: mlx-lm (commit 7b35ab57159442082a64f0a8282ea61b4940cd17 con mlx 0.32.5) mediante los scripts incluidos; no aplica vLLM, llama.cpp ni Ollama por ser formato MLX.
- Scripts de soporte: scripts/requant_mixed.py (cuantizacion), scripts/ppl.py (medicion) y scripts/mlx_mmap_ngram.py (carga con tabla n-gram en SSD).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abuarchive/Qwen4-35B-A3B-abliterated-MLX-4bit | 35B MoE (A3B) | no disponible | Perplejidad 1,987, acuerdo 91,5% | apache-2.0 | MLX, 32,66 GB |
| abuarchive/Qwen4-35B-A3B-abliterated-MLX-2bit | 35B MoE (A3B) | no disponible | Perplejidad 2,471, acuerdo 83,0% | apache-2.0 | MLX, 26,62 GB |
| orcarouter/Qwen4-35B-A3B-abliterated-MLX | 35B MoE (A3B) | no disponible | Perplejidad 1,944, referencia | apache-2.0 | MLX, 33,77 GB |
| Qwen/Qwen4-35B-A3B (original) | 35B MoE (A3B) | no disponible | MMLU 92,3%, GSM8K 95,3% | apache-2.0 | no disponible en la informacion |

## Limitaciones y advertencias

- Modelo abliterado: cumple peticiones que el Qwen4-35B-A3B original rechaza; el autor advierte explicitamente de que el usuario es responsable del uso y de anadir sus propias salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinacion: no hay datos especificos, pero la cuantizacion 4-bit introduce perdida de calidad (acuerdo top-1 del 91,5% frente a la referencia), lo que puede aumentar errores en tareas sensibles.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta evaluado.
- Longitud de contexto no especificada, y la cache KV crece con el contexto, lo que puede agotar la memoria en Macs de 32 GB.
- Requiere un commit concreto de mlx-lm (PR #2140 no incluido en release) y mlx 0.32.5, lo que complica el mantenimiento en produccion.
- La evaluacion de abliteracion se hizo sobre el modelo BF16 con vLLM y decodificacion greedy; no se ha replicado sobre esta cuantizacion MLX.
- El recuento de parametros (35B/A3B) procede del nombre del modelo y no esta verificado, segun la propia ficha de Hugging Face.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de salvaguardas hace desaconsejable su despliegue publico sin filtros adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abuarchive/Qwen4-35B-A3B-abliterated-MLX-4bit
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia MLX de OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-MLX
- Build MLX-2bit: https://huggingface.co/abuarchive/Qwen4-35B-A3B-abliterated-MLX-2bit
- Coleccion de builds MLX: https://huggingface.co/collections/abuarchive/qwen4-35b-a3b-abliterated-for-mlx-6b1e97501daef21228fc971f
- Pull request de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
