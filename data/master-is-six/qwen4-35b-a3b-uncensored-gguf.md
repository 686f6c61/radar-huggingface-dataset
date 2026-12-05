# master-is-six/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, publicado por el usuario master-is-six bajo licencia Apache 2.0. Se trata de una version "abliterated" y "uncensored" del modelo base Qwen/Qwen4-35B-A3B, es decir, con los mecanismos de rechazo reducidos o eliminados mediante tecnicas de abliteracion, manteniendo segun el autor la calidad original ("zero-lobotomy"). El repositorio ofrece dos cuantizaciones: Q4_K_M (recomendada para consumo) y Q8_0 (casi sin perdida, 56 GiB).

El modelo base es un transformer tipo Mixture-of-Experts con 55.518.065.792 parametros totales segun los safetensors del modelo original, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35 mil millones de parametros y unos 3 mil millones activos por token (dato no confirmado explicitamente en la informacion disponible). Esta disenado para generacion de texto, razonamiento, codigo y matematicas, e incluye capacidades de vision segun las notas de despliegue (modulo `model.visual`).

La relevancia de esta ficha radica en que ofrece una via de despliegue local en llama.cpp, Ollama y LM Studio con soporte nativo para la arquitectura `qwen4exp`, con velocidades declaradas de 191 tok/s en generacion sobre GPU Blackwell con Q4_K_M. No obstante, conviene tratar con cautela los benchmarks declarados, que no estan verificados y proceden de un conjunto de evaluacion propio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen4-35B-A3B), con modulo visual (`model.visual`) |
| Parametros totales | 55.518.065.792 (dato de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B segun la nomenclatura "A3B" (no confirmado explicitamente) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con Mixture-of-Experts (MoE), segun se deduce de la nomenclatura "35B-A3B" y de las notas del autor sobre "Hyper-Connection-Aware". Las notas de despliegue mencionan 40 capas, un modulo `model.visual` (vision) y una tabla N-gram de 20.48B parametros que puede mantenerse en RAM de CPU, lo que apunta a innovaciones en decodificacion especulativa mediante MTP (multi-token prediction) y a un mecanismo de atencion o conexiones especiales que el autor denomina "hyper-connection".

La version publicada en este repositorio es una cuantizacion GGUF de un modelo previamente "abliterated" (master-is-six/Qwen4-35B-A3B-Abliterated), que a su vez deriva del Qwen/Qwen4-35B-A3B original. La abliteracion elimina direcciones de rechazo en el espacio de activaciones, y el autor afirma mantener la calidad con un "zero-lobotomy" (sin eliminar capacidades). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. El autor menciona una divergencia KL de 0.0118 respecto al modelo original en la version BF16.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y resolucion de problemas (ARC-Challenge declarado al 99%).
- Matematicas (GSM8K declarado al 96%).
- Generacion de codigo (HumanEval pass@1 declarado al 95%).
- Capacidades de vision segun la presencia del modulo `model.visual` y la mencion "VLM PASS" en la suite del autor.
- Soporte de decodificacion especulativa mediante MTP (multi-token prediction) en vLLM y SGLang.
- Modo "uncensored": reduccion de rechazos en contenido sensible, orientado a usos creativos y de investigacion.
- Compatibilidad con tool calling y function calling a traves de los runtimes de inferencia (llama.cpp server, Ollama), aunque no se detalla soporte nativo explicito en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: con Q4_K_M y 24-32 GB de VRAM se puede ejecutar en una RTX 4090 o similar mediante llama.cpp, Ollama o LM Studio, lo que permite prototipar sin depender de la nube.
- Generacion de codigo en pipelines de desarrollo: el modelo declara un 95% en HumanEval pass@1 y puede integrarse en asistentes de programacion locales que no envian codigo a servidores externos.
- Razonamiento matematico y analisis: con un 96% declarado en GSM8K, es util para tutoria automatica, resolucion de problemas paso a paso y verificacion de calculos en entornos educativos.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el modelo original.
- Escritura creativa y roleplay: la variante "uncensored" esta pensada para ficcion literaria y narrativa sin filtros excesivos, aunque la version especifica de roleplay es otro modelo de la suite del autor.
- Procesamiento de documentos con vision: el modulo visual permite extraer informacion de imagenes o capturas en flujos de automatizacion documental, siempre que se valide su calidad real.
- Atencion al cliente en ingles y chino: conversaciones multi-turno con contexto conversacional, aunque la longitud de contexto no esta documentada y limita la planificacion.

## Benchmarks y rendimiento

Los siguientes resultados son declarados por el autor del modelo y no estan verificados de forma independiente. Proceden de su propia suite de evaluacion.

| Metrica | Resultado declarado | Verificado |
|---|---|---|
| ARC-Challenge (100) | 99.0 | No |
| GSM8K (100) | 96.0 | No |
| HumanEval pass@1 (60) | 95.0 | No |
| Media macro (260) | 96.67 | No |
| Velocidad de generacion Q4_K_M (tok/s, Blackwell) | 191.0 | No |

Ademas, el autor reporta 159.7 tok/s en prompt y 191.0 tok/s en generacion con CUDA llama-cli sobre Q4_K_M, y una divergencia KL de 0.0118 respecto al modelo original en la version BF16. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM para Q4_K_M: 24-32 GB, o descarga parcial con offload a CPU.
- VRAM para Q8_0: 64-96 GB (referencia casi sin perdida, 56 GiB de pesos).
- BF16 en una sola GPU: 80-96 GB (RTX PRO 6000, A100, H100), manteniendo las 40 capas, el modulo visual y el lm_head en GPU (~68 GiB) y la tabla N-gram de 20.48B en RAM de CPU.
- GPU de consumo: Q4_K_M cabe en una RTX 4090 (24 GB) con offload parcial o en GPUs de 32 GB; Q8_0 requiere GPUs profesionales o multi-GPU.
- Opciones de despliegue: llama.cpp (master con soporte `qwen4exp`), llama-server con API compatible con OpenAI, Ollama, LM Studio, vLLM y SGLang (con decodificacion especulativa MTP).
- Rendimiento declarado: 191 tok/s de generacion con Q4_K_M en GPU Blackwell; no hay datos de latencia para otras configuraciones.
- Parametros de muestreo recomendados por el autor: temperature=0.6, top_p=0.95, min_p=0.05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 55.5B totales (~3B activos) | No disponible | Apache 2.0 | GGUF | Version abliterated, benchmarks no verificados |
| Qwen/Qwen4-35B-A3B (base) | 55.5B totales (~3B activos) | No disponible | Apache 2.0 | Safetensors | Modelo original con alineacion estandar |
| master-is-six/Qwen4-35B-A3B-Abliterated | 55.5B totales (~3B activos) | No disponible | Apache 2.0 | BF16 | Version BF16 del mismo modelo abliterated |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | No disponible | No disponible | Apache 2.0 | BF16 | Variante orientada a roleplay y ficcion literaria |

No se dispone de datos de benchmarks independientes que permitan comparar el rendimiento real frente a alternativas de la misma categoria. Los datos de contexto y parametros activos del modelo base no estan confirmados en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados (ARC 99%, GSM8K 96%, HumanEval 95%) no estan verificados y proceden de una suite propia del autor; deben tomarse como orientativos.
- La abliteracion puede degradar la coherencia en tareas complejas y aumentar la probabilidad de contenido inapropiado o sesgado; no es recomendable para produccion orientada al publico general sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la reduccion de mecanismos de rechazo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar aplicaciones con documentos largos.
- El modelo requiere llama.cpp master con soporte `qwen4exp`; versiones antiguas pueden no cargarlo correctamente.
- En despliegues con decodificacion especulativa MTP, el autor advierte que valores agresivos de K>=2 pueden degradar la estabilidad en tareas de codigo o estructuradas.
- Aunque la licencia es Apache 2.0, el uso comercial de una version uncensored conlleva responsabilidad legal y reputacional sobre el contenido generado.
- El repositorio tiene muy pocas descargas (23) y un solo like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo BF16 abliterated: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante roleplay: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante web/frontend: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Galeria interactiva: https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
- Suite de benchmarks del autor: https://huggingface.co/datasets/master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench
