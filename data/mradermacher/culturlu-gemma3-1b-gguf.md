# mradermacher/CulTURLU-Gemma3-1B-GGUF

## Resumen

CulTURLU-Gemma3-1B-GGUF es la version cuantizada en formato GGUF del modelo CulTURLU-Gemma3-1B, desarrollado originalmente por el grupo ytu-ce-cosmos y empaquetado por mradermacher. Se trata de un ajuste fino de Gemma 3 de 1.000 millones de parametros orientado a contenido cultural y conversacional en turco e ingles, con licencia Gemma.

El modelo resuelve la necesidad de disponer de un asistente ligero especializado en turco que pueda ejecutarse en hardware modesto mediante llama.cpp u otros motores compatibles con GGUF. Al estar cuantizado en multiples precisiones (desde Q2_K hasta f16), permite desplegar el modelo en CPUs, GPUs de consumo o entornos con poca VRAM, manteniendo el soporte bilingue turco-ingles.

Su relevancia actual radica en la escasez de modelos abiertos de tamano reducido con buen desempeño en turco y en la facilidad de integracion en aplicaciones locales, ya que el formato GGUF es compatible con herramientas como llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3, segun el nombre del modelo base) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion estatica del modelo base ytu-ce-cosmos/CulTURLU-Gemma3-1B, que a su vez deriva de la familia Gemma 3 de Google. La arquitectura subyacente es un transformer decoder-only con aproximadamente 1.000 millones de parametros, segun los metadatos del Hub. No se dispone de informacion detallada sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

El proceso de cuantizacion realizado por mradermacher es estatico (quantize_version 2, output_tensor_quantised 1), sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion. Se ofrecen doce variantes de cuantizacion con tamanos que van desde 0,8 GB (Q2_K, Q3_K_S, IQ4_XS) hasta 2,1 GB (f16).

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Contenido orientado a tematica cultural turca (segun los tags del modelo: turkish, culture).
- Soporte de conversaciones multi-turno (tag conversational).
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Capacidades de razonamiento, codigo o matematicas: no disponibles de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y multi-step reasoning: no disponible.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local en turco: el modelo puede gestionarse mediante llama.cpp u Ollama en equipos de consumo para mantener conversaciones multi-turno en turco sin conexion a internet, gracias a su tamano reducido (~1 GB en Q4_K_M).
- Chatbot de atencion al cliente en turco: integrable en aplicaciones web o moviles mediante un backend local con llama.cpp, ofreciendo respuestas en turco con baja latencia en hardware modesto.
- Prototipado rapido de aplicaciones culturales: util para experimentar con generacion de texto sobre tematica cultural turca en fase de desarrollo, sin necesidad de infraestructura GPU dedicada.
- Educacion y aprendizaje de turco: puede emplearse como asistente de practica conversacional en entornos educativos, ejecutandose en portatiles sin GPU.
- Investigacion sobre modelos pequenos bilingues: sirve como punto de partida para estudiar el comportamiento de modelos de ~1B en tareas bilingues turco-ingles y comparar con otras alternativas.
- Despliegue en entornos con recursos limitados: al caber en menos de 1 GB en cuantizaciones Q4, es adecuado para dispositivos edge, Raspberry Pi o contenedores con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,2 GB para cuantizaciones Q2_K a Q8_0; ~2,1 GB para f16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CulTURLU-Gemma3-1B-GGUF | ~1B | no disponible | tr, en | gemma | GGUF |
| Gemma 3 1B (Google) | ~1B | no disponible | multilingue | gemma | safetensors, GGUF |
| Llama 3.2 1B | ~1,2B | no disponible | multilingue | Llama | safetensors, GGUF |
| Qwen2.5 1.5B | ~1,5B | no disponible | multilingue | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un ajuste fino sobre Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en todos los modelos de ~1B; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: solo soporta turco e ingles; el contexto maximo no esta documentado en la informacion disponible.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial (terminos de uso de Gemma de Google); es necesario revisar dichos terminos antes de un despliegue en produccion.
- Caveat importante: las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- No hay cuantizaciones ponderadas ni imatrix disponibles, lo que puede afectar la calidad relativa frente a otras cuantizaciones del mismo tamano.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/CulTURLU-Gemma3-1B-GGUF
- Modelo base: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-1B
- Pagina de descargas del autor: https://hf.tst.eu/model#CulTURLU-Gemma3-1B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
