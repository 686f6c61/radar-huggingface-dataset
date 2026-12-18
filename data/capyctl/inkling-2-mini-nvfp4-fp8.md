# capyctl/Inkling-2-Mini-NVFP4-FP8

## Resumen

Inkling-2-Mini-NVFP4-FP8 es una derivación cuantizada de forma selectiva del modelo Thinking Machines' Inkling 2 Mini, publicada por el usuario capyctl sobre el repositorio base `thinkingmachines/Inkling-2-Mini`. Se trata de un checkpoint multimodal de tipo image-text-to-text que conserva los expertos nativos en NVFP4/MXFP8, la cabeza de salida en BF16, el borrador DSpark y el tokenizador sin modificaciones, y aplica FP8 E4M3 únicamente a 144 proyecciones de atención repartidas en sus 24 capas físicas.

La motivación técnica es reducir el tráfico denso de pesos en un modelo con núcleo "loopeado": 24 capas físicas pero 48 visitas de ejecución, ya que las 12 capas centrales se recorren tres veces. Al cuantizar solo las proyecciones de atención repetidas, se logra un ahorro lógico estimado de 1.286.086.656 bytes por token de salida en decodificación batch-one, sin tocar los expertos de bajo bit ni la cabeza compartida con DSpark.

El checkpoint está pensado para servirse con SGLang (con un parche de cargador suministrado) y se ha medido en hardware GB10. Su relevancia actual radica en que demuestra una estrategia de cuantización quirúrgica sobre modelos híbridos MoE con bucles de capas, manteniendo la fidelidad de los tensores no objetivo y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con núcleo loopeado (24 capas físicas, 48 visitas de ejecución; las 12 capas centrales se visitan tres veces) y mezcla de expertos (MoE) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y la model card no lo declara) |
| Parametros activos | No disponible (se menciona top-8/128 expertos en el desglose de bytes lógicos, sin cifra de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens por defecto en el modelo (límite no medido; recuperación verificada hasta 220k y decodificación hasta 110k) |
| Tipos de cuantizacion | NVFP4 y MXFP8 en expertos (capas 0-19 y 20-23 respectivamente), FP8 E4M3FN en 144 proyecciones de atención con escalas FP32 por canal de salida, BF16 en cabeza de salida y resto de tensores no objetivo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard principal de 18.882.995.072 bytes; índice con 1.388 tensores y 18.882.827.424 bytes de payload) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura híbrida con un núcleo loopeado: 24 capas físicas que se ejecutan como 48 visitas, porque las 12 capas centrales se recorren tres veces. Comparte pesos almacenados entre visitas, pero eso no elimina las lecturas repetidas de pesos, que es precisamente el cuello de botella que esta cuantización selectiva ataca. El modelo combina expertos MoE de bajo bit (NVFP4 en las capas 0-19 y MXFP8 en las 20-23) con mecanismos adicionales como routers, controladores de bucle, sinks, convoluciones, base de logits relativos y normas, todos ellos preservados sin cambios.

La conversión aplicada en este checkpoint afecta exactamente a 144 matrices E4M3FN correspondientes a las proyecciones `wq_du`, `wk_dv`, `wv_dv`, `wr_du`, `gate_attn` y `wo_ud` en las 24 capas de atención, con 144 nuevas escalas FP32 de dequantización de forma `[output_channels, 1]`. El conversor usa escalado por máximo absoluto por fila y redondeo al más cercano en E4M3, sin calibración de activaciones ni búsqueda de objetivo de calidad. El motor utiliza el método linear FP8 de compressed-tensors con activaciones FP8 dinámicas por token y salidas BF16 hacia los kernels de atención y bucle sin modificar; una pequeña proyección de sink se separa en su propia linear BF16. Los 1.100 tensores no objetivo se copiaron y verificaron contra los hashes del modelo fuente, y el borrador `mtp.safetensors` y el tokenizador permanecen idénticos byte a byte. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional y multimodal image-text-to-text (pipeline declarado).
- Razonamiento con modo de esfuerzo configurable (por defecto high effort 0.9 en las mediciones).
- Generación de código: HumanEval medido en 149/164 en este checkpoint.
- Razonamiento matemático: GSM8K medido en 240/250.
- Uso de herramientas (tool calling): 28/30 en las pruebas de tools.
- Decodificación especulativa mediante el borrador DSpark incluido (gamma 7 / block 8 en la configuración medida).
- Capacidad de contexto largo: ventana por defecto de 1.048.576 tokens, con recuperación verificada hasta 220k y decodificación estable hasta 110k.
- Capacidades multilingües: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana por defecto de 1.048.576 tokens, aunque en producción conviene limitar el contexto a rangos verificados (hasta 220k para recuperación).
- Generación de código en producción: con HumanEval de 149/164 y soporte de tool calling (28/30), puede integrarse en pipelines de asistencia de código o revisión automatizada con llamadas a herramientas.
- Razonamiento matemático asistido: con GSM8K de 240/250, es adecuado para resolución de problemas aritméticos y tutoría matemática en entornos con verificación posterior.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extracción de información y resúmenes.
- Agentes multi-paso con decodificación especulativa: el borrador DSpark incluido (gamma 7 / block 8) permite acelerar generaciones largas en flujos agénticos donde la latencia de decodificación es crítica.
- Despliegue en hardware de borde o estación de trabajo GB10: el ahorro de 1.286.086.656 bytes por token de salida en decodificación batch-one reduce el tráfico de pesos en un entorno con ancho de banda limitado como GB10, lo que lo hace apto para inferencia local de un modelo multimodal grande.
- Servicio de alto rendimiento con SGLang: con el parche de cargador y la configuración medida, alcanza 134,13 tokens/s agregados con 8 streams en prompts cortos y 32,72 tokens/s de decodificación a 110k de contexto.

## Benchmarks y rendimiento

Mediciones realizadas en GB10 con SGLang PR #51926 (commit `92e894ef904bfdb5c0cf2f2a541cbd4eec023573`) más el parche de cargador, DSpark gamma 7 / block 8, KV en BF16, memory share 0.80, MAX_JOBS=2, high effort 0.9, temperatura cero, EOS normal, prompts fijos de chat/código, un warm-up y tres rondas medidas. Los tokens cortos son tokens de finalización nativos agregados por ronda de wall span (incluye un stream); la decodificación larga excluye TTFT; ambas con límite de 512 tokens de salida total incluyendo razonamiento.

| Configuración | Tokens/s cortos, 1 / 2 / 4 / 8 streams | Decode tokens/s, 8k / 32k / 64k / 110k | GSM8K | Tools | HumanEval |
|---|---|---|---:|---:|---:|
| Este checkpoint, SGLang DSpark parcheado | 47,31 / 66,59 / 89,06 / 134,13 | 42,67 / 40,57 / 40,99 / 32,72 | 240/250 | 28/30 | 149/164 |
| Pesos originales, SGLang DSpark | 46,42 / 62,35 / 83,42 / 128,53 | 38,21 / 36,45 / 34,89 / 33,12 | 49/50 (solo screen) | 30/30 (solo screen) | 151/164 |
| Receta comunitaria estándar (`tv-std`) | 48,58 / 62,51 / 84,34 / 129,86 | 41,42 / 40,79 / … (truncado en la información disponible) | No disponible | No disponible | No disponible |

Las cifras de GSM8K y Tools del checkpoint original son de un screen reducido (49/50 y 30/30) y no directamente comparables con el conjunto completo medido en este checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el shard principal ocupa 18.882.995.072 bytes y el repo completo 19,5 GB, por lo que la inferencia requiere al menos ese espacio de pesos más KV y activaciones.
- GPU recomendadas: GB10 (única plataforma con mediciones publicadas); no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible (no se documenta prueba en GPUs consumer).
- Opciones de despliegue: SGLang nativo (PR #51926) con el parche de cargador suministrado; el checkpoint usa la librería `sglang` y el método linear FP8 de compressed-tensors. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: en GB10, 47,31 tokens/s agregados con 1 stream y 134,13 con 8 streams en prompts cortos; decodificación de 42,67 tokens/s a 8k de contexto y 32,72 tokens/s a 110k. No se publica latencia TTFT.
- Memoria: memory share 0.80 configurado en las mediciones; KV en BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-NVFP4-FP8 (este) | No disponible | 1.048.576 por defecto (verificado hasta 220k) | GSM8K 240/250, Tools 28/30, HumanEval 149/164; 134,13 tok/s a 8 streams | Apache 2.0 | Hugging Face, 282 descargas |
| Inkling-2-Mini (original, SGLang DSpark) | No disponible | No disponible | GSM8K 49/50 (screen), Tools 30/30 (screen), HumanEval 151/164; 128,53 tok/s a 8 streams | No disponible en la información | Modelo base en `thinkingmachines/Inkling-2-Mini` |
| Receta comunitaria `tv-std` (vLLM, pesos originales) | No disponible | 262.144 | 129,86 tok/s a 8 streams; resto truncado | No disponible en la información | Repositorio comunitario `tonyd2wild/Inkling-2-Mini-NVFP4-DGX-Spark` |
| Receta comunitaria `tv-fp8` (vLLM, FP8 KV) | No disponible | 1.048.576 | No disponible | No disponible en la información | Repositorio comunitario |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye modelos de otras familias con los que contrastar parámetros o benchmarks.

## Limitaciones y advertencias

- La cuantización FP8 de atención usa escalado por máximo absoluto por fila y redondeo al más cercano, sin calibración de activaciones ni búsqueda de objetivo de calidad; puede introducir degradación no medida en tareas distintas de las evaluadas.
- El límite de contexto de 1.048.576 tokens es el valor por defecto del modelo, no una capacidad medida: solo se verificó recuperación hasta 220k y decodificación hasta 110k.
- El checkpoint requiere un parche de cargador específico y una versión concreta de SGLang (PR #51926, commit fijado); no es un despliegue estándar.
- El repositorio del autor indica que la fuente `shardiolabs/Inkling-2-Mini-NVFP4-FP8` era privada hasta que se fusionara el PR de la receta; la disponibilidad estable depende de esa fusión.
- Los ahorros de bytes por token son cálculos lógicos derivados de formas, no tráfico DRAM medido ni predicción de velocidad.
- No se declaran idiomas soportados, sesgos conocidos ni tasas de alucinación.
- No hay mediciones publicadas en GPUs distintas de GB10, por lo que el rendimiento en A100, H100 o GPUs de consumo es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de SGLang deben verificarse por separado.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/capyctl/Inkling-2-Mini-NVFP4-FP8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio fuente de la cuantización: https://huggingface.co/shardiolabs/Inkling-2-Mini-NVFP4-FP8
- Conversor y manifiesto por tensor: https://github.com/shardiolabs/recipes/tree/main/sglang/inkling-2-mini-shardiolabs-fp8-gb10/convert
- Comparativa de builds en GB10: https://github.com/shardiolabs/recipes/tree/main/comparisons/inkling-2-mini-builds-gb10
- Receta comunitaria de referencia: https://github.com/tonyd2wild/Inkling-2-Mini-NVFP4-DGX-Spark
