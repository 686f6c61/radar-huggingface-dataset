# Beinsezii/llama-quants-ministral-3b

## Resumen

Beinsezii/llama-quants-ministral-3b es un repositorio de cuantizaciones GGUF del modelo Ministral 3B de Mistral AI, publicado por el usuario Beinsezii bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una coleccion de pesos convertidos a practicamente todos los formatos de cuantizacion soportados por llama.cpp, con el objetivo de servir como material de referencia para benchmarks y pruebas de rendimiento entre tipos de cuantizacion.

El modelo base es Ministral 3B, un transformer decoder-only de aproximadamente 3.429 millones de parametros. El repositorio incluye 27 variantes que van desde BF16 sin perdida hasta Q1_0, pasando por formatos de coma flotante de 8 y 4 bits (F8_E4M3, NVFP4, MXFP4) y las familias K-quant e I-quant de llama.cpp. Esta diversidad lo convierte en un banco de pruebas util para medir el impacto de la cuantizacion en calidad, velocidad y uso de memoria sobre un mismo modelo de referencia.

Su relevancia actual es practica: permite a desarrolladores e investigadores comparar el comportamiento de un modelo pequeno (3B) bajo distintos esquemas de compresion sin tener que generar las cuantizaciones ellos mismos. El tamano del repositorio (63 GB) refleja la acumulacion de todas las variantes. No se dispone de informacion sobre el pipeline, los idiomas soportados ni datos de entrenamiento especificos en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Ministral 3B de Mistral AI) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, F8_E4M3, Q6_K, Q5_1, Q5_K, Q5_0, Q4_1, NVFP4, Q4_K, Q4_0, IQ4_NL, MXFP4, IQ4_XS, Q3_K, IQ3_S, IQ3_XXS, Q2_K, IQ2_S, IQ2_XS, Q2_0, TQ2_0, IQ2_XXS, IQ1_M, TQ1_0, IQ1_S, Q1_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico repo con multiples variantes etiquetadas) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye el modelo Ministral 3B de Mistral AI convertido a formato GGUF y cuantizado con las herramientas de llama.cpp. La arquitectura subyacente es un transformer decoder-only de aproximadamente 3,4 mil millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base.

La aportacion tecnica del repositorio es la cobertura exhaustiva de tipos de cuantizacion: incluye formatos de coma flotante de bajo ancho (F8_E4M3, NVFP4, MXFP4), la familia K-quant (Q2_K a Q6_K), la familia I-quant (IQ1_S a IQ4_XS), los formatos legacy (Q4_0, Q5_0, Q5_1, Q4_1, Q8_0) y los formatos ternarios/binarios experimentales (TQ1_0, TQ2_0, Q1_0, Q2_0). Esta variedad permite estudiar la degradacion de calidad y el ahorro de memoria en un rango amplio de regimenes de compresion sobre el mismo modelo.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento general y respuesta a instrucciones heredados del modelo base Ministral 3B.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que las variantes pueden servirse mediante infraestructura compatible con la API de Hugging Face.
- Ejecucion local via llama.cpp: todas las variantes estan en GGUF y pueden cargarse con llama.cpp, Ollama u otros runners compatibles.
- Comparacion de cuantizaciones: capacidad practica de ejecutar el mismo modelo bajo 27 esquemas de precision distintos para evaluar calidad y velocidad.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Benchmarking de cuantizaciones: usar las variantes Q8_0, Q6_K, Q4_K e IQ2_XS para medir la perdida de calidad (perplejidad, tareas de razonamiento) frente al coste en bits, tal como sugiere el ejemplo de `llama bench` de la model card.
- Evaluacion de formatos de bajo ancho: probar NVFP4, MXFP4 y F8_E4M3 para determinar cual ofrece mejor relacion calidad/memoria en GPUs con soporte nativo de estos tipos.
- Despliegue en hardware limitado: seleccionar IQ1_S o Q1_0 para ejecutar un modelo de 3B en dispositivos con muy poca RAM o VRAM, aceptando la perdida de calidad asociada.
- Pruebas de regresion en pipelines de inferencia: comparar el comportamiento de distintas cuantizaciones sobre el mismo prompt set para detectar que variantes son aptas para produccion.
- Prototipado de asistentes conversacionales: usar Q4_K o Q5_K como base para un chatbot local en una estacion de trabajo con GPU de consumo.
- Investigacion sobre cuantizacion: analizar la degradacion por capas o por tipo de tensor comparando los pesos BF16 con las variantes comprimidas.
- Educacion y demostraciones: mostrar en talleres como cambia el tamano y la calidad de un modelo segun el esquema de cuantizacion elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye un ejemplo de invocacion de `llama bench` para comparar variantes, pero no aporta cifras de rendimiento ni de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la variante. BF16 requiere aproximadamente 6,9 GB solo para pesos (3,43B x 2 bytes); Q8_0 ronda los 3,6 GB; Q4_K aproximadamente 2 GB; IQ2_XS cerca de 1 GB; Q1_0 por debajo de 1 GB. Hay que sumar la memoria de la cache KV, que depende del contexto.
- GPU recomendadas: para BF16 y Q8_0, una RTX 3090/4090 (24 GB) o A100/H100 son suficientes y dejan margen para contexto largo. Para Q4_K y Q5_K basta con una GPU de 8-12 GB.
- Cabe en GPU de consumo: si. Practicamente todas las variantes por debajo de Q8_0 caben en tarjetas de 6-8 GB (RTX 3060, RTX 4060, etc.); las variantes IQ1/IQ2 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp (nativo), Ollama, servidores compatibles con GGUF y cualquier runner que soporte los tipos de cuantizacion incluidos. Los formatos NVFP4 y MXFP4 requieren soporte especifico del backend.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Beinsezii/llama-quants-ministral-3b | 3,43B | no disponible | Apache 2.0 | GGUF (27 variantes) | Repo de cuantizaciones para benchmarking |
| Ministral 3B (Mistral AI) | 3,43B | no disponible | no disponible | safetensors | Modelo base original |
| Llama 3.2 3B | 3,2B | 128k (segun model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar |
| Qwen2.5 3B | 3,1B | 32k (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con licencia permisiva |

Los datos de contexto y licencia de los modelos comparados provienen de sus respectivas model cards publicas y no de la informacion proporcionada en esta busqueda; conviene verificarlos antes de usarlos en produccion.

## Limitaciones y advertencias

- Las variantes de muy baja precision (Q1_0, IQ1_S, IQ1_M, TQ1_0, Q2_0) degradan notablemente la calidad; no son recomendables para uso en produccion salvo experimentacion.
- El repositorio es una recopilacion de cuantizaciones, no un modelo con model card tecnica detallada: faltan datos de entrenamiento, contexto, idiomas y evaluaciones.
- Riesgo de alucinacion inherente al modelo base de 3B; no se han publicado evaluaciones especificas en este repo.
- No se dispone de informacion sobre sesgos conocidos del modelo base en la documentacion proporcionada.
- Aunque la licencia del repo es Apache 2.0, conviene verificar los terminos del modelo base Ministral 3B de Mistral AI antes de un uso comercial, ya que la licencia del derivado no siempre coincide con la del original.
- El tamano del repo (63 GB) implica descargas grandes si se clonan todas las variantes; se recomienda descargar solo el archivo GGUF concreto que se necesite.
- Los formatos NVFP4, MXFP4 y F8_E4M3 requieren hardware y versiones de llama.cpp con soporte para esos tipos; en backends antiguos pueden no cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beinsezii/llama-quants-ministral-3b
- Modelo base Ministral 3B (Mistral AI): no disponible en la informacion proporcionada
- llama.cpp (repositorio oficial): no disponible en la informacion proporcionada
- Documentacion de cuantizaciones GGUF: no disponible en la informacion proporcionada
