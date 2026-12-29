# kataguru/Gemma-4-31B-it-QuantWise-v4.1-GGUF

## Resumen

Gemma-4-31B-it-QuantWise-v4.1-GGUF es una familia de cuantizaciones GGUF del modelo denso multimodal google/gemma-4-31b-it, publicada por el usuario kataguru en Hugging Face bajo licencia Apache 2.0. El paquete incluye tres niveles de calidad (Good, Medium y Small) generados con la receta QuantWise 4.1, un método propio de compresión sub-4-bit basado en GPTQ con rotaciones de Paley/Kronecker Hadamard, Ridge regularizado sobre GELU_tanh y una asimetría de bits DOWN > UP. El objetivo es ofrecer una versión de Gemma-4-31B-it que quepa en GPUs de consumo (16 GB y 24 GB) con capacidades de visión y OCR, manteniendo la fidelidad de las proyecciones frente a la referencia BF16.

El modelo base tiene 30.697.345.596 parámetros (aproximadamente 30,7 B) en arquitectura densa de 60 capas, con tamaño de oculto H=5376 y FF=21504. El repo ocupa 53,1 GB en total y aporta tres pesos cuantizados (19,45 GiB, 15,77 GiB y 12,32 GiB) más dos proyectores de visión (BF16 de 1,2 GiB y Q8_0 de 0,77 GiB). Es relevante porque publica métricas de perplejidad verificadas en finés, inglés y código que muestran mejoras de hasta 2,42× frente a la cuantización estándar imatrix RTN al mismo tamaño de fichero.

El autor declara que el modelo es compatible con llama.cpp y LM Studio, con decodificación de 67,6–90,1 tok/s en una RTX 5090 según el nivel de cuantización, y que el nivel Small más el proyector Q8_0 cabe completamente en una GPU de 16 GB. La fecha de creación del repo es 2026-12-29.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (60 capas, H=5376, FF=21504, activacion GELU_tanh) |
| Parametros totales | 30.697.345.596 (modelo base); pesos cuantizados en tres variantes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ2_S, IQ3_S, IQ4_NL, Q5_K, Q6_K segun nivel; proyector de vision mmproj en BF16 y Q8_0 |
| Idiomas soportados | El modelo base no declara lista oficial en esta ficha; el autor reporta evaluacion en finlandes, ingles y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31b-it, un transformer denso de 60 capas con dimension de oculto 5376 y dimension intermedia 21504, activacion GELU_tanh y capacidad multimodal con proyector de vision. Esta ficha no es un modelo entrenado desde cero, sino tres cuantizaciones GGUF derivadas oficialmente del checkpointer BF16 (base_model_relation: quantized). El autor aplica la receta QuantWise 4.1 que incluye: un imatrix multilingue de 120 fragmentos (fines, ingles, codigo y CoT) con proteccion frente a evaluacion; una asimetria estricta de bits DOWN > UP (ffn_down con mayor precision que ffn_gate y ffn_up); proteccion de capas de frontera L0, L1, L58 y L59; GPTQ exacto via Cholesky en todas las proyecciones lineales de atencion (q, k, v, o) y MLP (gate, up); y Ridge regularizado unificado GELU_tanh mas Cholesky-GPTQ en ffn_down.

Para la vision, el autor incluye el proyector oficial mmproj de Gemma-4 en BF16 y Q8_0, verificado en llama-mtmd-cli con codificacion de imagen de 103 ms y OCR con precision de caracter. No se dispone de informacion sobre datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones del modelo base mas alla de las mencionadas.

## Capacidades

- Generacion de texto conversacional en el modelo -it de Gemma-4.
- Razonamiento y codigo (el autor reporta evaluacion en Python iterativo de fib(n) y perplejidad de codigo).
- Multimodal: vision con proyector mmproj oficial (BF16 y Q8_0), incluyendo OCR con precision de caracter verificada.
- Compatibilidad con llama.cpp y LM Studio mediante formato GGUF.
- Etiquetas think mencionadas en las pruebas del autor (el modelo base las emplea en modo razonamiento).
- Soporte multilingue evaluado en finlandes, ingles y codigo; no disponible la lista oficial de idiomas del modelo base.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.

## Casos de uso

- Despliegue en GPU de consumo con vision: el nivel Small (12,32 GiB) mas el proyector Q8_0 (0,77 GiB) cabe en una RTX 5060 Ti, 5070 Ti o 4080 de 16 GB, lo que permite OCR y conversacion multimodal en escritorio sin servidor dedicado.
- Atencion al cliente en produccion con LM Studio: el nivel Medium (15,77 GiB) ofrece un equilibrio calidad-memoria y se carga en GPUs de 24 GB o en modo hibrido GPU+RAM con 12 GB de VRAM, suficiente para cargas conversacionales moderadas.
- Procesamiento de documentos en finlandes o multilingue: las metricas del autor muestran una mejora de 2,42× en perplejidad de finlandes no visto con el nivel Small frente a imatrix RTN, lo que lo hace apto para correccion, resumen o extraccion en ese idioma.
- Generacion de codigo en entornos de desarrollo locales: perplejidad de codigo reducida en un 32,9 % en Small frente a RTN, adecuada para autocompletado asistido y scripts Python en estaciones de trabajo con 24 GB.
- OCR y extraccion de datos de imagenes: el proyector mmproj unido a Good o Medium permite digitalizar documentos escaneados con 103 ms de codificacion de imagen en una RTX 5090.
- Evaluacion y comparacion de tecnicas de cuantizacion: los tres niveles y la comparativa contra BF16 e imatrix RTN sirven para reproducir estudios de compression sub-4-bit en entornos academicos o de ingenieria.
- Prototipado multilingue con despliegue ligero: llama.cpp permite ejecutar el nivel Small en Mac Apple Silicon de 24 GB o superior con consumo de memoria controlado.

## Benchmarks y rendimiento

El autor publica perplejidad no vista (menor es mejor) en finlandes, ingles y codigo, medida con llama-b13709 en RTX 5090 con -ngl 99 -c 512 --chunks 16 -fa on frente a referencia BF16 y a imatrix RTN:

| Nivel | imatrix RTN (FI / EN / Code) | QuantWise 4.1 (FI / EN / Code) | Mejora FI | Caida MSE en 60L (410 proj.) |
|---|---|---|---|---|
| BF16 referencia | 341,68 / 30,42 / 32,78 | — | — | — |
| Good (19,45 GiB) | 333,03 / 30,10 / 30,41 | 353,44 / 33,68 / 31,18 | — | -38,1 % (397/410) |
| Medium (15,77 GiB) | 724,60 / 54,51 / 45,37 | 467,32 / 44,85 / 41,13 | -35,5 % | -39,3 % (403/410) |
| Small (12,32 GiB) | 1054,79 / 60,39 / 58,81 | 435,85 / 49,22 / 39,47 | -58,7 % (2,42×) | -38,2 % (397/410) |

El autor reporta tambien velocidades de decodificacion en RTX 5090: Good 67,6–67,8 tok/s, Medium 77,5 tok/s y Small 89,7–90,1 tok/s, y 103 ms de codificacion de imagen en el proyector de vision. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras citadas son perplejidades internas del autor.

## Requisitos de hardware

- VRAM para inferencia: Good 19,45 GiB (100 % en GPU de 24 GB con vision); Medium 15,77 GiB (24 GB GPU o 16 GB ajustado solo texto); Small 12,32 GiB (16 GB GPU con vision, o 12 GB GPU + 16 GB RAM con offload de 6–8 capas). Proyector de vision adicional: 0,77–1,2 GB de VRAM.
- GPUs recomendadas: RTX 5090 (referencia de los datos del autor), RTX 3090, 4090 y 5090 para Good en 24 GB; RTX 5060 Ti, 5070 Ti y 4080 para Small en 16 GB; Mac Apple Silicon de 24–32 GB segun nivel.
- Cabe en GPU de consumo: si, con Small en 16 GB con vision y Medium con offload parcial en 12 GB de VRAM.
- Opciones de despliegue: llama.cpp (binarios llama-mtmd-cli con --jinja para vision), LM Studio y build llama-b13709 u similar. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: segun el autor, 67,6–90,1 tok/s de decodificacion en RTX 5090 segun nivel y 103 ms de codificacion de imagen. El resto de plataformas no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-it-QuantWise-v4.1 (este repo) | ~30,7 B (tres cuantizaciones) | no disponible | GGUF | Apache 2.0 | Vision mmproj BF16/Q8_0; perplejidades reportadas por el autor |
| google/gemma-4-31b-it (base) | ~30,7 B | no disponible | BF16 original | Apache 2.0 | Referencia BF16 del repo; no publica perplejidades en esta ficha |
| Cuantizacion estandar imatrix RTN de Gemma-4-31B-it | ~30,7 B | no disponible | GGUF | Apache 2.0 (segun base) | Usada como linea base por el autor; sin repo oficial verificado en esta ficha |

No se han localizado otros modelos comparables especificos en la informacion proporcionada; los datos son exclusivamente los del propio autor.

## Limitaciones y advertencias

- Todos los benchmarks de perplejidad y los tiempos son autoinformados por el autor; conviene reproducirlos antes de desplegar en produccion.
- El modelo base no lista idiomas oficiales en esta ficha; la evaluacion del autor se limita a finlandes, ingles y codigo y el resto de lenguas puede degradarse mas.
- Las cuantizaciones sub-4-bit (niveles Medium y Small) degradan la calidad frente a BF16; el propio autor senala que Good es el nivel que mas se acerca al suelo de referencia.
- El paquete declara 0 % pruning, pero las cuantizaciones de 2–3 bits conllevan riesgo de alucinacion en tareas factuales y matematicas; no hay benchmarks estandar para cuantificar ese riesgo.
- El modelo declara capacidades de vision y OCR verificadas por el autor, pero no se han facilitado pruebas externas; en produccion conviene validar el OCR sobre el dominio concreto.
- Licencia Apache 2.0 declarada en el repo; el usuario debe verificar que la licencia del modelo base google/gemma-4-31b-it (normalmente con terminos adicionales de uso en versiones previas de Gemma) se cumple para su uso comercial concreto.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe comunidad que haya reportado incidencias.
- Restricciones de contexto y longitud maxima: no disponible en la informacion.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Gemma-4-31B-it-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- DOI Zenodo de la receta QuantWise 4.1: https://zenodo.org/record/25700661 (10.5281/zenodo.25700661)
