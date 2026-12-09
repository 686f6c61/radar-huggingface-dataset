# mradermacher/DexAI-3.6-GGUF

## Resumen

DexAI-3.6-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo base DexAI-3.6, publicada por el usuario mradermacher, conocido por distribuir versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo original lo desarrolla rajarshisomvanshi y, por la información disponible, se trata de un modelo conversacional de aproximadamente 7.600 millones de parámetros (7,615,616,512 según los pesos en safetensors), lo que lo sitúa en la categoría de modelos de tamano medio aptos para hardware de consumo.

La relevancia de esta publicación es fundamentalmente práctica: al ofrecer múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de F16 e IQ4_XS), permite desplegar el modelo en una amplia gama de configuraciones de memoria, desde GPUs de gama media hasta sistemas con CPU y RAM limitada. Sin embargo, la información pública es muy escasa: no se especifican licencia, idiomas, arquitectura detallada ni datos de entrenamiento, por lo que esta ficha debe interpretarse con cautela y muchos campos quedan marcados como no disponibles.

La ficha se centra en lo que sí puede verificarse: el tamano del modelo, el conjunto de cuantizaciones ofrecidas, el formato de pesos y las implicaciones prácticas de despliegue. Cualquier dato sobre rendimiento, entrenamiento o capacidades específicas más allá de lo conversacional no puede confirmarse con la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, no confirmado) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base DexAI-3.6. Por el recuento de parámetros (~7,6 B) y la etiqueta "conversational", es razonable suponer una arquitectura transformer decoder-only orientada a diálogo, pero esto no está confirmado en la documentación disponible. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o instrucción supervisada.

Lo que sí está documentado es el proceso de cuantización: la model card indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere una conversión desde pesos Hugging Face a GGUF mediante la herramienta de cuantización de llama.cpp, generando cuantizaciones estáticas (no dinámicas) con los tipos K-quant e I-quant habituales. No se mencionan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional: el tag "conversational" indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Despliegue local: al estar en formato GGUF, es compatible con llama.cpp, Ollama y otros runners que consumen este formato.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en una GPU de consumo de 8-12 GB de VRAM para probar flujos de diálogo sin depender de APIs externas.
- Despliegue en entornos con recursos limitados: la cuantización Q2_K o IQ4_XS permite ejecutar el modelo en sistemas con poca memoria, útil para demos o pruebas de concepto en portátiles.
- Integración en pipelines de llama.cpp: al ser GGUF, puede incorporarse en aplicaciones C++ o Python que usen llama-cpp-python para generar respuestas en local.
- Servicio de chat autoalojado: con Q8_0 o F16 en una GPU de 16-24 GB, se puede montar un endpoint conversacional privado para uso interno, evitando enviar datos a terceros.
- Evaluación comparativa de cuantizaciones: el amplio conjunto de quants permite medir la degradación de calidad entre Q2_K y Q8_0 en tareas de diálogo, útil para investigación sobre cuantización.
- Base para fine-tuning o experimentación: partiendo del modelo original en safetensors, se puede adaptar a dominios concretos y luego recuantizar con el mismo esquema para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamano de ~7,6 B y cuantización):
  - F16: ~15-16 GB
  - Q8_0: ~8-9 GB
  - Q6_K: ~6,5-7 GB
  - Q5_K_M: ~5,5-6 GB
  - Q4_K_M: ~4,5-5 GB
  - Q3_K_M: ~3,5-4 GB
  - Q2_K: ~2,5-3 GB
  - IQ4_XS: ~4-4,5 GB
- GPU recomendadas: RTX 4090 (24 GB) para F16/Q8_0 sin problemas; RTX 3080/4070 (10-12 GB) para Q5/Q6; RTX 3060 (12 GB) o GPUs de 8 GB para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, en la mayoría de configuraciones con cuantizaciones Q4 y superiores; Q2_K e IQ4_XS permiten incluso GPUs de 4-6 GB o ejecución parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere también despliegue vía endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base (licencia, contexto, rendimiento) para establecer una comparativa rigurosa. Se indica "no disponible". Como referencia de categoría, modelos de ~7 B en GGUF como Llama 3.1 8B o Mistral 7B ocupan un nicho similar, pero no se puede confirmar equivalencia de rendimiento sin benchmarks.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor del modelo base antes de usarlo en producción.
- Idiomas no documentados: no hay garantía de calidad en castellano u otros idiomas distintos del que se usó en el entrenamiento (desconocido).
- Riesgo de alucinación: inherente a los modelos generativos de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados; al no conocerse el dataset de entrenamiento, no se pueden evaluar sesgos específicos.
- Contexto desconocido: no se indica la longitud de ventana, lo que limita el diseño de aplicaciones con conversaciones largas.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- Modelo base de autor individual: sin garantías de mantenimiento, soporte ni actualizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DexAI-3.6-GGUF
- Modelo base: https://huggingface.co/rajarshisomvanshi/DexAI-3.6
