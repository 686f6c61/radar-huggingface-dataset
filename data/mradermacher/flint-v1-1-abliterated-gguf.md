# mradermacher/Flint-v1.1-abliterated-GGUF

## Resumen

Flint-v1.1-abliterated-GGUF es una cuantización estática en formato GGUF del modelo Flint-v1.1-abliterated, publicado por el usuario mradermacher a partir del repositorio original de orcarouter. Se trata de un modelo conversacional de aproximadamente 39.800 millones de parámetros (39.785.287.456 según los pesos en safetensors del modelo base), empaquetado en múltiples niveles de cuantización para facilitar su despliegue en hardware con recursos limitados mediante llama.cpp y herramientas compatibles.

El término "abliterated" indica que el modelo ha sido sometido a una técnica de ablación de direcciones de rechazo en el espacio de activaciones, orientada a reducir las negativas del modelo ante determinadas peticiones. Esta ficha describe únicamente el artefacto GGUF publicado; la información sobre el entrenamiento original, la composición del dataset y los detalles de la abliteración no está disponible en la información proporcionada.

La relevancia de este repositorio es práctica: ofrece el modelo en una batería amplia de cuantizaciones (desde Q2_K hasta Q8_0, pasando por IQ4_XS y Q4_K_M) con un tamaño de repositorio de 169,5 GB, lo que permite elegir el equilibrio entre calidad y consumo de memoria según el hardware disponible. La licencia no está especificada en la información disponible, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el formato de pesos; no confirmado) |
| Parametros totales | 39.785.287.456 (~39,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. El dato de parámetros totales (39.785.287.456) procede de los pesos en safetensors del modelo original, y el artefacto aquí descrito es una conversión a GGUF con cuantización estática (metadatos `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), lo que confirma que la conversión se realizó desde pesos en formato Hugging Face.

El sufijo "abliterated" sugiere que el modelo base ha pasado por un proceso de ablación de direcciones de rechazo, una técnica que modifica las activaciones internas para reducir la tendencia del modelo a negarse a responder. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio indica un uso orientado a diálogo multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el artefacto puede servirse mediante infraestructura de endpoints compatible con el formato GGUF.
- Reducción de rechazos: por el proceso de abliteración, se espera una menor tasa de negativas ante peticiones que el modelo original rechazaría; no se documenta el alcance exacto de este efecto.
- Razonamiento y código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local de un modelo de ~40B en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M o IQ4_XS, el modelo puede ejecutarse con llama.cpp en equipos con 24-32 GB de VRAM o con memoria unificada, sin depender de servicios en la nube.
- Experimentación en investigación sobre alineación y rechazo: la variante abliterated permite estudiar cómo cambia el comportamiento del modelo al eliminar direcciones de rechazo, comparándolo con el modelo original.
- Prototipado de asistentes conversacionales: el tag `conversational` y la amplia gama de cuantizaciones permiten iterar rápidamente en entornos de desarrollo con recursos modestos.
- Servido en infraestructura de endpoints: la etiqueta `endpoints_compatible` facilita integrar el modelo en plataformas de inferencia que aceptan GGUF, útil para pruebas de concepto internas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye desde Q2_K hasta Q8_0, lo que permite medir la degradación de calidad por nivel de cuantización en tareas concretas del equipo.
- Fine-tuning o destilación sobre el modelo base: los pesos originales en safetensors del repositorio de orcarouter permiten partir del modelo sin cuantizar para adaptaciones posteriores, usando el GGUF solo para validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (estimación a partir del número de parámetros, no confirmada por el autor):
  - Q2_K: en torno a 15-16 GB.
  - Q3_K_M: en torno a 19-20 GB.
  - Q4_K_M / IQ4_XS: en torno a 23-25 GB.
  - Q5_K_M: en torno a 28-29 GB.
  - Q6_K: en torno a 33-34 GB.
  - Q8_0: en torno a 42-43 GB.
  - x-f16: en torno a 80 GB.
- GPU recomendadas: A100 80 GB o H100 para f16 y Q8_0; A100 40 GB, L40S o RTX 6000 Ada para Q5/Q6; RTX 4090 (24 GB) para Q4_K_M o IQ4_XS con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con cuantizaciones Q4 o inferiores y contexto reducido; en GPUs de 16 GB solo con Q2_K y contexto muy limitado, o mediante offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints compatibles; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-abliterated-GGUF (este) | ~39,8B | no disponible | no disponible | GGUF | Cuantizaciones estaticas de Q2_K a Q8_0 |
| Flint-v1.1-abliterated (original) | ~39,8B | no disponible | no disponible | safetensors | Modelo base sin cuantizar de orcarouter |
| Alternativas de ~40B abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar el uso comercial; es imprescindible consultar el repositorio original de orcarouter antes de cualquier despliegue en producción.
- El proceso de abliteración reduce los rechazos del modelo, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o dañino; no se han documentado evaluaciones de seguridad sobre esta variante.
- Riesgo de alucinación: no cuantificado en la información disponible; como en cualquier modelo de lenguaje, se recomienda verificación humana en aplicaciones críticas.
- La cuantización introduce degradación de calidad respecto al modelo en f16, especialmente en Q2_K y Q3_K_S; no se han publicado evaluaciones comparativas por nivel.
- No se dispone de información sobre la longitud de contexto soportada ni sobre los idiomas cubiertos, lo que limita la planificación de casos de uso multilingües o de contexto largo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- El tamaño del repositorio (169,5 GB) exige espacio en disco considerable si se descargan todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Flint-v1.1-abliterated-GGUF
- Modelo base original: https://huggingface.co/orcarouter/Flint-v1.1-abliterated
