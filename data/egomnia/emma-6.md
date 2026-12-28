# egomnia/emma-6

## Resumen

Emma-6 es un modelo de lenguaje en italiano desarrollado por Egomnia S.p.A., una empresa italiana, con enfoque en soberania tecnologica y experimentacion. Se trata de un transformer decoder-only de aproximadamente 1.550 millones de parametros, disenado para comprension y generacion de texto en italiano como idioma principal. El modelo se ha entrenado desde cero sobre un corpus italiano de aproximadamente 100 GB de texto bruto, equivalente a unos 25.000 millones de tokens tras el preprocesado.

La arquitectura emplea Grouped Query Attention (GQA) con una configuracion 4:1 (32 cabezas de atencion y 8 cabezas clave/valor), SwiGLU como activacion, RMSNorm, RoPE con theta de 500.000 y embeddings compartidos entre entrada y salida. El contexto maximo es de 4.096 tokens y el vocabulario de 64.000 tokens mediante un tokenizer SentencePiece BPE con byte fallback.

El modelo ha pasado por un pipeline de preentrenamiento autorregresivo (90.000 pasos, aproximadamente 141.600 millones de tokens procesados), seguido de Supervised Fine-Tuning (SFT) sobre unos 120.000 ejemplos prompt/respuesta y una etapa final de Direct Preference Optimization (DPO). Su relevancia radica en ser un modelo abierto en italiano construido desde cero, no un fine-tuning sobre modelos existentes, con pesos en PyTorch y ONNX bajo licencia OpenRAIL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, SwiGLU, RMSNorm y RoPE |
| Parametros totales | Aproximadamente 1.550 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos en PyTorch bfloat16 y exportacion ONNX) |
| Idiomas soportados | Italiano |
| Licencia | OpenRAIL |
| Formato de pesos | PyTorch y ONNX |

Detalles adicionales de configuracion: hidden size de 2.048, 32 capas de transformer, 32 cabezas de atencion, 8 cabezas KV, dimension de cabeza de 64, multiplicador de feed-forward de 8/3, dropout 0, embeddings compartidos y RoPE theta de 500.000.

## Arquitectura y entrenamiento

Emma-6 es un transformer decoder-only denso con atencion de consulta agrupada (GQA). La configuracion 4:1 de GQA (32 cabezas Q frente a 8 cabezas K/V) reduce el coste de memoria y computo de la atencion respecto a multi-head attention completa, manteniendo multiples cabezas de consulta. La normalizacion RMSNorm, la activacion SwiGLU y la codificacion posicional RoPE con theta de 500.000 siguen las convenciones habituales de los transformers modernos. Los embeddings de entrada y salida estan compartidos (tied), lo que reduce el numero de parametros en la capa de salida con un vocabulario de 64.000 tokens.

El preentrenamiento se realizo por prediccion autorregresiva del siguiente token con 90.000 pasos de optimizacion, secuencia de 4.096 tokens, bfloat16, FSDP ZeRO-2, gradient checkpointing y acumulacion de gradientes. La tasa de aprendizaje sigue un schedule coseno con warmup lineal, optimizador AdamW con weight decay de 0,1 y gradient clipping. Cada paso de optimizacion equivale a aproximadamente 1,57 millones de tokens, lo que supone unos 141.600 millones de tokens procesados en total, es decir, varias pasadas sobre el corpus de 25.000 millones de tokens. El preprocesado del corpus incluye eliminacion de HTML y URLs, normalizacion Unicode NFKC, normalizacion de espacios, segmentacion en frases y deduplicacion exacta mediante hashing Blake2b de 64 bits.

Tras el preentrenamiento se aplico SFT con loss masking sobre la respuesta (unos 120.000 ejemplos prompt/respuesta, multiples epocas) para mejorar la instruccion, el comportamiento conversacional y la generacion en italiano. Posteriormente se aplico DPO con datos de preferencia que distinguen respuestas preferidas y rechazadas, orientado a mejorar la adherencia a instrucciones, la utilidad y la coherencia conversacional. No se menciona el uso de RLHF con reward model. El entrenamiento se ejecuto sobre NVIDIA H200 (141 GB por GPU).

## Capacidades

- Generacion de texto en italiano con foco en calidad linguistica y coherencia conversacional.
- Instruccion y seguimiento de ordenes tras las etapas de SFT y DPO.
- Conversacion multiturno dentro de la ventana de 4.096 tokens.
- Razonamiento basico y respuesta a preguntas generales en italiano.
- Escritura y reformulacion de textos: resumenes, parafraseo, redaccion asistida.
- Generacion de codigo y matematicas: no documentada de forma explicita en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingue: solo italiano declarado.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente en italiano: el modelo puede gestionar conversaciones multiturno en italiano con un contexto de 4.096 tokens, adecuado para historiales de soporte de longitud moderada y respuestas alineadas mediante SFT y DPO.
- Asistencia a la redaccion en italiano: generacion y reformulacion de correos, articulos y documentacion administrativa, aprovechando el entrenamiento sobre un corpus italiano amplio (100 GB de texto bruto).
- Investigacion linguistica y academica: al ser un modelo entrenado desde cero sobre italiano con tokenizer propio, sirve como base para estudios de representaciones linguisticas y evaluacion de modelos nativos en italiano.
- Punto de partida para fine-tuning especifico de dominio: los pesos PyTorch y la licencia OpenRAIL permiten adaptar el modelo a sectores como legal, sanitario o administracion publica italiana con datos propietarios.
- Prototipado de asistentes conversacionales soberanos: organizaciones que requieren alojar el modelo en infraestructura propia por requisitos de privacidad pueden desplegarlo localmente sin dependencias de APIs extranjeras.
- Evaluacion comparativa de modelos italianos: util como referencia abierta en benchmarks de italiano para comparar con modelos multilingues o fine-tunings de modelos base.
- Generacion de contenido de baja latencia: con 1.550 millones de parametros, el modelo es viable en una sola GPU de gama alta, lo que permite despliegues con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,1 GB solo de pesos (1.550 millones de parametros), mas overhead de activaciones, cache KV y contexto; en la practica, entre 4 y 6 GB para contexto corto.
- En cuantizacion de 8 bits: aproximadamente 1,6 GB de pesos; en 4 bits: aproximadamente 0,8-1 GB de pesos (cuantizacion no documentada oficialmente por el autor, por lo que requiere conversion propia).
- GPU recomendadas: el entrenamiento se realizo sobre NVIDIA H200; para inferencia son suficientes GPUs consumer como RTX 3090, RTX 4090 o incluso GPUs con 8 GB de VRAM en cuantizacion.
- Caben en GPU consumer: si, en RTX 3060 12 GB, RTX 4080, RTX 4090 y similares con margen amplio en bfloat16 o fp16.
- Opciones de despliegue: los pesos estan en PyTorch y ONNX; el despliegue con vLLM, llama.cpp, Ollama o TGI requeriria conversion a los formatos soportados por cada herramienta (GGUF para llama.cpp/Ollama), no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emma-6 (Egomnia) | ~1,55 B | 4.096 | Italiano | OpenRAIL | Hugging Face (PyTorch, ONNX) |
| Modelos italianos abiertos comparables | no disponible | no disponible | Italiano / multilingue | no disponible | no disponible |
| Llama 3.2 1B | 1,24 B | 131.072 | Multilingue (incluye italiano) | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 1.5B | 1,54 B | 32.768 | Multilingue (incluye italiano) | Apache 2.0 | Hugging Face |

Nota: los datos de Llama 3.2 1B y Qwen2.5 1.5B se incluyen como referencia de categoria por tamano; no se dispone de comparativas de rendimiento publicadas para Emma-6 frente a ellos. La comparativa con otros modelos italianos nativos queda como no disponible al no encontrarse alternativas documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con texto italiano, puede heredar sesgos presentes en fuentes italianas (prensa, web, foros) sin filtrado documentado mas alla de la limpieza de formato y deduplicacion.
- Riesgo de alucinacion: es un modelo de 1,55 B con contexto de 4.096 tokens; la generacion de hechos verificables es limitada y no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de contexto: la ventana de 4.096 tokens es corta frente a los estandares actuales (32K-128K), lo que limita tareas de resumen de documentos largos o conversaciones extensas.
- Limitaciones de idioma: solo italiano declarado; el rendimiento en otros idiomas, incluido el castellano, no esta garantizado.
- Restricciones de licencia: OpenRAIL impone restricciones de uso (clausulas de uso aceptable, prohibicion de determinados usos daninos); no es una licencia permisiva tipo Apache o MIT y conviene revisar las clausulas antes de uso comercial.
- Etapa experimental: el autor declara explicitamente que el modelo es experimental y no compite con modelos propietarios de frontera.
- Capacidades no documentadas: no hay informacion sobre tool calling, function calling, agentes ni generacion de codigo, por lo que no debe asumirse su soporte en produccion.
- Formato de despliegue: no se proporcionan archivos GGUF ni recetas de cuantizacion oficiales; el despliegue en herramientas como llama.cpp u Ollama requiere conversion manual.
- Entrenamiento sobre multiples epocas: el modelo vio el corpus aproximadamente 5-6 veces (141.600 millones de tokens sobre 25.000 millones), lo que aumenta el riesgo de sobreajuste respecto a un entrenamiento de una sola pasada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/egomnia/emma-6
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles en la informacion proporcionada.
