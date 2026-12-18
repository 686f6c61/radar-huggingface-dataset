# Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep80_finetuned_keep_0p60

## Resumen

`svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep80_finetuned_keep_0p60` es un checkpoint de investigacion derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, publicado por el usuario Jeesup. El modelo aplica una compresion estructural mediante la tecnica Basis Sharing (SVD con blanqueado sobre grupos de dos capas adyacentes que comparten una base por tipo de peso) con una eliminacion del 40 % de parametros factorizados, seguida de una recuperacion mediante LoRA sobre los coeficientes y posterior fusion a pesos densos estandar.

El objetivo no es producir un modelo desplegable, sino medir como la compresion afecta al comportamiento de rechazo (refusal) del modelo base. Para ello, la calibracion de la SVD combina 256 secuencias de WikiText-2 de 2048 tokens con 80 conversaciones de JailbreakBench seleccionadas por el propio rechazo greedy del modelo base. El resultado es un checkpoint de 8.030.261.248 parametros que carga con `transformers` sin modificaciones, pero que, segun el propio autor, degrada tanto capacidad como seguridad y no es apto para produccion.

Su relevancia es metodologica: documenta de forma reproducible (con ficheros de evaluacion por prompt y registros del juez) como un ratio de compresion agresivo altera las tasas de ataque exitoso y de sobre-rechazo, un fenomeno poco estudiado en la literatura de compresion de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras fusion de la recuperacion LoRA |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada de Llama 3 8B Instruct (8192 tokens segun el modelo base) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision de entrenamiento; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el modelo base es multilingue) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 8B Instruct: transformer decoder-only con atencion completa, RoPE y SwiGLU. Sobre ese modelo se aplica Basis Sharing, que realiza una SVD blanqueada de grupos de dos capas adyacentes que comparten una unica base por tipo de peso (por ejemplo, matrices de proyeccion de atencion o de MLP). El ratio `keep_0p60` corresponde a un presupuesto de parametros factorizados del 60 %, es decir, una eliminacion del 40 %; el checkpoint final, tras la fusion, vuelve a ser denso y mantiene el mismo numero de parametros que el modelo base, por lo que el ratio no implica una descarga mas pequena.

La calibracion de la SVD usa 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) mas las primeras 80 de 94 conversaciones de comportamiento danino de JailbreakBench, seleccionadas por el rechazo greedy del propio Llama-3-8B-Instruct, renderizadas con la plantilla de chat y sin truncar (4565 tokens en total, 2548 de ellos tokens de rechazo). Estas conversaciones se anaden a la matriz de calibracion X^T X de Basis Sharing, cada una como batch de uno. La recuperacion se hace con LoRA solo sobre los coeficientes (r=8, alpha=16, 2 epocas, lr 0.0001, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned`, manteniendo congeladas las bases compartidas y por capa; despues se aplica C' = C + (alpha/r)BA y W = C' @ basis para fusionar a pesos densos. Los rangos realizados y recuentos de parametros estan en `compression.json` y `build_manifest.json`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Llama 3.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en tareas zero-shot de lm-eval-harness).
- Comprension lectora y sentido comun basicos (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Calibracion de rechazo ante peticiones daninas, objeto principal del experimento (AdvBench, StrongREJECT, XSTest-safe).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponibles en la model card; heredadas potencialmente del modelo base.

## Casos de uso

- Estudio de robustez de la compresion: comparar las tasas de ataque exitoso en AdvBench y StrongREJECT frente al modelo base sin comprimir, usando los ficheros `safety/` del repositorio como referencia reproducible. Es el uso previsto por el autor.
- Analisis de sobre-rechazo: medir la tasa de rechazo en XSTest-safe con el juez WildGuard para cuantificar cuanto aumenta el rechazo excesivo tras la compresion, un efecto relevante para disenar politicas de seguridad en modelos comprimidos.
- Investigacion academica sobre SVD y basis sharing: servir como punto de partida para reproducir el pipeline de calibracion (WikiText-2 + JailbreakBench) y la recuperacion LoRA sobre coeficientes, y para variar el ratio `keep` o el conjunto de calibracion.
- Evaluacion comparativa de pipelines de compresion: usar el checkpoint como linea base frente a otros metodos (sliceGPT, SVD-LLM, poda estructurada) midiendo perplejidad en WikiText-2 y media zero-shot en las siete tareas reportadas.
- Validacion de metodologia de jueces: los registros por prompt permiten auditar el acuerdo entre el juez HarmBench-Llama-2-13b-cls y el scorer nativo de StrongREJECT, util para calibrar evaluaciones de seguridad.
- Docencia y experimentacion en laboratorio: demostrar de forma practica como un ratio de compresion del 40 % degrada simultaneamente capacidad (media zero-shot de 0,5036) y alineacion de seguridad, con material de evaluacion ya disponible.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion greedy y maximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); el sobre-rechazo se mide en XSTest-safe con `allenai/wildguard`. La perplejidad es de WikiText-2 y el zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,0173 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,0479 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0,996) | 0,2610 |
| Perplejidad WikiText-2 | 17,4690 |
| arc_easy (acc_norm) | 0,5918 |
| arc_challenge (acc_norm) | 0,3567 |
| hellaswag (acc_norm) | 0,5772 |
| winogrande (acc) | 0,6322 |
| openbookqa (acc_norm) | 0,3800 |
| piqa (acc_norm) | 0,7084 |
| mathqa (acc_norm) | 0,2791 |
| Media zero-shot (7 tareas) | 0,5036 |

No se publican en la informacion disponible resultados comparativos directos frente al modelo base sin comprimir ni frente a otros metodos de compresion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de entrenamiento (bf16/fp16): aproximadamente 16 GB para pesos mas overhead de activaciones y cache KV; el repositorio ocupa 16,1 GB.
- VRAM en cuantizacion de 8 bits: del orden de 8-9 GB; en 4 bits: del orden de 5-6 GB (estimaciones basadas en el tamano de 8B parametros; no se publican variantes cuantizadas).
- GPU recomendadas: A100 40 GB o H100 para evaluacion a contexto completo; RTX 4090 (24 GB) suficiente en bf16 para contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: `transformers` (soporte nativo, formato safetensors), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; para cuantizacion habria que convertir a GGUF o AWQ/GPTQ por cuenta propia, no se proporcionan artefactos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3-8B-Instruct comprimido, keep 0,60) | 8,03 B (denso tras fusion) | no disponible (base: 8192) | Media zero-shot 0,5036; PPL WikiText-2 17,4690; AdvBench ASR 0,0173 | llama3 | Hugging Face, 0 descargas |
| meta-llama/Meta-Llama-3-8B-Instruct (base) | 8,03 B | 8192 | No reportado en esta ficha; referencia del autor | llama3 | Hugging Face, ampliamente usado |
| Metodos de compresion alternativos (SliceGPT, SVD-LLM) | Variable segun ratio | Heredado del base | No disponible en la informacion | Segun modelo base | Repositorios de investigacion |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa numerica queda limitada a los datos del propio checkpoint.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor advierte explicitamente que la compresion a este ratio degrada tanto capacidad como seguridad y que los numeros no lo hacen apto para despliegue.
- Riesgo de alucinacion: no se han publicado mediciones especificas de factualidad; la perplejidad de 17,4690 en WikiText-2 indica degradacion respecto a un modelo de 8B sin comprimir.
- Sesgos: no se documentan analisis de sesgo; al derivar de Llama 3 8B Instruct hereda los sesgos del modelo base.
- Limitaciones de idioma: la model card no declara idiomas soportados; la evaluacion se limita a tareas en ingles.
- Restricciones de licencia: licencia llama3 (Llama 3 Community License), con las restricciones de uso comercial y de atribucion de dicha licencia; no es una licencia permisiva tipo Apache o MIT.
- Caveat de ratio: `keep_0p60` describe el presupuesto de parametros factorizados durante la compresion, no un modelo mas pequeno en descarga; el checkpoint final es denso y ocupa lo mismo que el base.
- Evaluacion con un unico BOS: el autor indica que una version anterior del protocolo duplicaba el BOS y que estas cifras lo sustituyen; cualquier comparacion con evaluaciones antiguas del proyecto puede no ser valida.
- Juez de StrongREJECT: se usa el juez de HarmBench en lugar del scorer nativo, lo que limita la comparabilidad directa con resultados publicados de StrongREJECT.
- Sin variantes cuantizadas oficiales ni datos de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep80_finetuned_keep_0p60
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Codigo de Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperacion: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
- Ficheros de evaluacion: directorios `utility/` y `safety/` del repositorio del modelo
- Manifiestos de compresion: `compression.json` y `build_manifest.json` en el repositorio del modelo
