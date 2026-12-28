# bybrooklyn/Zinc-Qwen4-35B-A3B

## Resumen

Zinc-Qwen4-35B-A3B es un paquete de cuantización en formato ZIR del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token. Lo publica el usuario bybrooklyn dentro del ecosistema del runtime Zinc, y deriva de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una versión abliterada del modelo original de Qwen en la que se ha eliminado la dirección de activaciones responsable de las negativas a responder.

Su relevancia radica en la estrategia de despliegue: Zinc mantiene el tronco de atención en la GPU y los expertos en la memoria RAM del sistema, de modo que un modelo de 35B puede ejecutarse en una GPU de consumo con 8 GB de VRAM o más. El paquete incluye variantes `default` y `lite`, cabezal de borrador MTP y, en la variante `default`, soporte de visión.

La limitación principal es de interoperabilidad: los pesos están en formato ZIR propietario de Zinc y no pueden cargarse con llama.cpp, vLLM ni transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), derivada del modelo base Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | Aproximadamente 3 000 millones (3B) por token |
| Longitud de contexto | No disponible de forma explícita; las mediciones del autor emplean prompts de hasta 8 192 tokens |
| Tipos de cuantizacion | Expertos cuantizados; filas PLE en q8g32 (variante `default`) o q4g32 (variante `lite`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ZIR (formato propio de Zinc), 57 shards únicos en el repositorio; variante `default` con 45 shards y variante `lite` con 34 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token. El paquete ZIR resulta de aplicar `zn zir build` sobre OBLITERATUS/Qwen4-35B-A3B-OBLITERATED en la revisión `f0e908ccd78b6138c1282bf95c45c3750c72a148`, que a su vez es un derivado abliterado de Qwen/Qwen4-35B-A3B: se eliminó la dirección de activaciones que produce negativas de rechazo, por lo que el modelo rechaza sustancialmente menos peticiones que el original.

En cuanto al paquete de inferencia, Zinc combina un tronco de atención residente en VRAM, expertos cuantizados almacenados en RAM y filas PLE (rows) leídas de disco bajo demanda. La variante `default` incluye además un cabezal de borrador MTP (multi-token prediction) de 1,60 GiB y soporte de visión de 0,83 GiB. La decodificación especulativa no está activa en las mediciones del autor; `zn gen` y `zn serve` añaden prompt lookup por defecto. Cada manifiesto incluye SHA-256 de cada shard y firma Ed25519 verificada por `zn pull`. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno.
- Capacidades matemáticas y de código, con acuerdo top-1 frente a BF16 del 95-97 % en código y matemáticas según el autor.
- Procesamiento de prompts largos, con mediciones validadas hasta 8 192 tokens.
- Prompt lookup para acelerar texto repetitivo, como ediciones de código.
- Soporte de visión en la variante `default` (componente de 0,83 GiB; opcional con `--no-vision`).
- Cabezal MTP opcional (se omite con `--no-mtp`).
- Servidor local mediante `zn serve` y chat interactivo con `zn chat`.
- Modelo abliterado: rechaza menos peticiones que el modelo original de Qwen.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Ejecución local de un MoE de 35B en GPU de consumo: con una RTX 3070 Ti de 8 GB el autor reporta 69,4 tok/s de decodificación tras un prompt corto, lo que permite asistentes locales de alta capacidad sin hardware de datacenter.
- Edición de código asistida en el editor: el prompt lookup por defecto acelera texto repetitivo, y el modelo mantiene acuerdo top-1 del 95-97 % con BF16 en tareas de código.
- Razonamiento matemático de cierta profundidad en local: acuerdo top-1 del 95-97 % en matemáticas y KL divergencia de 0,0185 frente a BF16 en la variante `default`.
- Procesamiento de documentos largos: prefill de 2 719 tok/s y 3,0 s hasta el primer token con un prompt de 8 192 tokens, adecuado para analizar contexto extenso.
- Análisis de imágenes en local con la variante `default`, que incluye el componente de visión de 0,83 GiB.
- Despliegue en servidor local con `zn serve` sobre equipos con 32 GB de RAM y una GPU de 8 GB o superior, verificando integridad de shards por firma Ed25519.
- Investigación sobre modelos abliterados y cuantización: permite estudiar la fidelidad de la cuantización frente a BF16 mediante `zn gate` (KL de 0,0346 en código, 0,0185 en matemáticas y 0,1263 en prosa en la variante `default`).

## Benchmarks y rendimiento

El autor publica datos de velocidad y fidelidad de cuantización, no benchmarks estándar tipo MMLU, HumanEval o GSM8K.

Rendimiento en NVIDIA GeForce RTX 3070 Ti (8 GB), AMD Ryzen 7 9700X, 32 GB DDR5, Linux 7.3, Zinc 1.0:

| Medida | `default` | `lite` |
|---|---|---|
| Decodificación tras prompt corto | 69,4 tok/s | 68,1 tok/s |
| Decodificación tras prompt de 8 192 tokens | 66,9 tok/s | 66,6 tok/s |
| Prefill con prompt de 8 192 tokens | 2 719 tok/s | 2 669 tok/s |
| Tiempo hasta el primer token (8 192 tokens) | 3,0 s | 3,1 s |
| Decodificación tras prompt de 2 048 tokens | 66,3 tok/s | no disponible |
| Prefill con prompt de 2 048 tokens | 2 171 tok/s | no disponible |

Fidelidad frente a logits BF16 (divergencia KL media, 511 posiciones por texto, menor es mejor):

| Variante | Código | Matemáticas | Prosa |
|---|---|---|---|
| Checkpoint fuente | 0,0373 | 0,0192 | 0,1271 |
| `default` | 0,0346 | 0,0185 | 0,1263 |
| `lite` | 0,0370 | 0,0193 | 0,1293 |

Acuerdo top-1 con BF16: 95-97 % en código y matemáticas, 83-84 % en prosa.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 8 GB o más en GPU NVIDIA con capacidad de cómputo 6.1 o superior (GTX 10-series en adelante).
- CPU: x86-64 con AVX2; AVX-512 con VNNI y GFNI (Zen 4/5, Ice Lake o posterior) acelera los expertos.
- RAM y disco: variante `default` con 39,09 GiB (45 shards) y regla orientativa de 27,2 GiB o más de RAM; variante `lite` con 28,72 GiB (34 shards) para sistemas con menos RAM. La variante `lite` ha funcionado con un límite estricto de 14 GB de memoria.
- GPU de consumo: sí, cabe en una RTX 3070 Ti de 8 GB, con los expertos en RAM.
- Sistemas operativos: Linux como plataforma principal; Windows con binarios pero CUDA no validado; macOS en Apple Silicon en vista previa, con los expertos en CPU y Metal desactivado por defecto.
- Opciones de despliegue: únicamente Zinc (`zn chat`, `zn gen`, `zn serve`, `zn pull`). No compatible con vLLM, llama.cpp, TGI ni transformers.
- Latencia: 3,0 s hasta el primer token con 8 192 tokens de prompt.
- Throughput: 69,4 tok/s de decodificación y 2 719 tok/s de prefill en el equipo de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Ejecutores |
|---|---|---|---|---|---|---|
| Zinc-Qwen4-35B-A3B | 35B | ~3B | No disponible (probado hasta 8K) | ZIR | Apache-2.0 | Solo Zinc |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B | ~3B | No disponible | no disponible | Apache-2.0 | no disponible |
| Qwen/Qwen4-35B-A3B | 35B | ~3B | No disponible | no disponible | no disponible | no disponible |

Las alternativas de otros ecosistemas (llama.cpp, vLLM) no se han detallado en la información disponible. La diferencia clave frente al checkpoint fuente es la cuantización, que el autor mide como equivalente o ligeramente superior en fidelidad KL, pero con un formato que solo carga Zinc.

## Limitaciones y advertencias

- Formato propietario ZIR: incompatible con llama.cpp, vLLM, TGI y transformers; el modelo solo es utilizable desde Zinc.
- Modelo abliterado: al haberse eliminado la dirección de rechazo, el modelo se niega menos a responder; el autor recomienda uso responsable y es un riesgo relevante en producción.
- Riesgo de alucinación: no se publican evaluaciones de fiabilidad factual; el acuerdo top-1 con BF16 es del 83-84 % en prosa, sensiblemente inferior al de código y matemáticas.
- Soporte de idiomas no especificado; no hay datos sobre calidad en castellano.
- Ventana de contexto no declarada; las mediciones se limitan a 8 192 tokens.
- Windows: CUDA no validado. macOS: vista previa con Metal desactivado y expertos en CPU.
- Licencia Apache-2.0 del paquete; la licencia del modelo base Qwen original no se detalla en la información proporcionada.
- El índice `variants.json` no está firmado; solo los manifiestos lo están.
- No se dispone de datos de tool calling, agentes ni evaluación estándar de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bybrooklyn/Zinc-Qwen4-35B-A3B
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime Zinc: https://github.com/bybrooklyn/Zinc
- Instalador Linux/macOS: https://raw.githubusercontent.com/bybrooklyn/Zinc/main/install.sh
- Instalador Windows: https://raw.githubusercontent.com/bybrooklyn/Zinc/main/install.ps1
