# mradermacher/bh-agentmujo-1-9b-GGUF

## Resumen

bh-agentmujo-1-9b-GGUF es la versión cuantizada en formato GGUF del modelo BH-Language-AI/bh-agentmujo-1-9b, un modelo de lenguaje de aproximadamente 8.950 millones de parámetros orientado específicamente a function calling y a flujos de trabajo con agentes de IA. La cuantización la ha realizado mradermacher, un colaborador habitual de la comunidad de Hugging Face especializado en generar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo base está desarrollado por BH-Language-AI y está especializado en el idioma bosnio (código ISO `bs`).

El modelo resuelve el problema de disponer de un LLM de tamaño medio (9B) que pueda ejecutarse en hardware de consumo y que esté afinado para tareas de agente: invocación de funciones, razonamiento multi-paso y conversación estructurada en bosnio. Su relevancia radica en que combina un tamaño manejable (con cuantizaciones que van desde 4 GB hasta 18 GB) con una especialización clara en tool calling, lo que lo hace útil para integrarlo en pipelines de automatización sin depender de APIs externas.

La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que facilita su adopción en producción. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada; la model card del repositorio GGUF se centra en los detalles de cuantización y no aporta datos técnicos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, presumiblemente decoder-only; no confirmado en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base presumiblemente en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base BH-Language-AI/bh-agentmujo-1-9b. Por el tamaño (8,95B parámetros) y el ecosistema (transformers, GGUF), se trata presumiblemente de un transformer decoder-only de escala 9B, pero no se confirma en la información proporcionada si emplea atención completa, atención lineal, arquitectura híbrida u otra variante. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado.

Lo que sí se desprende de las etiquetas del repositorio es que el modelo ha sido afinado específicamente para function calling y para su uso como agente de IA (`function-calling`, `ai-agents`), y que su idioma principal es el bosnio. La cuantización realizada por mradermacher es de tipo estático (no imatrix), según se indica en la model card: "weighted/imatrix quants seem not to be available (by me) at this time". Se ofrecen 12 variantes de cuantización, desde Q2_K (4,0 GB) hasta f16 (18,0 GB), pasando por Q4_K_M (5,8 GB) y Q8_0 (9,6 GB), que la propia model card marca como "fast, recommended" y "fast, best quality" respectivamente.

## Capacidades

- Generación de texto conversacional en bosnio, con soporte multi-turno.
- Function calling / tool calling: el modelo está etiquetado explícitamente para invocación de funciones, lo que permite estructurar llamadas a APIs y herramientas externas.
- Flujos de agente: etiquetado para `ai-agents`, lo que sugiere capacidad de razonamiento multi-paso y orquestación de tareas.
- Capacidades multilingües: limitadas al bosnio según la información disponible; no se confirman otros idiomas.
- No se dispone de información sobre modo thinking, visión, audio, matemáticas avanzadas ni generación de código especializada.
- Compatible con endpoints (`endpoints_compatible` en las etiquetas), lo que facilita su despliegue en infraestructuras de inferencia estándar.

## Casos de uso

- Automatización de atención al cliente en bosnio: el modelo puede gestionar conversaciones multi-turno con usuarios bosnios y, gracias a su especialización en function calling, derivar consultas a sistemas internos (CRM, bases de datos) mediante llamadas estructuradas.
- Agentes de automatización de tareas administrativas: integrado en un orquestador de agentes, puede interpretar instrucciones en bosnio y ejecutar acciones concretas (consultar APIs, enviar formularios, actualizar registros) mediante tool calling.
- Asistentes virtuales para administración pública o servicios locales en Bosnia y Herzegovina: al estar entrenado específicamente en bosnio, es adecuado para desplegar asistentes que interactúen con ciudadanos en su idioma nativo.
- Extracción estructurada de información: usar el modelo para convertir texto libre en bosnio en JSON estructurado mediante function calling, útil para pipelines de procesamiento documental.
- Prototipado de agentes en local: con cuantizaciones Q4_K_M (5,8 GB) o Q5_K_M (6,6 GB) puede ejecutarse en GPUs de consumo, lo que permite desarrollar y probar flujos de agente sin costes de API.
- Enrutamiento de consultas en sistemas RAG: el modelo puede clasificar y enrutar preguntas de usuarios bosnios hacia las fuentes de datos adecuadas mediante llamadas a funciones, integrándose en arquitecturas de recuperación aumentada.
- Despliegue en entornos con requisitos de soberanía de datos: al ser Apache 2.0 y ejecutable en local, permite procesar datos sensibles de usuarios bosnios sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~4,0 GB de pesos; ~5-6 GB de VRAM en total.
  - Q4_K_M: ~5,8 GB de pesos; ~7-8 GB de VRAM en total.
  - Q5_K_M: ~6,6 GB de pesos; ~8-9 GB de VRAM en total.
  - Q8_0: ~9,6 GB de pesos; ~11-12 GB de VRAM en total.
  - f16: ~18,0 GB de pesos; ~20-22 GB de VRAM en total.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 (cualquier cuantización hasta Q8_0).
  - Profesional: A100, H100 para f16 o para mayor throughput con Q8_0.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones (Q4_K_M en adelante con 8 GB o más de VRAM).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: vLLM, TGI, transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (especializados en bosnio y function calling). Se indica "no disponible" para parámetros de rendimiento y benchmarks de los modelos alternativos, ya que no se han proporcionado datos.

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| bh-agentmujo-1-9b | ~8,95B | no disponible | Apache 2.0 | Bosnio, function calling, agentes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para bosnio (`bs`); su rendimiento en castellano, inglés u otros idiomas no está garantizado y probablemente sea deficiente.
- Sesgos: no se dispone de información sobre sesgos conocidos; al estar entrenado principalmente en bosnio, puede reflejar sesgos culturales y lingüísticos del corpus utilizado.
- Alucinación: como todo LLM, existe riesgo de generar información falsa o inventar llamadas a funciones inexistentes; es necesario validar las salidas en producción.
- Contexto: se desconoce la longitud máxima de contexto; no se debe asumir una ventana amplia sin verificarlo.
- Datos de entrenamiento: no se especifican la composición del dataset ni las técnicas de alineación, lo que dificulta evaluar su robustez y seguridad.
- Cuantizaciones estáticas: las versiones GGUF son cuantizaciones estáticas (sin imatrix), lo que puede implicar una pérdida de calidad algo mayor que las cuantizaciones ponderadas en los niveles bajos (Q2_K, Q3_K_S).
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original por si hubiera condiciones adicionales no reflejadas en el repositorio GGUF.
- Madurez: el repositorio tiene muy pocas descargas (1.813) y likes (1), lo que sugiere poca validación por parte de la comunidad; conviene realizar pruebas propias antes de adoptarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/bh-agentmujo-1-9b-GGUF
- Modelo base: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Página de descargas del cuantizador: https://hf.tst.eu/model#bh-agentmujo-1-9b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
