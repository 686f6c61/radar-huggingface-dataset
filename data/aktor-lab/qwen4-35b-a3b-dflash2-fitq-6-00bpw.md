# aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw

## Resumen

Este repositorio contiene un drafter de decodificación especulativa DFlash2 cuantizado en formato FITQ (tensorfold) a 6.00 bits por peso (bpw), preparado por aktor-lab para emparejarse con los modelos objetivo Qwen4-35B-A3B también cuantizados en FITQ. No es un modelo de lenguaje completo, sino el componente "drafter" que propone tokens candidatos que luego son verificados por el modelo objetivo Qwen4-35B-A3B. Su función es acelerar la decodificación reduciendo la lectura de pesos del drafter de 0.51 GiB (BF16) a 0.28 GiB, acortando cada ronda de borrador sin alterar la tasa de aceptación.

El modelo base original es Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen4, y el drafter proviene de RadixArk/Qwen4-35B-A3B-Dflash2 en BF16. La cuantización FITQ t6 emplea trellis partido, bloques de entrada Hadamard de hasta 4.096 y escalas de fila en fp16, con 47 lineales cuantizados y 34 tensores exactos de normalización y selección. El autor reporta paridad exacta de salida frente al objetivo sin cuantizar en las pruebas realizadas.

La relevancia actual radica en que permite acelerar la inferencia de un MoE de 35B parámetros con 3B activos en hardware Blackwell (DGX Spark GB10, RTX 5090, RTX PRO 6000), con ganancias medidas de hasta +7,76 % en decodificación single-stream y paridad de tokens verificada. El repositorio pesa 0,5 GB y acumula 1.877 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 speculative drafter (trellis cuantizado) para objetivo Qwen4 MoE |
| Parametros totales | no disponible (drafter; el objetivo Qwen4-35B-A3B tiene 35B) |
| Parametros activos | no disponible (objetivo MoE con 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ t6 (6.00 bpw), trellis partido, escalas de fila fp16 |
| Idiomas soportados | no disponible |
| Licencia | other (pesos del drafter; recetas y tarjeta Apache-2.0) |
| Formato de pesos | drafter.fitq (455,7 MB) + config.json obligatorio |

## Arquitectura y entrenamiento

El drafter DFlash2 es un componente de decodificación especulativa que propone tokens candidatos para que el modelo objetivo Qwen4-35B-A3B los verifique. La cuantización FITQ t6 aplica trellis partido con bloques de entrada Hadamard de hasta 4.096 elementos y escalas de fila en fp16, generando 128 registros: 47 lineales t6, 47 vectores de signo y 34 tensores exactos de normalización y selección. El proceso de cuantización no requiere datos de calibración (round-to-trellis), lo que garantiza que el drafter no puede alterar la salida del objetivo, ya que TensorFold verifica cada token propuesto contra el modelo objetivo.

El drafter original proviene de RadixArk/Qwen4-35B-A3B-Dflash2 en BF16 (model.safetensors con SHA-256 50dd263e...). El config.json del repositorio es byte-idéntico al de la fuente RadixArk y es obligatorio junto a drafter.fitq para que TensorFold cargue la arquitectura. El tiempo de cuantización reportado es de 181 segundos en una DGX Spark. La verificación `fitq verify` confirma 128/128 payloads y 102.144 escalas sin errores.

## Capacidades

- Aceleración de decodificación especulativa para modelos Qwen4-35B-A3B cuantizados en FITQ.
- Generación de borradores de tokens verificados contra el objetivo con paridad exacta (48/48 solicitudes, 6.144/6.144 IDs sin discrepancias en pruebas greedy).
- Compatibilidad con decodificación single-stream y por lotes (c=1, c=4, c=8).
- Soporte de visión en el pipeline de referencia (pruebas con JPEG y WebP vía `--vision` HTTP 200).
- Emparejamiento automático con `model_type=qwen4_moe` sin flags adicionales.
- No es un modelo de chat ni de generación autónoma; su función es exclusivamente la aceleración de inferencia.

## Casos de uso

- Aceleración de servidores de inferencia: desplegar el drafter junto al objetivo Qwen4-35B-A3B FITQ en TensorFold para reducir la latencia por token en decodificación single-stream, con ganancias medidas de +7,76 % en DGX Spark.
- Servicio de chat de baja latencia: usar el drafter en configuraciones c=1 para conversaciones interactivas donde el tiempo hasta el primer token y el throughput importan, manteniendo paridad exacta de salida.
- Despliegue en hardware Blackwell: aprovechar la compatibilidad verificada con sm_120a y sm_121a (RTX 5090, RTX PRO 6000, DGX Spark GB10) para inferencia en estaciones de trabajo y nodos compactos.
- Pipelines con requisitos de reproducibilidad: emplear la verificación de tokens contra el objetivo para garantizar que la salida sea idéntica a la del modelo sin cuantizar, útil en entornos regulados.
- Procesamiento por lotes de contexto largo: usar el drafter en configuraciones c=4 y c=8 con contexto extendido (pruebas con 16.404 y 32.757 tokens HTTP 200) para cargas de trabajo de documentos largos.
- Inferencia multimodal ligera: integrar el drafter en pipelines que procesan imágenes JPEG y WebP junto con texto, aprovechando el soporte de visión del objetivo.
- Investigación en decodificación especulativa: servir como referencia reproducible para estudiar el impacto de la cuantización trellis en la tasa de aceptación y el throughput.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Decodificación single-stream (DGX Spark, objetivo 4.00 bpw) | 75,17 vs 69,58 tok/s (+7,76 %, IC 95 % +3,47 % a +9,01 %) |
| c=4 | +2,72 % |
| c=8 | +1,56 % |
| Paridad greedy (48 solicitudes, 8.192 IDs) | 48/48, 6.144/6.144 IDs, 0 discrepancias |
| ABBA vs brazo A1 | 234 filas, 29.952 IDs idénticos |
| RTX PRO 6000 96 GB (sm_120) | 8/8 exacto KL=0,0; 20/20 soak c=4 a 219,742 tok/s |
| RTX 5090 (450 W) | `--parallel 1` 6.284,92 tok/s copia; `--parallel 2` 2.856,15 tok/s copia |
| DGX Spark GB10 copia verbatim | +51,92 % hasta 977,03 tok/s; 171,7K +41,31 % hasta 788,54 tok/s |
| RTX 5090 copia | +26,29 % a +98,0 % |

## Requisitos de hardware

- VRAM del drafter: 0,28 GiB para matrices FITQ y kit, más 0,19 GiB de scratch (frente a 0,51 GiB en BF16).
- El drafter se suma al objetivo Qwen4-35B-A3B; el requisito total depende de la cuantización del objetivo (tiers FITQ por debajo de 4.00 bpw).
- GPUs verificadas: DGX Spark GB10 (sm_121), RTX 5090 (sm_120a, límite de 450 W), RTX PRO 6000 96 GB (sm_120).
- Cabe en GPUs de consumo con suficiente VRAM para el objetivo; el drafter por sí solo ocupa menos de 0,5 GiB.
- Motor de despliegue: TensorFold (rama qwen4-fitq), con soporte de servidor Linux y compilación cruzada para Windows (sin afirmación de velocidad en Windows).
- Throughput reportado: hasta 6.284,92 tok/s en copia con RTX 5090 `--parallel 1`; 219,742 tok/s en soak c=4 con RTX PRO 6000.
- Tiempo de cuantización: 181 s en una DGX Spark.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos | Licencia | Notas |
|---|---|---|---|---|
| aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | Drafter FITQ t6 | 455,7 MB (0,28 GiB en dispositivo) | other | Este modelo; +7,76 % single-stream |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter BF16 | 0,51 GiB | no disponible | Fuente original; sin aceleración FITQ |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE | 35B (3B activos) | no disponible | Modelo completo, no drafter |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el objetivo Qwen4-35B-A3B y el motor TensorFold; sin ellos no genera salida útil.
- El config.json es obligatorio junto a drafter.fitq; sin él la carga falla con FileNotFound.
- La licencia es "other" para los pesos del drafter; las recetas y la tarjeta son Apache-2.0, pero el uso comercial de los pesos requiere revisar los créditos y la licencia del autor.
- Las ganancias de velocidad están medidas en hardware Blackwell concreto (DGX Spark, RTX 5090, RTX PRO 6000) y límites de potencia declarados; no se garantizan en otras GPUs.
- No hay afirmación de velocidad para Windows (solo verificación por compilación cruzada y tests de host).
- No se dispone de información sobre sesgos, idiomas o alucinación del drafter, ya que su salida se verifica contra el objetivo.
- La cuantización no usa calibración, lo que preserva la paridad, pero el rendimiento depende de la tasa de aceptación del objetivo.
- No se han publicado datos de benchmarks del objetivo Qwen4-35B-A3B en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold: https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Modelos del autor: https://huggingface.co/aktor-lab
- Modelo base del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recibo DGX Spark: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n2-dflash2-fitq-6bpw-self-quant-20261204/README.md
- Recibo release gate: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-windows-suffix-3accfe344-20261212/README.md
