# claroche1/nsnet2-sparse-rowfusion

## Resumen

NSNet2 sparse-rowfusion es un conjunto de seis checkpoints de mejora de voz (speech enhancement) basados en la arquitectura NSNet2, entrenados con máscaras de sparsity semi-estructurada fijas: 2:4, 4:8, 1:4, bloques 1×4 al 80 %, no estructurada al 80 % y un control denso. Lo publica el usuario claroche1 en Hugging Face, con código y receta de entrenamiento en el repositorio LarocheC/eco8-neaixt (rama `sparse-masks-rowfusion`). El objetivo no es tanto superar al NSNet2 denso como servir de banco de pruebas reproducible para trabajo de empaquetado sparse-dense MatMul y generación de código en inferencia con batch 1.

El modelo se entrenó sobre VoiceBank-DEMAND-16k y se evalúa con PESQ sobre las 824 utterances completas del conjunto de test. Cada variante se distribuye como checkpoint de PyTorch, grafo ONNX en FP32 y en int8 estático (QDQ), y exportación en numpy con ceros explícitos y máscaras. La conclusión principal del autor es que ninguno de los patrones de sparsity probados cuesta calidad medible: la dispersión entre las seis variantes (0,012 PESQ) está dentro de la variación run-to-run (~0,010 sd).

La relevancia actual reside en el hallazgo negativo: la sparsity no compra velocidad hoy. El RTF en int8 es de 0,121–0,125 en todas las variantes, densa y 80 % dispersa por igual, y el fichero int8 ocupa 2,78 MiB independientemente del patrón, porque onnxruntime almacena los ceros explícitamente y multiplica por ellos. Cerrar esa brecha es precisamente el propósito de estos checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NSNet2 (red recurrente tipo ConvFSENet/NSNet2 para mejora de voz); variantes adicionales ConvFSENet en `new_design/` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa tramas de 16 ms de forma streaming |
| Tipos de cuantizacion | FP32 y int8 estático (PTQ QDQ, pesos simétricos per-channel, calibración MinMax sobre 200 utterances) |
| Idiomas soportados | no disponibles (modelo de procesamiento de señal de voz, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`g_best`, `config.json`), ONNX (`g_best_fp32.onnx`, `g_best_int8.onnx`), numpy (`weights.npz` con pesos, máscaras, sesgos y vectores de referencia) |

## Arquitectura y entrenamiento

NSNet2 es una red de mejora de voz orientada a streaming que opera trama a trama (16 ms por paso), por lo que en despliegue cada capa es un producto matriz-vector con N = 1. Durante el entrenamiento N = 256 · T. Los pesos se almacenan en layout row-major `(M, K)` y se usan como `y = W · x + b` con `x` de forma `(K, N)`. El agrupamiento de los patrones N:M se hace a lo largo de K, contiguo dentro de cada fila, siguiendo la convención NVIDIA 2:4.

Las seis variantes se obtuvieron por fine-tuning desde la misma línea base densa con un calendario idéntico (lr 3e-4, 120 épocas), de modo que la máscara es la única variable. El dataset es JacobLinCool/VoiceBank-DEMAND-16k y la métrica principal es PESQ. El bloque `new_design/` añade modelos NSNet2 y ConvFSENet de diseño nuevo (densos y 2:4@c1, anchos de 64 a 384) y el hallazgo de que, en un modelo sano, 2:4 compra velocidad de kernel a igual número de no ceros, no calidad. La exportación incluye `manifest.json` con formas, patrón, eje de agrupamiento, sparsity alcanzada, colas irregulares y N en inferencia frente a entrenamiento, además de un `verify.py` que solo requiere numpy para comprobar formas, coherencia máscara/peso, conformidad con el patrón y vectores golden.

## Capacidades

- Mejora y denoising de voz en streaming, trama a trama a 16 kHz (dataset VoiceBank-DEMAND-16k).
- Inferencia en batch 1 con latencia de trama de 16 ms, apta para pipelines de audio en tiempo real.
- Exportación a ONNX FP32 e int8 estático con la máscara de sparsity preservada bit a bit en el grafo int8.
- Exportación numpy con ceros explícitos, máscaras uint8 y vectores de referencia para validación numérica de kernels.
- Conformidad verificable con patrones 2:4, 4:8, 1:4, bloques 1×4 al 80 % y no estructurada al 80 %.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de señal de audio, no un modelo de lenguaje.

## Casos de uso

- Investigación en kernels sparse-dense MatMul: los checkpoints sirven como banco de pruebas reproducible para medir si un kernel aprovecha la sparsity 2:4 o 1×4 en batch 1, comparando contra el control denso con la misma receta de entrenamiento.
- Generación de código para operadores dispersos: los ficheros `weights.npz` con máscaras y vectores golden permiten validar implementaciones de matmul disperso sin ambigüedad numérica, usando `ref_y = W @ ref_x + bias` como oráculo.
- Verificación de cuantización en producción: el script `verify_int8_sparsity.py` comprueba que la máscara sobrevive a la cuantización int8 bit a bit, útil en pipelines de despliegue que exigen conformidad con el patrón tras PTQ.
- Denoising de voz en dispositivos con presupuesto de cómputo ajustado: el grafo ONNX int8 con RTF de ~0,12 es desplegable en onnxruntime para limpieza de audio en tiempo real en CPU.
- Estudio de la relación sparsity-calidad: las seis variantes permiten cuantificar el coste real de cada patrón con fine-tuning, frente a la poda por magnitud sin reentrenamiento (que cuesta 0,378 PESQ en 2:4 y 0,656 en 1×4 al 80 %).
- Evaluación de compresores de modelos: el hallazgo de que el fichero int8 ocupa 2,78 MiB independientemente del patrón sirve para documentar que onnxruntime no elimina ceros, y como caso de estudio para herramientas de empaquetado que sí lo hagan.
- Integración en pipelines de audio con requisitos de licencia permisiva: la licencia MIT permite uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

PESQ sobre las 824 utterances completas del test de VoiceBank-DEMAND, fine-tuning idéntico (lr 3e-4, 120 épocas) desde la misma línea base densa:

| Directorio | Patron | Sparsity | PESQ FP32 | PESQ int8 | Delta (int8-FP32) | RTF int8 |
|---|---|---:|---:|---:|---:|---:|
| `dense` | denso (control) | 0 % | 2,777 | 2,783 | +0,006 | 0,121 |
| `2_4` | 2:4 | 50,0 % | 2,779 | 2,781 | +0,002 | 0,125 |
| `4_8` | 4:8 | 50,0 % | 2,779 | 2,790 | +0,011 | 0,122 |
| `1_4` | 1:4 | 75,0 % | 2,781 | 2,784 | +0,003 | 0,123 |
| `1x4_80` | bloques 1×4 | 80,0 % | 2,770 | 2,779 | +0,009 | 0,124 |
| `unstructured_80` | no estructurada | 80,0 % | 2,776 | 2,774 | −0,002 | 0,121 |

Observaciones del autor: la sparsity no dificulta la cuantización (todos los delta están dentro de la banda de ruido de ±0,01 y cinco de seis son positivos); la máscara sobrevive a int8 bit a bit, con sparsity ligeramente por encima del objetivo en las variantes N:M (0,5016 / 0,5011 / 0,7510) y soporte de bloque de 0,2000 en `1x4_80`. La sparsity no aporta velocidad: el RTF int8 es 0,121–0,125 en todos los brazos y el fichero int8 ocupa 2,78 MiB siempre. La dispersión entre las seis variantes (0,012 PESQ) es estadísticamente indistinguible de la variación run-to-run (~0,010 sd). Como referencia, la línea base publicada de 200 épocas alcanza 2,845; todas las variantes de esta ficha quedan ~0,07 por debajo por ser fine-tunes acortados con discriminador reinicializado, penalización común a todos los brazos.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras concretas; el repo ocupa 0,3 GB y el grafo int8 pesa 2,78 MiB, lo que indica una huella muy reducida apta para CPU.
- GPU recomendadas: no disponible; el modelo está orientado a inferencia en batch 1 con RTF ~0,12, por lo que no requiere GPU de datacenter.
- Cabe en GPU consumer: sí, por tamaño (repo de 0,3 GB); no se especifican modelos concretos de tarjeta.
- Opciones de despliegue: onnxruntime (grafos FP32 e int8), PyTorch (checkpoint `g_best` + `config.json`), numpy para validación de kernels.
- Latencia y throughput: RTF int8 de 0,121–0,125 según variante; latencia por trama de 16 ms en streaming. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PESQ (VoiceBank-DEMAND) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSNet2 sparse-rowfusion (este) | no disponible | no aplica (trama 16 ms) | 2,770–2,781 (120 epocas); 2,845 en baseline de 200 epocas | MIT | Hugging Face + GitHub |
| NSNet2 baseline de 200 epocas (claroche1/sparse-nsnet2-checkpoints) | no disponible | no aplica | 2,845 | no disponible en la informacion | Hugging Face |
| NSNet2 denso (control de esta ficha) | no disponible | no aplica | 2,777 | MIT | Incluido en el repo |
| Poda por magnitud sin fine-tuning (2:4 / 1×4 al 80 %) | no disponible | no aplica | 2,845 − 0,378 / 2,845 − 0,656 | no aplica | Referencia del autor |

No se dispone de comparativas con otros modelos de mejora de voz (por ejemplo, Demucs, FRCRN o DeepFilterNet) en la información proporcionada.

## Limitaciones y advertencias

- La sparsity no reduce la latencia en el despliegue actual: onnxruntime almacena los ceros explícitamente y multiplica por ellos, por lo que el RTF y el tamaño del fichero int8 son idénticos en denso y en 80 % disperso.
- Todos los brazos quedan ~0,07 PESQ por debajo de la línea base publicada de 200 épocas, por ser fine-tunes acortados con discriminador reinicializado; las curvas seguían subiendo en la época 120.
- No debe leerse un orden en la tabla de resultados: la variante 1:4 encabezando con 75 % de sparsity es artefacto de la validación, no un resultado.
- La poda por magnitud sin fine-tuning es un guía pesimista del coste real del patrón (0,378 y 0,656 PESQ de pérdida frente a ~0 en fine-tuning).
- Modelo específico de voz a 16 kHz sobre VoiceBank-DEMAND; no hay datos sobre generalización a otros dominios de ruido, otros idiomas o frecuencias de muestreo distintas.
- No hay información sobre sesgos demográficos o de acento en los datos de entrenamiento.
- Riesgo de alucinación no aplica en el sentido de modelos generativos de texto, pero sí existe riesgo de artefactos de audio y de sobre-supresión en condiciones fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el dataset VoiceBank-DEMAND tiene sus propias condiciones que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/claroche1/nsnet2-sparse-rowfusion
- Repositorio de código, receta de entrenamiento y herramientas de exportación: https://github.com/LarocheC/eco8-neaixt (rama `sparse-masks-rowfusion`, ver `SPARSE_MATMUL_COLLAB.md`)
- Checkpoints NSNet2 baseline de 200 épocas: https://huggingface.co/claroche1/sparse-nsnet2-checkpoints
- Dataset: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
