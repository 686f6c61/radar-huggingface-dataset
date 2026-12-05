# CanadaApollo6/Ornith-1.5-122B-DFlash2

## Resumen

Ornith-1.5-122B-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, no un modelo de lenguaje autónomo. Lo desarrolla Inco AI y esta pensado para acelerar la inferencia del modelo objetivo `ornith-ai/Ornith-1.5-122B` dentro de un servidor de decodificación especulativa. Este repositorio concreto es un espejo sin cambios de `incoai/Ornith-1.5-122B-DFlash2`, alojado en la cuenta CanadaApollo6 para que el catalogo M3TiS descargue solo desde esa cuenta.

La innovacion tecnica es DFlash 2, un drafter de difusion por bloques: predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos en cada posicion, tras lo cual un selector ligero traza una ruta coherente entre ellos. Incorpora convoluciones dinamicas de dos tomas (two-tap) en el backbone para evitar que el borrador se degrade hacia el final del bloque. La decodificacion es sin perdida: la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribucion.

El checkpoint tiene 930.278.912 parametros en safetensors (1,9 GB de repositorio) y se distribuye bajo licencia Apache-2.0. Se ejecuta con SGLang 0.5.21 y requiere el modelo objetivo Ornith-1.5-122B para funcionar; por si solo no genera texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusion por bloques (block-diffusion) con selector de rutas candidatas y convoluciones dinamicas two-tap; base Qwen3 |
| Parametros totales | 930.278.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se menciona compatibilidad con objetivos GGUF Q8_0 y K-quants, con advertencia de perdida de aceptacion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; incluye `mask_embedding.safetensors` (copia BF16 exacta de la fila del token mascara del objetivo) |

## Arquitectura y entrenamiento

DFlash 2 es un modelo borrador de difusion por bloques para decodificacion especulativa. En lugar de generar tokens de uno en uno, predice un bloque completo en una sola pasada y mantiene los mejores candidatos en cada posicion; un selector ligero recorre despues esos candidatos para elegir una ruta coherente. Las convoluciones dinamicas two-tap del backbone evitan la degradacion del borrador hacia el final del bloque. La decodificacion es lossless: la salida greedy es identica a la del modelo objetivo y el muestreo conserva su distribucion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO. El modelo se distribuye como drafter para el objetivo Ornith-1.5-122B y se sirve con SGLang 0.5.21, con backend de atencion TensorRT-LLM para el objetivo y FlashAttention 4 para la atencion del borrador. El tamano de bloque de especulacion recomendado es 16 (15 tokens borrador por paso de verificacion).

## Capacidades

- Borrador de tokens para decodificacion especulativa: predice bloques de hasta 15 tokens por paso de verificacion para que el modelo objetivo los valide.
- Decodificacion sin perdida: la salida greedy coincide exactamente con la del objetivo y el muestreo preserva la distribucion.
- Aceleracion de throughput en tareas de razonamiento, matematicas y codigo (ver benchmarks).
- Integracion con SGLang 0.5.21 mediante `--speculative-algorithm DFLASH`.
- Compatibilidad con objetivos cuantizados en GGUF, con caveat sobre la fila del token mascara.
- No soporta tool calling, agentes ni vision por si mismo: esas capacidades dependen del modelo objetivo.
- Capacidades multilingues: no disponibles como dato propio; heredadas del objetivo.

## Casos de uso

- Servicio de inferencia de alto throughput: desplegar Ornith-1.5-122B con DFlash 2 en SGLang para multiplicar los tokens por segundo en produccion, especialmente con concurrencia alta (hasta 2,98x en GSM8K a concurrencia 32).
- Razonamiento matematico en lote: procesar grandes volumenes de problemas tipo MATH-500, donde la longitud de aceptacion alcanza 9,20 y el throughput a concurrencia 8 llega a 2.378,4 tok/s.
- Generacion de codigo en pipelines: acelerar tareas HumanEval/MBPP en entornos de evaluacion o generacion masiva de codigo, con speedups de 2,53x y 1,98x a concurrencia 1 respectivamente.
- Chat multi-turno: servir conversaciones con MT-Bench como referencia, donde el speedup es mas modesto (1,34x a concurrencia 1) pero sigue reduciendo coste por token.
- Evaluacion de modelos: reducir el tiempo de ejecucion de suites de benchmark sobre el objetivo sin alterar las salidas, gracias a la naturaleza lossless de la decodificacion.
- Despliegue en clústeres con GPU de ultima generacion: usar el drafter junto al objetivo en configuraciones TP2 sobre NVIDIA GB300, tal como se valido en la evaluacion oficial.
- Sustitucion de decodificacion autorregresiva en servidores existentes: activar el algoritmo DFLASH en SGLang sin cambiar el modelo objetivo ni los prompts.

## Benchmarks y rendimiento

Evaluacion oficial: SGLang 0.5.21, dos NVIDIA GB300 (TP2), TensorRT-LLM para atencion del objetivo, FlashAttention 4 para el borrador, bloque de especulacion 16, temperatura 0,6, top-p 0,95, top-k 20, thinking activado, maximo 4096 tokens nuevos, 128 muestras por tarea.

Longitud de aceptacion (mayor es mejor):

| Tarea | DFlash 2 |
|---|---:|
| GSM8K | 8,33 |
| MATH-500 | 9,20 |
| HumanEval | 8,64 |
| MBPP | 6,37 |
| MT-Bench | 5,41 |

Throughput a concurrencia 1 (tok/s y speedup frente a autorregresivo):

| Tarea | Autorregresivo | DFlash 2 |
|---|---:|---:|
| GSM8K | 257,9 | 585,5 (2,27x) |
| MATH-500 | 265,8 | 705,5 (2,65x) |
| HumanEval | 265,2 | 672,1 (2,53x) |
| MBPP | 262,4 | 519,4 (1,98x) |
| MT-Bench | 265,0 | 355,0 (1,34x) |

Throughput a concurrencia 8:

| Tarea | Autorregresivo | DFlash 2 |
|---|---:|---:|
| GSM8K | 994,8 | 1.866,8 (1,88x) |
| MATH-500 | 1.020,0 | 2.378,4 (2,33x) |
| HumanEval | 1.076,3 | 2.295,0 (2,13x) |
| MBPP | 984,1 | 1.562,3 (1,59x) |
| MT-Bench | 1.001,9 | 1.173,5 (1,17x) |

Throughput a concurrencia 32:

| Tarea | Autorregresivo | DFlash 2 |
|---|---:|---:|
| GSM8K | 1.358,5 | 4.043,1 (2,98x) |
| MATH-500 | 1.845,4 | 4.440,1 (2,41x) |
| HumanEval | 1.930,6 | 4.811,0 (2,49x) |
| MBPP | 1.570,7 | 3.124,7 (1,99x) |
| MT-Bench | 1.691,6 | 2.287,1 (1,35x) |

No se han publicado resultados de benchmarks de calidad del modelo objetivo en la informacion disponible; las cifras anteriores miden exclusivamente la aceleracion del drafter.

## Requisitos de hardware

- VRAM del drafter: 1,9 GB de repositorio en safetensors; el peso real en memoria depende del backend y del dtype, pero es reducido frente al objetivo.
- El coste dominante es el modelo objetivo Ornith-1.5-122B, que requiere multiples GPU; la configuracion validada usa dos NVIDIA GB300 con TP2.
- No cabe en GPU de consumo junto al objetivo de 122B; el drafter por si solo no es utilizable sin el objetivo.
- Despliegue: SGLang 0.5.21 con `--speculative-algorithm DFLASH`, `--speculative-draft-model-path`, `--speculative-num-draft-tokens 16`, `--attention-backend trtllm_mha`, `--mamba-radix-cache-strategy extra_buffer` y `--mem-fraction-static 0.8`.
- Throughput medido: hasta 4.811,0 tok/s en HumanEval a concurrencia 32 y 705,5 tok/s a concurrencia 1 en MATH-500.
- Latencia: no se publican cifras de latencia por token; solo throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Ornith-1.5-122B-DFlash2 | Drafter block-diffusion | 930.278.912 | no disponible | Apache-2.0 | Hugging Face (espejo) |
| DFlash (original, z-lab) | Drafter block-diffusion | no disponible | no disponible | no disponible | GitHub z-lab/dflash |
| Ornith-1.5-122B (objetivo) | LLM base | 122B (nominal) | no disponible | no disponible | Hugging Face ornith-ai |

No se dispone de datos de rendimiento de los drafters alternativos en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de aceptacion o speedup entre ellos.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Ornith-1.5-122B no genera texto; su unica funcion es borrar tokens para verificacion.
- Con objetivos GGUF Q8_0 y K-quants, la fila del token mascara (248077) se almacena como ceros por limitaciones de escala en fp16, lo que reduce aproximadamente a la mitad la aceptacion del borrador. Existe `mask_embedding.safetensors` como copia BF16 exacta para sustituirla.
- El rendimiento depende fuertemente del backend y la version de SGLang (validado solo con 0.5.21).
- El speedup es menor en tareas conversacionales (MT-Bench, 1,34x a concurrencia 1) que en matematicas o codigo.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones idiomaticas propias; estas dependen del modelo objetivo.
- Licencia Apache-2.0 permite uso comercial, pero el espejo no anade garantias sobre el modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un espejo de infraestructura, no un artefacto con comunidad validada.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/CanadaApollo6/Ornith-1.5-122B-DFlash2
- Repositorio original: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Modelo objetivo: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Blog DFlash 2: https://inco.ai/blog/dflash2/
- GitHub DFlash: https://github.com/z-lab/dflash
- SGLang: https://github.com/sgl-project/sglang
