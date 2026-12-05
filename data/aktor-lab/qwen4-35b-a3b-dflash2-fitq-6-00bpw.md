# aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw

## Resumen

Este repositorio contiene un drafter de decodificación especulativa (speculative decoding) cuantizado, no un modelo de lenguaje completo. Se trata de una cuantización FITQ t6 (6.00 bits por peso) del drafter DFlash2 `RadixArk/Qwen4-35B-A3B-Dflash2`, desarrollada por aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai) para acompañar a los pesos principales de Qwen4-35B-A3B en formato FITQ sobre el motor TensorFold. El drafter es un modelo auxiliar pequeño que propone tokens candidatos que el modelo objetivo verifica después, acelerando la generación sin alterar la salida.

El artefacto pesa 455,7 MB en disco (0,28 GiB en dispositivo) y reduce las lecturas de pesos del drafter BF16 original de 0,51 GiB a 0,28 GiB, acortando cada ronda de borrador. Según la model card, en una DGX Spark con el objetivo de 4.00 bpw decodifica un 7,76 % más rápido en flujo único que el drafter BF16 (75,17 frente a 69,58 tok/s), con paridad exacta de salida.

Su relevancia es práctica: permite acelerar inferencia de Qwen4-35B-A3B en hardware de gama alta sin recalibrar ni degradar la calidad del modelo objetivo, ya que TensorFold verifica cada token propuesto contra el objetivo. Está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash2 (derivado de Qwen4 MoE, `model_type=qwen4_moe`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el objetivo Qwen4-35B-A3B es MoE con 3B activos; el drafter es auxiliar) |
| Longitud de contexto | no disponible para el drafter (probado con prompts de 8.192 y 128K tokens sobre el objetivo) |
| Tipos de cuantizacion | FITQ t6 (6.00 bits por peso), trellis dividido, bloques Hadamard de entrada ≤ 4.096, escalas de fila fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.fitq` (formato propietario de TensorFold), requiere `config.json` adyacente |
| Tamano en disco | 455,7 MB (455.691.840 bytes) |
| Huella en dispositivo | 0,28 GiB matrices FITQ + 0,19 GiB scratch |
| SHA-256 | `47406efe770a3b00ac54301d9919763f670ae1b4f572ed1419ec26e3cd39e9b2` |

## Arquitectura y entrenamiento

El modelo es una cuantización del drafter DFlash2 BF16 `RadixArk/Qwen4-35B-A3B-Dflash2`, no un entrenamiento nuevo. La cuantización FITQ t6 usa redondeo a trellis sin datos de calibración, con 47 lineales cuantizados en t6 (trellis dividido, bloques Hadamard de entrada de hasta 4.096 y escalas de fila fp16), 47 vectores de signo y 34 tensores exactos de normalización y selectores, sumando 128 registros. El proceso de cuantización tardó 181 s en una DGX Spark.

La innovación clave es que, al no usar calibración y verificar TensorFold cada token propuesto contra el modelo objetivo, el drafter no puede alterar la salida final del objetivo. El drafter se empareja con los objetivos Qwen4-35B-A3B FITQ en sus distintas variantes (6.00, 5.00, 4.00 y 3.50 bpw) sin flags adicionales, siempre que `config.json` esté presente junto a `drafter.fitq`; sin él, la carga falla con `FileNotFound`.

## Capacidades

- Aceleración de decodificación especulativa: propone tokens candidatos que el objetivo Qwen4-35B-A3B verifica, aumentando el throughput de generación.
- Paridad exacta de salida: verificación de cada token propuesto contra el objetivo, con 48/48 peticiones idénticas (6.144/6.144 IDs, 0 discrepancias) en modo greedy.
- Compatibilidad con todos los tiers FITQ de Qwen4-35B-A3B (6.00, 5.00, 4.00 y 3.50 bpw).
- Funcionamiento en flujo único y en concurrencia (c=1, c=4, c=8).
- Soporte de contextos largos sobre el objetivo (probado con prompts de 128K tokens).
- No genera texto por sí mismo ni tiene capacidades de razonamiento, código o visión propias: es un componente auxiliar de inferencia.

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B en producción: emparejar este drafter con el objetivo FITQ 4.00 bpw en una DGX Spark para obtener un 7,76 % más de velocidad en flujo único con salida idéntica.
- Despliegue en estaciones con RTX PRO 6000 Blackwell 96 GB: usar el drafter junto al objetivo para decodificación en flujo único y por lotes (c=4, c=8) con FP8 KV y caché de prompt desactivada.
- Reducción de huella de memoria en GPU de gama alta: el drafter ocupa solo 0,28 GiB de matrices frente a 0,51 GiB del BF16, liberando VRAM para el objetivo o para lotes mayores.
- Evaluación de pipelines de decodificación especulativa: usar los receipts y scripts del repositorio para reproducir las pruebas ABBA y verificar paridad de salida antes de adoptar el drafter.
- Investigación sobre cuantización sin calibración: el enfoque de redondeo a trellis sin datos de calibración es un caso de estudio para cuantizar componentes auxiliares sin degradar la calidad del objetivo.
- Integración en despliegues con TensorFold: al cargar sin flags en todos los tiers FITQ, simplifica la configuración de entornos con distintos niveles de cuantización del objetivo.

## Benchmarks y rendimiento

Datos de la model card sobre DGX Spark con el objetivo de 4.00 bpw (greedy, FP8 KV, caché de prompt desactivada, prompts calibrados de 8K, 400 tokens de salida):

| Metrica | Drafter FITQ 6.00 bpw | Drafter BF16 | Diferencia |
|---|---:|---:|---:|
| Decodificacion c=1 | 75,17 tok/s | 69,58 tok/s | +7,76 % (IC 95 %: +3,47 % a +9,01 %) |
| Agregado c=4 | no disponible | no disponible | +2,72 % |
| Agregado c=8 | no disponible | no disponible | +1,56 % |
| Paridad de salida | 48/48 exacta | referencia | 0 discrepancias |

Precisión de los objetivos FITQ frente a BF16 (corpus v1, 65.504 predicciones):

| Tier | Tamano | KL directa | Top-1 | Top-5 | PPL FITQ vs BF16 |
|---|---:|---:|---:|---:|---|
| 6.00 bpw | 48,43 GB | 0,02479 | 95,03 % | 99,87 % | 3,808 vs 3,804 |
| 5.00 bpw + MTP | 44,17 GB | 0,03065 | 94,37 % | 99,80 % | 3,804 vs 3,812 |
| 4.00 bpw | 40,01 GB | 0,03695 | 93,97 % | 99,71 % | 3,807 vs 3,813 |
| 3.50 bpw + MTP | 37,93 GB | 0,05186 | 92,76 % | 99,58 % | 3,799 vs 3,809 |

El dominio multilingüe es el más débil en todos los tiers (KL 0,069 a 6.00 bpw, 0,082 a 5.00, 0,105 a 4.00 y 0,143 a 3.50 bpw; top-1 multilingüe de 83,6 % a 3.50 bpw).

## Requisitos de hardware

- VRAM del drafter: 0,28 GiB de matrices FITQ más 0,19 GiB de scratch (0,51 GiB de pesos en la versión BF16).
- GPU validadas en la model card: DGX Spark (GB10) y RTX PRO 6000 Blackwell 96 GB (`sm_120`); el motor TensorFold es requisito.
- Cabe en cualquier GPU consumer con suficiente VRAM para el objetivo Qwen4-35B-A3B; el drafter por sí solo es marginal. El objetivo de 4.00 bpw ocupa 17,05 GiB en tarjeta y 40,01 GB en disco.
- Despliegue: motor TensorFold (rama `qwen4-fitq`), no compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: 75,17 tok/s en c=1 con el objetivo de 4.00 bpw en DGX Spark; +2,72 % en c=4 y +1,56 % en c=8 frente al drafter BF16.
- Tiempo de cuantización: 181 s en una DGX Spark.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | Drafter FITQ t6 | 455,7 MB | no disponible | Apache-2.0 | Hugging Face (0 descargas) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter BF16 | 0,51 GiB en dispositivo | no disponible | no disponible | Hugging Face |
| aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw | Objetivo FITQ | 40,01 GB | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros drafters de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el objetivo Qwen4-35B-A3B en formato FITQ y el motor TensorFold; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Requiere `config.json` byte-idéntico al de RadixArk junto a `drafter.fitq`; sin él la carga falla.
- Las ganancias de velocidad son modestas en concurrencia (+2,72 % en c=4, +1,56 % en c=8) y se midieron en DGX Spark con el objetivo de 4.00 bpw; no hay datos para otros objetivos u hardware.
- El dominio multilingüe es el más degradado en los objetivos FITQ (KL 0,069 a 6.00 bpw y 0,143 a 3.50 bpw), lo que puede afectar a cargas de trabajo multilingües.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.
- La cuantización sin calibración depende de la verificación de TensorFold para garantizar paridad; fuera de ese motor no se puede asumir la misma exactitud.
- No se han publicado datos de sesgos, alucinación o idiomas soportados para el drafter; esos riesgos recaen sobre el modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Modelo base (drafter BF16): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo FITQ 6.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw
- Objetivo FITQ 5.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw
- Objetivo FITQ 4.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Objetivo FITQ 3.50 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-3.50bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Perfil de Hugging Face del autor: https://huggingface.co/aktor-lab
- Receipt Item #160 (benchmark del drafter): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/item160-spark2-dflash2-fitq-6bpw-self-quant-20261204/README.md
