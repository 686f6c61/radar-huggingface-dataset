# mlx-community/Qwen3.8-27B-MACaQ-W4A16-mlx

## Resumen

Qwen3.8-27B-MACaQ-W4A16-mlx es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por la organizacion mlx-community. El modelo base lo desarrolla Alibaba Qwen y esta disenado para generacion de texto y conversacion. Esta version emplea MACaQ, un metodo de cuantizacion post-entrenamiento calibrada en MXFP4 descrito en el paper arXiv 2611.10649, e implementado de forma nativa en MLX a traves del repositorio macaq-mlx.

El objetivo es reducir el peso del checkpoint de 54,7 GB en bf16 a 18,1 GB manteniendo una fidelidad alta respecto al modelo original. Para ello cuantiza las 400 capas lineales del decodificador a 4,25 bits por peso (valores E2M1 con escala E8M0 por bloque de 32 pesos) y mantiene las activaciones en bf16, mientras embeddings, lm_head, normas y parametros de compuerta permanecen en bf16. La arquitectura subyacente combina bloques de atencion completa con bloques Gated-DeltaNet, segun se deduce de la descripcion de las capas cuantizadas.

Es relevante para quienes quieran ejecutar un modelo de gran tamano en hardware Apple Silicon con MLX: el autor reporta unos 26-31 tok/s en decodificacion greedy sobre un M5 Max, frente a unos 9 tok/s en bf16, con un pico de memoria de 23,6 GB. La licencia es Apache 2.0 y el modelo es solo texto: la torre de vision del checkpoint base no se incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atencion completa y bloques Gated-DeltaNet (hibrida), segun las capas descritas en la model card |
| Parametros totales | 6.373.018.624 (dato real de safetensors); el nombre comercial indica 27B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 W4A16 (4,25 bits por peso en las 400 lineales del decodificador; activaciones bf16); embeddings, lm_head y normas en bf16 |
| Idiomas soportados | en (segun la model card y los tags) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MXFP4) para MLX; requiere `trust_remote_code` con el loader `macaq_model.py` |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido: la model card distingue bloques de atencion completa (con proyecciones q/k/v/o) y bloques Gated-DeltaNet (con in_proj_qkv, in_proj_z y out_proj, ademas de conv1d y parametros de compuerta de 48 canales en in_proj_a e in_proj_b). Sobre esa base, esta publicacion no entrena el modelo: aplica una cuantizacion post-entrenamiento calibrada.

El metodo MACaQ reescribe cada lineal y = xW^T como y = ((x ⊙ t)B)((W ⊘ t)B)^T, donde t es una escala por canal de entrada y B es una matriz de Hadamard normalizada de 32x32 en bloques. Solo se cuantiza (W ⊘ t)B; la escala y la rotacion se aplican en linea. Los codigos MXFP4 se eligen minimizando un error de salida ponderado por la Hessiana en dos pasos: un cribado de exponente sobre e0 + {+1, 0, -1} por bloque de 32 y un refinamiento por descenso de coordenadas sobre movimientos de codigo ±1 (Flip-Refinement, K = 512 iteraciones por fila). La calibracion usa 262.144 tokens intercalados de WikiText-2 train y C4 train, con lambda = 1.0 y alpha = 1.0. El proceso completo llevo unos 24 minutos de calibracion y 23 de cuantizacion en un Apple M5 Max de 128 GB. No se mencionan RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con plantilla de chat aplicada mediante el tokenizer.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque la model card advierte que la calidad en codigo, chat y multilingue no se midio mas alla de una comprobacion corta de generacion greedy con 6 prompts.
- No incluye vision: la torre de vision del checkpoint base se ha eliminado y el modelo es solo texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card; no se midio calidad en otros idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint de 18,1 GB cabe en equipos con 24 GB o mas de memoria unificada y ofrece 26-31 tok/s en un M5 Max, lo que permite usar el modelo en portatiles de gama alta sin GPU dedicada.
- Prototipado de asistentes conversacionales en ingles: la plantilla de chat y el servidor `mlx_lm.server` permiten levantar una API compatible con OpenAI en local para iterar sobre prompts y flujos de conversacion.
- Generacion de texto por lotes en entornos con memoria limitada: frente a los 54,7 GB del bf16, la version cuantizada reduce el requisito de memoria a un tercio, lo que facilita ejecutar tareas de resumen o redaccion en un solo equipo.
- Evaluacion de tecnicas de cuantizacion: al incluir `macaq_provenance.json` con la receta, los hashes de calibracion y las versiones de software, sirve como referencia reproducible para comparar MACaQ frente a la cuantizacion afina de `mlx_lm.convert`.
- Investigacion sobre fidelidad de cuantizacion: los datos de KLD y acuerdo top-1 frente a bf16 permiten estudiar el impacto de la cuantizacion en la distribucion de salida sin necesidad de reentrenar.
- Despliegue de bajo consumo en estaciones de trabajo Mac: el pico de memoria de 23,6 GB y el uso de `quantized_matmul(mode="mxfp4")` nativo de MLX simplifican el despliegue sin dependencias de CUDA.
- Base para ajuste fino o destilacion en ingles: el checkpoint cuantizado puede servir como punto de partida para experimentos con MLX, aunque la model card no documenta soporte de entrenamiento.

## Benchmarks y rendimiento

Los datos publicados comparan la fidelidad frente al modelo bf16 con el mismo harness y los mismos tokens de evaluacion:

| Modelo | Tamano | KLD WikiText-2 | KLD C4 | Acuerdo top-1 WikiText-2 / C4 | PPL WikiText-2 | PPL C4 |
|---|---|---|---|---|---|---|
| bf16 | 54,7 GB | 0 | 0 | 1 / 1 | 7,0532 | 9,4876 |
| Este modelo (MACaQ) | 18,1 GB | 0,0277 | 0,0306 | 0,926 / 0,929 | 7,1565 | 9,6032 |
| `mlx_lm.convert -q` (affine 4-bit, grupo 64) | ~18,9 GB | 0,0402 | 0,0401 | 0,909 / 0,918 | 7,1690 | 9,7063 |
| `mlx_lm.convert -q --q-mode mxfp4` | ~18,1 GB | 0,0606 | 0,0574 | 0,888 / 0,891 | 7,2023 | 9,8595 |

La KLD es la KL media por token entre bf16 y el modelo cuantizado sobre el vocabulario completo de 248k tokens, con 16x512 posiciones de WikiText-2 test y C4 validation. La perplejidad se calcula sobre el conjunto completo de WikiText-2 test y 128 ventanas aleatorias de 2048 tokens de C4 validation. La calibracion se hizo sobre los splits de entrenamiento de los mismos corpus, por lo que las evaluaciones son held-out pero dentro del dominio.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 18,1 GB de pesos; pico medido de 23,6 GB durante la inferencia en un M5 Max de 128 GB.
- GPU recomendadas: Apple Silicon con MLX; el autor reporta resultados en un M5 Max. No hay datos para A100, H100 ni RTX 4090, ya que el formato depende de `quantized_matmul(mode="mxfp4")` de MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 24 GB de memoria unificada; no se documenta soporte para GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.chat` y `mlx_lm.server`, siempre con `--trust-remote-code`; requiere mlx-lm actualizado y el loader `macaq_model.py` incluido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 26-31 tok/s en decodificacion greedy en un M5 Max, frente a unos 9 tok/s en bf16; la transformacion en linea anade un 3-9% por capa lineal con batch 1 respecto a mxfp4 simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | KLD WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-MACaQ-W4A16-mlx | 6.373.018.624 (safetensors) | no disponible | 18,1 GB | 0,0277 | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B bf16 (base) | no disponible | no disponible | 54,7 GB | 0 | Apache 2.0 | Hugging Face |
| Cuantizacion affine 4-bit de mlx_lm.convert | no disponible | no disponible | ~18,9 GB | 0,0402 | Apache 2.0 | MLX |
| Cuantizacion mxfp4 de mlx_lm.convert | no disponible | no disponible | ~18,1 GB | 0,0606 | Apache 2.0 | MLX |

No se dispone de datos de benchmarks estandar ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de vision del checkpoint base no esta incluida, por lo que no admite entradas de imagen.
- Dominio de calibracion limitado a Wikipedia en ingles y texto web; la calidad en codigo, chat y otros idiomas no se midio mas alla de 6 prompts de generacion greedy.
- Requiere `trust_remote_code`: cargar sin esa opcion falla de forma deliberada, ya que un load mxfp4 estandar descartaria la escala por canal y la rotacion, produciendo salidas incorrectas. Conviene revisar `macaq_model.py` antes de confiar en el.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3.8-27B.
- Discrepancia de parametros: el nombre indica 27B pero el recuento real de safetensors es de 6.373.018.624; la informacion no aclara el motivo.
- Dependencia de hardware Apple: el formato esta pensado para MLX y no se documenta su uso en CUDA ni en otras plataformas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus condiciones deben verificarse en el repositorio original.
- Sin datos de contexto maximo ni de soporte de tool calling, lo que limita la planificacion de despliegues en produccion que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen3.8-27B-MACaQ-W4A16-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de MACaQ: https://arxiv.org/abs/2611.10649
- Implementacion macaq-mlx: https://github.com/rgarcia-fx/macaq-mlx
- Write-up con ablaciones: https://github.com/rgarcia-fx/macaq-mlx/blob/main/docs/WRITEUP.md
