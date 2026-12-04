# ldd19/Qwen4-35B-A3B-W4A16-RTN

## Resumen

Qwen4-35B-A3B-W4A16-RTN es una cuantizacion no oficial del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario ldd19. Se trata de una compresion a int4 de los pesos (W4A16, solo pesos, activaciones en BF16) aplicada exclusivamente a los expertos enrutados de las 40 capas del decoder, pensada para ejecutar el modelo en dos tarjetas Ampere de 20 GB mediante los kernels Marlin int4 MoE de vLLM. No esta respaldada ni producida por Qwen.

El modelo base es un transformer MoE con vision (pipeline image-text-to-text) que incorpora componentes poco habituales: tabla n-gram (PLE), hiperconexiones, atencion dispersa con indexer, Gated DeltaNet y una capa MTP para decodificacion especulativa. El checkpoint cuantizado ocupa 62 GB, de los cuales 38 GB corresponden a la tabla n-gram en BF16, que vLLM mantiene en memoria de host fijada y no consume VRAM.

La relevancia practica es que permite servir un modelo de gran tamano en hardware de consumo profesional (2x RTX 3080 20 GB) con una perdida de calidad muy contenida: error cuadratico relativo medio de 1.17e-2 y coseno de aproximadamente 0.993 respecto a los pesos BF16. Es una opcion atractiva para despliegues con presupuesto de VRAM limitado, siempre que se acepte la dependencia de un PR de vLLM aun no fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE con vision, atencion dispersa con indexer, Gated DeltaNet, hiperconexiones, tabla n-gram (PLE) y capa MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo base) |
| Longitud de contexto | 32.768 tokens (maximo probado en la configuracion de servicio) |
| Tipos de cuantizacion | int4 simetrica, group size 128, sin zero point, solo pesos (W4A16); formato compressed-tensors pack-quantized |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 62 GB en total |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con capacidad multimodal (image-text-to-text). La cuantizacion afecta unicamente a los expertos enrutados de las 40 capas del decoder (`mlp.experts.*.{gate_proj, up_proj, down_proj}`), con la proyeccion fusionada `gate_up_proj` dividida en `gate_proj` y `up_proj` por experto. El resto de componentes se copia bit a bit del checkpoint BF16 (revision c06f0c19): tabla n-gram (PLE), embeddings de tokens, lm_head, router, expertos compartidos, pesos de hiperconexion, atencion, atencion dispersa, indexer, Gated DeltaNet, todas las normas, la torre de vision y la capa MTP con sus expertos.

El metodo de cuantizacion es round-to-nearest con busqueda de clipping por grupo (ratio de escala en {1.0, 0.95, 0.9, 0.85, 0.8}, minimizando el error cuadratico del grupo). No se emplearon datos de calibracion ni GPTQ ni AWQ. El error cuadratico relativo medio sobre todos los tensores de expertos es 1.17e-2, con coseno de aproximadamente 0.993 frente a los pesos BF16. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de vision no se ha probado en esta cuantizacion.
- Capacidad de codigo y matematicas (evidenciada por el resultado en GSM8K).
- Soporte de modo de razonamiento (reasoning parser `qwen4` en vLLM).
- Decodificacion especulativa mediante la capa MTP incluida sin cuantizar (no probada en este checkpoint).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Servicio de inferencia en hardware de consumo profesional: el modelo cabe en 2x RTX 3080 20 GB con tensor parallel 2, lo que permite desplegar un MoE de 56.8B parametros en estaciones de trabajo sin GPUs de datacenter.
- Generacion de texto a gran escala con presupuesto de VRAM ajustado: con 10.9 GiB de pesos por GPU y 32K de contexto, es adecuado para APIs internas de chat y resumen donde el coste por GPU es critico.
- Razonamiento matematico y resolucion de problemas: el resultado de GSM8K (0.875 en 5-shot) indica que la cuantizacion preserva la capacidad aritmetica del modelo base, por lo que sirve para asistentes de calculo y tutoria.
- Procesamiento multimodal en produccion: la torre de vision se incluye sin cuantizar, de modo que el modelo puede recibir imagenes y texto, aunque este extremo no se ha validado en esta cuantizacion y requiere pruebas propias.
- Despliegue con vLLM en entornos con multiples usuarios: el throughput medido (704-747 tok/s con 16 usuarios y 911 tok/s con 64) lo hace viable para servicios concurrentes de tamano medio.
- Prototipado e investigacion: al ser Apache-2.0 y ejecutable en GPUs consumer, sirve para experimentar con arquitecturas MoE hibridas (Gated DeltaNet, atencion dispersa, hiperconexiones) sin acceso a clusters.
- Evaluacion de tecnicas de cuantizacion: el checkpoint y su comparativa con NVFP4 permiten estudiar el impacto de W4A16 RTN frente a FP4 en kernels Marlin sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en 2x RTX 3080 20 GB (SM86), tensor parallel 2, sin P2P, 32K de contexto y sin decodificacion especulativa, comparando con RadixArk/Qwen4-35B-A3B-NVFP4:

| Metrica | NVFP4 (RadixArk) | W4A16 (este modelo) |
|---|---|---|
| Pesos por GPU | 11.6 GiB | 10.9 GiB |
| Tokens de salida/s, 1 usuario | 108 | 110 |
| ms por token de salida, 1 usuario | 8.98 | 8.74 |
| Tokens de salida/s, 4 usuarios | 321 | 332 |
| Tokens de salida/s, 16 usuarios | 678 | 704-747 |
| Tokens de salida/s, 64 usuarios | 812 | 911 |
| Tiempo hasta el primer token, prompt de 8K | 1.94 s | 1.92 s |
| GSM8K, 200 preguntas, 5-shot, strict match | 0.885 | 0.875 |

El autor advierte que la muestra de GSM8K es pequena (error estandar aproximado de ±0.023) y solo demuestra que la cuantizacion no rompe el modelo. No se ejecutaron otros benchmarks.

## Requisitos de hardware

- VRAM estimada: 10.9 GiB de pesos por GPU en la configuracion de 2 GPUs; el total del checkpoint es 62 GB, pero 38 GB corresponden a la tabla n-gram en BF16 que vLLM mantiene en memoria de host fijada y no ocupa VRAM.
- GPUs probadas: 2x RTX 3080 20 GB (SM86) con tensor parallel 2 y sin P2P.
- GPUs recomendadas: cualquier par de GPUs Ampere o superior con al menos 20 GB cada una y soporte de kernels Marlin int4 MoE; con NVLink o P2P se pueden omitir `NCCL_P2P_DISABLE=1` y `--disable-custom-all-reduce`.
- Cabe en GPU consumer: si, en 2x RTX 3080 20 GB; no se ha probado en otras GPUs consumer ni en configuraciones de una sola GPU.
- Opciones de despliegue: vLLM con el PR #71659 (soporte `qwen4_moe`, aun no en release; los numeros se obtuvieron con el head `dae9b505`). No se ha probado SGLang. No hay informacion sobre llama.cpp, Ollama o TGI para este formato compressed-tensors.
- Latencia y throughput: 8.74 ms por token de salida con 1 usuario; 1.92 s hasta el primer token con prompt de 8K; 911 tokens/s de salida con 64 usuarios.
- Comando de servicio de referencia: `vllm serve ldd19/Qwen4-35B-A3B-W4A16-RTN --served-model-name qwen4 --tensor-parallel-size 2 --max-model-len 32768 --gpu-memory-utilization 0.92 --max-num-seqs 64 --trust-remote-code --language-model-only --reasoning-parser qwen4 --disable-custom-all-reduce`, con `NCCL_P2P_DISABLE=1` y `VLLM_USE_FLASHINFER_SAMPLER=0` en GPUs sin P2P.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56.8B totales, ~3B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-W4A16-RTN (este) | 56.8B totales, ~3B activos | 32K probado | int4 W4A16 RTN | Apache-2.0 | Hugging Face, requiere PR de vLLM |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56.8B totales, ~3B activos | no disponible | NVFP4 | no disponible | Hugging Face |

En rendimiento medido, este W4A16 supera ligeramente al NVFP4 en throughput (911 frente a 812 tok/s con 64 usuarios) y ocupa menos VRAM por GPU (10.9 frente a 11.6 GiB), con una diferencia de calidad en GSM8K de 0.01 puntos dentro del margen de error. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta producida ni respaldada por Qwen; los cambios se limitan a los expertos enrutados y el resto se copia del checkpoint BF16.
- Dependencia de software no liberado: el soporte de `qwen4_moe` en vLLM esta en el PR #71659, no en una release; los numeros se obtuvieron con un head concreto y pueden variar.
- Vision no validada: todas las pruebas usaron `--language-model-only`; la entrada de imagen y video no se ha probado aunque la torre de vision este incluida.
- Sin probar en SGLang ni en GPUs distintas de la RTX 3080 (SM86).
- Decodificacion especulativa MTP no probada con este checkpoint, aunque la capa MTP se incluye sin cuantizar.
- Calidad de contexto largo no evaluada mas alla de 32K.
- Evaluacion de calidad limitada a una unica prueba de GSM8K con 200 preguntas (error estandar de aproximadamente ±0.023); no hay datos de MMLU, HumanEval ni otros benchmarks.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse sobre el modelo base.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingue.
- Requiere `--trust-remote-code` y, en GPUs sin P2P, ajustes adicionales (`NCCL_P2P_DISABLE=1`, `--disable-custom-all-reduce`) que reducen el rendimiento de comunicacion.
- Licencia Apache-2.0 permite uso comercial, pero el aviso de copyright de Qwen debe conservarse segun el `LICENSE` incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ldd19/Qwen4-35B-A3B-W4A16-RTN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Comparativa NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- PR de vLLM con soporte qwen4_moe: https://github.com/vllm-project/vllm/pull/71659
