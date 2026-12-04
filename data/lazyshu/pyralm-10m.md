# Lazyshu/PyraLM-10M

## Resumen

PyraLM-10M es un modelo de lenguaje causal (decoder-only) de 9.987.600 parametros entrenado desde cero por el autor independiente Lazyshu. Se presenta como una entrada en la categoria de modelos de lenguaje pequenos (SLM) dentro del ecosistema Open SLM Leaderboard, con el objetivo de demostrar que una arquitectura cuidadosamente disenada y un pipeline de entrenamiento riguroso pueden alcanzar un indice de inteligencia competitivo en el rango de los 10 millones de parametros. Su interes radica en la experimentacion arquitectonica: introduce un esquema de FFN piramidal con allocacion decreciente de dimensiones a lo largo de 18 capas, junto con un tokenizador BPE propio de 5.120 tokens.

El modelo emplea una arquitectura Transformer decoder-only con atencion GQA (8 cabezas de consulta, 2 de clave/valor, head_dim de 32), RoPE con theta de 10000, QK-Norm por cabeza y una ventana local de 16 tokens en la primera capa. La FFN SwiGLU sigue un patron piramidal con dimensiones [624x5, 408x5, 312x4, 232x4] repartidas en 18 capas, y se incorporan convoluciones causales depthwise tipo Canon-A/C con kernel de 4 y enmascaramiento por documento. La longitud de contexto es de 512 tokens.

El entrenamiento se realizo en dos etapas: un preentrenamiento de 20.000 millones de tokens sobre corpus abiertos en ingles (FineWeb-Edu, Cosmopedia-v2, DCLM-Baseline, entre otros) con filtrado lexico Aho-Corasick para eliminar contaminacion de los benchmarks oficiales, y un post-entrenamiento sobre 112.644 ejemplos de QA y matematicas no pertenecientes al leaderboard. El checkpoint publicado es una trayectoria unica de entrenamiento, sin merging, model soups, SWA ni EMA, lo que refuerza la trazabilidad del resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con FFN piramidal (PyraLMForCausalLM), atencion GQA, RoPE, Peri-LN, convoluciones causales depthwise Canon-A/C |
| Parametros totales | 9.987.600 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente FP32/BF16; no se documentan variantes GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension oculta (d_model) | 256 |
| Cabezas de atencion | 8 query, 2 KV (GQA), head_dim = 32 |
| Capas | 18 |
| Tokenizador | BPE propio de 5.120 tokens (bos_token = null, pad = 0, eos = 1) |
| SHA-256 de pesos | 457f89e1606e066b70e9e0f4724a4a588c17a041acc3839da0334f2eed923fa2 |

## Arquitectura y entrenamiento

La arquitectura se basa en un Transformer decoder-only de 18 capas con un esquema de FFN piramidal que reduce progresivamente la dimension interna de las capas SwiGLU: [624x5, 408x5, 312x4, 232x4]. La atencion usa GQA con 8 cabezas de consulta y 2 de clave/valor (head_dim de 32), RoPE con theta de 10000, QK-Norm por cabeza y una compuerta de salida por cabeza. La primera capa incorpora una ventana de atencion local de 16 tokens. La normalizacion es Peri-LN con RMSNorm, y se anaden convoluciones causales depthwise Canon-A/C con kernel de 4 y enmascaramiento por documento para mejorar la mezcla local de informacion. El codigo de atencion, Peri-LN y Canon se adapta de Ethoric-10M (licencia MIT), sobre el que PyraLM-10M introduce la asignacion piramidal de FFN (pasando de 12 capas uniformes de 721 a 18 capas con [624..232]), un tokenizador BPE propio de 5.120 tokens y un pipeline independiente de preentrenamiento y post-entrenamiento.

El preentrenamiento consta de 20.000 millones de tokens (15.400 millones en etapa principal y 4.600 millones en etapa de annealing) sobre corpus abiertos en ingles: FineWeb-Edu, Cosmopedia-v2, TxT360-v2, DCLM-Baseline, FineMath-4plus, FineWiki, Tiny-Strange-Textbooks, OpenMathInstruct-2, FinePhrase, Orca-Math y QA-Commonsense. Todos los documentos se filtraron con un filtro lexico Aho-Corasick congelado para eliminar coincidencias con los splits de train, validation y test de los cinco benchmarks oficiales (HellaSwag, ARC-Easy, ARC-Challenge, PIQA y ArithMark-3.0). El post-entrenamiento (etapa 2) se realizo sobre 112.644 ejemplos en 2.081 pasos, con lr = 5e-5 y batch global de 128, usando exclusivamente conjuntos publicos de QA y matematicas no pertenecientes al leaderboard (SocialIQA, CommonsenseQA, SciQ, QASC, GSM8K, Orca-Math, ASDiv, SVAMP) mas 24.000 ejercicios aritmeticos simbolicos y cuantitativos verificados programaticamente. No se emplearon tecnicas de promediado de pesos (EMA, SWA, model soups ni merging).

## Capacidades

- Generacion de texto causal en ingles con contexto de hasta 512 tokens.
- Razonamiento basico de sentido comun y respuesta a preguntas de opcion multiple (evaluado en HellaSwag, ARC, PIQA).
- Aritmetica simbolica y cuantitativa de complejidad moderada, reforzada en la etapa de post-entrenamiento con ejercicios verificados.
- Resolucion de problemas matematicos de nivel escolar (entrenado sobre GSM8K, Orca-Math, ASDiv, SVAMP).
- Generacion de texto libre a partir de prompts cortos, con coherencia limitada por el tamano del modelo.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de modo de razonamiento extendido, vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Experimentacion academica en arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar el efecto del FFN piramidal frente a configuraciones uniformes en el rango de 10M de parametros, con un checkpoint reproducible y SHA-256 publicado.
- Investigacion sobre contaminacion de benchmarks: el pipeline de filtrado Aho-Corasick y la publicacion de resultados por semilla permiten auditar la metodologia de evaluacion en modelos pequenos.
- Generacion de texto de bajo coste en dispositivos embebidos: con menos de 10M de parametros, el modelo cabe en memoria de microcontroladores o SoCs modestos para tareas de autocompletado o generacion de plantillas en ingles.
- Educacion y divulgacion: util como ejemplo didactico de entrenamiento desde cero de un SLM, con trazabilidad completa de etapas, hiperparametros y composicion del dataset.
- Clasificacion y scoring ligero: el modelo puede emplearse para puntuar la verosimilitud de secuencias cortas en ingles (filtrado de datos, deteccion de texto anomalo) aprovechando su bajo coste computacional.
- Pruebas de pipelines de evaluacion: al seguir el protocolo del Open SLM Leaderboard (FP32, add_bos_token=False, max_length 512), resulta adecuado para validar herramientas de evaluacion zero-shot antes de escalar a modelos mayores.
- Baseline para destilacion o comparativas: sirve como referencia inferior en estudios de escalado o como estudiante en experimentos de destilacion desde modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluacion local zero-shot en FP32 bajo el protocolo del Open SLM Leaderboard (pendiente de verificacion independiente):

| Modelo | Parametros | Intelligence Index | HellaSwag (acc_norm) | ARC-Easy (acc_norm) | ARC-Challenge (acc_norm) | PIQA (acc_norm) | ArithMark-3 (acc_norm) |
|---|---:|---:|---:|---:|---:|---:|---:|
| PyraLM-10M (release, seed 31) | 9,99M | 16,30 | 28,44 | 40,36 | 24,15 | 58,32 | 58,00 |
| PyraLM-10M (media 3 semillas, s19/s23/s31) | 9,99M | 16,23 ± 0,07 | 28,46 | 40,43 | 24,03 | 58,63 | 56,97 |
| Ethoric-10M (referencia upstream, eval local FP32) | 9,97M | 12,94 | 28,75 | 37,58 | 24,66 | 59,85 | 41,60 |

Nota de reproducibilidad: las tres semillas de la etapa 2 (19, 23, 31) partieron del mismo checkpoint preentrenado de 20B tokens y todas superaron 16,18 en el indice (16,19 / 16,19 / 16,30; desviacion tipica muestral de 0,07). La evaluacion se ejecuto dos veces de forma independiente sobre los 16.428 items con predicciones identicas bit a bit (max_abs_diff = 0,0).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (9,99M parametros x 4 bytes ≈ 40 MB de pesos, mas activaciones y cache KV para contexto de 512). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema. Ejemplos: RTX 4090, RTX 3060, GTX 1650, e incluso en Raspberry Pi o microcontroladores con suficiente RAM.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas e integradas modernas.
- Opciones de despliegue: transformers (libreria nativa, requiere `trust_remote_code=True` por la arquitectura personalizada). No se documentan variantes GGUF ni soporte verificado en llama.cpp, Ollama, vLLM o TGI; al tratarse de una arquitectura custom con codigo propio, la integracion en estos motores requeriria portar el codigo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Por el tamano, se espera throughput muy alto en CPU y GPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Intelligence Index (local FP32) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PyraLM-10M | 9,99M | 512 | 16,30 | MIT | Hugging Face (transformers, custom code) |
| Ethoric-10M | 9,97M | no disponible | 12,94 | MIT | Hugging Face (techdotus/Ethoric-10M) |
| Otros SLM del Open SLM Leaderboard en el rango 10M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible se limita a Ethoric-10M, del que PyraLM-10M adapta parte del codigo (atencion, Peri-LN, Canon) y sobre el que mejora el indice en 3,36 puntos, principalmente por el salto en ArithMark-3.0 (58,00 frente a 41,60) y ARC-Easy (40,36 frente a 37,58), mientras que Ethoric-10M obtiene resultados ligeramente superiores en HellaSwag, ARC-Challenge y PIQA.

## Limitaciones y advertencias

- Modelo de 10M de parametros: la coherencia, el conocimiento factual y la capacidad de razonamiento son muy limitados; no es adecuado para tareas de produccion que requieran precision.
- Riesgo elevado de alucinacion: al ser un modelo pequeno entrenado sobre un volumen reducido de tokens, genera con frecuencia afirmaciones incorrectas o incoherentes.
- Contexto muy corto (512 tokens): no admite conversaciones multi-turno largas ni documentos extensos.
- Solo ingles: no se documenta soporte de castellano ni de otros idiomas; su uso en espanol producira resultados deficientes.
- Resultados de benchmarks no verificados: el autor indica explicitamente que la evaluacion es local y esta pendiente de verificacion independiente por el Open SLM Leaderboard; los numeros deben tratarse con cautela.
- Arquitectura personalizada: requiere `trust_remote_code=True` en transformers y no es compatible de serie con motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) sin portar el codigo.
- Sin datos publicados sobre sesgos: no se documenta analisis de sesgos, toxicidad ni evaluaciones de seguridad.
- Licencia MIT: permite uso comercial y modificacion sin restricciones adicionales, pero el autor no ofrece garantias ni soporte.
- Fecha de publicacion futura en los metadatos (2026-12-03): conviene verificar la vigencia del repositorio antes de integrarlo.
- Sin descargas ni likes en el momento de la consulta: ecosistema practicamente inexistente, sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-10M
- Model card en chino: https://huggingface.co/Lazyshu/PyraLM-10M/blob/main/README_zh.md
- Modelo upstream Ethoric-10M: https://huggingface.co/techdotus/Ethoric-10M
- Open SLM Leaderboard: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
