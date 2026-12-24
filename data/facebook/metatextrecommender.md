# facebook/MetaTextRecommender

## Resumen

MetaTextRecommender es un modelo de recomendación de texto desarrollado por Meta (publicado bajo el espacio de nombres `facebook` en Hugging Face) y obtenido mediante ajuste fino del modelo base `meta-models/Muse-Glimmer-30B`. Por su nombre y por el modelo del que parte, está orientado a tareas de recomendación y ranking de contenido textual, no a generación generalista. La ficha del repositorio indica que el acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos.

La información pública disponible es muy limitada. El repositorio no declara pipeline, no lista idiomas de forma explícita (aunque incluye la etiqueta `en`) y no aporta detalles sobre datos de entrenamiento, arquitectura interna ni resultados de evaluación. El modelo base, con 30B de parámetros según su denominación, es el único dato cuantitativo fiable sobre el tamaño.

Su relevancia radica en que se trata de un ajuste fino de un modelo de 30B destinado a recomendación, publicado con licencia Apache 2.0, lo que facilita su integración en pipelines de ranking y personalización, siempre que el usuario cumpla el proceso de acceso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (inferida del modelo base `Muse-Glimmer-30B`); detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; al ser un modelo de 30B y Apache 2.0, debería ser cuantificable a GGUF/AWQ/GPTQ, pero no está confirmado |
| Idiomas soportados | etiqueta `en` en el repositorio; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estándar de Hugging Face, no confirmado explícitamente) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la ficha. Se trata de un ajuste fino (`finetune`) sobre `meta-models/Muse-Glimmer-30B`, cuyo nombre sugiere una arquitectura transformer de 30B parámetros. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o refuerzo por retroalimentación humana.

Tampoco hay datos sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. La propia ficha del repositorio no incluye model card detallada en la información proporcionada.

## Capacidades

- Recomendación y ranking de contenido textual: es la tarea principal inferida del nombre del modelo.
- Generación de texto: heredada del modelo base de 30B, aunque no se detallan capacidades específicas.
- Idioma principal: inglés (etiqueta `en`).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles más allá del inglés.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Sistema de recomendación de artículos o noticias: el modelo puede puntuar y ordenar candidatos textuales generados por un sistema de recuperación previo (dos etapas: retrieval + ranking) para personalizar el feed de cada usuario.
- Ranking de resultados de búsqueda: dado un conjunto de documentos recuperados, reordenarlos según su relevancia para la consulta del usuario en un motor de búsqueda interno o corporativo.
- Recomendación de contenido en plataformas de streaming o editoriales: puntuar descripciones, sinopsis y reseñas para sugerir títulos afines al historial del usuario.
- Personalización de correos y notificaciones: seleccionar entre varias plantillas o variantes de texto la más adecuada para cada segmento de usuarios en campañas de marketing.
- Filtrado de respuestas en chatbots: en un pipeline de atención al cliente, elegir entre varias respuestas candidatas generadas por otro modelo la más pertinente.
- Evaluación de relevancia en datasets de anotación: usar el modelo como juez automático para pre-etiquetar pares consulta-documento antes de la revisión humana.
- Recomendación de código o documentación técnica: sugerir fragmentos de documentación o ejemplos de código relevantes para la consulta de un desarrollador dentro de una plataforma de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 30B en FP16 requiere aproximadamente 60 GB de VRAM; en cuantización de 8 bits, unos 30 GB; en 4 bits, unos 15-18 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no en mediciones publicadas del modelo.
- GPU recomendadas: A100 80GB, H100 80GB o 2x A6000 para FP16; L40S o RTX 4090 (24 GB) para cuantización en 8 o 4 bits.
- ¿Cabe en consumer GPU? En cuantización 4 bits podría caber en una RTX 4090 o RTX 3090 con 24 GB, siempre que se confirme compatibilidad con llama.cpp o similar.
- Opciones de despliegue: vLLM y TGI (si los pesos están en safetensors y la arquitectura es compatible); llama.cpp/Ollama solo si existen conversiones GGUF publicadas o se generan, lo cual no está confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos de recomendación comparables publicados con benchmarks. Se indica como referencia el propio modelo base:

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| MetaTextRecommender | 30B (base) | no disponible | Apache 2.0 | Restringido (gated) |
| Muse-Glimmer-30B (base) | 30B | no disponible | no disponible | no disponible |
| Alternativas de recomendación | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; un modelo de recomendación entrenado con datos de Meta puede heredar sesgos de los datos de interacción subyacentes.
- Riesgo de alucinación: no aplica directamente a una tarea de ranking, pero sí a cualquier uso generativo no previsto.
- Limitaciones de contexto o idioma: solo se declara inglés; no se especifica la longitud de contexto, lo que obliga a verificar la documentación interna antes de usarlo con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated), por lo que es necesario aceptar los términos del repositorio en Hugging Face.
- Caveat para producción: la ausencia de benchmarks y de model card detallada impide validar su rendimiento frente a alternativas; se recomienda una evaluación propia sobre un conjunto de validación representativo antes del despliegue.
- No hay información sobre el formato de pesos ni sobre cuantizaciones oficiales, lo que puede dificultar la integración con servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/facebook/MetaTextRecommender
- Repositorio del modelo base: no disponible como URL directa en la información proporcionada (referencia: `meta-models/Muse-Glimmer-30B`)
- Paper: no disponible
- Blog oficial: no disponible
- Demo: no disponible
