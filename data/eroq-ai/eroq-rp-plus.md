# eroq-ai/eroq-rp-plus

## Resumen

eroq RP+ es un modelo de generación de texto especializado en roleplay y conversación con personajes, desarrollado por eroq-ai. Se presenta como el modelo insignia de la compañía para su red de consumo y está diseñado específicamente para mantener la coherencia de personaje en escenas largas, incluso a temperaturas de muestreo altas, con un ajuste anti-repetición que evita que las conversaciones prolongadas degeneren en fórmulas repetitivas. Es relevante ahora porque cubre un nicho concreto, el de las aplicaciones de compañía, ficción interactiva y escritura de escenas, con soporte para dos registros de escritura diferenciados.

El modelo no publica pesos: el repositorio de Hugging Face es únicamente una model card y la inferencia se realiza en los servidores de eroq a través de su estudio web o de una API compatible con el formato de OpenAI. Esto lo sitúa en la categoría de modelos propietarios accesibles solo por API, no como un modelo descargable para despliegue local.

La información técnica disponible es escasa: no se especifican arquitectura, número de parámetros, longitud de contexto exacta ni datos de entrenamiento. La model card se centra en capacidades de producto (persistencia de personaje, registros de escritura, streaming, visión de entrada) y en políticas de uso, más que en detalles de implementación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona persistencia de personaje "at turn 200", sin cifra de tokens) |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | no disponible |
| Licencia | eroq-terms (licencia propia, enlazada a eroq.ai/legal/terms) |
| Formato de pesos | no disponible (no se publican pesos; acceso solo por API) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo (transformer, MoE, híbrido u otra), el número de parámetros, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO. La model card no incluye detalles de implementación.

Lo que sí se documenta es el ajuste de comportamiento: el modelo está "roleplay-tuned" con énfasis en cuatro propiedades. Primera, persistencia de persona: la ficha de personaje proporcionada por el usuario se mantiene en vigor en turnos avanzados, no solo al principio de la conversación. Segunda, ausencia de ruptura de personaje para sermonear: los turnos oscuros o intensos se resuelven dentro del personaje y dentro de la política de uso. Tercera, muestreo anti-repetición diseñado para que las escenas largas no colapsen en las mismas frases. Cuarta, dos registros diferenciados: modo escena (prosa inmersiva) y modo mensajería (mensajes cortos estilo chat). Se menciona también un modo "Roleplay+" orientado al estado de la escena.

## Capacidades

- Generación de texto conversacional y narrativo en dos registros: prosa de escena inmersiva y mensajería corta estilo chat.
- Persistencia de personaje a lo largo de escenas largas, con ficha de personaje y estado del mundo inyectados mediante el campo de contexto.
- Soporte de "Elements" y personajes mencionados con @ en el estudio de escritura.
- Streaming mediante server-sent events (SSE).
- Entrada de imágenes: el usuario puede enviar fotos y el personaje reacciona a ellas.
- Contenido sin censura dentro de la política de uso aceptable (ficción para mayores de 18 años, sin menores, sin personas reales identificables sin consentimiento, sin contenido ilegal).
- Compatibilidad con el formato de petición de OpenAI (`POST /v1/chat/completions`), lo que permite portar código existente cambiando la URL base y el identificador de modelo.
- Funciona como proxy para JanitorAI y SillyTavern.
- Soporte de MCP en `https://eroq.ai/mcp`.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso orientado a agentes.

## Casos de uso

- Aplicaciones de compañía conversacional: el modelo mantiene la persona definida en la ficha de personaje durante cientos de turnos, lo que permite construir productos de chat con personajes persistentes sin que el personaje se desvíe con el tiempo.
- Ficción interactiva: el modo escena genera prosa inmersiva en tercera persona cercana, adecuado para narrativa ramificada donde el lector toma decisiones y el modelo sostiene el tono y el estado de la escena.
- Escritura de escenas y guiones: el estudio de escritura con plantillas y elementos mencionados sirve como sala de guionistas para redactar diálogos y escenas con coherencia de personaje.
- Productos de mensajería estilo DM: el registro de mensajería produce respuestas cortas y casuales, una a una, apropiado para interfaces de chat tipo aplicación de mensajería.
- Integración en apps existentes vía API compatible con OpenAI: cualquier cliente OpenAI puede apuntarse a `https://eroq.ai/v1` cambiando la URL base y el identificador de modelo, lo que reduce el coste de migración en productos de chat ya construidos.
- Integración en frontends de rol (JanitorAI, SillyTavern): el modelo funciona como proxy, de modo que comunidades que ya usan estas herramientas pueden conectarse sin desarrollo adicional.
- Reacción a imágenes en conversaciones: en productos donde el usuario envía fotos, el personaje puede reaccionar a la imagen, lo que habilita experiencias de chat multimodal ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo no se distribuye en pesos, por lo que no es posible ejecutarlo localmente.
- GPU recomendadas: no aplica para despliegue propio; la inferencia la ejecuta eroq en su infraestructura.
- Cabe en GPU de consumo: no, al no publicarse pesos ni existir artefactos GGUF u otros formatos descargables.
- Opciones de despliegue: únicamente a través de la API de eroq (`https://eroq.ai/v1`, compatible con OpenAI) o del estudio web en eroq.ai. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card solo confirma streaming por SSE.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de eroq RP+ que permitan una comparación cuantitativa fiable con alternativas. A modo orientativo de categoría, se listan modelos de rol/conversación de referencia, sin comparación numérica:

| Modelo | Distribución | Pesos descargables | Licencia | Notas |
|---|---|---|---|---|
| eroq RP+ | Solo API (eroq) | No | eroq-terms | Enfoque en roleplay, dos registros, visión de entrada |
| Alternativas abiertas de rol (familia de modelos comunitarios de roleplay) | Descarga local | Sí | Variables según modelo | Requieren despliegue propio y ajuste de sampling |
| Modelos generalistas de instrucción de gran tamaño | API o local | Según proveedor | Según proveedor | No especializados en persistencia de personaje |

No disponible una comparación con cifras de parámetros, contexto o benchmarks por falta de datos publicados del modelo.

## Limitaciones y advertencias

- No se publican pesos: no es posible auditar el modelo, ejecutarlo en local ni verificar sus datos de entrenamiento.
- No se especifican arquitectura, parámetros, contexto en tokens ni idiomas soportados, lo que dificulta evaluar su idoneidad técnica más allá de la descripción de producto.
- Riesgo de alucinación: no cuantificado en la información disponible; en aplicaciones de ficción el riesgo es inherente a la generación libre.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: licencia propia "eroq-terms"; el uso está sujeto a los términos de eroq y a su política de uso aceptable. El contenido es solo para mayores de 18 años, solo ficción, sin menores, sin personas reales identificables sin consentimiento y sin contenido ilegal. Las solicitudes que incumplen la política se rechazan antes de facturar.
- Dependencia de proveedor: al ser solo API, la disponibilidad, latencia, precios y continuidad del servicio dependen de eroq.
- El etiquetado "not-for-all-audiences" y "uncensored" implica que el contenido puede no ser apto para todos los públicos y requiere controles de acceso en productos de consumo.
- Privacidad: eroq declara que no entrena con prompts ni renders y que el modo privado no conserva nada, pero no se aportan detalles técnicos verificables.

## Enlaces

- Hugging Face: https://huggingface.co/eroq-ai/eroq-rp-plus
- Estudio web: https://eroq.ai/studio/text
- Página del modelo: https://eroq.ai/models/eroq-rp-plus
- Documentación de la API: https://eroq.ai/docs
- Referencia de Chat API: https://eroq.ai/docs/chat
- Endpoint MCP: https://eroq.ai/mcp
- Ejemplos de código: https://github.com/eroqai/eroq-api-examples
- Términos de licencia: https://eroq.ai/legal/terms
- Política de uso aceptable: https://eroq.ai/legal/aup
- Panel de desarrolladores: https://eroq.ai/dashboard/developers
