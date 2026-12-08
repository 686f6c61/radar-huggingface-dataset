# james58899/Hy-MT2-30B-A3B-ONNX

## Resumen

Hy-MT2 30B-A3B ONNX es una conversión al formato ONNX del modelo de traducción Hy-MT2 30B-A3B de Tencent, publicada por el usuario james58899. Parte de la cuantización int4 AutoRound de Intel y conserva los pesos en su rejilla int4 original, empaquetados como `MatMulNBits` y `QMoE` para su ejecución con onnxruntime. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 30 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, especializado en traducción automática.

La relevancia de esta ficha radica en que ofrece una ruta de despliegue en ONNX con cuantización de 4 bits, lo que reduce el peso del repositorio a 31,6 GB y permite ejecutar un modelo MoE de traducción de gran tamaño en entornos con onnxruntime, incluida la ruta rápida de prefill para WebGPU. La conversión fue realizada con scripts generados por Claude, según advierte el propio autor, y no incluye garantías de validación, por lo que debe auditarse antes de su uso en producción.

El modelo está pensado para pipelines de traducción multilingüe y conserva la licencia Apache 2.0 del modelo original. No se dispone de información sobre los idiomas concretos soportados ni sobre resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 30B (30 mil millones) |
| Parametros activos | 3B (aproximadamente, top-8 expertos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (AutoRound, simetrica, grupo 128); activaciones y KV cache en fp16; router en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`MatMulNBits`, `QMoE`), tokenizer y config incluidos |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 30B parámetros totales y unos 3B activos por token. En la conversión ONNX, los expertos se implementan con el operador `QMoE` de `com.microsoft`: se seleccionan los top-8 expertos por sigmoid más un sesgo de experto, se mezclan con la sigmoid normalizada (`router_weights`) y el factor de escala del router se pliega en la proyección down. El decoder incluye caché KV mediante `GroupQueryAttention`, con activaciones y caché en fp16 y router en fp32. La embedding, el `lm_head` y el router permanecen sin cuantizar.

Los pesos se conservan en la rejilla int4 simétrica con grupo 128 de la cuantización AutoRound de Intel. En `MatMulNBits`, cada grupo de 128 se escribe como cuatro bloques de 32 que comparten su escala, que es el tamaño de bloque que requiere la ruta rápida de prefill para WebGPU; `QMoE` mantiene bloque 128. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Traducción automática: es la tarea principal declarada en el pipeline (`translation`).
- Generación de texto condicionada a la tarea de traducción.
- Ejecución con onnxruntime, con soporte de caché KV para generación autorregresiva.
- Ruta rápida de prefill para WebGPU gracias al empaquetado de bloques de 32 en `MatMulNBits`.
- Capacidades multilingües: no se detallan los idiomas concretos en la información disponible.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Traducción por lotes de documentación técnica: el modelo puede procesar textos largos en pipelines offline con onnxruntime, aprovechando la cuantización int4 para reducir requisitos de memoria frente al checkpoint original en fp16.
- Servicio de traducción en el navegador o en el cliente: la ruta rápida de prefill para WebGPU permite desplegar la inferencia en entornos web con aceleración gráfica, adecuada para aplicaciones que requieren privacidad de datos.
- Traducción integrada en herramientas de edición: al ejecutarse con onnxruntime, puede incrustarse en aplicaciones de escritorio o plugins que ya usan el ecosistema ONNX sin depender de frameworks de Python pesados.
- Localización de contenido multilingüe: el modelo base está especializado en traducción, por lo que encaja en pipelines de localización de webs, aplicaciones y material de marketing.
- Investigación en eficiencia de inferencia: la combinación de MoE con 3B activos y cuantización int4 lo convierte en un banco de pruebas para estudiar latencia y throughput en onnxruntime y WebGPU.
- Evaluación de conversiones ONNX: útil para equipos que necesitan comparar el rendimiento de un modelo MoE de traducción en ONNX frente a otros runtimes, siempre tras validar la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 31,6 GB; con activaciones y caché KV en fp16, se recomienda al menos 32-40 GB de memoria para inferencia cómoda, aunque el tamaño exacto depende de la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegues de servidor; en consumer, RTX 4090 (24 GB) puede ser insuficiente para el modelo completo y requeriría particionado u offloading.
- Cabe en consumer GPU: no de forma holgada; solo con técnicas de offloading o reduciendo el contexto.
- Opciones de despliegue: onnxruntime (CPU, CUDA, WebGPU), con soporte de `MatMulNBits` y `QMoE`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT2 30B-A3B ONNX (este) | 30B totales, 3B activos | no disponible | Apache 2.0 | ONNX int4 | Hugging Face |
| tencent/Hy-MT2-30B-A3B | 30B totales, 3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Intel/Hy-MT2-30B-A3B-int4-AutoRound | 30B totales, 3B activos | no disponible | Apache 2.0 (hereda) | safetensors int4 | Hugging Face |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- La conversión fue realizada con scripts generados por Claude y el autor advierte explícitamente que debe verificarse antes de su uso; no hay garantía de validación.
- Riesgo de alucinación y errores de traducción inherentes al modelo base, no evaluados en esta conversión.
- No se detallan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues multilingües.
- La cuantización int4 puede degradar la calidad de traducción frente al checkpoint original en fp16; no se aportan métricas comparativas.
- El uso comercial está permitido por la licencia Apache 2.0, pero la cuantización de Intel pide seguir la licencia del modelo original.
- El tamaño del repositorio (31,6 GB) limita su despliegue en hardware de consumo.
- No se han publicado benchmarks ni evaluaciones de calidad en la información disponible.

## Enlaces

- [james58899/Hy-MT2-30B-A3B-ONNX en Hugging Face](https://huggingface.co/james58899/Hy-MT2-30B-A3B-ONNX)
- [tencent/Hy-MT2-30B-A3B (modelo base)](https://huggingface.co/tencent/Hy-MT2-30B-A3B)
- [Intel/Hy-MT2-30B-A3B-int4-AutoRound (cuantización de origen)](https://huggingface.co/Intel/Hy-MT2-30B-A3B-int4-AutoRound)
- [Licencia Apache 2.0](https://huggingface.co/tencent/Hy-MT2-30B-A3B)
