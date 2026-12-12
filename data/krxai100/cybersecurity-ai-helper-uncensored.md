# Krxai100/Cybersecurity-AI-helper-Uncensored

## Resumen

Cybersecurity-AI-helper-Uncensored es un ajuste fino (finetune) del modelo Qwen3.5-4B, publicado por el usuario Krxai100 en Hugging Face. Se distribuye en formato GGUF, cuantizado en Q8_0, y va acompañado de un fichero de proyección multimodal (mmproj) en F16 que habilita el procesamiento de imágenes mediante el binario `llama-mtmd-cli` de llama.cpp. El modelo se presenta como un asistente especializado en ciberseguridad y sin censura ("uncensored"), orientado a conversación y análisis técnico.

El modelo tiene 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) según los metadatos de safetensors, y el repositorio ocupa 5,3 GB, lo que es coherente con una cuantización Q8_0 del modelo de lenguaje más el proyector visual. La arquitectura de referencia es la de Qwen3.5, un transformer denso de la familia Qwen, con capacidades de visión heredadas del modelo base.

Su relevancia es limitada pero concreta: ofrece un modelo pequeño, ejecutable en hardware de consumo, con capacidades multimodales y un sesgo declarado hacia contenido de ciberseguridad sin restricciones de alineamiento. La información publicada por el autor es mínima (no hay detalles de dataset de entrenamiento, licencia ni idiomas), por lo que muchas especificaciones deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con proyector multimodal |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (proyector mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); safetensors referenciados en metadatos |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer denso de aproximadamente 4,3 mil millones de parámetros. Sobre esa base se ha realizado un finetune orientado a conversación y a contenido de ciberseguridad, y posteriormente se ha convertido a GGUF mediante Unsloth, que el autor cita como herramienta de entrenamiento y conversión. El repositorio incluye además un fichero `F16-mmproj.gguf`, que es el proyector visual que permite el uso multimodal con `llama-mtmd-cli`; esto implica que el modelo base incorpora capacidades de visión (vision-language model).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO o qué técnica de alineamiento (o desalineamiento) se aplicó. El autor indica únicamente que el entrenamiento fue "2x faster with Unsloth", sin más detalles técnicos. Tampoco se documenta ninguna innovación de arquitectura propia: se trata de un finetune estándar sobre la arquitectura Qwen3.5.

## Capacidades

- Generación de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja`).
- Procesamiento de imágenes (multimodal) mediante el proyector mmproj y el binario `llama-mtmd-cli`.
- Orientación declarada a tareas de ciberseguridad (análisis, explicación de conceptos, asistencia técnica).
- Modo "uncensored": el autor indica ausencia de restricciones de alineamiento, lo que afecta al tipo de respuestas que produce.
- Ejecución local en CPU/GPU mediante llama.cpp.
- Tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (no se declaran idiomas).

## Casos de uso

- Asistencia en análisis de seguridad: el modelo puede explicar conceptos de ciberseguridad, interpretar trazas y ayudar a redactar informes técnicos, aprovechando su finetune específico en el dominio.
- Revisión de configuraciones y scripts: al estar orientado a seguridad, puede ayudar a identificar malas prácticas en ficheros de configuración o scripts, siempre con validación humana.
- Análisis de capturas o diagramas: gracias al proyector multimodal, puede describir imágenes de pantallas, diagramas de red o capturas de herramientas de seguridad.
- Laboratorios y formación: útil en entornos controlados (CTFs, laboratorios de prácticas) para generar explicaciones y pistas sobre técnicas de seguridad.
- Despliegue local en estaciones de trabajo: con ~4,3 B de parámetros en Q8_0, cabe en GPU de consumo y permite uso offline sin enviar datos a la nube, algo relevante en contextos de seguridad.
- Prototipado de chatbots especializados: sirve como base para experimentar con asistentes de dominio acotado en llama.cpp u Ollama.
- Investigación sobre modelos sin alineamiento: útil para estudiar el comportamiento de modelos "uncensored" en tareas de evaluación de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 de un modelo de ~4,3 B ocupa aproximadamente 4,5-5 GB; con overhead de contexto, se recomienda al menos 6-8 GB de VRAM para GPU, o ejecución en CPU con suficiente RAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en el extremo profesional, A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en Q8_0; con cuantizaciones menores (no publicadas en este repo) cabría en 6 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y por compatibilidad de formato GGUF, potencialmente Ollama u otros runners compatibles; vLLM/TGI no aplican directamente al GGUF publicado.
- Latencia y throughput: no disponibles; dependerán del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cybersecurity-AI-helper-Uncensored | ~4,3 B | no disponible | Sí (mmproj) | no disponible | GGUF en HF |
| Qwen3.5-4B (base) | ~4,3 B | no disponible | Según variante | según Qwen | HF |
| Qwen2.5-3B / 7B | 3 B / 7 B | hasta 128K (según variante) | No en todas | Apache 2.0 (típico) | HF |
| Llama 3.2 3B | 3 B | 128K | Sí (variante 11B/90B) | Llama license | HF |

La comparación es aproximada: al no publicarse benchmarks ni licencia, no es posible establecer una comparación de rendimiento rigurosa. Frente a los modelos base de Qwen o Llama, la diferencia principal es el finetune de dominio y la ausencia declarada de alineamiento.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial; debe consultarse al autor antes de cualquier despliegue en producción.
- Modelo "uncensored": puede generar contenido dañino, instrucciones peligrosas o material ilegal; requiere filtros y supervisión si se expone a usuarios.
- Riesgo elevado de alucinación: es un modelo pequeño (~4,3 B) y no se documenta su entrenamiento ni evaluaciones.
- Sin información sobre sesgos, idiomas ni contexto máximo; el comportamiento multilingüe es incierto.
- El uso en ciberseguridad debe limitarse a entornos autorizados y con fines defensivos o formativos.
- El repositorio tiene muy poca tracción (79 descargas, 2 likes) y no hay garantía de mantenimiento o soporte.
- La model card es mínima; no hay documentación de dataset, evaluación ni limitaciones por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Krxai100/Cybersecurity-AI-helper-Uncensored
- Unsloth (herramienta citada): https://github.com/unslothai/unsloth
- llama.cpp (backend de ejecución): https://github.com/ggml-org/llama.cpp
