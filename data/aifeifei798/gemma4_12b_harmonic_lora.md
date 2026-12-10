# aifeifei798/gemma4_12b_harmonic_lora

## Resumen

Gemma-4-12B-Harmonic-LoRA es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-12B-it-qat-q4_0-unquantized`, un Gemma-4 de 12.000 millones de parametros en su variante instruct con cuantizacion QAT. Lo desarrolla el usuario independiente aifeifei798 y su propuesta es poco convencional: en lugar de mejorar el modelo con mas datos o RLHF, introduce un filtrado frecuencial en el eje de secuencia de las proyecciones de atencion mediante una DCT-II por bloques de 8 tokens, aplicada durante el entrenamiento con un estimador de gradiente recto (STE). El autor sostiene que este filtrado actua como un regularizador cognitivo en tiempo de inferencia que reduce la "charla generica" y mejora la profundidad de razonamiento en decodificacion voraz.

El modelo es relevante ahora por dos motivos. Primero, por la economia de recursos: el adaptador se entrena en 100 pasos (unos 6 minutos) sobre una unica RTX 5090 D de 32 GB, con un dataset pequeno y curado (`HuggingFaceH4/no_robots`). Segundo, porque propone una hipotesis tecnica concreta y verificable sobre los picos de atencion y el sobreajuste a tokens outliers, algo que la comunidad puede reproducir o refutar con el codigo publicado en `flashcodec-kv`.

Conviene leerlo con cautela: la evidencia presentada es una comparacion cualitativa en un unico prompt de generacion de codigo, no un conjunto de benchmarks estandarizados. El repositorio pesa 0,1 GB (solo pesos del adaptador) y esta etiquetado exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-4) con adaptador LoRA y filtros DCT-II/STE en proyecciones K y V |
| Parametros totales | 12.000 millones (modelo base); el adaptador LoRA no declara recuento propio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento; la del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | Base en QAT q4_0 (segun el identificador del modelo base); adaptador en safetensors sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un Gemma-4 de 12B en variante instruct, descrito por el autor como "Unified Multimodal / Causal LM", con cuantizacion aware training en q4_0. Sobre el se entrena un LoRA de rango 16, alpha 32 y dropout 0,05 sobre los modulos `q_proj` y `o_proj`, mientras que las proyecciones K y V se interceptan con filtros DCT-STE diferenciables en los 88 modulos de atencion activos. El entrenamiento usa AdamW con learning rate 1e-4, warmup lineal, batch efectivo de 8 (batch 1 x 8 pasos de acumulacion), contexto de 512 tokens con gradient checkpointing y 100 pasos totales en una RTX 5090 D.

La innovacion tecnica es el llamado Harmonic-QAT: en cada forward pass, las proyecciones K y V se trocean en bloques de 8 tokens, se proyectan sobre una base ortonormal DCT-II de 8 coeficientes, se cuantizan simetricamente a 8 bits por fila de frecuencia (separando la componente DC de las componentes AC) y se reconstruyen por IDCT con un estimador de gradiente recto para que el gradiente atraviese la cuantizacion. El autor afirma que el resultado es un "temporal noise shaping" que reparte el jitter de alta frecuencia en paquetes de coseno suaves, forzando a la atencion a mirar flujos semanticos de baja frecuencia en lugar de coincidencias de tokens aisladas. No se documentan etapas de RLHF ni DPO; el dataset es unicamente `HuggingFaceH4/no_robots`, demostraciones humanas en ingles.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Gemma-4 instruct.
- Razonamiento y generacion de codigo, con enfasis declarado en completitud funcional bajo presupuestos de tokens ajustados.
- Escritura creativa y estilistica: el autor reporta metaforas literarias sostenidas y humor seco en decodificacion voraz.
- Hereda las capacidades del modelo base (segun el autor, arquitectura multimodal unificada), aunque el adaptador se entrena solo con texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; depende del modelo base y no se valida en el adaptador.
- Soporte de agentes y razonamiento multi-paso: no evaluado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo con presupuesto de tokens estricto: el autor demuestra que el adaptador completa una clase `RingBuffer` entera (con `append()`, `get_all()` y `__len__()`) dentro de 384 tokens nuevos, mientras que el base trunca la salida. Encaja en pipelines donde el coste por token es critico.
- Asistentes conversacionales con tono no corporativo: el filtrado frecuencial busca evitar cliches y respuestas de manual, util para productos de marca con voz propia.
- Escritura creativa y copy publicitario: la preservacion de metaforas multicapa sin romper el registro es adecuada para generacion de narrativa corta y textos de marketing.
- Prototipado rapido de variantes de modelo: el coste de entrenamiento (6 minutos en una GPU consumer) permite iterar sobre el adaptador para experimentar con estilos o tareas concretas sin reentrenar el base.
- Investigacion sobre atencion y KV-cache: el codigo de `flashcodec-kv` sirve como banco de pruebas para estudiar picos de atencion y cuantizacion por frecuencia.
- Educacion y demostraciones tecnicas: ejemplo reproducible de QAT con STE sobre LoRA en hardware de consumo, util en cursos y talleres.
- Evaluacion comparativa de decodificacion voraz: escenario controlado para medir si el filtrado DCT reduce el sobreajuste a n-gramas genericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato empirico es una comparacion cualitativa en un prompt de generacion de codigo con `max_new_tokens=384` y decodificacion voraz:

| Metrica / aspecto | Gemma-4-12B-it base | Harmonic-QAT LoRA (100 pasos) |
|---|---|---|
| Completitud funcional | Fallo / truncado; consume el presupuesto en docstrings y termina a mitad de `get_all()`; no genera `__len__()` | Completo y ejecutable al 100%; implementa `append()`, `get_all()` y `__len__()` |
| Presupuesto de tokens | Agotado antes de terminar | Ajustado al limite de 384 tokens |

Esta tabla refleja una unica evaluacion del autor y no constituye evidencia estadistica. No hay mediciones de latencia, throughput ni calidad agregada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB; el modelo base en q4_0 ronda los 7-8 GB de pesos, mas overhead de contexto y activaciones. Con contexto de 512 tokens, cabe holgadamente en 12 GB.
- GPU recomendadas: RTX 5090 D (usada para entrenar), RTX 4090, RTX 4080, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas en cuantizacion q4_0; en 8 GB puede requerir cuantizaciones adicionales del adaptador o del base.
- Opciones de despliegue: carga via PEFT sobre el base en Hugging Face Transformers; el autor menciona `llama.cpp` en el contexto del KV-cache, aunque no se documenta una ruta GGUF del adaptador. vLLM y TGI no estan validados en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo tarda unos 6 minutos en una RTX 5090 D, dato que no extrapola a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Harmonic-LoRA | 12B (base) + LoRA | 512 en entrenamiento | LoRA con filtrado DCT-II en atencion | Apache 2.0 | Hugging Face (23 descargas) |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | No disponible | Instruct QAT q4_0 | Gemma Terms (segun modelo base) | Hugging Face |
| Adaptadores LoRA convencionales sobre Gemma-4 | 12B (base) + LoRA | Depende del entrenamiento | Fine-tuning estandar supervisado | Variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Evidencia empirica minima: la mejora se demuestra con un unico prompt y sin benchmarks estandarizados; el resultado puede no generalizar.
- Entrenamiento muy corto: 100 pasos sobre un dataset pequeno limitan la cobertura de dominios y estilos.
- Solo ingles: el repositorio declara exclusivamente `en`; el rendimiento en castellano no esta validado.
- Contexto de entrenamiento de 512 tokens: aunque el base soporte mas, el adaptador no se ha expuesto a secuencias largas y puede degradarse fuera de ese rango.
- Riesgo de alucinacion: heredado del modelo base; el filtrado frecuencial no lo mitiga y podria enmascararlo con un tono mas seguro.
- Sesgos: el dataset `no_robots` es curado y humano, pero no se documenta analisis de sesgos del adaptador.
- Licencia: el adaptador es Apache 2.0, pero el uso comercial depende de los terminos del modelo base Gemma, que pueden imponer restricciones adicionales.
- Tool calling y agentes: no validados; no asumir su funcionamiento en produccion sin pruebas propias.
- Reproducibilidad: requiere el codigo de `flashcodec-kv` y la implementacion exacta del STE para replicar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aifeifei798/gemma4_12b_harmonic_lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Codigo y mecanismo (flashcodec-kv): https://github.com/aifeifei798/flashcodec-kv
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- DOI de la model card: https://doi.org/10.57967/hf/11235
