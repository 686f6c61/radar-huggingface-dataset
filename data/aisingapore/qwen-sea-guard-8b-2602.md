# aisingapore/Qwen-SEA-Guard-8B-2602

## Resumen

Qwen-SEA-Guard-8B-2602 es un modelo de clasificación de seguridad (safety classifier) desarrollado por AI Singapore dentro de la familia SEA-LION (Southeast Asian Languages In One Network). Se trata de un ajuste fino del modelo multimodal aisingapore/Qwen-SEA-LION-v4-8B-VL, orientado a determinar si una petición de usuario o una respuesta de un asistente LLM es "safe" o "unsafe", con especial atención a las particularidades culturales y lingüísticas del sudeste asiático. El modelo se presenta como parte de la colección SEA-Safeguard, que incluye también una variante de 4B.

Técnicamente es un transformer decoder multimodal (arquitectura Qwen3-VL) que acepta entradas de texto e imagen, con una ventana de contexto de 128.000 tokens y soporte para ocho idiomas: birmano, inglés, indonesio, malayo, tagalo, tamil, tailandés y vietnamita. Su salida está restringida a una clasificación binaria en texto plano ("safe" o "unsafe"), lo que lo hace directamente utilizable como filtro de moderación sin necesidad de ingeniería de prompts adicional.

Su relevancia actual radica en que cubre un hueco poco atendido: la moderación de contenido con sensibilidad cultural para lenguas del sudeste asiático, un ámbito donde la mayoría de los guardrails disponibles están centrados en inglés o en grandes idiomas occidentales. El modelo se distribuye bajo licencia Apache-2.0 según la model card (aunque el campo de licencia del repositorio aparece como "other") y es compatible con vLLM para inferencia rápida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder multimodal (Qwen3-VL), fine-tuning completo supervisado |
| Parametros totales | 770.288 (según safetensors; el nombre comercial indica 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; soporte de cuantización vía vLLM no detallado) |
| Idiomas soportados | Birmano, inglés, indonesio, malayo, tagalo, tamil, tailandés, vietnamita |
| Licencia | Apache-2.0 según model card; campo del repositorio marcado como "other" |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de aisingapore/Qwen-SEA-LION-v4-8B-VL, un modelo de la familia Qwen3-VL adaptado al sudeste asiático. La arquitectura es un decoder transformer multimodal que procesa tanto texto como imágenes mediante un procesador (AutoProcessor) que gestiona plantillas de chat, tokens de imagen y tensores de rejilla (image_grid_thw). El ajuste se realizó mediante supervisión completa (full supervised fine-tuning) sobre el dataset de entrenamiento del proyecto SEA-Guard, empleando el tokenizador por defecto de Qwen3-VL. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, indicando únicamente "More information needed" en la sección de datos de entrenamiento y evaluación.

La innovación principal no reside en la arquitectura, sino en el propósito y los datos: el modelo está entrenado para emitir una clasificación binaria ("safe"/"unsafe") sobre interacciones humano-LLM, incorporando criterios de seguridad cultural específicos para contextos del sudeste asiático. El prompt de sistema recomendado define el rol como clasificador y distingue entre evaluar la petición del usuario y evaluar la respuesta del asistente. No se documentan técnicas de RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Clasificación binaria de seguridad: devuelve "safe" o "unsafe" para una petición de usuario o para una respuesta de un asistente LLM.
- Análisis de interacciones completas: puede evaluar conjuntamente prompt y respuesta, determinando que el resultado final es "unsafe" si cualquiera de los dos lo es.
- Procesamiento multimodal: acepta entradas de imagen junto con texto para clasificación de seguridad visión-texto.
- Soporte multilingüe en ocho idiomas del sudeste asiático más inglés, con sensibilidad cultural regional.
- Integración con plantillas de chat: utiliza el formato conversacional de Qwen3-VL mediante apply_chat_template.
- Compatibilidad con vLLM para inferencia de alta velocidad.
- Capacidad de ajuste adicional (downstream fine-tuning) sobre datasets específicos de seguridad visión-texto.
- No se documenta soporte explícito de tool calling, function calling ni modos de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Moderación de chatbots en producción: el modelo actúa como filtro previo o posterior a las respuestas de un asistente, clasificando cada interacción como "safe" o "unsafe" antes de mostrarla al usuario final, con cobertura de ocho lenguas del sudeste asiático.
- Plataformas de contenido generado por usuarios en Indonesia, Tailandia o Vietnam: permite detectar peticiones o respuestas problemáticas en indonesio, tailandés o vietnamita sin depender de traductores intermedios al inglés.
- Moderación de contenido visual: al aceptar entradas de imagen, puede clasificar la seguridad de publicaciones que combinan texto e imagen, útil en redes sociales o foros regionales.
- Cumplimiento normativo y auditoría: registro y clasificación automatizada de conversaciones para auditorías de seguridad, aprovechando la ventana de 128k tokens para procesar hilos completos con contexto.
- Filtrado en pipelines de agentes: integrado como guardrail en sistemas multi-paso, evaluando tanto las instrucciones del usuario como las respuestas intermedias del agente antes de ejecutar acciones.
- Investigación en seguridad lingüística: base para estudiar sesgos y criterios de seguridad en lenguas de bajos recursos, o para continuar el entrenamiento con datasets propios de visión-texto.
- Despliegue en infraestructura regional: al ser compatible con vLLM y tener una variante de 4B, puede servirse en GPUs de gama media dentro de la propia región, reduciendo latencia y costes de transferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index de la model card declara una entrada "sft" con la lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 117 GB, lo que sugiere pesos en bfloat16 de aproximadamente 8B parámetros (unos 16 GB de pesos). En bfloat16 se necesitan del orden de 16-20 GB de VRAM para los pesos más overhead de activaciones y contexto; con cuantización a 8 bits bajaría a unos 8-10 GB y a 4 bits a unos 5-6 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en bfloat16 con contexto largo; L40S o A10G para cargas moderadas; RTX 4090 (24 GB) suficiente para bfloat16 sin contexto máximo.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) en bfloat16 con contexto reducido; en GPUs de 12-16 GB requeriría cuantización.
- Opciones de despliegue: transformers con Qwen3VLForConditionalGeneration, vLLM (soporte explícito mencionado en la model card), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no documentado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas SEA | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-SEA-Guard-8B-2602 | ~8B (según nombre) | 128k | 8 idiomas + inglés | Apache-2.0 (model card) | Clasificador binario multimodal |
| Qwen-SEA-Guard-4B-040226 | ~4B (según nombre) | no disponible | no disponible | no disponible | Variante ligera de la misma colección |
| Llama Guard (Meta) | 8B / 1B | 4k-8k según versión | Principalmente inglés | Llama Community License | Guardrail de referencia, sin foco SEA |
| ShieldGemma (Google) | 2B / 9B / 27B | 8k | Principalmente inglés | Gemma Terms of Use | Clasificador de seguridad, sin multimodalidad SEA |

La comparación con Llama Guard y ShieldGemma es aproximada: no se dispone de datos de rendimiento del modelo de AI Singapore que permitan una comparación cuantitativa. La ventaja diferencial de Qwen-SEA-Guard es la cobertura de ocho lenguas del sudeste asiático y la entrada multimodal; sus competidores genéricos están centrados en inglés y no incorporan sensibilidad cultural regional.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card advierte que, como todo modelo generativo, puede producir texto no fundamentado o irrelevante; la salida debería validarse con verificación secundaria.
- Supervisión humana recomendada: los resultados no deben tratarse como determinaciones absolutas, especialmente en producción.
- Sesgos: al estar entrenado con criterios de seguridad cultural específicos del sudeste asiático, los umbrales de "safe"/"unsafe" pueden no alinearse con los de otras regiones o con políticas corporativas distintas.
- Cobertura lingüística limitada: solo ocho idiomas del sudeste asiático más inglés; no cubre español ni otras lenguas europeas.
- Ambigüedad de licencia: la model card indica Apache-2.0, pero el campo de licencia del repositorio figura como "other"; conviene verificar antes de uso comercial.
- Documentación incompleta: no se detallan datos de entrenamiento, número de tokens, composición del dataset ni resultados de evaluación, lo que dificulta estimar su fiabilidad.
- Salida restringida: el modelo está optimizado para devolver solo "safe" o "unsafe"; no es adecuado para generación de texto libre ni para tareas fuera de la clasificación de seguridad.
- Contexto largo sin validación publicada: aunque declara 128k tokens, no hay benchmarks que confirmen el rendimiento en ventanas extensas.
- Formato de prompt sensible: requiere usar el prompt de sistema exacto documentado para obtener resultados correctos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Qwen-SEA-Guard-8B-2602
- Modelo base: https://huggingface.co/aisingapore/Qwen-SEA-LION-v4-8B-VL
- Variante 4B: https://huggingface.co/aisingapore/Qwen-SEA-Guard-4B-040226
- Variante 8B (fecha 040226): https://huggingface.co/aisingapore/Qwen-SEA-Guard-8B-040226
- Colección SEA-Guard / SEA-LION Guard v1: https://huggingface.co/collections/aisingapore/sea-guard-sea-lion-guard-v1
- Paper SEA-Guard: https://arxiv.org/abs/2602.01618
- Paper adicional referenciado: https://arxiv.org/abs/2512.05501
- Licencia Apache-2.0: https://choosealicense.com/licenses/apache-2.0/
