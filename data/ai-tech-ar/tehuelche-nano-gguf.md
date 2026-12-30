# AI-Tech-AR/Tehuelche-nano-GGUF

## Resumen

Tehuelche-nano es un modelo de lenguaje de 101 millones de parámetros desarrollado por AI-Tech (Argentina) bajo el proyecto AR.T.L.A.S. Se trata de un transformer solo-decodificador de 12 capas y dimensión 768, entrenado desde cero en español y ajustado específicamente para responder a partir de documentos recuperados (RAG). Su tokenizador es un BPE byte-level propio de 16.384 tokens entrenado con texto en español, y la arquitectura exportada sigue el formato de Qwen3 para ser compatible con Transformers, llama.cpp/GGUF y Ollama.

El modelo está diseñado para una tarea muy concreta: recibir fragmentos recuperados de un sistema de recuperación, contestar únicamente con lo que dicen esos fragmentos, citar la fuente y avisar cuando el dato no está presente. No está pensado para razonamiento complejo, programación ni conocimiento memorístico. Su relevancia radica en ser un modelo pequeño, ejecutable en hardware muy modesto, con licencia CC-BY-SA-4.0 y entrenado íntegramente en español, lo que lo hace útil para despliegues locales de RAG en entornos con recursos limitados.

El modelo se distribuye en formato GGUF (cuantización q8_0) y también en formato Transformers, con una plantilla de chat ChatML sin bloques de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo-decodificador, 12 capas, dimensión 768 (formato exportado Qwen3) |
| Parametros totales | ~101 M (101.078.016 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | GGUF q8_0 (disponible en el repo) |
| Idiomas soportados | español (es) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF y Transformers (safetensors) |

## Arquitectura y entrenamiento

Tehuelche-nano es un transformer solo-decodificador de 12 capas con dimensión 768, construido sobre la base de código MiniMind (Apache-2.0). Utiliza un tokenizador BPE byte-level propio de 16.384 tokens entrenado con texto en español. La arquitectura exportada sigue el formato de Qwen3, lo que permite su carga en Transformers, llama.cpp/GGUF y Ollama. La plantilla de chat es ChatML (`<|im_start|>rol … <|im_end|>`), sin etiquetas think ni bloques de razonamiento.

El preentrenamiento se realizó con FineWeb-2 en español, incluyendo una proporción de páginas de dominios .ar. El ajuste posterior se centró en preguntas sobre documentos con fragmentos distractores (SQAC y RAG_Multilingual filtrado) en los formatos de AR.T.L.A.S. Nexus y AR.T.L.A.S. RAG, junto con conversación general (OASST2, Aya) e identidad Tehuelche. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto en español con plantilla de chat ChatML.
- Respuesta a partir de documentos recuperados (RAG): contesta solo con lo que dicen los fragmentos, cita el fragmento y avisa cuando el dato no está.
- Manejo de fragmentos distractores en el contexto de entrada.
- Conversación general básica (ajustado con OASST2 y Aya).
- Identidad de modelo Tehuelche / AR.T.L.A.S.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no está pensado para ello).
- Capacidades multilingües: solo español.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Atención al cliente basada en documentación: el modelo recibe fragmentos recuperados de una base de conocimiento y responde citando el fragmento exacto, lo que permite auditar la respuesta contra la fuente. Es adecuado porque su ajuste específico prioriza la fidelidad al documento sobre el conocimiento paramétrico.
- Asistente de consulta sobre normativa o documentación interna: en un pipeline RAG con recuperación previa, el modelo contesta preguntas sobre manuales, políticas o contratos citando el fragmento, y avisa cuando la información no está en los documentos recuperados.
- Despliegue local en entornos con recursos limitados: con ~101 M de parámetros y cuantización q8_0, cabe en CPU o en GPUs de gama baja, lo que permite ejecutar un asistente RAG en portátiles o servidores modestos sin conexión a la nube.
- Integración en AR.T.L.A.S. Nexus y AR.T.L.A.S. RAG: el modelo está preparado para funcionar como núcleo local del ecosistema AR.T.L.A.S., seleccionándolo por su identificador en el Hub o mediante el archivo GGUF en llama.cpp.
- Verificación de respuestas con trazabilidad: al citar el fragmento fuente y avisar de la ausencia de datos, el modelo sirve en flujos donde se requiere que cada afirmación sea rastreable a un documento, por ejemplo en entornos legales o administrativos.
- Prototipado rápido de sistemas RAG en español: por su tamaño reducido y su licencia CC-BY-SA-4.0, es útil para experimentar con pipelines de recuperación y generación en español antes de escalar a modelos mayores.
- Ejecución con Ollama: mediante `ollama create tehuelche-nano -f Modelfile` y `ollama run tehuelche-nano`, se puede desplegar localmente para pruebas de conversación sobre documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una "prueba automática" en `prueba.md`, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~101 M de parámetros y cuantización q8_0, el peso del modelo ronda los 0,1 GB, por lo que la inferencia es viable en CPU y en GPUs de gama baja.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer moderna es suficiente.
- Cabe en consumer GPU: sí, con margen amplio, dado el tamaño del repositorio (0,1 GB) y los ~101 M de parámetros.
- Opciones de despliegue: Transformers, llama.cpp/GGUF (archivo `tehuelche-nano-q8_0.gguf`), Ollama, y el núcleo local AR.T.L.A.S. Nexus.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tehuelche-nano | ~101 M | 2048 tokens | CC-BY-SA-4.0 | GGUF y Transformers (Hugging Face) |
| MiniMind (base de código) | no disponible | no disponible | Apache-2.0 | GitHub |
| Qwen3 (formato de arquitectura exportada) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo muy pequeño: está pensado para buscar y citar información en documentos, no para razonar, programar ni responder de memoria.
- Fuera de la tarea RAG comete errores con frecuencia; la propia model card recomienda verificar las respuestas importantes en el documento citado.
- Riesgo de alucinación: aunque está ajustado para avisar cuando el dato no está, no se han publicado métricas de fidelidad.
- Limitación de idioma: solo español.
- Limitación de contexto: 2048 tokens de entrenamiento, lo que restringe el número y tamaño de fragmentos que se pueden pasar.
- Restricción de licencia: CC-BY-SA-4.0 implica atribución y compartir igual; hay que revisar las implicaciones para uso comercial y obras derivadas.
- Licencias de los datos de entrenamiento: FineWeb-2 (ODC-By 1.0), SQAC y RAG_Multilingual (CC-BY-SA-4.0), OASST2, Aya Dataset y Aya Collection (Apache-2.0).
- Sin datos publicados de benchmarks ni de latencia/throughput en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AI-Tech-AR/Tehuelche-nano-GGUF
- Repositorio Transformers: https://huggingface.co/AI-Tech-AR/Tehuelche-nano (referenciado en la model card)
- Base de código MiniMind: https://github.com/jingyaogong/minimind
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- SQAC: https://huggingface.co/datasets/PlanTL-GOB-ES/SQAC
- RAG_Multilingual: https://huggingface.co/datasets/projecte-aina/RAG_Multilingual
- OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Aya Dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Aya Collection: https://huggingface.co/datasets/CohereLabs/aya_collection_language_split
