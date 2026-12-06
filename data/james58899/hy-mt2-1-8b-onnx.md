# james58899/Hy-MT2-1.8B-ONNX

## Resumen

Hy-MT2-1.8B-ONNX es una conversión al formato ONNX del modelo de traducción automática Hy-MT2-1.8B, desarrollado originalmente por Tencent. Esta versión, publicada por el usuario james58899, empaqueta dos variantes de pesos (fp16 y q4f16) listas para ser ejecutadas con ONNX Runtime, lo que facilita el despliegue en entornos web y de borde sin necesidad de depender de frameworks de Python pesados. El modelo base emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de 1.800 millones de parámetros especializado en traducción.

La relevancia de esta ficha radica en que ofrece una vía de despliegue pragmática para un modelo de traducción de tamaño medio: el formato ONNX con soporte de WebGPU permite ejecutar la inferencia directamente en el navegador o en dispositivos con recursos limitados, algo que las distribuciones habituales en safetensors o GGUF no cubren con la misma comodidad. La licencia Apache 2.0 del modelo base se mantiene en esta conversión.

No obstante, el propio autor advierte de que los scripts de conversión fueron generados por Claude y que la conversión se ejecutó con ellos, por lo que recomienda verificar su corrección antes de usarla en producción. Esta ficha se limita a describir lo que la model card y los metadatos de Hugging Face declaran; cualquier dato no presente en esa información se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, según tag del modelo base) |
| Parametros totales | 1.800 millones (1.8B, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (bf16 convertido a fp16) y q4f16 (int4 simétrico, grupo 128, como MatMulNBits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (embed_tokens y decoder_model_merged, con KV cache en GroupQueryAttention) |

## Arquitectura y entrenamiento

El modelo base Hy-MT2-1.8B emplea la arquitectura identificada en los tags como `hunyuan_v1_dense`, es decir, un transformer denso de 1.800 millones de parámetros orientado a traducción automática. Esta conversión ONNX preserva la estructura del modelo original: un módulo de embeddings (`embed_tokens`) y un decodificador con caché KV implementada mediante el operador `GroupQueryAttention` de ONNX Runtime. Las activaciones y la caché KV se almacenan en fp16, y el `lm_head` está atado a los embeddings, leyendo su archivo de datos externo.

La variante `q4f16` parte del checkpoint cuantizado Intel/Hy-MT2-1.8B-int4-AutoRound, cuyo grid int4 simétrico con grupo 128 se representa como `MatMulNBits`. Cada grupo de 128 se escribe como cuatro bloques de 32 que comparten su escala, que es el tamaño de bloque que requiere la ruta rápida de prefill de WebGPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. El autor señala que en WebGPU el operador `MatMul` de ONNX Runtime acumula fp16 en fp16, por lo que la variante `fp16` en WebGPU es algo menos exacta que en CPU.

## Capacidades

- Traducción automática: el pipeline declarado es `translation`, por lo que la función principal del modelo es traducir texto entre idiomas.
- Generación de texto condicionada a la tarea de traducción, con plantilla de chat incluida en el repositorio.
- Ejecución mediante ONNX Runtime, con soporte de CPU y de WebGPU (con las matizaciones de precisión indicadas).
- Dos variantes de precisión: fp16 para mayor fidelidad y q4f16 para menor huella de memoria.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento en la información disponible.
- Capacidades multilingües: no disponibles en detalle; los idiomas concretos no se especifican en la model card.

## Casos de uso

- Traducción en el navegador: gracias al formato ONNX y a la ruta WebGPU, el modelo puede ejecutarse del lado del cliente para traducir texto sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones que manejan contenido sensible.
- Traducción en dispositivos de borde: la variante q4f16 reduce la huella de memoria y permite desplegar el modelo en equipos con recursos limitados, como mini-PC o dispositivos embebidos con ONNX Runtime.
- Servicio de traducción de bajo coste: al ser un modelo de 1.8B parámetros, puede servirse en una sola GPU de gama media o incluso en CPU para cargas moderadas, con menor coste operativo que modelos de mayor tamaño.
- Integración en pipelines de procesamiento documental: el modelo puede formar parte de un flujo que extraiga texto y lo traduzca por lotes, aprovechando la caché KV para secuencias largas dentro de los límites del contexto.
- Prototipado rápido de productos de traducción: la disponibilidad de pesos ONNX y scripts de conversión facilita experimentar con distintas precisiones y comparar calidad frente a velocidad antes de comprometerse con una arquitectura de despliegue.
- Traducción offline en aplicaciones de escritorio: al no requerir un servidor de inferencia basado en Python, el modelo puede empaquetarse en aplicaciones nativas que usen ONNX Runtime como dependencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 5,2 GB e incluye ambas variantes. La variante q4f16 reduce aproximadamente a la cuarta parte el peso de los pesos respecto a fp16, aunque el tamaño exacto por variante no se detalla.
- GPU recomendadas: no disponibles en la información proporcionada. La ruta WebGPU de ONNX Runtime sugiere compatibilidad con GPUs expuestas a través de navegador, pero no se enumeran modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño del modelo base (1.8B) es plausible en GPUs de consumo con suficiente memoria, pero la model card no lo verifica.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU), con los archivos `embed_tokens_{fp16,q4f16}.onnx` y `decoder_model_merged_{fp16,q4f16}.onnx`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El autor advierte explícitamente de que los scripts de conversión fueron escritos por Claude y que la conversión se ejecutó con ellos; recomienda verificar su corrección antes de usar el modelo y declina responsabilidad ("use it at your own risk").
- En WebGPU, la variante fp16 es algo menos exacta que en CPU debido a la acumulación fp16 en fp16 del operador `MatMul`.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la evaluación previa para casos de uso concretos.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de calidad de traducción en la model card.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del checkpoint original de Tencent.
- El repositorio tiene pocas descargas (99) y ningún "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/james58899/Hy-MT2-1.8B-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Checkpoint cuantizado de referencia: https://huggingface.co/Intel/Hy-MT2-1.8B-int4-AutoRound
