# heabsy/Qwen3.8-27B-Uncensored

## Resumen

Qwen3.8-27B-Uncensored es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B publicado por el usuario heabsy en Hugging Face. Se trata de una variante "abliterated" y "uncensored", es decir, un modelo al que se le han eliminado o atenuado los mecanismos de rechazo aprendidos durante el alineamiento, con el objetivo de que responda sin las restricciones típicas de seguridad de los modelos comerciales. El modelo conserva la arquitectura y el pipeline del original: es un modelo multimodal de tipo image-text-to-text, basado en la familia qwen3_5, con 27.781.427.952 parámetros totales (unos 27,8 mil millones) y pesos en safetensors.

El modelo está pensado para investigación sobre alineamiento, evaluación de sesgos y experimentación con modelos sin censura, así como para tareas de razonamiento, tool calling y contexto largo que hereda del modelo base. Declara soporte de inglés y multilingüe, y se distribuye bajo una licencia propia denominada "heabsy-model-license", con acceso restringido (gated) que obliga a aceptar condiciones en Hugging Face antes de la descarga.

La relevancia de esta ficha es doble: por un lado, documenta un caso de finetune no oficial sobre un modelo base de gran tamaño; por otro, advierte de que los datos disponibles son escasos (2 descargas, 0 likes, sin benchmarks publicados), por lo que cualquier evaluación de producción debe hacerse con cautela y verificación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5, pipeline image-text-to-text) |
| Parámetros totales | 27.781.427.952 (~27,8 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el modelo base declara soporte de contexto largo; el valor exacto no se especifica) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (license:other) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-27B |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamaño del repo | 55,6 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen/Qwen3.8-27B, por lo que hereda la arquitectura del modelo base de la familia qwen3_5, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). El número de parámetros totales confirmado por los safetensors es de 27.781.427.952. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO en el finetune; la model card solo declara las etiquetas "uncensored", "abliterated", "reasoning", "tool-calling", "long-context" y "conversational".

La innovación declarada es la eliminación de los mecanismos de rechazo (abliteration) respecto al modelo base, manteniendo las capacidades de razonamiento, tool calling y contexto largo. No se documentan detalles técnicos del proceso de abliteration (capas intervenidas, direcciones de rechazo eliminadas, dataset utilizado) ni métricas de degradación respecto al original. Tampoco se especifica si el ajuste afectó a la torre de visión o solo al decodificador de texto.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta "conversational").
- Razonamiento explícito (etiqueta "reasoning"; la model card menciona etiquetas think, sin que se detalle su formato exacto).
- Tool calling / function calling (etiqueta "tool-calling").
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Soporte de contexto largo (etiqueta "long-context"; longitud exacta no disponible).
- Capacidades multilingües (etiquetas "en" y "multilingual").
- Respuestas sin censura ni rechazos aprendidos (etiqueta "uncensored"/"abliterated").
- No se documentan capacidades de audio ni de agentes multi-paso más allá de lo que implica el tool calling.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo se comporta un LLM sin mecanismos de rechazo, comparándolo con el Qwen3.8-27B original para medir el efecto de la abliteration en sesgos y utilidad.
- Evaluación de sesgos y robustez: útil para probar prompts adversariales y analizar qué contenidos genera un modelo sin censura, en entornos controlados de laboratorio.
- Generación de código y razonamiento técnico: al conservar las capacidades del modelo base, puede emplearse en tareas de programación y resolución de problemas, con la advertencia de que no hay benchmarks que confirmen el rendimiento tras el finetune.
- Asistente conversacional de dominio cerrado: en despliegues internos donde el operador asume la responsabilidad del contenido, puede gestionar diálogos multi-turno con contexto largo.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre información de capturas, diagramas o documentos escaneados, siempre que se valide la calidad de la torre de visión tras el ajuste.
- Tool calling en pipelines internos: integración en flujos que requieren llamadas a funciones (APIs, bases de datos) gracias a la etiqueta tool-calling heredada.
- Experimentación con contexto largo: análisis de documentos extensos o historiales de conversación largos, sujeto a confirmar la ventana real soportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales para este finetune, ni comparación con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55,6 GB solo para pesos (27,8 B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 64-80 GB de VRAM.
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB, o múltiples GPU (por ejemplo, 2× A100 40 GB con tensor parallelism).
- Cuantización: no se publican variantes GGUF/AWQ/GPTQ; para caber en GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) sería necesario cuantizar a 4 bits (unos 14-16 GB), lo que requiere generar los pesos cuantizados a partir de los safetensors originales.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados para este finetune y requerirían verificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| heabsy/Qwen3.8-27B-Uncensored | ~27,8 B | no disponible | heabsy-model-license | Gated | Finetune uncensored/abliterated |
| Qwen/Qwen3.8-27B (base) | ~27,8 B | no disponible en esta ficha | licencia del modelo base | Según el repo original | Modelo original alineado, con rechazos |
| Otros finetunes uncensored de la familia Qwen | variable | variable | variable | variable | No se dispone de datos concretos verificables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido dañino, ilegal o sexualmente explícito; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Sin benchmarks: no hay evidencia publicada de que el finetune conserve las capacidades del modelo base; la abliteration puede degradar razonamiento y tool calling.
- Sesgos: al eliminar los rechazos, es probable que afloren sesgos del dataset de entrenamiento con mayor facilidad; no se documentan evaluaciones de sesgo.
- Alucinación: riesgo inherente a los LLM, no cuantificado para este finetune.
- Licencia "heabsy-model-license": licencia personalizada no estándar; es imprescindible revisar sus términos antes de cualquier uso comercial, y además hereda las condiciones del modelo base Qwen.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Idiomas: solo se declaran inglés y multilingüe de forma genérica; no hay evaluación por idioma, incluido el castellano.
- Contexto: la longitud exacta no está documentada; no debe asumirse la del modelo base sin verificación.
- Madurez: 2 descargas y 0 likes indican un modelo sin validación por la comunidad; no se recomienda en producción sin auditoría propia.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
