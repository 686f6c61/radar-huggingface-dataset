# AI-Tech-AR/Tehuelche-mini-1.7B

## Resumen

Tehuelche-mini-1.7B es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por AI-Tech (Argentina) dentro del ecosistema AR.T.L.A.S., especializado en generación aumentada por recuperación (RAG) en español. Se construye mediante ajuste LoRA sobre Qwen3-1.7B (Alibaba) y está diseñado para consultar documentos: responde únicamente con lo que contienen los fragmentos recuperados, cita el fragmento del que sale cada dato y avisa cuando la respuesta no está en la evidencia. El problema que resuelve es el de la fidelidad documental en asistentes en español sobre corpus pequeños, donde un modelo de 1.7B generalista tiende a responder de memoria y alucinar.

La relevancia actual radica en su tamaño reducido (aproximadamente 1,1 GB en cuantización Q4_K_M) y su integración con formatos RAG operativos: cuatro protocolos de AR.T.L.A.S., incluido el formato RAG con marcas `[n]` y el formato Nexus con `[Fragmento n]`. El modelo se ofrece en transformers y en GGUF, con soporte declarado para llama.cpp y Ollama, lo que permite ejecutarlo en portátiles o entornos de recursos limitados. Su ventana de contexto, los tipos de cuantización completos y el número de tokens de entrenamiento no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B, 28 capas) con ajuste LoRA r=32 sobre atención y MLP fusionado en los pesos |
| Parametros totales | 1.700 M (según model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Español (es) |
| Licencia | CC-BY-SA-4.0 (base Qwen3-1.7B bajo Apache-2.0, incluida como LICENSE-Qwen3) |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de Qwen3 con 28 capas y 1.700 millones de parámetros. ESG es que AI-Tech realizó un ajuste LoRA de rango 32 sobre las capas de atención y MLP, posteriormente fusionado en los pesos. El ajuste se realizó sobre 22.293 conversaciones compuestas por: preguntas sobre documentos extraídas de SQAC (12.000 ejemplos) y RAG_Multilingual (624), preguntas sobre documentos institucionales ficticios generados para la prueba (7.000), conversación general a partir de Aya Dataset y OASST2 (2.500) e identidad (resto). No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset de conversación general. No se menciona el uso de RLHF ni DPO.

Como innovación operativa, el modelo distingue dos modos de razonamiento: por defecto responde rápido sin razonamiento interno, y activa el modo de razonamiento si el mensaje incluye `/think` o si se pasa `enable_thinking=true`. Asimismo, implementa cuatro formatos de interacción del ecosistema AR.T.L.A.S.: Nexus (citación con `[Fragmento n]`), agentes, AR.T.L.A.S. RAG (citación `[n]`) y RAG como proveedor de Nexus. Los documentos institucionales usados en la prueba son ficticios, reservados y no se emplearon durante el entrenamiento.

## Capacidades

- Generación de texto en español con enfoque específico en preguntas sobre documentos recuperados.
- RAG con citas explícitas: responde solo con la evidencia proporcionada y marca el fragmento del que procede cada dato.
- Señalización de falta de evidencia: avisa cuando la respuesta no aparece en los fragmentos.
- Razonamiento en modo opt-in mediante el prefijo `/think` o `enable_thinking=true`.
- Conversación multi-turno con identidad propia del modelo.
- Capacidad multilingüe limitada al español (es).
- Sin soporte declarado de tool calling, function calling, agentes autónomos ni visión/audio.
- Formato AR.T.L.A.S. Nexus y formato RAG como proveedor de Nexus, orientados a integración con herramientas de búsqueda local.

## Casos de uso

- Asistente de atención al cliente sobre documentación interna: el modelo consulta fragmentos recuperados de bases documentales y cita la fuente de cada afirmación, lo que permite al operador verificar la respuesta antes de enviarla. Es adecuado porque está ajustado específicamente para responder a partir de evidencia y avisar si no la encuentra.
- Búsqueda y consulta de corpus institucionales: integrado en pipelines de RAG con formatos `[n]` o `[Fragmento n]`, sirve para que empleados pregunten sobre normativa, contratos o procedimientos y obtengan respuestas trazables al documento fuente.
- Verificación documental con contrato de fidelidad: el modelo marca cuando no encuentra la respuesta, por lo que puede usarse como primer filtro en revisiones documentales donde la alucinación es más costosa que un "no encontrado".
- Despliegue local en portátiles o entornos sin GPU: con GGUF Q4_K_M de aproximadamente 1,1 GB, puede ejecutarse mediante llama.cpp u Ollama en equipos de consumo para asistentes personales sobre documentos propios.
- Prototipado rápido de asistentes RAG en español: la disponibilidad en transformers y GGUF, junto con el formato de citación, acelera la validación de ideas de producto en entornos de desarrollo con presupuesto reducido.
- Integración en aplicaciones de escritorio del ecosistema AR.T.L.A.S. Nexus: el modelo se registra en el núcleo local escribiendo `AI-Tech-AR/Tehuelche-mini-1.7B-GGUF`, lo que permite añadir un asistente conversacional local sobre documentación del usuario.
- Generación de resúmenes con anclaje documental: a partir de fragmentos recuperados, produce resúmenes en español con citas, útil en flujos de trabajo de análisis de noticias o informes institucionales.
- Estimación de preguntas frecuentes sobre un corpus: sobre documentos de la organización (como las noticias y artículos de Wikipedia de SQAC), permite construir un asistente FAQ con trazabilidad de respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la información disponible. La model card indica explícitamente "(sin prueba)" para la sección de resultados y advierte que el rendimiento puede variar con documentos reales, ya que los documentos institucionales de prueba son ficticios.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M (aproximadamente 1,1 GB de pesos), se espera un uso total en torno a 1,5–2 GB para el modelo y el contexto, sin sobrecarga significativa de KV cache para ventanas cortas. En Q8_0 el requisito es mayor (del orden de 2–2,5 GB de pesos); no se dispone de cifras oficiales.
- GPU recomendadas: no disponible de forma explícita en la información. Por tamaño, el modelo puede ejecutarse en GPU de consumo como RTX 3060, RTX 4060/4070 o superiores, así como en A100/H100 si se busca throughput en servidor.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con al menos 4 GB de VRAM en Q4_K_M y 6 GB en Q8_0 según estimaciones por tamaño, no confirmadas por el autor.
- Opciones de despliegue: Transformers (repositorio `AI-Tech-AR/Tehuelche-mini-1.7B`), llama.cpp, Ollama mediante Modelfile (`ollama create tehuelche-mini -f Modelfile`), y TGI según la etiqueta `text-generation-inference` del modelo. El modelo está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.
- El recuento de parámetros de la tarjeta de Hugging Face no está verificado y no se ha utilizado para inferir tamaño de pesos ni VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tehuelche-mini-1.7B | 1.700 M | No disponible | RAG y citas en español, LoRA sobre Qwen3-1.7B | CC-BY-SA-4.0 | Hugging Face, GGUF, Ollama |
| Qwen3-1.7B (base) | 1.700 M | No disponible en esta ficha | Generalista multilingüe | Apache-2.0 | Hugging Face, GGUF |
| Otros modelos de 1-2B en español | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación se limita al modelo base Qwen3-1.7B, disponible bajo Apache-2.0 y orientado a uso general, frente al ajuste específico de Tehuelche para RAG con citas. No se dispone de información de otros modelos comparables en el material proporcionado.

## Limitaciones y advertencias

- Modelo pequeño: la model card advierte que rinde mejor buscando y citando información en documentos que razonando o respondiendo de memoria.
- Riesgo de alucinación: puede equivocarse; se recomienda verificar las respuestas importantes en el documento citado.
- Rendimiento no validado con documentos reales: los documentos de prueba son ficticios y reservados; el rendimiento puede variar en corpus reales.
- Soporte idiomático restringido al español; no se declaran capacidades multilingües.
- No se declara soporte de tool calling, function calling ni agentes autónomos.
- Licencia CC-BY-SA-4.0: se permite uso comercial, copia y redistribución citando autoría (AI-Tech · AR.T.L.A.S.) y fuentes, pero las versiones modificadas distribuidas deben compartirse bajo la misma licencia.
- El modelo base Qwen3-1.7B se distribuye bajo Apache-2.0 y su licencia se adjunta como `LICENSE-Qwen3`.
- Longitud de contexto y tipos de cuantización fuera de los GGUF listados no están documentados.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI-Tech-AR/Tehuelche-mini-1.7B
- Repositorio GGUF: https://huggingface.co/AI-Tech-AR/Tehuelche-mini-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Web del autor: https://ai-tech.ar
- Contacto: contacto@ai-tech.ar
- Dataset SQAC: https://huggingface.co/datasets/PlanTL-GOB-ES/SQAC
- Dataset RAG_Multilingual: https://huggingface.co/datasets/projecte-aina/RAG_Multilingual
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PEFT: https://github.com/huggingface/peft
