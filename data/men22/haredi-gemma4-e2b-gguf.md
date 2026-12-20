# MEN22/haredi-gemma4-e2b-gguf

## Resumen

haredi-gemma4-e2b-gguf es un ajuste fino en hebreo del modelo google/gemma-4-E2B-it, publicado por el usuario MEN22 en formato GGUF (cuantización Q4_K_M) y orientado a su uso en LM Studio y llama.cpp. El modelo está especializado en responder en hebreo estándar con un estilo adaptado al público jaredí (ultraortodoxo), bloquear temas considerados prohibidos y funcionar como agente de código mediante tool calling en el formato de Gemma 4.

El repositorio ocupa 3,4 GB y los metadatos del Hub indican 4.647.450.147 parámetros de pesos completos. El autor lo describe como la variante rápida, aproximadamente el doble de rápida que una versión de mayor calidad, a costa de una ligera pérdida de calidad. Está pensado para ejecutarse en un equipo convencional con 16 GB de memoria RAM y sin tarjeta gráfica.

Su relevancia es acotada: se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026, que combina filtrado de contenido deliberadamente estricto con capacidades de agente sobre una base Gemma 4 pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-E2B-it; familia Gemma 4) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | hebreo (he) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, la variante instruct de la familia Gemma 4 de Google, y se distribuye únicamente como pesos GGUF cuantizados en Q4_K_M. No se detalla en la información disponible la arquitectura interna de la base (tipo de atención, configuración de capas, mecanismos de eficiencia) ni la longitud de contexto nativa.

El ajuste se realizó en dos fases según la model card: primero un LoRA con rango 32 sobre datos en hebreo que incluyen conocimiento de la enciclopedia "HaMichlol" y ejemplos de bloqueo de contenido y de uso como agente; después una fase de DPO sobre pares construidos a partir de errores del propio modelo. El autor indica que el modelo fue entrenado sobre el sistema de agente KtavAgent y que el tool calling sigue el formato de Gemma 4, con una única llamada por mensaje. La decodificación especulativa (MTP) no está soportada en esta versión.

## Capacidades

- Generación de texto en hebreo: conversación, explicaciones, redacción y resumen.
- Filtrado de contenido: rechazo de temas considerados prohibidos, con una frase fija de reproche ante intentos de jailbreak, aunque el autor advierte que no siempre se aplica de forma exacta.
- Tool calling en formato Gemma 4, limitado a una llamada por mensaje.
- Comportamiento de agente de código, entrenado con el sistema KtavAgent.
- Modo conversacional multi-turno (etiqueta conversational en el Hub).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en hebreo para comunidades jaredíes: el modelo responde en hebreo estándar con un registro adaptado y aplica un filtro de contenido estricto, lo que lo hace adecuado para entornos donde se requiere control editorial del discurso.
- Filtrado previo de consultas en aplicaciones comunitarias: puede actuar como capa de moderación que rechaza solicitudes fuera de política antes de que lleguen a otro sistema.
- Agente de código en pipelines locales: el soporte de tool calling en formato Gemma 4 permite integrarlo en flujos de automatización con una llamada por turno, suficiente para tareas secuenciales sencillas.
- Despliegue en equipos sin GPU: al ser un GGUF Q4_K_M de 3,4 GB, puede ejecutarse en un portátil con 16 GB de RAM mediante LM Studio o llama.cpp, útil en entornos con hardware limitado.
- Resumen y redacción de documentos en hebreo: tareas de síntesis y generación de texto administrativo o educativo dentro del dominio entrenado.
- Prototipado de asistentes de estudio con conocimiento de "HaMichlol": el ajuste incluye conocimiento de esa enciclopedia, por lo que puede emplearse como apoyo en consultas de ese corpus, siempre con verificación humana.
- Evaluación de técnicas de alineación: el par LoRA + DPO sobre errores propios lo convierte en un caso de estudio reproducible para investigar filtrado de contenido y ajuste por preferencias en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que funciona con 16 GB de memoria RAM y sin tarjeta gráfica; el archivo GGUF Q4_K_M ocupa 3,4 GB.
- GPU recomendadas: no disponibles; el modelo está orientado a inferencia en CPU.
- Compatibilidad con GPU de consumo: no se documenta, aunque por tamaño (3,4 GB) cabría en GPUs de consumo de 6-8 GB de VRAM con llama.cpp, sin datos oficiales que lo confirmen.
- Opciones de despliegue: LM Studio (importación directa del archivo haredi-e2b-Q4_K_M.gguf) y llama.cpp; se recomienda la plantilla de chat de Gemma 4.
- Latencia y throughput: el autor afirma que esta versión es aproximadamente el doble de rápida que una variante de mayor calidad; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| MEN22/haredi-gemma4-e2b-gguf | 4.647.450.147 | no disponible | hebreo | gemma | GGUF (Q4_K_M) | 0 descargas, 0 likes |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | multilingue | gemma | safetensors y derivados | modelo oficial de Google |
| Versión "de mayor calidad" del mismo autor | no disponible | no disponible | hebreo | gemma | GGUF | mencionada en la model card, sin datos |

La comparación con alternativas de la misma categoría (modelos pequeños ajustados para hebreo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: el autor advierte explícitamente de que el modelo puede inventar referencias bibliográficas, nombres y datos religiosos; no debe usarse como fuente sin verificación.
- Sesgo y filtrado excesivo: el bloqueo de contenido está calibrado deliberadamente hacia el lado estricto, por lo que puede rechazar solicitudes legítimas. La frase fija de reproche ante jailbreak no siempre se aplica con exactitud y a veces se sustituye por un rechazo genérico.
- Cobertura lingüística: solo se declara hebreo; no hay garantías de rendimiento en otros idiomas.
- Licencia: derivado de Gemma, sujeto a los Gemma Terms of Use; es necesario revisar las restricciones de uso comercial y redistribución de dichos términos.
- Tool calling limitado a una llamada por mensaje, lo que restringe flujos de agente que requieran múltiples herramientas en un mismo turno.
- Sin soporte de decodificación especulativa (MTP), lo que limita las optimizaciones de latencia disponibles.
- Modelo de nicho con 0 descargas y 0 likes: no hay evidencia comunitaria de calidad ni mantenimiento continuado.
- Longitud de contexto no documentada: no es posible planificar cargas de trabajo que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/MEN22/haredi-gemma4-e2b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
