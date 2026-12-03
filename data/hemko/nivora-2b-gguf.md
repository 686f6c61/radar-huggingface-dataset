# hemko/nivora-2b-gguf

## Resumen

Nivora 2B (GGUF) es una redistribución sin modificación de pesos del modelo LiquidAI/LFM3-Omni-2B, publicada por el usuario hemko en formato GGUF para su uso en la aplicación Nivora, un asistente de IA privado y local-first. El modelo original fue desarrollado por Liquid AI y combina capacidades de texto, visión y audio en una arquitectura de aproximadamente 1.730 millones de parámetros. Esta versión GGUF facilita la ejecución local en dispositivos móviles y de escritorio mediante llama.cpp, sin necesidad de infraestructura en la nube.

El repositorio incluye tres artefactos: una cuantización Q4_K_M de aproximadamente 1,1 GB pensada como opción por defecto para móvil y escritorio, una versión F16 de unos 3,5 GB para máxima calidad en escritorio, y un proyector multimodal (mmproj) de aproximadamente 292 MB que habilita las capacidades de visión y audio. Al tratarse de una redistribución, las capacidades técnicas, el entrenamiento y el rendimiento son los del modelo base LFM3-Omni-2B de Liquid AI.

La relevancia de esta ficha radica en que ofrece un punto de entrada práctico para desplegar un modelo omni (texto, visión y audio) de tamaño reducido en hardware de consumo, con la salvedad de que la licencia LFM Open v1.0 impone restricciones al uso comercial gratuito para empresas con facturación anual superior a 10 millones de dólares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base LiquidAI/LFM3-Omni-2B) |
| Parámetros totales | 1.728.801.600 (dato de safetensors del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (~1,1 GB) y F16 (~3,5 GB); proyector mmproj Q4_K_M (~292 MB) |
| Idiomas soportados | no disponibles (la model card está redactada en francés, pero no se declara cobertura lingüística) |
| Licencia | LFM Open License v1.0 (lfm-open-1.0), copyright Liquid AI |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación (RLHF/DPO) en la información proporcionada. Lo que sí se conoce es que el modelo base, LiquidAI/LFM3-Omni-2B, es un modelo omni de Liquid AI que integra procesamiento de texto, visión y audio, y que esta redistribución conserva los pesos sin modificaciones, limitándose a convertirlos a formato GGUF y a renombrarlos para la aplicación Nivora.

La innovación técnica destacable de esta publicación no reside en el modelo en sí, sino en el empaquetado: la separación entre el archivo de pesos cuantizado y el proyector multimodal (mmproj) permite desplegar el modelo con llama.cpp habilitando visión y audio de forma modular, y la inclusión de una variante Q4_K_M de ~1,1 GB lo hace viable en dispositivos móviles. No se han publicado en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset ni técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, orientada a un asistente personal privado y local-first.
- Procesamiento de visión: el proyector mmproj-Q4_K_M (~292 MB) habilita la entrada de imágenes junto con el modelo de lenguaje.
- Procesamiento de audio: el mismo proyector multimodal permite entrada de audio, según la denominación Omni del modelo base.
- Ejecución local mediante llama.cpp, sin dependencia de servicios en la nube.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integración con APIs compatibles con OpenAI.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio especial: no disponible más allá de la mención Omni del modelo base.

## Casos de uso

- Asistente personal privado en móvil: la cuantización Q4_K_M de ~1,1 GB permite ejecutar el modelo en un teléfono mediante llama.cpp, manteniendo las conversaciones en el dispositivo y sin enviar datos a la nube, lo que encaja con el enfoque local-first de la aplicación Nivora.
- Asistente de escritorio con máxima calidad: la variante F16 de ~3,5 GB se puede cargar en un portátil o sobremesa con GPU de consumo para obtener la mejor fidelidad de respuesta en tareas de texto y conversación.
- Descripción de imágenes en local: cargando el proyector mmproj junto con los pesos, el modelo puede recibir imágenes y generar descripciones o responder preguntas sobre ellas, útil para accesibilidad o catalogación de fotos sin subirlas a un servicio externo.
- Transcripción y comprensión de audio en local: el soporte Omni del modelo base, activado por el proyector, permite procesar entradas de audio para tareas de asistencia por voz en el dispositivo.
- Prototipado de aplicaciones omni: al ser un GGUF compatible con llama.cpp y con endpoints compatibles, sirve para construir y probar rápidamente prototipos de asistentes multimodales en entornos de desarrollo sin infraestructura dedicada.
- Integración en aplicaciones de escritorio con requisitos de privacidad: sectores como sanidad, legal o educación pueden desplegar el modelo en equipos locales para tareas de resumen o conversación sobre documentos sensibles, evitando el envío de datos a terceros.
- Evaluación de modelos omni pequeños: investigadores pueden usar esta redistribución para comparar el rendimiento de un modelo omni de ~1,7B parámetros en formato GGUF frente a alternativas de texto, midiendo el coste de añadir visión y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB con Q4_K_M y unos 3,5 GB con F16, a los que se suman ~292 MB del proyector mmproj cuando se usan visión o audio.
- GPU recomendadas: no disponibles de forma específica; por tamaño, cualquier GPU de consumo con al menos 4 GB de VRAM debería poder cargar la variante Q4_K_M, y con 6-8 GB la variante F16 junto con el proyector.
- Cabe en GPU de consumo: sí, tanto en tarjetas de gama media (por ejemplo, RTX 3060 o superiores) como potencialmente en dispositivos móviles con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp como motor principal (formato GGUF); el tag endpoints_compatible sugiere compatibilidad con servidores de API estilo OpenAI, aunque no se detalla la herramienta concreta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, se puede comparar con el propio modelo base y con otras redistribuciones GGUF de tamaño similar:

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nivora 2B (GGUF) | ~1,73B | no disponible | GGUF | LFM Open v1.0 | Redistribución de LFM3-Omni-2B con visión y audio |
| LiquidAI/LFM3-Omni-2B | ~1,73B | no disponible | safetensors | LFM Open v1.0 | Modelo base original de Liquid AI |
| Alternativas de ~2B en GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos comparativos en la información |

## Limitaciones y advertencias

- Al ser una redistribución sin modificación de pesos, hereda todos los sesgos y limitaciones del modelo base LiquidAI/LFM3-Omni-2B, que no se detallan en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones específicas de fidelidad.
- Cobertura de idiomas no declarada: no se especifica qué lenguas soporta ni con qué calidad, lo que supone un riesgo para despliegues multilingües.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas sin verificar previamente el modelo base.
- Restricción de licencia: la LFM Open License v1.0 limita el uso comercial gratuito a empresas con facturación anual inferior a 10 millones de dólares; por encima de ese umbral se requiere licencia comercial de Liquid AI.
- El repositorio no está afiliado ni aprobado por Liquid AI, según indica la propia model card; para producción conviene evaluar la trazabilidad y el soporte del modelo base original.
- La model card está redactada en francés y no incluye información sobre tool calling, agentes ni rendimiento, lo que dificulta la evaluación para casos de uso avanzados.
- El tag de licencia en Hugging Face aparece como "other" con nombre lfm-open-1.0, por lo que conviene revisar el archivo LICENSE del repositorio antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hemko/nivora-2b-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia LFM Open v1.0: incluida en el archivo LICENSE del repositorio (no se proporciona URL externa en la información disponible)
