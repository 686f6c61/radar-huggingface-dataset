# litert-community/medgemma-2-e4b-it-litert-lm

## Resumen

MedGemma 2 E4B IT LiteRT-LM es una conversión al formato LiteRT-LM del modelo médico multimodal `google/medgemma-2-E4B-it`, publicada por la comunidad `litert-community`. El modelo base, desarrollado por Google, pertenece a la familia MedGemma (derivada de la arquitectura Gemma) y está especializado en tareas clínicas y sanitarias, tanto de texto como multimodales. Esta variante concreta no es un modelo nuevo, sino un empaquetado optimizado para inferencia on-device mediante el runtime LiteRT (antes TensorFlow Lite), pensado para ejecutarse en dispositivos con recursos limitados sin depender de infraestructura en la nube.

La relevancia de esta ficha radica en que permite desplegar un modelo médico de aproximadamente 4 mil millones de parámetros en entornos locales (móviles, portátiles, edge), algo poco habitual en el ámbito sanitario, donde los requisitos de privacidad y cumplimiento normativo (por ejemplo, HIPAA o RGPD) empujan a procesar datos sensibles en el propio dispositivo. El sufijo "E4B" indica un tamaño efectivo de 4B parámetros, y "IT" que está ajustado para instrucciones (instruction-tuned).

La licencia es `health-ai-developer-foundations` (HAI-DEF), una licencia específica de Google para modelos sanitarios con condiciones de uso restringidas, y el acceso al repositorio está protegido (gated): es necesario aceptar las condiciones en Hugging Face. El repositorio ocupa 10,8 GB y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), multimodal; empaquetado en formato LiteRT-LM |
| Parametros totales | no disponible (denominacion E4B sugiere ~4B efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el formato LiteRT-LM suele incluir cuantizacion int8/int4, pero no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF) |
| Formato de pesos | LiteRT-LM (runtime LiteRT/TFLite); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `google/medgemma-2-E4B-it` es un transformer de la familia Gemma 4 adaptado al dominio médico mediante ajuste fino supervisado e instrucciones, con capacidades multimodales (texto e imagen). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset clínico ni si se aplicaron técnicas de RLHF o DPO. La variante publicada por `litert-community` no reentrena el modelo: convierte los pesos al formato LiteRT-LM para permitir inferencia eficiente en dispositivos, habitualmente con cuantización y optimizaciones de kernels específicos para CPU/GPU/NPU móviles.

La innovación principal de esta publicación es el propio empaquetado on-device: LiteRT-LM es el runtime de Google para ejecutar modelos de lenguaje en local, con soporte para aceleración por hardware y un formato de pesos compacto. No se detallan en la información disponible técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en el dominio médico y sanitario (explicación de conceptos clínicos, resúmenes de informes, respuestas a preguntas).
- Procesamiento multimodal: el modelo base admite entrada de imágenes, lo que habilita tareas de interpretación de imágenes médicas según las capacidades del modelo base.
- Ajuste para instrucciones (IT): sigue indicaciones en formato conversacional.
- Ejecución on-device mediante LiteRT-LM, sin necesidad de servidor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Triaje clínico en dispositivos móviles: un profesional sanitario podría usar el modelo en una tablet o teléfono para obtener orientación inicial sobre síntomas descritos en texto, manteniendo los datos en el dispositivo y evitando su envío a la nube, lo que facilita el cumplimiento del RGPD.
- Resumen de notas clínicas en local: integrado en una aplicación de escritorio de un centro de salud, el modelo puede condensar historiales o informes en texto sin exponer datos de pacientes a servicios externos.
- Asistencia en interpretación de imágenes médicas: gracias a la componente multimodal del modelo base, podría emplearse como apoyo en la revisión preliminar de radiografías o imágenes de dermatología en entornos con conectividad limitada.
- Educación y formación sanitaria: aplicaciones de simulación o estudio donde el modelo responde preguntas clínicas y explica conceptos médicos de forma interactiva en un portátil o dispositivo edge.
- Despliegue en zonas con conectividad deficiente: al ejecutarse con LiteRT-LM, permite llevar asistencia médica basada en IA a entornos rurales o de catástrofe sin infraestructura de red.
- Prototipado e investigación en IA sanitaria: investigadores pueden evaluar el comportamiento de un modelo médico de ~4B en hardware de consumo, comparando respuestas y midiendo latencia antes de escalar a versiones mayores.
- Filtrado y preprocesado de texto clínico en pipelines locales: el modelo puede clasificar o estructurar texto médico (por ejemplo, extraer entidades) en un dispositivo antes de enviar solo datos anonimizados a un sistema central.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 10,8 GB, lo que sugiere pesos con cuantización moderada; para inferencia se necesitaría un espacio de memoria del orden de varios GB (no se especifica el consumo exacto en la información disponible).
- GPU recomendadas: al estar orientado a LiteRT-LM, el objetivo son aceleradores móviles (GPU/NPU integradas en SoC) y CPUs; no se detallan GPU de servidor como A100 o H100.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3060 12 GB o superiores), aunque no se confirma en la información disponible.
- Opciones de despliegue: runtime LiteRT-LM (formato nativo). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| medgemma-2-e4b-it-litert-lm (este) | ~4B (E4B) | no disponible | HAI-DEF (restringida) | LiteRT-LM, on-device |
| google/medgemma-2-E4B-it (base) | ~4B (E4B) | no disponible | HAI-DEF (restringida) | safetensors, servidor/GPU |
| Modelos médicos open source de ~7B (p. ej. variantes de Llama) | ~7B | variable | variable (a menudo Apache/MIT) | GGUF, safetensors |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, licencia y formato de despliegue.

## Limitaciones y advertencias

- Licencia HAI-DEF: uso restringido y sujeto a las condiciones de Google para modelos sanitarios; es imprescindible revisar los términos antes de cualquier uso comercial o clínico.
- Acceso gated: requiere aceptar condiciones en Hugging Face; no es de descarga libre sin registro.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información médica incorrecta; no debe usarse como sustituto del juicio clínico profesional.
- Sesgos: no se documentan en la información disponible, pero los modelos médicos pueden reflejar sesgos de los datos de entrenamiento (poblaciones, idiomas, patologías).
- Idiomas: no especificados; no se garantiza cobertura multilingüe.
- Contexto: longitud no documentada, lo que limita la planificación para casos con documentos largos.
- Formato propietario: LiteRT-LM no es compatible con el ecosistema estándar (safetensors/GGUF) y requiere herramientas específicas de Google.
- Sin benchmarks publicados en esta ficha: no es posible validar su rendimiento frente a alternativas.
- Uso clínico: cualquier aplicación en producción sanitaria exige validación regulatoria (marcado CE, FDA) y supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- LiteRT (runtime): https://ai.google.dev/edge/litert
- Paper referenciado en tags (arXiv:2009.13081): https://arxiv.org/abs/2009.13081
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations
