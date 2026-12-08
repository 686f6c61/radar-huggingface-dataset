# aoleg/gemma-4-31B-it-uncensored-heretic-v2.basalt

## Resumen

Gemma 4 31B IT Uncensored Heretic v2 en formato Basalt es una conversión de pesos del checkpoint BF16 afinado por llmfan46 sobre el modelo base Gemma 4 31B de Google, eliminando los mecanismos de rechazo y alineación restrictiva del modelo original (proceso conocido como "abliteration" o "decensoring"). El autor de esta conversión, aoleg, empaqueta el modelo en el formato propietario de Basalt, un motor de inferencia local optimizado exclusivamente para GPUs NVIDIA con arquitectura Blackwell (sm_120).

El archivo es autocontenido: incluye los pesos cuantizados, el tokenizer, la plantilla de chat, el drafter de asistente de Google (para decodificación especulativa) y la torre de visión. Esto significa que el modelo conserva las capacidades multimodales del Gemma 4 original. La relevancia de esta ficha radica en que documenta un caso de cuantización para un runtime de nicho (Basalt 0.6.0 o superior), con licencia Apache 2.0 y sin datos públicos de benchmarks ni de uso.

Se trata de un modelo de 31 000 millones de parámetros, probablemente con arquitectura transformer densa (no se especifica MoE), derivado de la familia Gemma 4 de Google. La información pública disponible es muy limitada: no hay pipeline declarado, no se listan idiomas soportados y el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4 de Google; no se detalla en la model card) |
| Parametros totales | 31 000 millones (31B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion propietaria del formato Basalt (no se especifica el esquema exacto, p. ej. int4/int8); el checkpoint de origen es BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivo autocontenido para el motor Basalt; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B IT, un transformer denso de Google entrenado con datos multimodales (texto e imagen, dado que el paquete incluye torre de visión). Sobre ese checkpoint, llmfan46 aplicó un proceso de "heretización" o abliteration que elimina direcciones de activación asociadas a rechazos y respuestas condicionadas por alineación, dando lugar a la variante uncensored. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original, ya que la model card no lo detalla.

La innovación técnica destacable de este paquete es la integración del drafter de asistente de Google, que permite decodificación especulativa dentro del motor Basalt para acelerar la generación. Además, el diseño del runtime mantiene los pesos en la VRAM de la GPU y el embedding de tokens en RAM del sistema, lo que reduce la huella de memoria en la tarjeta. El formato Basalt exige la versión 0.6.0 o superior del motor y está restringido a GPUs NVIDIA Blackwell (sm_120).

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct (IT), con plantilla de chat incluida.
- Razonamiento y matemáticas: capacidades heredadas de Gemma 4 31B IT, aunque sin benchmarks públicos que las cuantifiquen en esta variante.
- Generación de código: presumiblemente conservada del modelo base, no verificada en esta conversión.
- Visión: incluye la torre de visión empaquetada, por lo que admite entrada de imágenes.
- Decodificación especulativa: integra el drafter de asistente de Google para acelerar la inferencia.
- Sin censura: el proceso heretic elimina los rechazos del modelo alineado, permitiendo respuestas sobre temas que el Gemma original declinaría.
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Capacidades multilingües: no disponibles (no se listan idiomas).

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo frente a uno alineado, comparando respuestas sobre temas sensibles en entornos controlados.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas adultos o controvertidos que el Gemma original rechazaría, con la torre de visión para descripciones de imágenes.
- Análisis de imágenes en local: al incluir la torre de visión, puede describir o extraer información de capturas, diagramas o fotografías en un flujo totalmente offline sobre una GPU Blackwell.
- Prototipado de asistentes conversacionales privados: despliegue local con API compatible con OpenAI y Anthropic que ofrece Basalt, útil para entornos sin conexión o con requisitos estrictos de privacidad.
- Evaluación de runtimes de inferencia: caso de prueba para medir el rendimiento de Basalt 0.6.0 con decodificación especulativa en tarjetas sm_120 frente a otros motores como vLLM o llama.cpp.
- Red teaming y pruebas de robustez: generación de prompts adversarios y respuestas sin filtro para auditar sistemas de moderación o clasificadores de seguridad.
- Fine-tuning posterior: al estar bajo Apache 2.0, sirve como punto de partida para ajustes específicos de dominio, aunque el formato Basalt requiere conversión previa a safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; un modelo de 31B en cuantización de 4 bits requiere típicamente entre 18 y 22 GB, pero el esquema exacto de Basalt no se especifica. El embedding de tokens se aloja en RAM del sistema, lo que reduce algo la presión sobre la VRAM.
- GPU compatibles: exclusivamente NVIDIA Blackwell (sm_120), es decir, generación RTX 50xx y GPUs de centro de datos Blackwell (B100/B200). No funciona en Ampere, Ada Lovelace ni Hopper.
- ¿Cabe en GPU de consumo? Probablemente sí en una RTX 5090 (32 GB de VRAM) si la cuantización es de 4 bits, pero no hay confirmación oficial ni cifras publicadas.
- Opciones de despliegue: únicamente el motor Basalt 0.6.0 o superior. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles. La decodificación especulativa mediante el drafter de Google debería mejorar el throughput respecto a decodificación autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| aoleg/gemma-4-31B-it-uncensored-heretic-v2.basalt | 31B | no disponible | Apache 2.0 | Basalt (solo Blackwell) | Variante sin censura, vision, drafter especulativo |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v2 | 31B | no disponible | Apache 2.0 (segun checkpoint) | safetensors BF16 | Checkpoint de origen, requiere conversion para otros motores |
| Gemma 4 31B IT (Google) | 31B | no disponible | Gemma Terms (no Apache 2.0) | safetensors, GGUF (comunidad) | Modelo alineado original, con rechazos |
| Modelos 30-34B abliterated de la comunidad (p. ej. variantes Qwen) | 30-34B | variable | variable | safetensors, GGUF | Alternativas sin censura con mayor ecosistema de runtimes |

## Limitaciones y advertencias

- El proceso heretic elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o explícitamente sensible sin filtro. No apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación: al eliminar mecanismos de alineación, también puede reducirse la cautela del modelo al admitir incertidumbre; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: hereda los sesgos del dataset de entrenamiento de Gemma 4, sin que se documente ningún filtrado adicional en esta variante.
- Compatibilidad restringida: solo funciona en GPUs NVIDIA Blackwell con Basalt 0.6.0 o superior. No hay soporte para CUDA en arquitecturas anteriores, ROCm, Apple Silicon ni CPU.
- Formato propietario: no es safetensors ni GGUF, lo que dificulta la inspección, la conversión y el uso con herramientas estándar del ecosistema.
- Idiomas y contexto no documentados: se desconoce la ventana de contexto efectiva y la cobertura lingüística de esta conversión.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 de Google está sujeto a los Gemma Terms; conviene verificar la compatibilidad de licencias antes de un despliegue comercial.
- Repositorio sin tracción: cero descargas y cero likes, sin issues ni validación comunitaria; el soporte y la reproducibilidad no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aoleg/gemma-4-31B-it-uncensored-heretic-v2.basalt
- Checkpoint de origen (llmfan46): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v2
- Perfil del autor de la conversión: https://huggingface.co/aoleg
