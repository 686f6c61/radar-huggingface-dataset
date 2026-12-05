# mradermacher/SatellaCortex-35B-A3B-v0.1-GGUF

## Resumen

SatellaCortex-35B-A3B-v0.1 es un modelo de lenguaje conversacional de tipo mezcla de expertos (MoE) desarrollado por el usuario EphAsad, publicado originalmente en Hugging Face. La versión aquí descrita es una conversión a formato GGUF realizada por mradermacher, pensada para su uso en herramientas de inferencia local como llama.cpp u Ollama. El nombre del modelo indica 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, aunque el dato real de safetensors del repositorio GGUF asciende a 56.376.690.560 parámetros totales, una discrepancia que conviene tener en cuenta.

El modelo se presenta como conversacional y su repo GGUF incluye una colección amplia de cuantizaciones estáticas (desde Q2_K hasta Q8_0, además de IQ4_XS y F16), lo que facilita su despliegue en hardware de consumo. La model card original no aporta información sobre arquitectura detallada, datos de entrenamiento, licencia ni idiomas soportados, por lo que buena parte de las especificaciones técnicas quedan como no disponibles.

La relevancia de esta ficha es principalmente práctica: permite identificar qué cuantizaciones están disponibles, estimar requisitos de hardware y advertir de las lagunas de información antes de evaluar el modelo en producción. No hay descargas ni likes registrados en el momento de la consulta, lo que sugiere un modelo muy reciente o de baja difusión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), según nomenclatura A3B; detalles no disponibles |
| Parámetros totales | 56.376.690.560 (dato real de safetensors); el nombre indica 35B |
| Parámetros activos | ~3B (según nomenclatura A3B); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible solo confirma que se trata de un modelo de tipo mezcla de expertos, a juzgar por la nomenclatura "35B-A3B" (parámetros totales y activos). No se dispone de detalles sobre el número de expertos, la estrategia de enrutamiento, el tipo de atención ni innovaciones técnicas concretas. Tampoco hay información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La conversión a GGUF ha sido realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estáticas. El repositorio ocupa 203,8 GB, coherente con un modelo de más de 56.000 millones de parámetros en múltiples formatos.

## Capacidades

- Generación de texto conversacional (el tag principal es "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere uso vía API compatible con OpenAI.
- Razonamiento multi-turno: no confirmado por falta de documentación.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs de consumo con 24-48 GB de VRAM, útil para prototipado sin depender de la nube.
- Chat conversacional autoalojado: el tag "conversational" y el formato GGUF lo hacen adecuado para asistentes en local mediante llama.cpp u Ollama, con control total de los datos.
- Evaluación comparativa de modelos MoE: sirve como banco de pruebas para estudiar el comportamiento de arquitecturas con ~3B parámetros activos frente a modelos densos de tamaño similar.
- Integración en pipelines con API compatible: el tag "endpoints_compatible" facilita conectarlo a frameworks que esperan una API estilo OpenAI para tareas de generación de texto.
- Experimentación académica: al ser una conversión GGUF de un modelo reciente, permite analizar el impacto de la cuantización en la calidad de las respuestas.
- Pruebas de robustez y alucinación: útil para medir el comportamiento de un modelo sin documentación pública antes de adoptarlo en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: F16 requeriría aproximadamente 113 GB; Q8_0 unos 60 GB; Q6_K unos 46 GB; Q5_K_M unos 39 GB; Q4_K_M unos 34 GB; Q3_K_M unos 26 GB; Q2_K unos 19 GB; IQ4_XS unos 31 GB (estimaciones a partir de 56.376 millones de parámetros, sin margen para caché KV).
- GPU recomendadas: H100 80 GB o A100 80 GB para F16 y Q8_0; A100 40 GB o dos RTX 4090 para Q4_K_M y Q5_K_M; RTX 4090 24 GB solo para Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K y Q3_K_S en GPUs de 24 GB; Q4_K_M requiere 32-48 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia o con especificaciones verificables.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no hay información sobre sesgos, datos de entrenamiento ni evaluación de seguridad.
- Discrepancia entre el nombre (35B) y los parámetros reales de safetensors (56,38B), lo que puede inducir a error en la planificación de recursos.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar el modelo base original.
- Idiomas no especificados: el rendimiento en castellano es desconocido.
- Riesgo de alucinación no evaluado por falta de benchmarks.
- Contexto máximo desconocido: limita la planificación de aplicaciones con ventanas largas.
- Cero descargas y likes: modelo sin validación comunitaria, lo que aumenta el riesgo en producción.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en modelos MoE.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SatellaCortex-35B-A3B-v0.1-GGUF
- Modelo base: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1
