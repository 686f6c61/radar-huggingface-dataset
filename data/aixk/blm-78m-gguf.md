# aixk/blm-78m-GGUF

## Resumen

El modelo `aixk/blm-78m-GGUF` es una versión cuantizada en formato GGUF del modelo blm-78m, un modelo de generación de texto multilingüe ultracompacto de 78 millones de parámetros (77.529.728 según los metadatos del Hub). Lo publica el usuario `aixk`, asociado al dominio baar.uk, y está orientado a entornos con recursos muy limitados, como dispositivos de borde, navegadores o sistemas embebidos.

El modelo cubre cinco idiomas: coreano, inglés, japonés, chino simplificado y español. Su tamaño reducido permite ejecutarlo en CPU o en GPU de gama baja con un consumo de memoria mínimo, lo que lo hace interesante para prototipado rápido, tareas de generación de texto sencillas y despliegues donde no es viable cargar modelos de miles de millones de parámetros.

La información pública disponible es escasa: la model card se limita a describir el tamaño, los idiomas y el carácter ultraligero del modelo, sin detallar la arquitectura, el dataset de entrenamiento ni resultados de benchmarks. La licencia no está especificada en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 77.529.728 (78M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | coreano, inglés, japonés, chino simplificado, español |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la model card ni en los metadatos del Hub. Se desconoce si se trata de un transformer decoder-only, una arquitectura híbrida o un modelo con atención lineal, así como el número de capas, la dimensión del modelo o el tamaño de la ventana de contexto.

Tampoco hay datos sobre el entrenamiento: no se indica el número de tokens utilizados, la composición del dataset, si hubo fases de ajuste supervisado, RLHF o DPO, ni qué innovaciones técnicas incorpora. El único dato verificable es el recuento de parámetros (77.529.728) y el tamaño del repositorio (0,4 GB), coherente con un modelo de 78M en formato GGUF junto con sus variantes de cuantización.

## Capacidades

- Generación de texto en cinco idiomas: coreano, inglés, japonés, chino simplificado y español.
- Etiquetado en el Hub como `conversational`, lo que sugiere soporte para diálogo, aunque no se documenta el formato de prompt recomendado.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que indica que puede servirse a través de infraestructura compatible con la API de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades específicas de código o matemáticas.

## Casos de uso

- Prototipado rápido de aplicaciones de chat multilingües: con 78M de parámetros, el modelo puede cargarse en segundos en un portátil y usarse para validar flujos conversacionales antes de migrar a un modelo mayor.
- Despliegue en dispositivos de borde o sistemas embebidos: su tamaño permite ejecución en CPU con llama.cpp u Ollama, sin necesidad de GPU dedicada, en escenarios como asistentes locales sin conexión.
- Generación de texto en navegador o aplicaciones web ligeras: el formato GGUF y el bajo consumo de memoria facilitan su integración en entornos con recursos restringidos.
- Filtrado y clasificación de texto multilingüe en pipelines de datos: puede usarse para tareas auxiliares de etiquetado o resumen breve en los cinco idiomas soportados.
- Educación y experimentación: adecuado para quienes quieren estudiar el comportamiento de modelos pequeños, cuantización GGUF y despliegue local sin infraestructura costosa.
- Servicio de completado de texto de baja latencia en entornos con limitaciones de memoria: útil cuando la prioridad es el tiempo de respuesta y el coste de cómputo, no la calidad máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de 78M de parámetros, las cuantizaciones GGUF típicas ocuparían del orden de decenas a unos pocos cientos de MB, aunque no se detallan las variantes publicadas.
- GPU recomendadas: no se especifican; por tamaño, el modelo es ejecutable en CPU y en GPU de gama baja (por ejemplo, GTX 1650 o superiores), aunque no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, si bien no se documenta.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp, Ollama y servidores compatibles con la API de Hugging Face (endpoints).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| aixk/blm-78m-GGUF | 78M | no disponible | no disponible | GGUF | 5 idiomas, ultraligero |
| Qwen2.5-0.5B-Instruct | 500M | 32K | Apache 2.0 | safetensors, GGUF | Modelo pequeño ampliamente documentado |
| SmolLM2-135M-Instruct | 135M | 8K | Apache 2.0 | safetensors, GGUF | Enfoque en inglés, benchmarks publicados |
| Gemma 2 2B | 2B | 8K | Gemma Terms | safetensors, GGUF | Mayor calidad, requiere más recursos |

La comparativa se ofrece como referencia de categoría; no hay datos de rendimiento del modelo blm-78m que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Ausencia de benchmarks: no hay evidencia publicada sobre calidad, razonamiento o fidelidad en los idiomas soportados.
- Riesgo de alucinación: al tratarse de un modelo de 78M de parámetros, es esperable una capacidad limitada para mantener coherencia en contextos largos y para tareas de razonamiento complejo.
- Contexto desconocido: no se documenta la longitud máxima de contexto, lo que dificulta planificar aplicaciones multi-turno.
- Documentación mínima: la model card no describe el formato de prompt, los tokens especiales ni las variantes de cuantización disponibles.
- Idiomas: aunque se declaran cinco idiomas, no hay evaluación por idioma que confirme un rendimiento homogéneo.
- Sin información sobre sesgos ni datos de entrenamiento, no es posible evaluar riesgos de contenido sesgado o tóxico.

## Enlaces

- Hugging Face: https://huggingface.co/aixk/blm-78m-GGUF
- Sitio oficial del autor: https://baar.uk/model/
- Contacto del autor: admin@baar.uk
