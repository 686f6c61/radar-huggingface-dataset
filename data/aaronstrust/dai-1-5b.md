# AaronsTrust/DAI-1.5B

## Resumen

DAI-1.5B es una cuantización en formato GGUF del modelo Qwen/Qwen2.5-1.5B-Instruct, publicada por el usuario AaronsTrust bajo el identificador AaronsTrust/DAI-1.5B. El modelo conserva la arquitectura y los pesos del Qwen2.5-1.5B-Instruct original (1.543.714.304 parámetros, transformer decoder-only denso) y se distribuye empaquetado para su uso con llama.cpp, lo que permite inferencia en CPU y en GPUs de gama baja sin necesidad de frameworks pesados.

La relevancia de esta publicación es limitada y muy específica: se trata de un artefacto de cuantización de un modelo base ya existente, no de un modelo entrenado desde cero. Su utilidad principal es el despliegue local en entornos con recursos restringidos mediante llama.cpp u Ollama, manteniendo el comportamiento conversacional del Qwen2.5-1.5B-Instruct original.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es "damnit-commercial-1.0", una licencia personalizada que no debe confundirse con la licencia Apache 2.0 del modelo base Qwen2.5-1.5B-Instruct, y cuyos términos comerciales no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para esta cuantizacion) |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | damnit-commercial-1.0 (licencia personalizada; el modelo base es Apache 2.0) |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención de tipo causal estándar, normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos con la cabeza de salida (tied embeddings). No hay innovaciones arquitectónicas propias de esta publicación, ya que DAI-1.5B es una conversión de pesos a GGUF, no un modelo reentrenado.

No se dispone de información sobre el proceso de cuantización concreto (herramienta utilizada, nivel de cuantización Q4_K_M, Q5_K_M, Q8_0, etc.), ni sobre datos de entrenamiento adicionales, RLHF o DPO aplicados por el autor de la cuantización. Toda la información de entrenamiento relevante corresponde al modelo base Qwen2.5-1.5B-Instruct, cuyo detalle no se incluye en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas sencillos de matemáticas y lógica.
- Generación de código en lenguajes habituales, con calidad limitada por el tamaño de 1.5B parámetros.
- Soporte de instrucciones y formato chat (ChatML) del modelo base.
- Inferencia en CPU mediante llama.cpp, sin necesidad de GPU.
- Compatibilidad con endpoints (tag endpoints_compatible) para servir el modelo vía API.
- Capacidades multilingües limitadas: la model card declara únicamente inglés, aunque el modelo base Qwen2.5 tiene cobertura multilingüe amplia no confirmada en esta cuantización.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en esta publicación.

## Casos de uso

- Inferencia local en portátiles sin GPU: al estar en formato GGUF, el modelo puede ejecutarse en CPU con llama.cpp, lo que permite prototipar asistentes conversacionales en máquinas sin acelerador gráfico.
- Despliegue en dispositivos de borde: con 1.5B parámetros y cuantización GGUF, cabe en equipos con 2-4 GB de RAM, adecuado para Raspberry Pi de gama alta o mini-PC.
- Chatbot de soporte offline: para entornos aislados (air-gapped) donde no se puede llamar a una API externa, el modelo puede servir respuestas conversacionales básicas mediante un servidor llama.cpp local.
- Generación de texto asistida en editores: integración vía API compatible con OpenAI (endpoints_compatible) para autocompletado o reescritura de párrafos cortos en inglés.
- Clasificación y etiquetado de texto ligero: uso del modelo como extractor de respuestas cortas en pipelines de procesamiento por lotes en CPU.
- Pruebas de integración de llama.cpp: útil como modelo de referencia pequeño para validar pipelines de cuantización, servidores de inferencia y herramientas de evaluación antes de escalar a modelos mayores.
- Educación y experimentación: permite a estudiantes ejecutar un LLM real en hardware modesto para estudiar comportamiento, prompts y limitaciones de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 1,5 y 2,5 GB para cuantizaciones de 4-5 bits; alrededor de 3 GB para cuantización de 8 bits (estimación basada en el tamaño del repo de 2,6 GB y los 1.543 M de parámetros; niveles exactos no disponibles).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060) puede alojar el modelo en cuantización Q4; en A100/H100 el modelo ocupa una fracción mínima de memoria y queda limitado por ancho de banda, no por capacidad.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer con 4 GB o más de VRAM, y también en CPU.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama (si se importa el GGUF), servidores compatibles con la API de OpenAI (tag endpoints_compatible), llama-cpp-python.
- Latencia y throughput: no disponibles en la información proporcionada. En CPU, con 1.5B parámetros, es razonable esperar decenas de tokens por segundo en hardware moderno, pero no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DAI-1.5B | 1.543 M | No disponible | damnit-commercial-1.0 | GGUF | Gated en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.543 M | 32.768 tokens (segun model card del base) | Apache 2.0 | Safetensors | Publico en Hugging Face |
| Llama-3.2-1B-Instruct | 1.240 M | 128.000 tokens | Llama 3.2 Community License | Safetensors, GGUF | Publico (con aceptacion de licencia) |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 tokens | Apache 2.0 | Safetensors, GGUF | Publico en Hugging Face |

La comparativa se limita a parámetros, contexto y licencia, ya que no hay datos de benchmarks para DAI-1.5B. Frente al Qwen2.5-1.5B-Instruct original, DAI-1.5B añade el formato GGUF pero impone una licencia personalizada y acceso restringido, lo que en la práctica lo hace menos conveniente que el modelo base para la mayoría de usos.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que complica la automatización de descargas y el uso en CI/CD.
- Licencia "damnit-commercial-1.0": licencia personalizada cuyos términos no están detallados; no se garantiza el uso comercial sin revisar el texto completo. El modelo base Qwen2.5-1.5B-Instruct es Apache 2.0, pero esta cuantización cambia la licencia.
- Idioma: la model card declara únicamente inglés, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinación: al ser un modelo de 1.5B parámetros, la tasa de alucinación es mayor que en modelos de mayor tamaño; no es adecuado para tareas de alta precisión sin verificación.
- Contexto: no se confirma la longitud de contexto efectiva en esta cuantización; el modelo base soporta hasta 32.768 tokens, pero no hay garantía de que la conversión GGUF lo preserve íntegramente.
- Sin datos de benchmarks ni de evaluación independiente: no hay evidencia publicada del rendimiento de esta cuantización concreta.
- Cero descargas y cero likes en el momento de la consulta: no hay señal de uso comunitario que valide la calidad de la conversión.
- Fecha de creación futura (2026-12-08): metadato anómalo que sugiere posible error de publicación o repositorio de prueba; conviene verificar la integridad de los pesos antes de usarlos en producción.
- Modelo pequeño: no apto para razonamiento complejo, matemáticas avanzadas ni generación de código de calidad industrial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AaronsTrust/DAI-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp (librería de inferencia): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue alternativo): https://ollama.com
