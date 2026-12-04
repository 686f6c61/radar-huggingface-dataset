# diffbot/Inkling-2-Mini-DFlash2-t5a-DGX-Spark

## Resumen

Inkling-2-Mini-DFlash2-t5a-DGX-Spark es una receta de despliegue publicada por Diffbot para ejecutar el modelo base thinkingmachines/Inkling-2-Mini en una única NVIDIA DGX Spark (GB10, 128 GB de memoria unificada). No se trata de un modelo nuevo entrenado desde cero, sino de un paquete que combina los pesos originales sin modificar con un modelo borrador (draft model) propio denominado t5a, basado en la técnica DFlash2 de decodificación especulativa, y con parches de kernel para SGLang. El objetivo declarado es acelerar cargas de trabajo de codificación agéntica y prompts de código largos sobre hardware de escritorio de gama alta.

El repositorio ocupa 1,5 GB e incluye únicamente el drafter t5a y la receta de servicio, no los pesos completos del modelo base, que deben descargarse por separado. La licencia es Apache 2.0. Según la model card, la receta logra una mejora de 1,80x en tiempo de pared frente a SGLang estándar y de 2,20x frente a vLLM estándar en una replay de 96 peticiones de codificación agéntica multi-turno con un solo usuario, manteniendo una divergencia KL de 0,00639 nats respecto a la implementación de referencia.

La relevancia actual reside en que demuestra que es posible servir un modelo con expertos cuantizados en NVFP4/MXFP8 sobre una única máquina GB10 con ganancias sustanciales de rendimiento, sin sacrificar calidad de forma apreciable. La información disponible sobre el modelo base (arquitectura, número de parámetros, contexto nativo) es muy limitada en esta ficha, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base; la receta usa decodificación especulativa con drafter DFlash2 (t5a) sobre SGLang |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (configuración de servicio reportada para la receta vLLM de referencia); contexto evaluado hasta 35K tokens en prefill y 32K en decode |
| Tipos de cuantizacion | Expertos en NVFP4 / MXFP8 (checkpoint original); no hay release en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (drafter t5a); pesos base en el repositorio de thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini pertenece a la familia Thinking Machines y se distribuye con expertos cuantizados en NVFP4 y MXFP8, sin versión en BF16. La implementación de referencia desquantiza dichos expertos y calcula con activaciones en BF16. La receta de Diffbot no modifica los pesos base: añade el drafter t5a, un modelo de decodificación especulativa DFlash2 afinado específicamente para codificación agéntica y código largo, y monta parches de kernel sobre la imagen estándar de SGLang fijada por digest.

El entrenamiento del drafter t5a se realizó mediante fine-tuning sobre el modelo base para la tarea de predicción de tokens en dominios de código y agentes, aunque la model card no detalla el volumen de datos, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica principal es la combinación de decodificación especulativa con kernels optimizados para GB10, que permite verificar cada token propuesto por el drafter contra el modelo objetivo, manteniendo la fidelidad de salida cerca de la referencia (97,43% de acuerdo top-1 frente al 97,54% de SGLang estándar y el 97,37% de vLLM estándar).

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Inkling-2-Mini.
- Codificación agéntica multi-turno: la receta está optimizada para sesiones con definiciones de herramientas y reutilización de caché de prefijo.
- Soporte de tool calling y function calling, implícito en las cargas de trabajo agénticas evaluadas (replay con definiciones de herramientas).
- Razonamiento multi-paso en bucles de agente, con presupuesto de salida por turno.
- Procesamiento de contexto largo: prefill eficiente hasta 35K tokens y decode estable a 32K.
- Decodificación especulativa con drafter t5a para acelerar la generación sin cambiar los pesos objetivo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking o visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de codificación en IDE con contexto largo: el modelo puede ingerir prompts de hasta 35K tokens (por ejemplo, varios archivos de un repositorio) y responder con explicaciones paso a paso, gracias a un prefill de 5.827 tokens/s en la receta, lo que reduce la latencia percibida al abrir un proyecto grande.
- Agente autónomo de resolución de incidencias: en un bucle de agente que alterna llamadas a herramientas y turnos de razonamiento, la receta completa una replay de 96 peticiones en 529,3 s con un usuario (frente a 952,5 s de SGLang estándar), lo que la hace adecuada para pipelines de CI/CD que necesitan retroalimentación rápida.
- Revisión de código automatizada en producción: con decodificación de 81,2 tokens/s por stream a un usuario y 30,1 tokens/s a cuatro usuarios, puede sostener revisiones concurrentes de pull requests sin degradar excesivamente el throughput.
- Servicio multi-usuario en una sola máquina: con 128 GB de memoria unificada en DGX Spark, la receta soporta cuatro sesiones simultáneas con un tiempo hasta el primer token de 2,69 s de mediana, adecuado para equipos pequeños de desarrollo.
- Generación de documentación técnica a partir de código: el prefill de 3.391 tokens/s en prompts de 2K y la decodificación de 101 tokens/s a 2K permiten resumir y documentar módulos de forma interactiva.
- Evaluación de calidad de modelos en producción: la receta incluye una metodología reproducible de comparación de divergencia KL y acuerdo top-1, útil para equipos que necesitan validar que un cambio de motor o de kernel no degrada la salida.
- Prototipado de agentes de código en hardware de escritorio: al ejecutarse en una DGX Spark con SGLang, permite desarrollar y probar agentes sin depender de clústeres de GPU en la nube.

## Benchmarks y rendimiento

Calidad frente a la implementación de referencia (transformers, BF16):

| Métrica | vLLM estándar | SGLang estándar | Esta receta |
|---|---:|---:|---:|
| Divergencia KL a la referencia (nats, menor es mejor) | 0,00600 | 0,00626 | 0,00639 |
| Acuerdo top-1 con la referencia | 97,37% | 97,54% | 97,43% |

Velocidad en replay de codificación agéntica (eval1, 96 peticiones):

| Métrica | vLLM estándar | SGLang estándar | Esta receta | vs vLLM | vs SGLang |
|---|---:|---:|---:|---:|---:|
| Tiempo de pared, 1 usuario (s) | 1161,8 | 952,5 | 529,3 | 2,20x | 1,80x |
| Tiempo de pared, 4 usuarios (s) | 963,3 | 804,7 | 451,3 | 2,13x | 1,78x |
| Decode por stream, mediana, 1 usuario (tokens/s) | 54,7 | 59,1 | 81,2 | 1,49x | 1,37x |
| Decode por stream, mediana, 4 usuarios (tokens/s) | 14,3 | 21,3 | 30,1 | 2,10x | 1,41x |
| Tiempo hasta el primer token, mediana, 1 usuario (s) | 2,36 | 1,95 | 1,30 | 1,82x | 1,51x |
| Tiempo hasta el primer token, mediana, 4 usuarios (s) | 4,13 | 2,91 | 2,69 | 1,53x | 1,08x |
| Tokens de salida de la replay, 1 usuario / 4 usuarios | 17.536 / 17.144 | 16.537 / 16.656 | 16.816 / 17.794 | | |

Contexto largo (tokens/s):

| Métrica | vLLM estándar | SGLang estándar | Esta receta | vs vLLM | vs SGLang |
|---|---:|---:|---:|---:|---:|
| Prefill fresco, prompt de 2K | 862 | 2128 | 3391 | 3,93x | 1,59x |
| Prefill fresco, prompt de 35K | 2381 | 3205 | 5827 | 2,45x | 1,82x |
| Decode, 1 stream, contexto 2K | 57,3 | 54,4 | 101,0 | 1,76x | 1,86x |
| Decode, 1 stream, contexto 32K (mediana) | 53,8 | 53,4 | 70,9 | 1,32x | 1,33x |
| Decode, 4 streams a 16K cada uno, agregado | 113,7 | 109,4 | 164,3 | 1,45x | 1,50x |

Las mediciones se realizaron el 2026-12-02 en una única DGX Spark, con 18 arranques de servidor (dos por motor y carga) en orden intercalado. Las peticiones son greedy (temperatura 0) con el presupuesto de salida del turno original. Las cifras de tiempo hasta el primer token mezclan generación y primer token en llamadas a herramientas que llegan en un solo bloque, por lo que son indicativas.

## Requisitos de hardware

- GPU: una única NVIDIA DGX Spark con GB10 y 128 GB de memoria unificada. La receta está específicamente ajustada a esta plataforma.
- VRAM estimada: no disponible de forma desagregada; el modelo base con expertos en NVFP4/MXFP8 y el drafter t5a deben caber en los 128 GB unificados junto con el sistema anfitrión.
- GPU de consumo: no se documenta soporte para RTX 4090 u otras GPU de consumo; la receta depende de kernels parcheados para GB10.
- Despliegue: SGLang con la imagen estándar fijada por digest y los parches de kernel montados en el arranque; vLLM se usa solo como referencia comparativa.
- Latencia y throughput: prefill de 5.827 tokens/s a 35K, decode de 70,9 tokens/s a 32K en un stream, y 164,3 tokens/s agregados con 4 streams a 16K.
- Memoria: la receta de vLLM de referencia usa `--gpu-memory-utilization 0.55` porque el valor por defecto de 0,9 no puede convivir con el sistema anfitrión en una Spark.

## Comparativa con modelos similares

| Aspecto | Esta receta (Inkling-2-Mini + t5a) | SGLang estándar con Inkling-2-Mini | vLLM estándar con Inkling-2-Mini |
|---|---|---|---|
| Modelo base | thinkingmachines/Inkling-2-Mini | thinkingmachines/Inkling-2-Mini | thinkingmachines/Inkling-2-Mini |
| Decodificación especulativa | Drafter DFlash2 t5a afinado para código agéntico | No documentada en la comparación | Drafter DSpark con 7 tokens de borrador |
| Contexto | 262.144 tokens (configuración reportada) | No disponible | 262.144 tokens |
| Calidad (KL a referencia) | 0,00639 nats | 0,00626 nats | 0,00600 nats |
| Tiempo de pared, 1 usuario | 529,3 s | 952,5 s | 1161,8 s |
| Licencia | Apache 2.0 | Apache 2.0 (modelo base) | Apache 2.0 (modelo base) |
| Disponibilidad | Hugging Face (diffbot) | Imagen lmsysorg/sglang | Imagen vllm/vllm-openai |

La comparación con modelos de otros autores de la misma categoría (mismo tamaño o misma tarea) no está disponible en la información proporcionada, ya que la model card solo compara variantes de servicio del mismo modelo base.

## Limitaciones y advertencias

- Los pesos del modelo base no están incluidos en este repositorio; es necesario descargarlos por separado desde thinkingmachines/Inkling-2-Mini.
- Las salidas no son bit-idénticas a las de SGLang estándar: los kernels y los lotes de verificación difieren en detalle de coma flotante, por lo que el texto greedy puede divergir entre motores.
- La receta está ajustada exclusivamente a DGX Spark (GB10); no se documenta su funcionamiento en otras GPU.
- No hay release en BF16 del modelo base, lo que limita la reproducibilidad exacta en otras plataformas.
- Las métricas de tiempo hasta el primer token mezclan generación y primer token en llamadas a herramientas monolíticas, por lo que deben interpretarse como indicativas.
- Los ratios de velocidad no están normalizados por longitud de salida: los motores emiten distinto número de tokens en la replay.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base por separado.
- El rendimiento medido corresponde a una única sesión de medición (2026-12-02) y puede variar con la versión de los kernels o de SGLang.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diffbot/Inkling-2-Mini-DFlash2-t5a-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia de implementación: thinkingmachines/Inkling-2-Mini @1fb4134b (transformers)
- Imagen SGLang: lmsysorg/sglang (digest fijado en la receta)
- Imagen vLLM: vllm/vllm-openai (digest c2dc759f)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
