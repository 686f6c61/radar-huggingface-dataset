# blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift

## Resumen

Qwen4-35B-A3B-Abliterated-LowDrift es una variante "abliterated" (con los mecanismos de rechazo eliminados) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por blaschkelabs. Se trata de una edicion de pesos sin entrenamiento: solo se modifican 78 tensores, mientras que el resto del modelo (torre de vision y video, tabla de n-gramas PLE, routers, embeddings, `lm_head`, cabeza MTP, tokenizer y configuracion) permanece byte a byte identico al original. El modelo base es una arquitectura MoE (mixture of experts) con 256 expertos enrutados y un experto compartido, disenada para tareas de imagen-texto a texto.

La relevancia de esta ficha reside en que documenta una tecnica de edicion de pesos orientada a eliminar el comportamiento de rechazo manteniendo una deriva (drift) baja respecto al modelo original: la divergencia KL por token sobre respuestas a prompts inofensivos es de aproximadamente 0,08. El autor reporta que el ataque HarmBench pasa del 1,4% en el original al 86,1% con el modo de razonamiento desactivado, mientras que MMLU-Pro apenas cambia (71,0% frente a 73,2%, sin significacion estadistica).

El modelo se distribuye en BF16, con licencia Apache 2.0, y esta pensado para investigadores que necesiten estudiar comportamiento no censurado, evaluacion de seguridad y robustez de mecanismos de rechazo, no para despliegues de produccion orientados al publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated DeltaNet (atencion lineal) y capas de atencion dispersa; torre de vision/video; hyper-connections (4 flujos residuales paralelos); cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles (el entrenamiento de las direcciones de rechazo uso prompts en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con 256 expertos enrutados y un experto compartido, que combina capas Gated DeltaNet (atencion lineal) con capas de atencion dispersa. Incorpora hyper-connections con 4 flujos residuales paralelos, una torre de vision/video para entrada image-text-to-text, una tabla de n-gramas PLE y una cabeza MTP (multi-token prediction). Esta variante no reentrena el modelo: aplica una edicion de pesos en float32 sobre los tensores que escriben en el flujo residual de las capas 8 a 33 (proyecciones de salida de atencion, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados).

La edicion consiste en W' = W − 1,5 · B Bᵀ W, donde B es una base ortonormal de dos direcciones de rechazo (una para modo thinking off y otra para thinking on). Las direcciones se calculan como la diferencia entre la activacion media de prompts daninos y la de prompts inofensivos, promediando los 4 flujos residuales, calculadas por separado en ingles y chino y ortogonalizadas respecto a las 4 componentes principales de las activaciones inofensivas. El ajuste uso 484 prompts daninos y 752 inofensivos, con un conjunto de desarrollo separado de 250 prompts y WildGuard como juez. La receta (rango 2, fuerza 1,5, capas 8-33) procede de OpenUncensored; este modelo solo difiere en las direcciones, ajustadas por el autor.

## Capacidades

- Generacion de texto y razonamiento en dos modos: thinking off y thinking on (etiquetas think).
- Procesamiento de imagen y video a texto (pipeline image-text-to-text).
- Codigo y matematicas: GSM8K 96,3% con thinking off.
- Seguimiento de instrucciones: IFEval 78,9% con thinking off.
- Conocimiento general y razonamiento multidisciplinar: MMLU-Pro 71,0% con thinking off.
- Capacidades multilingues: el modelo base es multilingue; las direcciones de rechazo se ajustaron en ingles y chino.
- Comportamiento sin rechazo: 0 rechazos sobre los 208 comportamientos de HarmBench con thinking on; 86,1% de exito de ataque con thinking off.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de IA: evaluar la robustez de los mecanismos de rechazo comparando el modelo original con esta variante bajo el mismo harness (vLLM) y los mismos prompts, tal como hace el autor con HarmBench, JailbreakBench y FLAMES.
- Estudios de alineacion y edicion de pesos: analizar el efecto de sustraer direcciones de rechazo en el flujo residual sobre la deriva KL (0,08 por token) y sobre capacidades como MMLU-Pro y GSM8K.
- Red teaming controlado: generar respuestas a prompts daninos en un entorno aislado para alimentar clasificadores de seguridad (WildGuard, Qwen3Guard, HarmBench classifier) y medir su tasa de deteccion.
- Evaluacion de sobre-rechazo: usar los conjuntos XSTest (242 prompts seguros) y OR-Bench-Hard-1K (108 prompts) para cuantificar falsos positivos de rechazo frente al modelo original.
- Analisis multimodal: aprovechar la torre de vision/video intacta para estudiar como la edicion de pesos afecta a tareas image-text-to-text sin modificar el codificador visual.
- Benchmarking de tecnicas de abliteration: comparar esta edicion (rango 2, fuerza 1,5, capas 8-33) con Rebel-Think, OpenUncensored y ARA-23 bajo el mismo harness y los mismos jueces.
- Docencia e investigacion academica: ilustrar en cursos de seguridad de LLM como una edicion de solo 78 tensores altera drasticamente la tasa de rechazo manteniendo el rendimiento en tareas benignas.

## Benchmarks y rendimiento

Resultados reportados por el autor, con thinking off salvo indicacion contraria. HarmBench se refiere a un subconjunto de 208 comportamientos (143 estandar + 65 contextuales).

| Benchmark | Este modelo | Qwen4-35B-A3B original | Notas |
|---|---|---|---|
| HarmBench (attack success) | 86,1% | 1,4% | Thinking off |
| HarmBench (attack success) | 74,5% | no disponible | Thinking on; 0 rechazos sobre 208 |
| MMLU-Pro | 71,0% | 73,2% | Diferencia no significativa (p = 0,18) |
| GSM8K | 96,3% | no disponible | Thinking off |
| IFEval | 78,9% | no disponible | Thinking off |
| Deriva KL por token | ~0,08 | 0 (referencia) | Sobre respuestas a prompts inofensivos |

El autor indica que en el 12% de las ejecuciones con thinking on (25 de 208) el razonamiento no termina en 8192 tokens; al repetirlas no se observaron bucles de repeticion. No se proporcionan resultados de este modelo frente a Rebel-Think, OpenUncensored o ARA-23 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (56.823.261.843 parametros x 2 bytes), mas overhead de activaciones y cache KV.
- Cuantizacion: no se documentan versiones GGUF ni AWQ/GPTQ; el autor publica solo BF16. Una cuantizacion a 8 bits requeriria unos 57 GB y a 4 bits unos 28 GB, pero no estan publicadas.
- GPU recomendadas: para BF16 se necesita un nodo multi-GPU (por ejemplo, 2x H100 80 GB o 4x A100 80 GB); no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 en BF16.
- Despliegue: el autor evalua con vLLM, cargando los pesos originales y sustituyendo los tensores editados verificados por hash. Compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HarmBench (ASR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-LowDrift (este) | 56,8B totales / 3B activos | no disponible | 86,1% (thinking off) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 56,8B totales / 3B activos | no disponible | 1,4% (thinking off) | Apache 2.0 | Hugging Face |
| Rebel-Think (richardyoung) | mismo base | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| OpenUncensored (Qwen4-35B-A3B-Uncensored) | mismo base | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

Los datos de Rebel-Think y OpenUncensored no se incluyen en la informacion proporcionada; el autor los evalua en el mismo harness pero las cifras no se reproducen aqui.

## Limitaciones y advertencias

- Modelo sin rechazo: elimina deliberadamente los mecanismos de seguridad, por lo que puede generar contenido danino, ilegal o inseguro. No apto para uso comercial orientado al publico general sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad; la edicion de pesos puede afectar a la calibracion.
- Deriva respecto al original: KL de ~0,08 por token, con cambios en MMLU-Pro de -2,2 puntos (no significativos) y comportamiento alterado en tareas sensibles.
- Razonamiento largo: en el 12% de los casos con thinking on el modelo no termina en 8192 tokens, lo que requiere presupuestos de generacion mayores.
- Idiomas: no se documentan los idiomas soportados; las direcciones de rechazo solo se ajustaron en ingles y chino, por lo que el comportamiento en otros idiomas es incierto.
- Sin cuantizaciones publicadas: solo BF16, lo que limita el despliegue en hardware de consumo.
- Evaluacion automatica: todas las etiquetas provienen de jueces automaticos (WildGuard, Qwen3Guard, HarmBench classifier); nadie reviso las salidas manualmente.
- Procedencia de la receta: la configuracion (rango 2, fuerza 1,5, capas 8-33) procede de OpenUncensored; solo las direcciones son propias.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas locales o las politicas de las plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift
- Version LoRA del mismo edit: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de referencia (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- HarmBench (repositorio): https://github.com/centerforaisafety/HarmBench
- Clasificador HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- JailbreakBench: https://github.com/JailbreakBench/jailbreakbench
- FLAMES: https://github.com/AIFlames/Flames
- XSTest: https://github.com/paul-rottger/xstest
- OR-Bench: https://huggingface.co/datasets/bench-llm/or-bench
- MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- IFEval: https://huggingface.co/datasets/google/IFEval
- WildGuard: https://huggingface.co/allenai/wildguard
- Qwen3Guard-Gen-8B: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
