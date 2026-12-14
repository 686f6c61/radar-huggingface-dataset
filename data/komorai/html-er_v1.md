# KomorAI/HTML-er_V1

## Resumen
HTML-er_V1 es un modelo de lenguaje conversacional publicado por KomorAI en Hugging Face, distribuido exclusivamente en formato GGUF y orientado a su ejecución con llama.cpp. Los metadatos del Hub indican una arquitectura Qwen2 y un total de 3.085.938.688 parámetros de pesos, lo que lo sitúa en la categoría de modelos de aproximadamente 3.000 millones de parámetros. El archivo disponible en el repositorio se denomina Qwen2.5-Coder-3B.Q4_K_M.gguf, por lo que el modelo base subyacente es Qwen2.5-Coder-3B, convertido a GGUF mediante Unsloth.

El propósito declarado por el nombre del repositorio (HTML-er) sugiere una especialización en generación o manipulación de HTML, aunque la model card no detalla el proceso de ajuste ni el conjunto de datos empleado. El modelo es relevante como ejemplo de publicación de un derivado de Qwen2.5-Coder en cuantización Q4_K_M para consumo en hardware modesto mediante llama.cpp, con soporte de plantilla Jinja.

La información pública es muy limitada: no se especifican licencia, idiomas, pipeline ni métricas de evaluación, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, según tag `qwen2`) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado: `Qwen2.5-Coder-3B.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La arquitectura corresponde a Qwen2, un transformer decoder-only con atención causal estándar, según el tag `qwen2` del repositorio. El nombre del archivo cuantizado indica que el modelo base es Qwen2.5-Coder-3B, un modelo de código de la familia Qwen2.5 de Alibaba, con aproximadamente 3.000 millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como SFT, RLHF o DPO en el derivado HTML-er_V1.

La única innovación técnica documentada es la conversión a formato GGUF mediante Unsloth, herramienta que facilita la cuantización y el empaquetado para llama.cpp. El repositorio incluye la plantilla Jinja necesaria para el modo conversacional (`--jinja`). No se documentan técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades
- Generación de texto conversacional en formato chat, con soporte de plantilla Jinja.
- Generación y manipulación de código, heredada del modelo base Qwen2.5-Coder-3B, con posible especialización en HTML según el nombre del repositorio (no confirmada en la model card).
- Ejecución local mediante llama.cpp y llama-cli.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso
- Generación de plantillas HTML: el modelo puede producir fragmentos o documentos HTML completos a partir de instrucciones en lenguaje natural, aprovechando su base Qwen2.5-Coder y su ejecución local con llama.cpp para integrarse en herramientas de desarrollo.
- Prototipado de interfaces web: dado su tamaño de 3B en cuantización Q4_K_M, puede ejecutarse en portátiles y usarse para generar maquetas HTML/CSS rápidas en entornos sin GPU dedicada.
- Asistente de edición de código en el editor: mediante llama.cpp y la plantilla Jinja, puede integrarse en extensiones locales que completen o reescriban fragmentos HTML sin enviar datos a la nube.
- Automatización de pipelines de documentación: el modelo puede convertir descripciones estructuradas en páginas HTML para informes o documentación técnica generada en CI.
- Educación y experimentación: adecuado para pruebas de ajuste y cuantización en entornos académicos por su tamaño reducido y formato GGUF estándar.
- Chat conversacional local: el tag `conversational` y la plantilla Jinja permiten desplegarlo como chatbot de propósito general en local, aunque su especialización real no está documentada.
- Evaluación de derivados comunitarios: útil como caso de estudio de conversión con Unsloth y despliegue con llama-cli en flujos de trabajo de MLOps.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 1,9 GB en disco, por lo que la inferencia requiere del orden de 2 a 3 GB de memoria (VRAM o RAM) incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); también funciona en CPU.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf KomorAI/HTML-er_V1 --jinja`), llama-cpp-python; no se documenta compatibilidad explícita con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomorAI/HTML-er_V1 | 3.085.938.688 | no disponible | GGUF (Q4_K_M) | no disponible | Hugging Face |
| Qwen2.5-Coder-3B (base) | ~3B | no disponible en esta ficha | safetensors, GGUF | no disponible en esta ficha | Hugging Face |
| Modelos 3B alternativos (p. ej. Llama 3.2 3B) | ~3B | no disponible en esta ficha | safetensors, GGUF | no disponible en esta ficha | Hugging Face |

La comparativa se limita a parámetros y formato porque no se dispone de datos de contexto, licencia ni benchmarks para HTML-er_V1 en la información proporcionada.

## Limitaciones y advertencias
- La model card no documenta el proceso de ajuste ni el dataset, por lo que la especialización en HTML es una inferencia a partir del nombre y no está verificada.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen2.5-Coder-3B antes de usarlo en producción.
- Idiomas no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en generación de código HTML complejo o con dependencias externas.
- Repositorio con cero descargas y cero likes: no hay evidencia comunitaria de calidad ni de mantenimiento.
- Solo se publica una cuantización (Q4_K_M); no hay versiones de mayor precisión (Q8, FP16) en el repositorio.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en flujos automatizados complejos.

## Enlaces
- Hugging Face: https://huggingface.co/KomorAI/HTML-er_V1
- Unsloth (herramienta de conversión citada en la model card): https://github.com/unslothai/unsloth
