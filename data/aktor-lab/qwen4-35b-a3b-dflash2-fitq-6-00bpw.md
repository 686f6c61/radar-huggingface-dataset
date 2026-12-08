# aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw

## Resumen

Este repositorio contiene un drafter de decodificación especulativa DFlash2 cuantizado con FITQ a 6,00 bits por peso (bpw), derivado del modelo `RadixArk/Qwen4-35B-A3B-Dflash2`. No es un modelo generativo completo, sino un componente auxiliar que acelera la inferencia del modelo objetivo Qwen4-35B-A3B cuando se ejecuta con el motor TensorFold. Lo desarrollan Lasse (Maxrio9) y Niklas Lenz (Nipale-ai) como coautores iguales, bajo el paraguas del proyecto aktor-lab.

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. El drafter aquí publicado ocupa solo 455,7 MB en disco y 0,28 GiB en dispositivo, frente a los 0,51 GiB de la versión BF16 original, lo que reduce las lecturas de pesos en cada ronda de borrador.

La relevancia de esta ficha reside en que documenta una pieza de infraestructura de inferencia más que un modelo autónomo: su utilidad depende enteramente de emparejarse con los objetivos Qwen4-35B-A3B cuantizados en FITQ sobre TensorFold. La cuantización no requiere calibración y, según el autor, no altera la salida del modelo objetivo porque cada token propuesto se verifica contra el objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DFlash2 sobre base Qwen4 MoE (`model_type=qwen4_moe`) |
| Parametros totales | No disponible (el drafter pesa 455,7 MB a 6,00 bpw) |
| Parametros activos | No disponible (el objetivo Qwen4-35B-A3B activa ~3B por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ t6 (6,00 bpw), trellis partido, bloques Hadamard de entrada ≤ 4.096, escalas de fila fp16 |
| Idiomas soportados | No disponible |
| Licencia | `other` (pesos del drafter sujetos a créditos y licencia del autor; recetas y tarjeta Apache-2.0) |
| Formato de pesos | `drafter.fitq` (formato propietario de TensorFold) + `config.json` obligatorio |

## Arquitectura y entrenamiento

El drafter DFlash2 es un componente de decodificación especulativa que propone tokens candidatos que el modelo objetivo verifica después. La cuantización FITQ t6 emplea un esquema de trellis partido con bloques de entrada Hadamard de hasta 4.096 elementos y escalas de fila en fp16. El archivo `drafter.fitq` contiene 128 registros: 47 lineales t6, 47 vectores de signo y 34 tensores exactos de normalización y selectores. No se aplicó calibración: el proceso es de redondeo a trellis sin datos de calibración, y el motor TensorFold verifica cada token borrador contra el objetivo, de modo que el drafter no puede alterar la salida final.

El drafter se deriva del BF16 `RadixArk/Qwen4-35B-A3B-Dflash2` (SHA-256 del `model.safetensors` original: `50dd263e...`). El `config.json` debe colocarse junto a `drafter.fitq` y es byte-idéntico al de la fuente; sin él, la carga falla con `FileNotFound`. La cuantización tardó 181 segundos en una DGX Spark. El modelo se empareja con objetivos Qwen4-35B-A3B en FITQ (tiers de 4,00 y 5,00 bpw) sin necesidad de flags adicionales.

## Capacidades

- Aceleración de decodificación especulativa: propone tokens candidatos para el objetivo Qwen4-35B-A3B, reduciendo la latencia por token en decodificación autorregresiva.
- Verificación exacta: el motor TensorFold valida cada token borrador contra el objetivo, garantizando paridad de salida (KL=0 en las pruebas publicadas).
- Compatibilidad multi-tier: funciona con los niveles de cuantización FITQ de 4,00 y 5,00 bpw del objetivo.
- Soporte multi-stream: los receipts reportan ganancias a concordancias c=1, c=4, c=8 y c=64.
- No es un modelo generativo autónomo: no produce texto por sí mismo ni soporta tool calling, agentes o capacidades multimodales de forma independiente.

## Casos de uso

- Aceleración de inferencia en producción: desplegar el objetivo Qwen4-35B-A3B en FITQ 4,00 bpw junto a este drafter para reducir la latencia de decodificación en un 7,76 % en single-stream en DGX Spark, según el autor.
- Servicio de chat de baja latencia: usar el drafter en configuraciones c=1 para conversaciones interactivas donde el tiempo hasta el primer token y el throughput por token son críticos.
- Procesamiento por lotes con concurrencia moderada: emplear c=4 o c=8, donde el autor reporta ganancias del 2,72 % y 1,56 % respectivamente en DGX Spark con el objetivo de 4,00 bpw.
- Despliegue en hardware de borde con memoria limitada: el drafter ocupa 0,28 GiB en dispositivo más 0,19 GiB de scratch, frente a 0,51 GiB del BF16, lo que libera memoria para el objetivo en GPUs con VRAM ajustada.
- Validación de pipelines de cuantización: servir como caso de referencia para verificar paridad exacta (KL=0) en flujos FITQ con verificación de tokens.
- Investigación en decodificación especulativa: usar los receipts ABBA y las pruebas de paridad como base para reproducir experimentos de aceptación y throughput en distintas GPUs (RTX PRO 6000, DGX Spark GB10).

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a throughput de decodificación y paridad, no a benchmarks de calidad tipo MMLU o HumanEval.

| Prueba | Entorno | Resultado |
|---|---|---|
| Single-stream vs drafter BF16 | DGX Spark, objetivo 4,00 bpw | 75,17 vs 69,58 tok/s (+7,76 %; IC 95 % +3,47 % a +9,01 %) |
| c=4 vs BF16 | DGX Spark, objetivo 4,00 bpw | +2,72 % |
| c=8 vs BF16 | DGX Spark, objetivo 4,00 bpw | +1,56 % |
| Paridad greedy | 48 peticiones, c=1/4/8 | 48/48, 6.144/6.144 IDs, 0 discrepancias |
| ABBA vs brazo A1 | — | 234 filas, 29.952 IDs idénticos |
| RTX PRO 6000, c=1 | Objetivo 4,00 bpw, pin `0eb16f75` | prose 291,6 / code 457,5 / conv 377,1 / structured 408,5 tok/s (+45,15 %) |
| RTX PRO 6000, c=8 | Objetivo 4,00 bpw, pin `0eb16f75` | media 1.249,5 tok/s; code 1.445,9 (+23,98 %) |
| RTX PRO 6000, prefill 4K | Objetivo 4,00 bpw | 22.192 tok/s (+11,21 %) |
| DGX Spark, c=1 | Objetivo 4,00 bpw, pin `0eb16f75` | prose 93,1 / code 131,6 / conv 101,0 / structured 136,1 (+4,35 %) |
| DGX Spark, c=8 | Objetivo 4,00 bpw, pin `0eb16f75` | media 341,5; code 357,6 (+1,47 %) |
| DGX Spark, preset plain streams=9, c=8 a 4K | Objetivo 4,00 bpw | +23,94 % media; +25,79 % mediana |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el drafter: 0,28 GiB de matrices FITQ más 0,19 GiB de scratch; el BF16 original requiere 0,51 GiB solo de pesos.
- VRAM total: debe sumarse a la del objetivo Qwen4-35B-A3B en FITQ (4,00 o 5,00 bpw), no disponible en esta ficha.
- GPUs validadas: RTX PRO 6000 (`sm_120`, 600 W, 3.090 MHz) y DGX Spark GB10 (`sm_121a`, con límite de reloj de 2.200 MHz en las pruebas).
- GPU de consumo: no se han publicado pruebas en RTX 4090 u otras consumer; el soporte depende del motor TensorFold y de la rama `qwen4-fitq`.
- Despliegue: exclusivamente mediante el motor TensorFold (rama `qwen4-fitq`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: ver tabla de benchmarks; en RTX PRO 6000 con c=8 se alcanzan 1.249,5 tok/s de media y 1.445,9 tok/s en código.
- Tiempo de cuantización: 181 s en una DGX Spark.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | Drafter especulativo FITQ 6,00 bpw | 455,7 MB | No disponible | `other` | Hugging Face (aktor-lab) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter especulativo BF16 (fuente) | 0,51 GiB en dispositivo | No disponible | No disponible | Hugging Face (RadixArk) |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE 35B totales / ~3B activos | No disponible | No disponible | No disponible | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento entre alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el objetivo Qwen4-35B-A3B en FITQ y el motor TensorFold; no funciona con vLLM, llama.cpp ni Ollama.
- Dependencia estricta del `config.json`: sin él, la carga falla con `FileNotFound`.
- Licencia `other`: los pesos del drafter tienen créditos y licencia propios distintos de la Apache-2.0 de recetas y tarjeta; es necesario revisar los términos antes de uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible: depende del objetivo, no del drafter.
- Las ganancias de throughput son específicas de hardware y configuración (RTX PRO 6000 y DGX Spark GB10 con límites de reloj concretos); no deben extrapolarse a otras GPUs sin validación.
- Las cifras de rendimiento provienen del autor y de receipts propios; no hay evaluación independiente publicada.
- El drafter no altera la salida del objetivo por diseño (verificación por token), pero un emparejamiento incorrecto con tiers no soportados puede degradar el rendimiento o fallar la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Otros modelos del autor: https://huggingface.co/aktor-lab
- Modelo fuente del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receipt DGX Spark (GB10, FITQ 6 bpw): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n2-dflash2-fitq-6bpw-self-quant-20261204/README.md
- Receipt RTX PRO 6000 (pin 0eb16f75): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtxpro6000-fitq-rc-0eb16f752-qualify-20261208/README.md
- Receipt DGX Spark (pin 0eb16f75): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-fitq-rc-0eb16f752-qualify-20261208/README.md
- Receipt preset plain streams=9: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-fitq-df2-plain-streams9-0eb16f752-20261208/README.md
- Receipt RTX PRO 6000 (pin ff17165d): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtxpro6000-fitq-rc-ff17165dc-qualify-20261208/README.md
- Receipt DGX Spark (pin ff17165d): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-fitq-rc-ff17165dc-qualify-20261208/README.md
