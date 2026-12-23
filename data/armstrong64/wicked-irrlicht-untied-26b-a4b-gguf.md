# armstrong64/Wicked-Irrlicht-Untied-26B-A4B-GGUF

## Resumen

Wicked-Irrlicht-Untied-26B-A4B-GGUF es una cuantizacion GGUF de alta fidelidad del modelo base armstrong64/Wicked-Irrlicht-Untied-26B-A4B, publicada por el usuario armstrong64. Se trata de un modelo de arquitectura Gemma 4 con mezcla de expertos (MoE), 25.971.339.550 parametros totales y aproximadamente 4B parametros activos por token (denominacion A4B), disenado especificamente para escritura creativa y cohesion en contextos largos de 32K o mas.

La cuantizacion, bautizada como DKL-18G (Degrade-One Delta-KL), ocupa 18,24 GB en un unico archivo GGUF con 5,61 bits por peso (BPW) y 659 tensores. Su principal innovacion es la calibracion de la matriz de importancia (imatrix) en dos regimenes: un 50% de datos generales multi-dominio y un 50% de ficcion creativa de contexto largo (fragmentos de 4.096 tokens), lo que permite cruzar cuatro veces la ventana deslizante de atencion de 1.024 tokens de Gemma 4 y ponderar adecuadamente las cinco capas de atencion global completas (blk.5, 11, 17, 23 y 29).

Es relevante porque demuestra una metodologia de cuantizacion guiada por medicion directa de distorsion KL por tensor sobre el propio modelo, en lugar de heuristicas fijas entre modelos, preservando la cabeza de salida sin atar (untied head) de Irrlicht en Q8_0 y manteniendo compatibilidad total con llama.cpp y LM Studio. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE basada en Gemma 4 (30 capas, ventana deslizante de 1.024 tokens y 5 capas de atencion global completa) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (denominacion A4B; valor exacto no disponible) |
| Longitud de contexto | 32K+ segun la model card (longitud maxima nativa no disponible) |
| Tipos de cuantizacion | GGUF DKL-18G: Q8_0, Q5_1, Q5_0, Q5_K, IQ4_XS, IQ4_NL (5,61 BPW) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); archivo unico de 18,24 GB |
| Libreria | gguf (llama.cpp / LM Studio) |
| SHA-256 | 163c2739040b6ca4891ea350c99f407a6e8f021286b2cf0b7532adb7f5bcdf14 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 en configuracion MoE: 30 capas de atencion con ventana deslizante de 1.024 tokens combinadas con 5 capas de atencion global completa (blk.5, 11, 17, 23, 29), MLPs densos compartidos (ffn_gate, ffn_up, ffn_down) y expertos enrutados en las capas MoE (ffn_gate_up_exps y ffn_down_exps). La cabeza de salida es un untied head de Irrlicht, preservado integramente en la cuantizacion, y se incrusta la plantilla de chat canonica de Google Gemma 4. El checkpoint GGUF contiene 659 tensores.

La cuantizacion DKL-18G se construyo con llama.cpp mainline incorporando sondeo Delta-KL (--dkl-probe con --target-scoring measured). El proceso consta de tres pasos: (1) calibracion imatrix dual con mezcla 50/50 entre calibration-v6 (492 fragmentos de 512 tokens) y ficcion creativa de 4K (60 fragmentos de 4.096 tokens); (2) medicion directa de la distorsion KL por tensor sobre pasajes de prosa creativa de 4.096 tokens; (3) fijacion de capas criticas para escritura creativa y contexto largo: output.weight, token_embd.weight, las 30 capas de atencion y los 30 MLPs densos compartidos en Q8_0, mientras que los expertos MoE enrutados se presupuestan dinamicamente segun el Delta-KL medido (ffn_down_exps: 5xQ8_0, 10xQ5_1, 11xQ5_0, 4xIQ4_NL; ffn_gate_up_exps: 17xIQ4_XS, 13xQ5_K), excluyendo cualquier tipo por debajo de 4 bits. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional y escritura creativa de alta fidelidad de voz, objetivo declarado de la cuantizacion.
- Cohesion en contextos largos de 32K+ tokens, con calibracion especifica para cruzar la ventana deslizante de 1.024 tokens.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Gemma 4, sin datos cuantitativos disponibles.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Compatibilidad con endpoints (tag endpoints_compatible) y plantilla de chat canonica de Gemma 4 embebida.

## Casos de uso

- Escritura creativa asistida de novela y relato largo: el modelo esta cuantizado con calibracion especifica de ficcion de 4K y preservacion en Q8_0 de atencion, MLPs densos y cabeza de salida, lo que mantiene la voz narrativa y la coherencia de personajes a lo largo de capitulos de 32K+ tokens.
- Generacion de dialogos y guiones con consistencia de estilo: la fidelidad de voz es el criterio de optimizacion principal de la cuantizacion (KLD mediana de 0,010838 sobre ficcion no vista), adecuada para produccion editorial asistida.
- Continuacion de documentos largos en LM Studio o llama.cpp: el archivo unico de 18,24 GB se carga directamente en herramientas de escritorio con soporte GGUF, sin necesidad de servidores de inferencia complejos.
- Prototipado local de asistentes conversacionales: al ser un MoE con ~4B parametros activos, la latencia por token es inferior a la de un denso de 26B, lo que permite iterar rapidamente en entornos de desarrollo.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta metricas reproducibles (KLD media 0,025429, mediana 0,010838, 93,291% de mismo top-1, PPL retenida 19,057215 frente a 18,810338 en BF16) que sirven como referencia para comparar metodologias imatrix.
- Generacion de resumenes y reescritura de textos extensos: la ventana de 32K+ y las cinco capas de atencion global permiten procesar documentos completos manteniendo referencias cruzadas entre secciones.
- Integracion en pipelines de escritura automatizada via endpoints compatibles: el tag endpoints_compatible facilita el despliegue detras de APIs compatibles con OpenAI en infraestructura propia.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas en la model card (ficcion no vista de 4K tokens):

| Metrica | Valor |
|---|---|
| Tamano del archivo | 18,24 GB |
| Bits por peso (BPW) | 5,61 |
| Mean KLD | 0,025429 ± 0,001050 |
| Median KLD | 0,010838 |
| Same Top-1 Token | 93,291% |
| Held-Out PPL (cuantizado) | 19,057215 |
| Held-Out PPL (BF16) | 18,810338 |
| Correlacion log-PPL vs BF16 | 99,44% |
| Mean Δp | 0,064 ± 0,061% |
| Median Δp | -0,000% |
| Max KLD | 3,510133 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18,24 GB de pesos en GGUF DKL-18G mas overhead de contexto KV; con ventana de 32K se recomienda al menos 24 GB de VRAM para evitar offloading a RAM.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa en GPU; A100 40/80 GB y H100 para despliegue en servidor con contextos largos y concurrencia.
- Cabe en GPU consumer: si, en tarjetas de 24 GB (RTX 4090, RTX 3090, RTX 4080 Super no alcanza por VRAM). En tarjetas de 16 GB requeriria offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (formato nativo), LM Studio, y cualquier servidor compatible con GGUF y endpoints compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles; al tratarse de un MoE con ~4B parametros activos se espera un throughput superior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wicked-Irrlicht-Untied-26B-A4B-GGUF (DKL-18G) | 26B totales / ~4B activos | 32K+ | no disponible | GGUF (18,24 GB, 5,61 BPW) | Cuantizacion calibrada para ficcion creativa y contexto largo |
| Wicked-Irrlicht-Untied-26B-A4B (base) | 26B totales / ~4B activos | 32K+ | no disponible | safetensors (BF16, presumible) | Modelo original sin cuantizar; PPL retenida de referencia 18,810338 |
| Otros GGUF de Gemma 4 MoE 26B-A4B | 26B totales / ~4B activos | 32K+ | no disponible | GGUF | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; la unica referencia interna es el modelo base BF16.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base armstrong64/Wicked-Irrlicht-Untied-26B-A4B y de Gemma 4 antes de desplegar en produccion.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del ingles sin evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion no lo mitiga y la calibracion orientada a ficcion puede favorecer respuestas creativas sobre respuestas factuales.
- La cuantizacion esta optimizada para escritura creativa y contexto largo; el rendimiento en tareas tecnicas (codigo, matematicas, tool calling) no ha sido medido y puede degradarse mas que en cuantizaciones de proposito general.
- Max KLD de 3,510133 en el peor tensor: existe al menos un tensor con distorsion notablemente superior a la media, lo que puede afectar a salidas especificas.
- Repositorio sin descargas ni likes: no hay validacion comunitaria ni reportes de uso en produccion.
- El archivo de 18,24 GB no cabe en GPU consumer de 16 GB sin offloading a RAM, lo que reduce drasticamente el throughput.
- La fecha de creacion del repositorio (2026-12-23) es posterior a la fecha actual de referencia habitual; conviene verificar la procedencia y reproducibilidad del checkpoint.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/armstrong64/Wicked-Irrlicht-Untied-26B-A4B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/armstrong64/Wicked-Irrlicht-Untied-26B-A4B
