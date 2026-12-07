# mradermacher/StreamAPD-8B-GGUF

## Resumen

StreamAPD-8B es un modelo multimodal de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) especializado en comprensión de vídeo en streaming y en interacción proactiva. Está desarrollado por Alexislhb (modelo base `Alexislhb/StreamAPD-8B`) y la versión aquí documentada es la cuantización GGUF publicada por mradermacher, un conocido empaquetador de cuantizaciones para la comunidad. El modelo se distribuye con licencia Apache 2.0.

La propuesta del modelo es procesar flujos de vídeo continuos y decidir de forma proactiva cuándo intervenir (proactive interaction), en lugar de limitarse a responder a consultas puntuales sobre un fotograma o un clip cerrado. Esto lo orienta a aplicaciones de asistencia en directo, monitorización y agentes que observan una señal de vídeo y actúan en el momento adecuado. La model card solo declara el idioma inglés y no ofrece detalles sobre arquitectura interna, datos de entrenamiento ni longitud de contexto.

Esta ficha documenta la versión GGUF, que facilita el despliegue en llama.cpp y entornos compatibles con cuantizaciones K-quant, con un rango de 3,4 GB (Q2_K) a 16,5 GB (f16), además de los ficheros mmproj necesarios para el procesamiento multimodal. Al tratarse de una cuantización del modelo base, las capacidades y limitaciones heredan las del original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vídeo-lenguaje; detalles internos no publicados en la información disponible) |
| Parámetros totales | 8.190.735.360 (8,2 B aprox.) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj en f16 y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Por las etiquetas de la model card (`video-llm`, `streaming-video`, `multimodal`, `proactive-interaction`) se trata de un modelo de lenguaje multimodal que combina un codificador visual con un modelo de lenguaje para procesar secuencias de vídeo continuas. El repositorio incluye ficheros `mmproj` (proyección multimodal) separados, lo que confirma la presencia de un componente visual acoplado al LLM.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o instrucción específica para la interacción proactiva. La model card de la cuantización no aporta innovaciones técnicas adicionales más allá de la propia tarea de streaming y la capacidad de intervención proactiva, que constituye el rasgo diferencial frente a modelos de vídeo offline.

## Capacidades

- Comprensión de vídeo en streaming: procesa flujos de vídeo continuos en lugar de clips cerrados.
- Interacción proactiva: el modelo puede decidir cuándo intervenir sobre la señal de vídeo sin una consulta explícita del usuario.
- Procesamiento multimodal: combina entrada visual (a través del proyector mmproj) con entrada de texto.
- Generación de texto conversacional en inglés.
- Soporte de cuantizaciones GGUF para inferencia local.
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; la interacción proactiva sugiere comportamiento tipo agente, pero no se documenta formalmente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales adicionales (modo thinking, audio, visión estática): no disponible.

## Casos de uso

- Asistencia en directo por vídeo: el modelo puede observar un flujo continuo (por ejemplo, una retransmisión o una videollamada) y emitir comentarios o alertas proactivas cuando detecta eventos relevantes, aprovechando su entrenamiento específico en streaming.
- Monitorización de seguridad en tiempo real: integrado en un pipeline de cámaras, el modelo puede analizar la señal y generar avisos cuando se identifica una situación anómala, sin necesidad de consultas manuales.
- Soporte a personas con discapacidad visual: descripción proactiva de escenas en directo, avisando de cambios u obstáculos relevantes a medida que ocurren en el flujo de vídeo.
- Moderación de contenido en emisiones en vivo: análisis continuo de un stream para detectar contenido inapropiado y señalarlo al operador en el momento.
- Agentes conversacionales con contexto visual: un asistente que mantiene una conversación mientras observa una señal de vídeo (por ejemplo, guiando una reparación o un tutorial en directo) y ofrece ayuda contextual.
- Investigación en interacción proactiva: base para experimentos académicos sobre cuándo y cómo debe intervenir un modelo multimodal en flujos continuos, gracias a su licencia Apache 2.0 y a las cuantizaciones ligeras para prototipado en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del LLM, sin contar el proyector visual ni el estado de vídeo):
  - Q2_K: ~3,4 GB.
  - Q4_K_M: ~5,1 GB (recomendado para equilibrio calidad/velocidad).
  - Q5_K_M: ~6,0 GB.
  - Q6_K: ~6,8 GB.
  - Q8_0: ~8,8 GB.
  - f16: ~16,5 GB.
- Proyector multimodal adicional: ~0,9 GB (mmproj-Q8_0) o ~1,3 GB (mmproj-f16).
- GPU consumer: cabe en GPUs con 8 GB o más de VRAM usando cuantizaciones Q4 o Q5; con 12-16 GB se puede usar Q8_0 o f16. Una RTX 4090 (24 GB) permite f16 con holgura.
- GPU profesionales: A100, H100 y similares no son necesarias para el modelo cuantizado, pero aportan mayor throughput si se sirve en producción.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; el modelo base en safetensors requiere transformers. No se confirma soporte de vLLM o TGI para esta variante GGUF.
- Latencia y throughput: no disponible en la información proporcionada. El procesamiento de vídeo en streaming añade coste por fotograma que depende del codificador visual y del hardware.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| StreamAPD-8B (esta ficha) | 8,2 B | no disponible | Apache 2.0 | GGUF / safetensors | Vídeo en streaming e interacción proactiva |
| Alternativas de vídeo-LLM de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos web y de vídeo es probable que herede sesgos de esas fuentes; no hay información oficial al respecto.
- Riesgo de alucinación: como todo LLM, puede generar descripciones o intervenciones incorrectas sobre el contenido del vídeo; en aplicaciones críticas se requiere verificación humana.
- La longitud de contexto no está documentada, lo que dificulta dimensionar la ventana de vídeo que puede procesar de forma fiable.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base (`Alexislhb/StreamAPD-8B`) por si añade condiciones adicionales.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- No se dispone de información sobre tool calling, agentes o razonamiento multi-paso, por lo que no debe asumirse su disponibilidad en producción.
- El procesamiento de vídeo en streaming puede introducir latencia y consumo de memoria adicionales no reflejados en el tamaño de los pesos.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/mradermacher/StreamAPD-8B-GGUF
- Modelo base: https://huggingface.co/Alexislhb/StreamAPD-8B
- Página de descargas de mradermacher para este modelo: https://hf.tst.eu/model#StreamAPD-8B-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher: https://www.nethype.de/
