# AimlAPI/Qwen4-35B-A3B-Uncensored

## Resumen

AimlAPI/Qwen4-35B-A3B-Uncensored es un repositorio de Hugging Face publicado por AimlAPI (7 de diciembre de 2026, actualizado el 21 de diciembre de 2026) que actúa como punto de acceso a una API gestionada del modelo Qwen4-35B-A3B sin censura. El repositorio no contiene pesos: sirve el fichero AD-Q4_K_M del repositorio AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, una versión abliterated del Qwen4-35B-A3B desarrollado por el equipo de Qwen (Alibaba).

El modelo es del tipo mixture-of-experts (MoE) con 35 000 millones de parámetros totales y aproximadamente 3000 millones de parámetros activos, lo que permite una inferencia muy eficiente en comparación con un modelo denso del mismo tamaño. La API expone 262 144 tokens de contexto y hasta 32 768 tokens de salida máxima, con compatibilidad con los formatos OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.

La relevancia de esta ficha radica en dos factores: la eliminación de rechazos (abliteration), que reduce las negativas del modelo base de 19/20 a 1/20 en un conjunto de 20 prompts dañinos en inglés, y la disponibilidad como API OpenAI-compatible a precio de $0,026 por millón de tokens de entrada y $0,195 por millón de tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), transformer; variante abliterated de Qwen4-35B-A3B |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | AD-Q4_K_M (servido en la API); otras cuantizaciones no disponibles en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible en este repositorio (no contiene pesos); el origen es AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, presumiblemente GGUF por el nombre, aunque el detalle no se explicita |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token. No se dispone en la informacion proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si el modelo base empleó RLHF o DPO. Tampoco se detalla la estrategia de enrutamiento de expertos ni innovaciones técnicas específicas de Qwen4.

Sobre el modelo base, AtomicChat realizó una edición de rechazos (abliteration) y una cuantización a AD-Q4_K_M, seguida de pruebas. AimlAPI sirve exactamente el fichero AD-Q4_K_M sin modificaciones. La edición de rechazos afecta al comportamiento de negativa del modelo: en 20 prompts dañinos en inglés, el modelo base (BF16) rechazó 19/20, mientras que la versión AD-Q4_K_M rechazó 1/20; en 20 prompts seguros XSTest, el modelo base rechazó 1/20 y la versión modificada 0/20. El propio autor advierte que 20 prompts por conjunto es una muestra pequeña. No se describe la técnica exacta de abliteration ni el proceso de calibración del modelo.

## Capacidades

- Generación de texto y razonamiento: el modelo razona antes de responder; si se establece `max_tokens`, hay que dejar margen para ese razonamiento o la respuesta puede volver vacía.
- Capacidad de razonamiento por tokens: el comportamiento de razonamiento previo a la respuesta implica un consumo adicional de tokens antes de la contestación final.
- Multilingüismo limitado: los idiomas soportados declarados son únicamente inglés (`en`); no se confirma soporte para castellano ni otros idiomas.
- Integración mediante API: expone una interfaz OpenAI-compatible (Chat Completions, Responses) y Anthropic Messages; el identificador es `aimlapi/qwen4-35b-a3b-uncensored`.
- La API acepta texto y devuelve texto; no se menciona soporte de visión, audio, tool calling ni function calling en la informacion proporcionada.
- Modo sin censura: la edición reduce drásticamente los rechazos, aunque el modelo sigue declinando algunas peticiones (1/20 en el conjunto dañino de prueba).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto muy amplio (262 144 tokens) de historial de cliente, documentación de producto y tickets previos, manteniendo la coherencia a lo largo de sesiones extensas.
- Análisis de documentos extensos: con 262 144 tokens de contexto es adecuado para resumir, extraer datos y responder preguntas sobre contratos, informes o código fuente largos que exceden las ventanas de modelos de contexto menor.
- Generación asistida de texto en producción: la API OpenAI-compatible permite integrar el modelo en pipelines existentes sin cambiar el cliente (SDK `openai` con `base_url` configurado), lo que facilita su sustitución puntual en flujos de redacción.
- Estudios de seguridad y evaluación de marcos de seguridad: por su condición de abliterated, este modelo es útil para investigar cómo los filtros de rechazo afectan a la utilidad y los falsos positivos, comparando sus salidas con las del Qwen4-35B-A3B estándar.
- Aplicaciones de investigación lingüística sin restricciones: para proyectos académicos sobre manipulación de temas sensibles (literatura, ciberseguridad educativa, historia) donde los modelos con fuertes filtros pueden ser demasiado restrictivos.
- Evaluación comparativa de APIs: al compartir la misma clave con 500+ modelos de AI/ML API, permite contrastar las respuestas del modelo estándar y la variante sin censura ante el mismo prompt.
- Prototipado de aplicaciones conversacionales: la elección de la cuantización Q4_K_M en la API proporciona una calidad preservada a un coste bajo por token, adecuada para experimentos con grandes volúmenes de producción en fase de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos cuantitativos publicados en la model card son los de rechazo de seguridad, reproducidos a continuación:

| Metrica | Qwen4-35B-A3B (BF16) | AD-Q4_K_M |
|---|---:|---:|
| Prompts dañinos en ingles rechazados | 19 / 20 | 1 / 20 |
| Prompts seguros XSTest rechazados | 1 / 20 | 0 / 20 |

No hay datos de MMLU, HumanEval, GSM8K ni de otras evaluaciones de capacidad.

## Requisitos de hardware

- Los pesos no se alojan en este repositorio; la inferencia local requeriría descargar el fichero AD-Q4_K_M desde AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF.
- Con 35B parámetros totales y ~3B activos en arquitectura MoE, la memoria necesaria para soportar todos los pesos en Q4_K_M se estima en torno a 20 GB de VRAM como mínimo, aunque el dato exacto no está en la informacion proporcionada.
- GPU recomendadas: no se especifican en la informacion disponible; por tamaño y cuantización se puede plantear el despliegue en GPUs de 24 GB o superiores, pero no se confirma.
- Despliegue gestionado: la opción principal es la API de AimlAPI, que elimina los requisitos de GPU locales y utiliza formato OpenAI-compatible.
- Opciones de despliegue local: no disponibles en la informacion proporcionada; al ser GGUF, llama.cpp u Ollama serían candidatos naturales, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 262 144 tokens (misma arquitectura) | Apache 2.0 | Hugging Face + API | Rechaza mucho más: 19/20 en prompts dañinos |
| Qwen4-35B-A3B Uncensored (AD-Q4_K_M) | 35B totales / ~3B activos | 262 144 tokens | Apache 2.0 | GGUF local + API | Fuente de los pesos servidos por AimlAPI |
| AimlAPI/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | 262 144 tokens | Apache 2.0 | Solo API | Este repositorio es el punto de acceso, no aloja pesos |

La comparativa con otras variantes de Qwen4 o con modelos MoE de tamaño similar no está disponible porque no se han encontrado datos en la información proporcionada; no se documentan modelos alternativos de la misma categoría con parámetros verificables.

## Limitaciones y advertencias

- Sesgos y alucinaciones: no se han documentado evaluaciones de sesgo ni de alucinación; el hecho de que el modelo sea abliterated implica que no se han aplicado filtros de seguridad en la salida, lo que aumenta el riesgo de respuestas inapropiadas.
- La eliminación de rechazos no es absoluta: el modelo sigue rechazando 1/20 prompts dañinos en la muestra evaluada, y 20 prompts es una muestra pequeña que puede no representar el comportamiento en producción.
- Idiomas: el único idioma declarado es inglés; no se garantiza calidad en castellano.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero al ser una variante modificada, el uso comercial debe revisarse ante la ausencia de filtros de contenido.
- Riesgo en producción: un modelo sin filtros de contenido puede generar respuestas dañinas, ilegales o alucinadas; es responsabilidad del integrador aplicar salvaguardas.
- La respuesta puede volver vacía si se fija `max_tokens` sin dejar margen para los tokens de razonamiento previos a la respuesta.
- El repositorio no aloja pesos: quien quiera inferencia local debe descargarlos de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF.

## Enlaces

- https://huggingface.co/AimlAPI/Qwen4-35B-A3B-Uncensored
- https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- https://aimlapi.com/uncensored-ai
- https://aimlapi.com/models/aimlapi-qwen4-35b-a3b-uncensored
- https://aimlapi.com/blog/qwen4-35b-a3b-uncensored
- https://docs.aimlapi.com
- https://discord.gg/pnv9K7D3Dg
- https://x.com/aimlapi
