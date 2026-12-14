# barozp/Qwen3.8-27B-Opus-Distill-v2-GGUF

## Resumen

Qwen3.8-27B-Opus-Distill-v2-GGUF es la distribucion en formato GGUF del modelo barozp/Qwen3.8-27B-Opus-Distill-v2, un ajuste fino de Qwen/Qwen3.8-27B entrenado sobre trazas de razonamiento de Claude Opus. El autor del ajuste y de la cuantizacion es el usuario de Hugging Face barozp. El modelo resuelve un problema concreto de la version anterior (v1): un bucle de auto-verificacion que consumia todo el presupuesto de tokens sin producir salida visible cuando se combinaban restricciones de formato como "no prose" y "no markdown". La v2 se reentreno sobre un dataset reconstruido en el que cada fila se traza a una traza original de Opus y se eliminaron las filas con el patron de bucle.

El modelo base tiene 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y es multimodal: el pipeline declarado es image-text-to-text y la torre de vision se distribuye como archivo mmproj independiente. Conserva la cabeza MTP (multi-token prediction) del modelo base, lo que permite decodificacion especulativa en llama.cpp y en Apple Silicon mediante los formatos MTPLX. La licencia es Apache 2.0.

La relevancia de esta ficha esta en que ofrece el modelo en un rango de cuantizaciones que va de 54,66 GB (BF16) a 7,87 GB (IQ1_M), lo que permite desplegarlo desde estaciones de trabajo con multiples GPU hasta equipos consumer con 8-12 GB de VRAM. No se han publicado mediciones de calidad (KL divergence o perplejidad) por archivo cuantizado, por lo que la eleccion de cuantizacion debe hacerse por tamano y dejando margen para la cache KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza MTP (multi-token prediction) y torre de vision; detalles completos de la arquitectura del modelo base no disponibles |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_XXS (imatrix), IQ2_XXS (imatrix), IQ1_M (imatrix, bloque MTP en q4_K); mmproj-f16 para la torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16, FP8 block-wise, MLX 4-bit/8-bit y MTPLX 3-bit/4-bit en repos hermanos |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.8-27B, un transformer multimodal de 27,3 mil millones de parametros con torre de vision y cabeza MTP. La cabeza MTP se conserva en los archivos GGUF (bloques `blk.64` y `nextn.*`), lo que habilita decodificacion especulativa: el modelo predice varios tokens por paso y un verificador los valida, reduciendo la latencia por token generado. La torre de vision se separa en un archivo mmproj-f16 de 0,93 GB, opcional si solo se necesita texto.

El entrenamiento de la v2 consistio en un ajuste fino sobre trazas de razonamiento de Claude Opus. El dataset se reconstruyo respecto a la v1 con dos cambios: cada fila queda trazada a una traza original de Opus y se eliminaron las filas que reproducían el patron de bucle de auto-verificacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. La cuantizacion se realizo con llama.cpp usando importance matrix (imatrix) en los niveles IQ, con la misma escalera de cuantizacion que el repositorio GGUF de la v1. No se midio la calidad de los archivos cuantizados frente al BF16 de origen.

## Capacidades

- Generacion de texto y razonamiento: el ajuste sobre trazas de Opus esta orientado a cadenas de razonamiento largas y estructuradas, con etiquetas think para el modo de pensamiento.
- Razonamiento multimodal: procesa imagenes junto con texto mediante la torre de vision incluida en mmproj-f16 (pipeline image-text-to-text).
- Generacion de codigo: capacidad heredada del modelo base Qwen3.8-27B; no se detalla en la model card.
- Matematicas: capacidad heredada del modelo base; no se detalla en la model card.
- Tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Agentes y razonamiento multi-paso: el modelo esta disenado para razonamiento multi-paso segun su naturaleza de distill de trazas de Opus, aunque no se documentan integraciones de agente.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Decodificacion especulativa: soportada via cabeza MTP en llama.cpp y en los formatos MTPLX para Apple Silicon.
- Modo de pensamiento: soportado mediante etiquetas think; los benchmarks del autor se midieron con thinking off.

## Casos de uso

- Razonamiento tecnico asistido en local: el modelo puede resolver problemas de analisis y planificacion con cadenas de razonamiento largas en un equipo con una sola GPU consumer, usando Q4_K_M (16,81 GB) o Q3_K_M (13,50 GB) y dejando margen para la cache KV.
- Analisis de documentos con imagenes: con el archivo mmproj-f16 cargado, el modelo procesa capturas, diagramas y documentos escaneados junto con texto, adecuado para extraccion de informacion de informes tecnicos o tickets con adjuntos.
- Generacion de codigo en pipelines de desarrollo: las cuantizaciones Q5_K_M y Q6_K conservan mas fidelidad al BF16 y permiten ejecutar el modelo en estaciones de trabajo con 24 GB de VRAM para tareas de autocompletado y revision de codigo.
- Prototipado de agentes de razonamiento: la cabeza MTP permite decodificacion especulativa, lo que reduce la latencia en bucles de razonamiento multi-paso donde el modelo genera muchos tokens antes de responder.
- Despliegue en Apple Silicon: los formatos MTPLX 3-bit y 4-bit del repositorio hermano permiten ejecutar el modelo con decodificacion especulativa en Macs con memoria unificada, util para desarrollo offline.
- Evaluacion de tecnicas de distill de razonamiento: el modelo sirve como caso de estudio de destilacion de trazas de un modelo propietario (Claude Opus) a un modelo abierto de 27B, con benchmarks comparativos base vs. distill publicados.
- Servicio de inferencia con llama.cpp en servidor: la cuantizacion Q8_0 (29,05 GB) o BF16 (54,66 GB) permite desplegar el modelo con la maxima fidelidad en GPUs de datacenter para tareas de razonamiento donde la calidad prima sobre el coste.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo fuente en BF16, no a los archivos GGUF. Medicion con lm-evaluation-harness, 0-shot, loglikelihood (multiple choice), plantilla de chat desactivada, `--limit 500` por tarea. El autor advierte que los valores absolutos no son comparables con los de otros harnesses y que la columna relevante es el delta frente al modelo base.

| Tarea | Metrica | Base | v2 | Delta | Delta v1 |
|---|---|---:|---:|---:|---:|
| wikitext | perplejidad por palabra (menor es mejor) | 8,4335 | 8,3788 | −0,055 | −0,09 |
| mmlu | acc | 0,8494 | 0,8476 | −0,002 | −0,001 |
| hellaswag | acc_norm | 0,7420 | 0,7500 | +0,008 | −0,002 |
| arc_challenge | acc_norm | 0,5880 | 0,6220 | +0,034 | +0,042 |
| gpqa_diamond | acc_norm | 0,2323 | 0,4697 | +0,237 | +0,263 |

El autor senala que GPQA-Diamond se midio con thinking off, por lo que el modelo base puntua cerca del azar (25%) y los valores no son comparables con los publicados por Qwen, medidos con thinking on y otro harness. No se han publicado mediciones de calidad (KL divergence o perplejidad) de los archivos cuantizados frente al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV): BF16 54,66 GB; Q8_0 29,05 GB; Q6_K 22,43 GB; Q5_K_M 19,54 GB; Q4_K_M 16,81 GB; Q3_K_M 13,50 GB; IQ3_XXS 11,43 GB; IQ2_XXS 8,67 GB; IQ1_M 7,87 GB. Anadir 0,93 GB si se carga la torre de vision (mmproj-f16).
- GPU recomendadas: H100 o A100 para BF16 y Q8_0; RTX 4090 (24 GB) para Q6_K y Q5_K_M; RTX 4080/3090 (16-24 GB) para Q4_K_M; GPUs de 12-16 GB para Q3_K_M e IQ3_XXS.
- Cabe en GPU consumer: si, desde Q4_K_M hacia abajo en tarjetas de 16 GB o mas; IQ2_XXS e IQ1_M caben en tarjetas de 8-12 GB, con perdida de calidad no medida.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (a partir de los GGUF), y los formatos hermanos para sglang/transformers (FP8), MLX (mlx-vlm) y MTPLX en Apple Silicon.
- Latencia y throughput: no disponibles; no se han publicado mediciones. La cabeza MTP habilita decodificacion especulativa que puede reducir la latencia por token, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Qwen3.8-27B-Opus-Distill-v2 (este) | 27,3B | no disponible | Apache 2.0 | GGUF, safetensors, FP8, MLX | Ajuste sobre trazas de Claude Opus; multimodal; cabeza MTP |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | no disponible en la informacion | safetensors | Modelo base sin destilar; referencia de los deltas de benchmark |
| Qwen3.8-27B-Opus-Distill (v1) | 27,3B | no disponible | Apache 2.0 | GGUF | Version anterior con bug de bucle de auto-verificacion; deltas de benchmark ligeramente superiores en gpqa_diamond y arc_challenge |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- No se ha medido la calidad de ningun archivo cuantizado frente al BF16 de origen: no hay KL divergence ni perplejidad por archivo, por lo que la eleccion de cuantizacion es a ciegas en terminos de fidelidad.
- La model card no declara idiomas soportados ni longitud de contexto; ambos datos son necesarios para planificar el despliegue y no estan disponibles.
- Los benchmarks publicados se midieron con thinking off y loglikelihood, lo que infravalora el rendimiento en razonamiento real y no es comparable con los numeros publicados por Qwen.
- El ajuste se realizo sobre trazas de razonamiento de Claude Opus; pueden persistir sesgos y estilos del modelo profesor, y el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modo de razonamiento largo puede producir cadenas de auto-verificacion, el problema que motivó la v2, aunque el autor afirma haber eliminado las filas con ese patron del dataset.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.8-27B y de trazas de un modelo propietario; conviene revisar las condiciones del modelo base y el origen de los datos de destilacion antes de un despliegue comercial.
- El bloque MTP se conserva en IQ1_M a q4_K, lo que aumenta el tamano de ese archivo respecto a una cuantizacion homogenea; la decodificacion especulativa en llama.cpp requiere soporte del runtime para la cabeza MTP.
- La torre de vision es opcional y se distribuye aparte; sin mmproj el modelo solo procesa texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-GGUF
- Modelo fuente BF16: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2
- Version FP8 block-wise: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-FP8
- Version MLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-8bit
- Version MTPLX 3-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-3bit
- Version MTPLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-4bit
- Version anterior v1: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill
- Repositorio GGUF de la v1: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-GGUF
- Discusion del bug de la v1: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill/discussions/1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
