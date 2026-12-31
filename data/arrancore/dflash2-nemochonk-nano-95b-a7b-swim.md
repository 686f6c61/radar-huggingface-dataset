# ARRANCORE/DFlash2-NemoChonk-Nano-95B-A7B-SWIM

## Resumen

DFlash2-NemoChonk-Nano-95B-A7B-SWIM es un drafter para decodificación especulativa, distribuido en formato GGUF por el usuario ARRANCORE, pensado para acelerar la inferencia del modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview (un MoE de 95B parámetros totales y 7B activos). No es un modelo conversacional autónomo, sino un modelo auxiliar de 921,7 millones de parámetros que propone tokens candidatos que el modelo grande verifica en paralelo, reduciendo el número de pasos de decodificación necesarios.

La aportación concreta de esta ficha es una recuantización tensor a tensor del drafter original de TensorFold mediante la técnica SWIM (Surgical Weight-wise Imatrix Mixed-precision): cada grupo de tensores se rebaja de precisión de forma individual y solo se conserva si mantiene la tasa de aceptación (τ) en paridad con la referencia Q4_K. El resultado es la tarjeta SWIM-S, que ocupa 303,0 MiB de VRAM frente a los 495,4 MiB de la referencia, un ahorro del 38,8 %, con una variación de τ de −1,1 % (5 aciertos y 6 fallos en 11 pares evaluados), considerada paridad.

Es relevante ahora porque libera 192 MiB de VRAM que, en el modelo objetivo, se traducen directamente en unos 20.000 tokens de contexto en f16 o en caché de expertos adicional en configuraciones cpu-moe con GPU de 16 GB. El repositorio indica 3.372 descargas y fue creado el 28 de diciembre de 2026, lo que lo sitúa como una publicación muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (drafter de decodificación especulativa DFlash2 para el modelo objetivo NemoChonk; el repositorio no detalla la arquitectura interna del drafter) |
| Parametros totales | 921,7 millones (921.720.064 según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo objetivo; el ejemplo de despliegue usa -c 131072) |
| Tipos de cuantizacion | GGUF mixto: SWIM-S con FFN en IQ2_XXS, atención/fc/conv en Q3_K y selectores en Q4_K; SWIM-L con FFN en Q3_K; variante candidata con FFN en IQ2_XS (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (librería gguf; también existe build en lm-format del drafter original en BF16 con bloque 16) |

## Arquitectura y entrenamiento

No se ha realizado ningún entrenamiento ni se han generado pesos nuevos: el modelo es una recuantización tensor a tensor del drafter TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 (921,7M parámetros, BF16, bloque 16). El drafter lee el readout de residuos por capa del modelo objetivo, lo que exige que el motor de inferencia grabe esas entradas intermedias; llama.cpp a partir de b13724 reconoce el tipo `nemochonk` pero todavía no las registra, y el repositorio proporciona un parche de dos líneas (PR #36099) más un binario precompilado para Windows x64 con CUDA 13.5.

La innovación técnica es SWIM (Surgical Weight-wise Imatrix Mixed-precision): cada grupo de tensores se rebaja de precisión de forma aislada y se mantiene únicamente si la tasa de aceptación de tokens no se degrada más allá del margen de paridad definido (|Δτ| < 3 % con signos en ambos sentidos). La matriz de importancia del FFN se recopila on-policy por el propio drafter durante una sesión especulativa en vivo. El autor señala que una cuantización Q8_0 uniforme no aporta ahorro y que bajar precisión no siempre reduce tamaño: los selectores en Q5_K ocupan 16 MiB más que los Q4_K oficiales.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa: propone hasta 15 tokens candidatos (n_max 15) por ronda de verificación contra el modelo objetivo.
- Aceleración de la decodificación del modelo objetivo NemoChonk-Nano-95B-A7B, reduciendo el número de pasos secuenciales por token aceptado.
- Integración con llama.cpp y forks que implementen el tap de `t_layer_inp` (PR #36099 y rama `nemochonk-layer-inputs` de vmfu/llama.cpp).
- Compatibilidad con servidores tipo endpoint (`endpoints_compatible` en los tags del Hub).
- No es un modelo de chat ni de razonamiento autónomo: no ejecuta tool calling, ni agentes, ni visión, ni audio por sí mismo; su función es exclusivamente especulativa.
- Captura de matriz de importancia on-policy para reoptimizar la cuantización del drafter (colector imatrix opcional incluido en el binario del repositorio).

## Casos de uso

- Despliegue del modelo objetivo en GPU de 16 GB con CPU-MoE: en esta configuración los expertos residen en memoria del sistema y una caché en VRAM determina la velocidad de decodificación; el drafter SWIM-S recupera 192 MiB que pueden dedicarse a esa caché o a contexto, mejorando el throughput sin degradar la aceptación.
- Maximización de contexto en GPU de 32 GB: cada MiB liberado del drafter es contexto adicional; los 192 MiB ahorrados equivalen a unos 19.701,76 tokens en f16 con este modelo objetivo, útil para tareas de resumen de documentos largos o análisis de repositorios completos.
- Evaluación comparativa de drafters cuantizados: el repositorio documenta el protocolo (11 pares = 12 materiales por 1 reinicio, greedy, n_max 15) y permite reproducir la medición de τ (tokens aceptados por ronda de verificación, incluyendo el token bonus) en un entorno propio.
- Investigación sobre cuantización mixta guiada por importancia: SWIM sirve como caso de estudio reproducible de cómo asignar precisión por grupo de tensores en un modelo de 921,7M parámetros sin perder tasa de aceptación.
- Integración en pipelines de servicio LLM autohospedados con llama-server: el drafter se carga con `--model-draft` y `--spec-type draft-dflash`, y puede añadirse a un servicio existente sin cambiar el modelo objetivo.
- Ajuste fino de la latencia en producción: en el caso de 16 GB descrito por el autor, el modelo objetivo corre a 35,9 tokens/s solo y a 5–24 tokens/s con draft en una lane cpu-moe, por lo que la elección de tarjeta del drafter (SWIM-S, SWIM-L o referencia Q4_K) permite calibrar el compromiso entre VRAM y τ.

## Benchmarks y rendimiento

Comparativa publicada por el autor en la model card. τ = tokens aceptados por ronda de verificación incluyendo el token bonus; objetivos y borradores en greedy; n_max 15; 11 pares = 12 materiales × 1 reinicio (un material excluido por el filtro de rondas). "Paridad" significa |Δτ| < 3 % con signos en ambos sentidos.

| Tarjeta | VRAM del drafter (MiB) | Ahorro vs referencia | Δτ vs referencia |
|---|---:|---:|---|
| DFlash2-NemoChonk-Nano-95B-A7B-SWIM-S (FFN IQ2_XXS, atención/fc/conv Q3_K, selectores Q4_K) | 303,0 | −38,8 % | −1,1 % (5+/6−), paridad |
| DFlash2-NemoChonk-Nano-95B-A7B-SWIM-L (FFN Q3_K) | 424 | −14,5 % | −0,3 % (4+/4−), paridad |
| Referencia Q4_K | 495,4 | — | base |
| Candidata FFN IQ2_XS (imatrix) | 319,8 | −35,4 % | +3,4 % vs referencia (4+/5−), −0,7 % vs base; medida, no recomendada |

Datos adicionales del autor: frente a la tarjeta base FFN-Q3_K, los mismos 11 pares dan Δτ −4,6 % (5+/6−), lo que atribuye a un coste de unos pocos puntos porcentuales del paso a FFN IQ2_XXS; frente al drafter original, esa base ya iba +4,1 % respecto a la referencia. En la lane cpu-moe de 16 GB, el modelo objetivo sin draft rinde 35,9 tokens/s y con cualquier draft 5–24 tokens/s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM del drafter: 303,0 MiB (SWIM-S), 424 MiB (SWIM-L) y 319,8 MiB (candidata IQ2_XS) según la tabla del autor; la referencia Q4_K ocupa 495,4 MiB.
- El requisito de VRAM del modelo objetivo (95B totales, 7B activos) no está detallado en el repositorio; el ejemplo de despliegue utiliza `--ngl 99 --cpu-moe --moe-cache-fit --load-mode mmap -c 131072`.
- GPU de 16 GB: el ejemplo del autor es una lane cpu-moe con los expertos en memoria del sistema y caché en VRAM; ahí el ahorro de 192 MiB se destina a caché de expertos.
- GPU de 32 GB: los 192 MiB ahorrados equivalen a unos 19.701,76 tokens de contexto en f16 con este objetivo.
- Binario precompilado para Windows x64 con CUDA 13.5 (`engine/llama-b13724-nemochonk-tap-imatrix-win-cuda135-x64.zip`, sha256 65078293e8c84f07), que corresponde al build exacto con el que se midieron las cifras publicadas; el repositorio no documenta requisitos para otras plataformas.
- Opciones de despliegue: llama-server de llama.cpp ≥ b13724 con el parche del tap de capas (PR #36099) o la rama `nemochonk-layer-inputs` de vmfu/llama.cpp; parámetros de draft `--spec-type draft-dflash --spec-draft-n-max 15 --spec-draft-p-min 0 --n-gpu-layers-draft 99`.
- Latencia y throughput: 35,9 tokens/s del objetivo sin draft y 5–24 tokens/s con draft en la lane cpu-moe de 16 GB, según el autor; no hay cifras para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM (MiB) | Δτ / rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| DFlash2-NemoChonk-Nano-95B-A7B-SWIM-S (este) | 921,7M | 303,0 | −1,1 % vs referencia (paridad) | mistral-5-ecosystem-open-weight-license | GGUF en el Hub |
| DFlash2-NemoChonk-Nano-95B-A7B-SWIM-L | 921,7M | 424 | −0,3 % vs referencia (paridad) | mistral-5-ecosystem-open-weight-license | GGUF en el Hub |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 (referencia Q4_K) | 921,7M | 495,4 | base (0 %) | no disponible en la información proporcionada | Hub (formato original) |
| Candidata FFN IQ2_XS | 921,7M | 319,8 | +3,4 % vs referencia; medida, no recomendada | mistral-5-ecosystem-open-weight-license | GGUF en el Hub |

No hay datos en la información disponible sobre otros drafters alternativos para el mismo modelo objetivo.

## Limitaciones y advertencias

- El drafter depende de un parche no fusionado en llama.cpp (PR #36099) que registra el readout de residuos por capa; sin él, el motor no graba las entradas que el draft necesita y la decodificación especulativa no funciona.
- La cuantización FFN IQ2_XXS de SWIM-S cuesta unos puntos porcentuales de τ frente a la base FFN-Q3_K (−4,6 %, 5+/6−); si se necesita ese margen, el autor recomienda SWIM-L (+121 MiB).
- Los resultados se midieron con decodificación greedy y n_max 15; el autor advierte que las tarjetas deben compararse en el bloque nativo del drafter y no con configuraciones arbitrarias.
- La evaluación se realizó con un conjunto reducido (11 pares = 12 materiales × 1 reinicio, con un material excluido), por lo que las cifras de paridad tienen ruido y no constituyen una evaluación exhaustiva.
- El repositorio no documenta idiomas soportados, sesgos ni riesgos de alucinación del drafter; su comportamiento hereda las limitaciones del modelo objetivo, que no se detallan aquí.
- Licencia `mistral-5-ecosystem-open-weight-license` (license: other): conviene revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no se recogen en la información proporcionada.
- El binario precompilado disponible es únicamente para Windows x64 con CUDA 13.5; otras plataformas exigen compilar llama.cpp con el parche aplicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-NemoChonk-Nano-95B-A7B-SWIM
- Licencia (LICENSE.md del repositorio): https://huggingface.co/ARRANCORE/DFlash2-NemoChonk-Nano-95B-A7B-SWIM/blob/main/LICENSE.md
- Modelo base (objetivo): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter original de TensorFold: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Código de construcción y parche: https://github.com/vmfu/DFlash2-NemoChonk-Nano-95B-A7B-SWIM
- Release con el binario precompilado: https://github.com/vmfu/DFlash2-NemoChonk-Nano-95B-A7B-SWIM/releases/tag/v1.0.0
- Pull request de llama.cpp con el tap de capas: https://github.com/ggml-org/llama.cpp/pull/36099
- Rama de llama.cpp con el parche: https://github.com/vmfu/llama.cpp
- Documentación de GGUF: https://huggingface.co/docs/hub/gguf
