# awais22/hunar-qwen3-1.7b-career-coach-kaggle

## Resumen

Hunar-qwen3-1.7b-career-coach-kaggle es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B, publicado por el usuario awais22 en Hugging Face. El modelo está especializado, según su nombre, en tareas de orientación profesional ("career coach"), y se distribuye principalmente en formato GGUF cuantizado Q4_K_M para su uso con llama.cpp y Ollama. El entrenamiento y la conversión a GGUF se realizaron con la herramienta Unsloth, según indica la propia model card.

Se trata de un modelo de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), lo que lo sitúa en la categoría de modelos pequeños, aptos para ejecución en hardware de consumo. Al derivar de Qwen3-1.7B, hereda la arquitectura transformer densa de la familia Qwen3, aunque la información publicada no detalla las características específicas del ajuste ni los datos utilizados.

La relevancia de este modelo es limitada en el momento de redactar esta ficha: cuenta con cero descargas y cero "likes", no declara licencia ni idiomas soportados, y la model card es prácticamente una plantilla generada automáticamente por Unsloth. Debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3-1.7B, un transformer denso de la familia Qwen3 desarrollada por Alibaba. La model card no proporciona detalles sobre la composición del dataset de ajuste fino, el número de tokens utilizados, ni si se emplearon técnicas de RLHF, DPO o supervisión directa. Tampoco se especifica si se congelaron capas o se aplicó LoRA/QLoRA, aunque el uso de Unsloth sugiere habitualmente técnicas de ajuste eficiente en parámetros.

La única información técnica concreta es que el entrenamiento y la conversión a GGUF se realizaron con Unsloth, y que se publica un único archivo cuantizado Q4_K_M. No se documentan innovaciones técnicas adicionales, ni configuraciones de decodificación, ni detalles sobre el tokenizador o la ventana de contexto efectiva tras el ajuste.

## Capacidades

- Generación de texto conversacional, presumiblemente orientada a temáticas de orientación profesional y desarrollo de carrera, según el nombre del modelo.
- Soporte de plantilla de chat mediante el flag `--jinja` en llama.cpp, lo que permite usar el formato de conversación de Qwen3.
- Compatibilidad con llama.cpp y Ollama para despliegue local.
- Soporte de tool calling / function calling: no confirmado en la información disponible (Qwen3 base lo soporta, pero no se verifica en este ajuste).
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no disponibles.
- Modo "thinking" (etiquetas think): no confirmado en este ajuste.

## Casos de uso

- Asistente conversacional de orientación profesional: el modelo puede mantener diálogos multi-turno sobre búsqueda de empleo, preparación de entrevistas o redacción de currículos, aprovechando su ajuste específico en temática de carrera.
- Prototipado rápido en local: gracias a su tamaño de 1,7B y su cuantización Q4_K_M (aproximadamente 1 GB), permite experimentar con un chatbot especializado en hardware modesto sin depender de APIs externas.
- Generación de borradores de cartas de presentación y perfiles profesionales: útil como herramienta de asistencia para redactar textos de búsqueda de empleo.
- Integración en aplicaciones de escritorio o móviles mediante llama.cpp: su reducido tamaño permite empaquetarlo en aplicaciones locales con requisitos de hardware mínimos.
- Educación y demostraciones: adecuado para talleres o tutoriales sobre fine-tuning y despliegue de modelos con Unsloth, llama.cpp y Ollama.
- Base para nuevos ajustes: puede servir como punto de partida para experimentos de personalización en el dominio de recursos humanos, dado su bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB con la cuantización Q4_K_M publicada; en torno a 3,5 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060 o superiores ofrecen margen suficiente. Para FP16, se recomienda al menos 4-6 GB de VRAM.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (incluye Modelfile), y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hunar-qwen3-1.7b-career-coach-kaggle | 1,7B | no disponible | no disponible | Hugging Face (GGUF) |
| Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | Apache 2.0 (según Qwen) | Hugging Face |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms of Use | Hugging Face |

La comparación con el Qwen3-1.7B original es la más directa: este ajuste hereda su arquitectura pero añade especialización en orientación profesional, a costa de una licencia no declarada y una documentación muy limitada. Frente a Llama 3.2 1B y Gemma 2 2B, el modelo de awais22 ofrece un tamaño similar pero carece de información pública sobre contexto, licencia e idiomas, lo que dificulta una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial está permitido, lo que supone un riesgo legal importante para producción.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas.
- Ventana de contexto no disponible: se desconoce el límite efectivo tras el ajuste.
- Riesgo de alucinación: como todo modelo de 1,7B, es propenso a generar información incorrecta, especialmente en consejos profesionales específicos.
- Sesgos conocidos: no documentados; al derivar de Qwen3, puede heredar sesgos del corpus original.
- Documentación mínima: la model card es una plantilla de Unsloth sin información sobre datos de entrenamiento, evaluación o limitaciones.
- Sin tracción comunitaria: cero descargas y cero "likes" en el momento de la consulta, lo que reduce la posibilidad de validación externa.
- Un solo archivo GGUF (Q4_K_M): no se ofrecen otras cuantizaciones ni pesos en safetensors listos para uso directo, aunque el repo incluye safetensors según los tags.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/awais22/hunar-qwen3-1.7b-career-coach-kaggle
- Unsloth (herramienta de entrenamiento y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- Qwen3 (familia base): https://huggingface.co/Qwen
