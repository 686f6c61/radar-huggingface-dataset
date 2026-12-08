# mradermacher/tinyllama-medical-chat-v1.3-GGUF

## Resumen

TinyLlama Medical Chat v1.3 es un ajuste fino del modelo TinyLlama orientado a conversaciones de tematica medica, publicado originalmente por el usuario falan42 en Hugging Face. El repositorio aqui descrito es una recopilacion de cuantizaciones GGUF estaticas producidas por mradermacher, un conocido publicador de versiones cuantizadas de modelos open source, que permite ejecutar el modelo en hardware modesto mediante llama.cpp y herramientas compatibles.

El modelo parte de la arquitectura TinyLlama, un transformer decoder-only de aproximadamente 1.100 millones de parametros, disenado para inferencia eficiente en CPU y GPUs de consumo. Su tamano reducido lo hace adecuado para prototipado rapido, entornos con recursos limitados y experimentacion con dominios especializados como el sanitario, aunque con las limitaciones propias de un modelo de esta escala.

La relevancia de esta ficha radica en que documenta una cuantizacion practica de un modelo de dominio medico de bajo coste. No obstante, la informacion publicada por el autor de las cuantizaciones es minima: no se detallan datos de entrenamiento, licencia ni benchmarks, por lo que muchas especificaciones deben marcarse como no disponibles. Se recomienda precaucion antes de cualquier uso en contextos reales de salud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en TinyLlama) |
| Parametros totales | 1.100.048.384 (1,1 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a TinyLlama, un transformer decoder-only con atencion causal, basado en la familia Llama y disenado para ser entrenado e inferido con recursos reducidos. El modelo base del que parte este ajuste es falan42/tinyllama-medical-chat-v1.3, un fine-tuning de TinyLlama orientado a conversaciones medicas en ingles. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino.

El repositorio documentado aqui no contiene el modelo original, sino las cuantizaciones GGUF generadas por mradermacher a partir de los pesos en safetensors. Segun la model card, se trata de cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1) y no se han publicado versiones con imatrix ni ponderadas en el momento de la redaccion. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a tematica medica segun el ajuste fino del modelo base.
- Respuesta a preguntas de dominio sanitario dentro de los limites de un modelo de 1,1 B de parametros.
- Conversacion multi-turno basica, sujeta a la ventana de contexto del modelo base (no documentada en esta ficha).
- Inferencia en CPU y GPU de consumo gracias a las cuantizaciones GGUF de 0,5 a 2,3 GB.
- Compatibilidad con endpoints y herramientas que aceptan formato GGUF (llama.cpp, Ollama, entre otras).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado de asistentes de triaje informativo: el modelo puede generar respuestas orientativas en ingles sobre sintomas comunes en entornos de demostracion, siempre con supervision humana y sin valor clinico.
- Educacion y divulgacion sanitaria: util para generar explicaciones simplificadas de conceptos medicos basicos en cuadernos o chatbots educativos de bajo coste.
- Pruebas de concepto en entornos con hardware limitado: al ocupar entre 0,5 y 1,3 GB en cuantizaciones habituales, permite desplegar un chatbot medico de demostracion en una Raspberry Pi o en un portatil sin GPU.
- Evaluacion de pipelines de cuantizacion: sirve como caso de estudio para comparar calidad entre Q2_K, Q4_K_M y Q8_0 en un dominio especializado.
- Generacion de borradores de texto sanitario en ingles: apoyo a la redaccion de resumenes o fichas informativas, siempre con revision profesional.
- Investigacion sobre sesgos en modelos medicos pequenos: su tamano permite ejecutar experimentos reproducibles en multiples configuraciones de cuantizacion.
- Integracion en demos con llama.cpp u Ollama: adecuado para talleres y pruebas internas donde no se requiere precision clinica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB (Q2_K) hasta 1,3 GB (Q8_0) para los pesos; el f16 requiere unos 2,3 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; tarjetas como GTX 1650, RTX 3050, RTX 4090 o A100 pueden ejecutarlo sin problema, aunque el modelo no aprovecha la capacidad de GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tinyllama-medical-chat-v1.3-GGUF (este) | 1,1 B | no disponible | no disponible | GGUF en HF |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens (segun model card publica de TinyLlama) | Apache 2.0 (segun model card publica de TinyLlama) | safetensors y GGUF |
| Phi-2 | 2,7 B | 2.048 tokens (segun model card publica de Phi-2) | MIT (segun model card publica de Phi-2) | safetensors y GGUF |
| Gemma-2B | 2 B | 8.192 tokens (segun model card publica de Gemma) | Terminos de uso de Gemma | safetensors y GGUF |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; los datos de contexto y licencia de este modelo no estan disponibles en la informacion proporcionada. En terminos de rendimiento, no se pueden establecer comparaciones numericas sin benchmarks publicados.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion: un modelo de 1,1 B ajustado en dominio medico puede generar afirmaciones incorrectas con apariencia de verosimilitud; no debe usarse como fuente clinica.
- Sesgos conocidos: no documentados, pero heredados del dataset de ajuste fino y del corpus de entrenamiento de TinyLlama, no auditados en esta ficha.
- Limitacion de idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Ventana de contexto no documentada: puede ser insuficiente para conversaciones largas o documentos extensos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base (falan42/tinyllama-medical-chat-v1.3) antes de cualquier despliegue.
- Cuantizaciones estaticas sin imatrix: la calidad puede degradarse notablemente en Q2_K y Q3_K, segun advierte el propio autor.
- Ausencia de benchmarks: no hay evidencia publicada de rendimiento en tareas medicas estandar.
- Uso en produccion sanitaria: desaconsejado sin validacion clinica, supervision humana y cumplimiento normativo (por ejemplo, MDR o RGPD en la UE).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/tinyllama-medical-chat-v1.3-GGUF
- Modelo base: https://huggingface.co/falan42/tinyllama-medical-chat-v1.3
- Pagina de descargas del autor: https://hf.tst.eu/model#tinyllama-medical-chat-v1.3-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
