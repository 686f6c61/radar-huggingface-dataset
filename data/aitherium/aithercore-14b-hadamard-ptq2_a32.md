# Aitherium/AitherCore-14B-Hadamard-PTQ2_A32

## Resumen

AitherCore-14B-Hadamard-PTQ2_A32 es una version cuantizada del modelo Ministral 3 14B Instruct de Mistral AI, publicada por Aitherium dentro de su familia de modelos comprimidos Aither. El modelo parte del checkpoint BF16 original de Ministral 3 14B Instruct (2512) y aplica una rotacion Walsh-Hadamard H_128 seguida de una cuantizacion post-entrenamiento PTQ2_A32 de 2,50 bits por peso sobre las 280 proyecciones lineales densas, manteniendo los embeddings y la cabeza de salida en Q6_K y los RMSNorms en F32.

El resultado es un archivo GGUF de 4,5743 GiB (4.911.647.712 bytes), un 49 % mas pequeno que los checkpoints Q4 de 8,91 GB y un 71 % menor que el FP8 original de 15,73 GB, pensado para ejecutarse en una unica GPU de 8 a 12 GB sin PyTorch mediante el runtime awzeal-core. La relevancia actual reside en que demuestra que una cuantizacion agresiva de 2,5 bpw con rotacion Hadamard preserva coherencia en un modelo denso de 14B, algo que la propia ablacion del autor con PTQ1_0 (1,75 bpw) no consigue.

El modelo conserva la arquitectura y el contexto del base: 40 capas densas con GQA, ventana de 256K tokens, tokenizador Tekken de 131K entradas y licencia Apache-2.0, lo que permite uso comercial y despliegue en modo MaaS multi-tenant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 40 capas con GQA (Mistral 3 / Ministral 3) |
| Parametros totales | 13.506.073.600 (13,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (segun model card; configuracion YaRN con orig_max_pos=16384 y beta=0,1) |
| Tipos de cuantizacion | PTQ2_A32 (2,50 bpw) en 280 proyecciones lineales densas con rotacion Walsh-Hadamard H_128; Q6_K en token_embd y output; F32 en RMSNorms (363 tensores en total) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4.911.647.712 bytes; 4,5743 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ministral 3 14B Instruct: 40 capas transformer densas con atencion grouped-query (GQA), tokenizador Tekken de 131K tokens y una ventana de contexto de 256K tokens implementada mediante escalado YaRN con `orig_max_pos=16384` y `beta=0,1` sobre las proyecciones Q, y `yarn_apply_scale=0` para coincidir con el `params.json` original de Mistral. No se trata de un MoE ni de un modelo hibrido: todas las capas son densas.

Sobre ese checkpoint BF16 se aplica un pipeline de cuantizacion post-entrenamiento sin QAT: rotacion Walsh-Hadamard H_128 sobre las activaciones y pesos, seguida de cuantizacion PTQ2_A32 a 2,50 bits por peso (40 bytes por bloque de 128) en las 280 proyecciones lineales densas (40 capas x 7 proyecciones). El autor reporta que el proceso de compresion completo tarda 51,29 s en una NVIDIA L40S. Adicionalmente, el formato admite la fijacion en caliente de adaptadores LoRA BF16 pre-Hadamard sin recuantizar los pesos base, mediante la identidad `y = (W H)(H x) + (alpha/r) B (A x)`. En las pruebas del autor, un LoRA de rango 32 entrenado sobre el BF16 sin cuantizar (loss de 1,0618 a 0,2835 en 272,38 s en L40S) se acopla directamente al modelo cuantizado y mejora el routing de dominio combinado del 25,00 % al 46,67 % y la cordura general del 50,0 % al 70,0 %. No se dispone de informacion sobre el dataset de entrenamiento original de Ministral 3 14B ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (la lista concreta de idiomas no esta disponible en la informacion proporcionada).
- Razonamiento y respuesta a instrucciones heredados del checkpoint Ministral 3 14B Instruct.
- Contexto largo de hasta 256K tokens mediante escalado YaRN.
- Ejecucion sin PyTorch mediante el runtime awzeal-core (librerias nativas `libawzeal_bonsai.so` y `libawzeal_cuda.so`), con soporte de CUDA graph completo a una unica lanzada de kernel por token.
- Acoplamiento en caliente de adaptadores LoRA BF16 pre-Hadamard sin recuantizar los pesos base.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local en portatil o estacion de trabajo con GPU de 8 a 12 GB: el archivo GGUF de 4,57 GiB mas la cache KV en FP16 a contexto 2048 cabe en GPUs consumer de gama media, permitiendo ejecutar un modelo de 14B sin depender de la nube.
- Despliegue en modo MaaS multi-tenant: la licencia Apache-2.0 del base y del derivado permite ofrecer inferencia hospedada comercialmente sin restricciones de atribucion adicionales mas alla de las de Apache-2.0.
- Ajuste fino ligero mediante LoRA: el formato admite entrenar un LoRA BF16 de rango 32 sobre el checkpoint original y acoplarlo al modelo cuantizado sin recuantizar, lo que reduce el coste de personalizacion por dominio.
- Sistemas de procesamiento de documentos largos: la ventana de 256K tokens con YaRN permite resumir o extraer informacion de contratos, informes o expedientes completos en una sola pasada.
- Asistentes conversacionales autoalojados: el modelo base es un instruct con formato conversacional, adecuado para chatbots internos con requisitos de soberania de datos.
- Evaluacion de tecnicas de cuantizacion extrema: el modelo sirve como referencia reproducible para investigar el limite practico de bpw en modelos densos de 14B, con recibos de benchmark publicados por el autor.
- Prototipado de pipelines de inferencia sin PyTorch: util en entornos donde no se quiere desplegar el stack de PyTorch, usando el CLI `bz_cli` de awzeal-core.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos en una NVIDIA L40S con `batch=1`, decodificacion greedy, proceso hijo aislado con `libawzeal_bonsai.so` y `libawzeal_cuda.so` sin PyTorch y evaluacion mecanica determinista. Las metricas de routing abierto, eleccion multiple con negativos duros y cordura general usan n=30, n=30 y n=10 respectivamente.

| Variante | Tamano exacto | Decode batch=1 | TTFT | Open Routing (n=30) | 4-Choice Hard-Neg (n=30) | General Sanity (n=10) |
|---|---|---|---|---|---|---|
| Upstream BF16 (Ministral-3-14B-Instruct-2512-BF16) | 27,89 GB | No disponible | No disponible | No disponible | No disponible | No disponible |
| Upstream FP8 (Ministral-3-14B-Instruct-2512) | 15,73 GB | No disponible | No disponible | No disponible | No disponible | No disponible |
| AitherCore-14B-PTQ1_0 (1,75 bpw, ablacion sin QAT) | 3,5123 GiB | 100,49 tok/s | 95,12 ms | 0,00 % | 0,00 % | 0,0 % |
| AitherCore-14B-Hadamard-PTQ2_A32 (base, antes de LoRA) | 4,5743 GiB | 89,12 tok/s | 94,62 ms | 3,33 % (top-dir 3,33 %) | 46,67 % (top-dir 80,00 %) | 50,0 % |
| PTQ2_A32 + LoRA BF16 pre-Hadamard (rango 32, tras LoRA) | 4,5743 GiB + 465,03 MiB de adaptador | 63,78 tok/s | 105,38 ms | 16,67 % (top-dir 63,33 %, JSON 100,0 %) | 76,67 % (top-dir 96,67 %) | 70,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a evaluaciones internas del autor sobre tareas de routing y eleccion multiple, no a benchmarks academicos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,68 GiB de pesos acoplados mas cache KV en FP16 a contexto 2048, segun la model card; el archivo GGUF ocupa 4.5743 GiB (4.911.647.712 bytes).
- GPU objetivo: una unica GPU de portatil o escritorio de 8 a 12 GB.
- GPU recomendadas: NVIDIA L40S es la plataforma donde el autor midio los benchmarks; no se especifican otras GPU validadas.
- Cabe en GPU consumer: si, en el rango de 8 a 12 GB, aunque no se detallan modelos concretos (por ejemplo, RTX 3060 12 GB, RTX 4070 o RTX 4090) en la informacion disponible.
- Opciones de despliegue: el runtime awzeal-core (CLI `bz_cli`, librerias `libawzeal_bonsai.so` y `libawzeal_cuda.so`), con soporte de CUDA graph completo a una lanzada de kernel por token. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 89,12 tok/s y TTFT de 94,62 ms en `batch=1` sobre L40S para el modelo base sin LoRA; 63,78 tok/s y TTFT de 105,38 ms con el LoRA de rango 32 acoplado. El tiempo de compresion del modelo fue de 51,29 s en L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Rendimiento en evaluacion del autor |
|---|---|---|---|---|---|
| AitherCore-14B-Hadamard-PTQ2_A32 (este modelo) | 13,5B densos | 256K | GGUF, 4,5743 GiB | Apache-2.0 | 89,12 tok/s (batch=1, L40S); routing 3,33 %; hard-neg 46,67 % |
| Upstream Ministral-3-14B-Instruct-2512-BF16 | 13,5B densos | 256K | BF16, 27,89 GB | Apache-2.0 | No disponible |
| Upstream Ministral-3-14B-Instruct-2512 (FP8) | 13,5B densos | 256K | FP8, 15,73 GB | Apache-2.0 | No disponible |
| AitherCore-14B-PTQ1_0 | 13,5B densos | 256K | GGUF, 3,5123 GiB | Apache-2.0 | 100,49 tok/s; routing 0,00 %; hard-neg 0,00 % |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria (por ejemplo, Llama 3 14B o Qwen 2.5 14B) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,50 bpw degrada la calidad respecto al BF16 original: en la evaluacion interna del autor, el modelo base sin LoRA obtiene solo un 3,33 % en routing abierto y un 50,0 % en cordura general.
- El modelo PTQ1_0 de la misma familia, a 1,75 bpw, colapsa por completo (0,00 % en routing y hard-neg), lo que indica que el margen de compresion adicional por debajo de 2,5 bpw es muy estrecho en un denso de 14B.
- El rendimiento en tareas de routing y eleccion multiple mejora sustancialmente con un LoRA acoplado, pero este adaptador anade 465,03 MiB y reduce el throughput de 89,12 a 63,78 tok/s.
- Los benchmarks publicados son evaluaciones internas del autor (n=30 y n=10) sin resultados de MMLU, HumanEval o GSM8K, por lo que no son directamente comparables con cifras academicas.
- El modelo esta pensado y probado con el runtime awzeal-core; no se documenta compatibilidad con otros motores de inferencia como llama.cpp, vLLM, Ollama o TGI.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas del derivado cuantizado.
- Licencia Apache-2.0: permite uso comercial y MaaS, pero exige mantener avisos de copyright y licencia; el modelo es un derivado de Ministral 3 14B Instruct, por lo que las obligaciones de Apache-2.0 aplican a ambos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad sobre las cifras publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Repositorio del runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
