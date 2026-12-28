# ARRANCORE/DFlash2-NemoChonk-Nano-95B-A7B-SWIM

## Resumen

DFlash2-NemoChonk-Nano-95B-A7B-SWIM es una re-cuantización tensor a tensor del drafter de decodificación especulativa TensorFold DFlash2, elaborada por ARRANCORE a partir del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. No se ha entrenado ni creado ningún peso nuevo: el repositorio redistribuye el drafter con una asignación de precisión mixta por grupo de pesos denominada SWIM (Surgical Weight-wise Imatrix Mixed-precision), donde cada tensor se rebaja de precisión únicamente si mantiene la paridad de rendimiento frente a la referencia Q4_K tras medirla con una matriz de importancia recogida con el propio drafter.

El modelo resuelve un problema de memoria en el despliegue de inferencia especulativa: el drafter ocupa VRAM que en la práctica compite con la caché de expertos y el contexto del modelo objetivo MoE. Con la variante SWIM-S se reduce el consumo del drafter de 495,4 MiB (Q4_K de referencia) a 303,0 MiB (−38,8 %), lo que en este caso equivale a aproximadamente 19,7k tokens de contexto f16 o a la misma cantidad de caché de expertos en un despliegue cpu-moe.

El modelo es relevante para desarrolladores que ejecutan motores llama.cpp con decodificación especulativa y que necesitan ajustar al máximo el presupuesto de memoria de GPU. La arquitectura del drafter no detalla en la ficha y el tamaño del repositorio es de 2,2 GB, correspondiente a los ficheros GGUF de las variantes ofrecidas (SWIM-S, SWIM-L y el candidato IQ2_XS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa tipo DFlash2 (no se detalla mas en la informacion disponible) |
| Parametros totales | No disponible para esta variante; el drafter de referencia indica 921,7M parametros en BF16, bloque 16 |
| Parametros activos | No disponible (el modelo objetivo base es MoE, pero no se proporcionan cifras activas en la ficha) |
| Longitud de contexto | No disponible como atributo propìo; la ficha muestra un ejemplo con `-c 131072` del modelo objetivo |
| Tipos de cuantizacion | GGUF con asignacion mixta por tensor: FFN en IQ2_XXS o Q3_K dependiendo de la variante, atencion/fc/conv en Q3_K, selectores en Q4_K; base con imatrix |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`, fichero `LICENSE.md`) |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es un drafter para decodificación especulativa: lee la lectura residual por capa del modelo objetivo (layer inputs) y propone tokens que el modelo objetivo verifica. La ficha indica que el drafter de referencia tiene 921,7M parámetros en BF16 con bloque 16, y que esta release lo redistribuye en GGUF sin volver a entrenar: cada tarjeta mantiene el cuerpo oficial con una asignación de precisión por grupo de pesos, determinada empíricamente midiendo la aceptación (τ) frente a la referencia.

El método SWIM emplea una matriz de importancia (imatrix) recogida en política (on-policy) por el propio drafter durante una sesión especulativa en vivo para decidir la cuantización del bloque FFN. La ficha destaca que un drafter en Q8_0 uniforme no aporta mejora y que "rebajar" no siempre reduce: los selectores en Q5_K ocupan 16 MiB más que el Q4_K oficial.

Las mediciones se hicieron con el trunk objetivo ISTA-DASLab GSQ-RCO IQ2_XXS (2,06 bpw) en una RTX 4070 Ti SUPER de 16 GB con expertos en memoria del sistema. En ese trasfondo, la referencia Q4_K alcanza τ 1,98 (greedy, n_max 15), un 23,1 % menos que el 2,57 que la propia ficha del drafter reporta sobre el trunk MXFP4/BF16; el motivo indicado es que un objetivo de 2 bits entrega al drafter características no vistas en entrenamiento. No se midieron: decodificación en GPU con el trunk completo, aceptación en contexto largo ni el trunk oficial BF16 de Mistral.

## Capacidades

- Decodificación especulativa para un modelo objetivo MoE (generación de borradores de token con verificación del objetivo).
- Drafter GGUF integrado en llama.cpp mediante `--spec-type draft-dflash`, con parámetros `--spec-draft-n-max`, `--spec-draft-p-min` y `--n-gpu-layers-draft`.
- Requiere una lectura residual por capa del modelo objetivo (`nemochonk`): la ficha indica que llama.cpp ≥ b13724 reconoce `nemochonk` pero aún no registra esa lectura, y aporta un parche de dos líneas (PR #36099, rama `nemochonk-layer-inputs` de vmfu/llama.cpp).
- Incluye un build listo para Windows x64 con CUDA 13.5, compilado desde b13724 con el tap y un recolector opcional de imatrix.
- No se anuncian capacidades de tool calling, agentes, visión, audio ni multilingües propias de este modelo; la ficha corresponde a un drafter complementario del objetivo.

## Casos de uso

- Despliegue de un modelo MoE de gran tamaño en GPU de 16 GB: el drafter SWIM-S consume 303 MiB en lugar de 495,4 MiB, liberando unos 192 MiB que pueden asignarse a caché de expertos o a contexto en la ruta cpu-moe.
- Servidores de contexto largo: la ficha cuantifica el ahorro en aproximadamente 19,7k tokens de contexto f16 en su equipo de prueba (RTX 4070 Ti SUPER), útil cuando el presupuesto de VRAM determina la longitud máxima de sesión.
- Aceleración de generación en llama.cpp con `llama-server`: integración directa con `--spec-type draft-dflash` y `--spec-draft-n-max 15` sin cambios en el modelo objetivo.
- Ajuste de calidad frente a memoria: permite elegir entre SWIM-S (paridad, −38,8 %), SWIM-L (paridad, −14,5 % con +121 MiB) o el candidato IQ2_XS (no recomendado, +3,4 % de τ frente a la referencia), según el presupuesto de VRAM disponible.
- Evaluación de pipelines de cuantización con imatrix: la ficha documenta el procedimiento de medir cada grupo de tensores por separado y conservar solo las rebajas en paridad, replicable para otros drafters.
- Investigación sobre aceptación especulativa con objetivos de baja precisión: los datos de τ 1,98 en un trunk IQ2_XXS frente a 2,57 en MXFP4/BF16 sirven para estudiar la degradación de aceptación cuando el objetivo cuantizado no coincide con el entrenamiento del drafter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha sí aporta métricas de aceptación especulativa propias:

| Variante | VRAM del drafter (MiB) | Ahorro vs referencia | Δτ vs referencia |
|---|---:|---:|---|
| SWIM-S (FFN IQ2_XXS, atencion/fc/conv Q3_K, selectores Q4_K) | 303,0 | −38,8 % | −1,1 % (5+/6−), paridad |
| SWIM-L (FFN Q3_K) | 424 | −14,5 % | −0,3 % (4+/4−), paridad |
| Referencia Q4_K | 495,4 | — | base |
| Candidato IQ2_XS (FFN IQ2_XS con imatrix) | 319,8 | −35,4 % | +3,4 % (4+/5−), no recomendado |

τ = tokens aceptados por ronda de verificación incluyendo el token bonus; objetivos y borradores greedy, n_max 15; 11 pares (12 materiales × 1 reinicio). La ficha define "paridad" como |Δτ| < 3 % con signos en ambos lados. También se indica que frente a la tarjeta base FFN-Q3_K, los mismos 11 pares dan Δτ −4,6 % (5+/6−), y que la propia base rinde +4,1 % frente a la referencia en esos materiales.

## Requisitos de hardware

- VRAM del drafter: 303,0 MiB para SWIM-S, 424 MiB para SWIM-L; la referencia Q4_K ocupa 495,4 MiB. El tamaño del repositorio es de 2,2 GB, correspondiente a todas las variantes GGUF.
- Las mediciones se realizaron en una RTX 4070 Ti SUPER de 16 GB con el trunk objetivo IQ2_XXS y los expertos en memoria del sistema (ruta cpu-moe).
- El ahorro de memoria del drafter equivale a aproximadamente 19,7k tokens de contexto f16 o a la misma cantidad de caché de expertos en un despliegue cpu-moe.
- Despliegue: llama.cpp con una build que incluya el tap de lecturas por capa (≥ b13724 más el parche), ya sea el binario precompilado para Windows x64 con CUDA 13.5 o una compilación propia a partir de `engine/nemochonk-layer-inputs.patch`.
- Throughput observado en el equipo de pruebas: el trunk solo a 35,9 t/s; con cualquier drafter, entre 5 y 24 t/s, porque cada token borrador arrastra sus propios expertos desde la RAM.
- La ficha indica que la mejora de velocidad pertenece a GPU que alojan el trunk completo y que ese caso no fue medido; tampoco se midió el contexto largo ni el trunk BF16 oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-NemoChonk-Nano-95B-A7B-SWIM-S | Drafter de referencia 921,7M en BF16; cuantizado a GGUF | No disponible | τ −1,1 % vs Q4_K, VRAM 303,0 MiB | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| DFlash2-NemoChonk-Nano-95B-A7B-SWIM-L | igual | No disponible | τ −0,3 % vs Q4_K, VRAM 424 MiB | igual | GGUF en Hugging Face |
| DFlash2-NemoChonk-Nano-95B-A7B-Q4_K (referencia TensorFold) | 921,7M | No disponible | base | igual | Hugging Face |
| Candidato SWIM IQ2_XS | igual | No disponible | τ +3,4 % vs referencia, no recomendado | igual | GGUF en Hugging Face |

No constan en la información disponible otros drafters comparables de la misma categoría.

## Limitaciones y advertencias

- No se han medido la decodificación en GPU con el trunk completo, la aceptación en contexto largo ni el trunk BF16 oficial de Mistral; los datos de aceptación solo aplican al trunk IQ2_XXS en la ruta cpu-moe.
- En un despliegue cpu-moe con expertos en RAM, el drafter reduce la velocidad (5-24 t/s frente a 35,9 t/s del trunk solo), porque cada token borrador arrastra expertos desde la memoria del sistema.
- La pérdida de aceptación empeora si el trunk objetivo es de baja precisión: la referencia cae a τ 1,98 en IQ2_XXS frente a 2,57 sobre MXFP4/BF16; el candidato IQ2_XS agrava esta caída.
- Requiere una versión de llama.cpp con el tap de lecturas residuales por capa, no disponible en el código base sin parche.
- Licencia `mistral-5-ecosystem-open-weight-license` con `license: other`; hay que revisar `LICENSE.md` antes de uso comercial.
- Los idiomas soportados no están documentados en la información disponible.
- Al ser un drafter complementario no genera contenido por sí solo; depende del modelo objetivo y de su motor.
- Señales de popularidad muy bajas en el Hub (0 descargas, 0 likes) y creación el 28 de diciembre de 2026; modelo de reciente publicación sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-NemoChonk-Nano-95B-A7B-SWIM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter de referencia: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- PR llama.cpp: https://github.com/ggml-org/llama.cpp/pull/36099
- Rama del fork: https://github.com/vmfu/llama.cpp
- Release del binario: https://github.com/vmfu/DFlash2-NemoChonk-Nano-95B-A7B-SWIM/releases/tag/v1.0.0
- Licencia: LICENSE.md en el repositorio de Hugging Face
