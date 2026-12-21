# By-Eureka/Qwen3.8-27B-eureka-sft-v1

## Resumen

Qwen3.8-27B-eureka-sft-v1 es un ajuste fino (SFT) del modelo base Qwen/Qwen3.8-27B, desarrollado por By-Eureka y publicado bajo licencia Apache 2.0. El modelo está especializado en demostración de teoremas en Lean 4: se entrenó directamente sobre el modelo base con ejemplos extraídos de soluciones verificadas del conjunto de datos Eureka, con el objetivo de completar términos de demostración y editar archivos Lean en entornos con Mathlib.

La arquitectura subyacente es la del modelo Qwen3.8-27B, un transformer multimodal de tipo image-text-to-text con torre de visión y pesos de predicción multi-token, que se conservan sin cambios en el checkpoint publicado. El repositorio contiene el checkpoint completo de 417 actualizaciones (111,1 GB), listo para cargarse con `transformers` sin adaptadores ni subcarpetas adicionales.

Su relevancia radica en que aplica SFT supervisado sobre un modelo grande para una tarea muy concreta y verificable (Lean 4), lo que permite evaluar directamente la calidad de las demostraciones generadas con el comprobador de Lean. Está pensado para completar huecos de demostración cuando se proporciona el contexto Lean circundante, no como un demostrador autónomo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y predicción multi-token |
| Parametros totales | No disponible (el recuento del alcance no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer multimodal con torre de visión y pesos de predicción multi-token que el autor indica que se mantienen sin cambios en el checkpoint. El ajuste fino se realizó mediante SFT supervisado con el framework Slime sobre backend Megatron, en ocho GPU GB200 con tensor parallelism 4 y data parallelism 2.

El conjunto de entrenamiento consta de 13.331 ejemplos extraídos de 1.734 familias de problemas del dataset Eureka. La distribución por tarea es la siguiente:

| Tarea | Ejemplos |
|---|---:|
| Demostrar una afirmación local | 3.924 |
| Demostrar una declaración | 4.131 |
| Proponer un lema o definición auxiliar | 3.563 |
| Producir ediciones de archivo | 1.713 |

Se entrenó durante una época con peso igual por ejemplo, tamaño de lote global de 32 y tasa de aprendizaje máxima de 2e-6. Los ejemplos provienen de soluciones finales verificadas, aunque el autor advierte que los pasos extraídos no fueron certificados de forma independiente.

## Capacidades

- Completar términos de demostración en Lean 4: dado el código fuente hasta el hueco, genera el término de demostración que falta.
- Demostrar declaraciones completas: si se proporciona el código hasta el `:=` final del teorema, genera el término de demostración.
- Proponer lemas o definiciones auxiliares como pasos intermedios.
- Producir ediciones de archivo Lean (1.713 ejemplos de entrenamiento de esta tarea).
- Compatible con el pipeline image-text-to-text del modelo base, aunque el uso previsto descrito es de completado de texto Lean.
- Uso con plantilla de chat del tokenizador y `enable_thinking=False` para completados directos.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso autónomo en la información disponible.

## Casos de uso

- Completado de demostraciones locales en Lean 4: el modelo recibe el código Lean hasta el hueco (por ejemplo, un `have` sin prueba) y devuelve el término de demostración; es adecuado porque el entrenamiento se centró específicamente en esta tarea (3.924 ejemplos).
- Asistencia en formalización de matemáticas: un investigador escribe la declaración del teorema y el modelo genera el término de demostración a partir del `:=`, útil para acelerar la formalización de resultados en Mathlib.
- Generación de lemas auxiliares: dado un objetivo de demostración, el modelo propone lemas o definiciones intermedias (3.563 ejemplos de entrenamiento), útil para descomponer demostraciones complejas.
- Edición automática de archivos Lean: el modelo puede producir ediciones de archivo (1.713 ejemplos), aplicable a pipelines que insertan o corrigen demostraciones en repositorios de código formal.
- Evaluación de pipelines de SFT para razonamiento formal: el checkpoint sirve como referencia para comparar estrategias de ajuste fino en tareas verificables con Lean.
- Integración en entornos de desarrollo asistido: combinado con el comprobador de Lean, puede formar parte de un bucle de sugerencia-verificación donde el desarrollador revisa y valida cada término generado.
- Investigación en demostración automática de teoremas: como punto de partida para estudiar el efecto del SFT sobre un modelo multimodal grande en una tarea de razonamiento formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 111,1 GB, pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible. El entrenamiento se realizó en ocho GPU GB200 con tensor parallelism 4 y data parallelism 2, lo que da una idea del orden de magnitud del hardware usado para el ajuste, no necesariamente para inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se carga con `transformers` (librería declarada) y está marcado como `endpoints_compatible`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de demostración de teoremas en Lean 4.

## Limitaciones y advertencias

- Los ejemplos de entrenamiento se extrajeron de soluciones finales verificadas, pero los pasos extraídos no fueron certificados de forma independiente.
- El completado local asume que se proporciona el contexto circundante; sin él, el modelo no tiene información suficiente para completar correctamente.
- El éxito en completado local no establece capacidad de demostración autónoma de teoremas.
- Las demostraciones generadas deben comprobarse siempre con Lean antes de darlas por válidas.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación más allá de la necesidad de verificación con el comprobador.
- No se documentan limitaciones de contexto o de idioma en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que conviene revisar.
- El número de descargas (54) y likes (0) es bajo, lo que sugiere poca validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/By-Eureka/Qwen3.8-27B-eureka-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset Eureka: https://huggingface.co/datasets/By-Eureka/eureka-rolloutsamples
