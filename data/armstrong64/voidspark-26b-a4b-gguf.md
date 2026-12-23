# armstrong64/Voidspark-26B-A4B-GGUF

## Resumen

Voidspark-26B-A4B-GGUF es una cuantizacion GGUF de alta fidelidad del modelo armstrong64/Voidspark-26B-A4B, publicada por el mismo autor (armstrong64) bajo el identificador DKL-18G. Se trata de un archivo unico de 18,24 GB con 5,61 bits por peso (BPW) disenado especificamente para preservar la "voz" del modelo en escritura creativa y la cohesion en contextos largos (32K+), manteniendo compatibilidad total con llama.cpp estandar y LM Studio.

El modelo subyacente emplea una arquitectura de tipo Gemma 4 (segun los tags de la model card) con atencion de ventana deslizante de 1.024 tokens combinada con 5 capas de atencion global completa, y una mezcla de expertos (MoE) en las capas de alimentacion, con un total de 30 capas y 659 tensores. La nomenclatura "26B-A4B" sugiere aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, aunque estos datos no se detallan explicitamente en la informacion disponible.

Su relevancia radica en la metodologia de cuantizacion: en lugar de aplicar heuristicas fijas entre modelos, el autor ha medido la distorsion KL real por tensor sobre pasajes de prosa creativa de 4.096 tokens, fijando las capas criticas (cabeza de salida sin atar, embeddings, atencion y MLPs densos compartidos) en Q8_0 y presupuestando los expertos MoE de forma dinamica segun su Delta-KL medido. El resultado es una correlacion de log-perplejidad del 99,44% frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 con atencion de ventana deslizante (1.024 tokens) y 5 capas de atencion global completa; MoE en capas FFN (30 capas, 659 tensores) |
| Parametros totales | ~26B (segun nomenclatura "26B"; no confirmado explicitamente en la model card) |
| Parametros activos | ~4B (segun nomenclatura "A4B"; no confirmado explicitamente en la model card) |
| Longitud de contexto | 32K+ (mencionado como objetivo de diseno; ventana deslizante de 1.024 tokens con 5 capas globales) |
| Tipos de cuantizacion | GGUF DKL-18G (5,61 BPW): Q8_0 en output.weight, token_embd, atencion y MLPs densos; expertos MoE en Q8_0, Q5_1, Q5_0, IQ4_NL, Q5_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card describe el modelo base como Gemma 4, con una arquitectura que combina atencion de ventana deslizante de 1.024 tokens en la mayoria de capas con 5 capas de atencion global completa (blk.5, 11, 17, 23 y 29). Las capas de alimentacion incorporan una mezcla de expertos (MoE) con expertos enrutados, ademas de MLPs densos compartidos en las 30 capas. La cabeza de salida (`output.weight`) esta sin atar (untied), lo que el autor denomina "anti-slop head" y que se preserva intacta en Q8_0. El modelo incluye la plantilla de chat canonica de Google Gemma 4 embebida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta publicacion es la metodologia de cuantizacion DKL-18G: calibracion de imatrix en doble regimen (50/50 entre calibracion general multi-dominio de 492 fragmentos de 512 tokens y ficcion creativa de contexto largo de 60 fragmentos de 4.096 tokens), sonda Degrade-One Delta-KL en vivo sobre 4.096 tokens de prosa creativa para medir la distorsion KL real por tensor, y asignacion de presupuesto de bits a los expertos MoE segun su Delta-KL medido, excluyendo todos los tipos por debajo de 4 bits.

## Capacidades

- Generacion de texto y escritura creativa, con enfasis declarado en la fidelidad de voz narrativa.
- Razonamiento y cohesion en contextos largos (32K+ tokens segun el diseno de la cuantizacion).
- Capacidad multilingue: no disponible (los idiomas no se especifican).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponible.
- Compatibilidad con llama.cpp estandar y LM Studio, con plantilla de chat Gemma 4 embebida.

## Casos de uso

- Escritura creativa de ficcion larga: el modelo esta calibrado especificamente sobre prosa creativa de 4.096 tokens y preserva la cabeza de salida sin atar en Q8_0, lo que lo hace adecuado para generar relatos y novelas con voz narrativa consistente a lo largo de capitulos.
- Continuacion de textos con contexto largo: la calibracion de imatrix cruza 4 veces la ventana deslizante de 1.024 tokens y pondera las 5 capas de atencion global, lo que favorece mantener coherencia argumental en pasajes de 32K+ tokens.
- Despliegue local en estacion de trabajo: al ser un GGUF de 18,24 GB compatible con llama.cpp y LM Studio, puede ejecutarse en equipos con GPU de consumo alta gama o con descarga parcial a CPU/RAM.
- Asistente de escritura en aplicaciones de terceros: la plantilla de chat Gemma 4 embebida permite integrarlo directamente en interfaces tipo chat sin configuracion adicional de prompt.
- Prototipado de pipelines de generacion de texto en investigacion: el formato GGUF y la disponibilidad de metricas de fidelidad (KLD, PPL, correlacion con BF16) facilitan evaluar el impacto de la cuantizacion en tareas de generacion.
- Fine-tuning o destilacion sobre el modelo base: al estar disponible el modelo base armstrong64/Voidspark-26B-A4B en BF16, esta cuantizacion sirve como referencia de inferencia para comparar calidad frente al original.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del archivo | 18,24 GB |
| Bits por peso (BPW) | 5,61 |
| KLD medio (ficcion no vista, 4K) | 0,02475 ± 0,00084 |
| KLD mediano | 0,00965 |
| Mismo token top-1 | 92,93% |
| Perplejidad held-out (vs BF16) | 19,462 (19,117) |
| Correlacion log-PPL vs BF16 | 99,44% |
| Delta PPL medio | -0,023% |
| Delta PPL mediano | 0,000% |
| KLD maximo | 2,22 |
| SHA-256 | 4b0e8308e0a3eb1a5b47c1cdcebdbce4ec422495791f9d9e9543c38b7ff611c9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,24 GB solo para los pesos en el archivo DKL-18G, mas la memoria de contexto KV (dependiente de la ventana configurada; con 32K de contexto y arquitectura MoE se requiere VRAM adicional no cuantificada en la informacion disponible).
- GPU recomendadas: no especificadas en la model card; por tamano de pesos, encajan GPU con 24 GB o mas (RTX 4090, RTX 3090, A5000, A6000, L40S, A100, H100).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto moderado; con contextos muy largos puede requerir descarga parcial a RAM o GPUs de mayor memoria.
- Opciones de despliegue: llama.cpp, LM Studio (compatibilidad declarada); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no incluye comparativas con otras cuantizaciones del mismo modelo ni con modelos de tamano similar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voidspark-26B-A4B-GGUF (DKL-18G) | ~26B totales / ~4B activos (segun nomenclatura) | 32K+ | no disponible | GGUF en Hugging Face |
| armstrong64/Voidspark-26B-A4B (base) | ~26B totales / ~4B activos (segun nomenclatura) | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la model card del modelo base antes de usarlo en produccion.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del ingles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido factuamente incorrecto.
- Sesgos conocidos: no disponibles.
- La cuantizacion introduce distorsion respecto a BF16 (KLD medio 0,02475, maximo 2,22, mismo token top-1 del 92,93%); aunque baja, no es nula y puede afectar a tareas sensibles.
- El modelo esta optimizado para escritura creativa y contexto largo; su rendimiento en tareas de codigo, matematicas o tool calling no esta documentado.
- No hay datos de benchmarks estandar que permitan comparar su calidad con otros modelos de la misma categoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente sin validacion comunitaria.
- La arquitectura Gemma 4 y la nomenclatura "26B-A4B" no estan confirmadas con detalle en la model card; los parametros totales y activos son inferidos de la nomenclatura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/armstrong64/Voidspark-26B-A4B-GGUF
- Modelo base: https://huggingface.co/armstrong64/Voidspark-26B-A4B
