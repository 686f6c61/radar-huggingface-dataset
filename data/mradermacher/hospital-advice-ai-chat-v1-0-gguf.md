# mradermacher/hospital-advice-ai-Chat-v1.0-GGUF

## Resumen

El modelo `hospital-advice-ai-Chat-v1.0` es un modelo de lenguaje conversacional de aproximadamente 1.100 millones de parametros, desarrollado por GodX777 y publicado originalmente en formato Hugging Face Transformers. Esta ficha documenta concretamente la version cuantizada en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo esta orientado a tareas de conversacion y, por su nombre, parece especializado en la provision de consejos o informacion relacionada con el ambito hospitalario. Se trata de un modelo pequeno (1.1B parametros) pensado para despliegue ligero, con soporte declarado unicamente para el idioma ingles. No se dispone de informacion publica sobre la arquitectura interna, el dataset de entrenamiento ni el proceso de alineacion.

Su relevancia practica reside en la disponibilidad de cuantizaciones estaticas que van desde 0,5 GB (Q2_K) hasta 2,3 GB (f16), lo que lo hace accesible para prototipos, entornos con recursos limitados y pruebas de concepto de asistentes conversacionales especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.100.048.384 (~1,1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base `GodX777/hospital-advice-ai-Chat-v1.0`. Por el numero de parametros (1.100.048.384) y la etiqueta `transformers`, se trata presumiblemente de un transformer decoder-only de escala ~1B, pero no hay confirmacion oficial en la informacion disponible.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino supervisado, RLHF o DPO. La model card del repositorio GGUF se limita a describir el proceso de cuantizacion estatica realizado por mradermacher, sin detallar el entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de tipo asistencial o informativo.
- Respuesta a preguntas dentro del dominio sugerido por su nombre (consejo hospitalario), aunque sin garantia de especializacion real verificada.
- Conversacion multi-turno basica (etiqueta `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Prototipado de asistentes conversacionales sanitarios: el modelo puede emplearse para validar flujos de dialogo en ingles sobre tematicas hospitalarias antes de invertir en modelos mayores, dado su bajo coste de inferencia.
- Chatbots de orientacion al paciente en entornos de demostracion: con cuantizaciones Q4_K_M (0,8 GB) puede desplegarse en un portatil para pruebas internas de experiencia de usuario.
- Generacion de respuestas FAQ en ingles: util para construir un sistema de preguntas frecuentes sobre servicios hospitalarios, siempre con supervision humana.
- Educacion y formacion: como ejemplo didactico de pipeline completo (modelo base, cuantizacion GGUF, despliegue con llama.cpp) en cursos de IA aplicada.
- Investigacion sobre modelos pequenos especializados: permite estudiar el comportamiento de un modelo de 1,1B afinado a un dominio concreto frente a modelos generalistas del mismo tamano.
- Despliegue en entornos con recursos muy limitados: la cuantizacion Q2_K (0,5 GB) permite ejecucion en CPU o GPUs integradas para pruebas de latencia y viabilidad.
- Integracion en pipelines de CI para pruebas de regresion conversacional: su reducido tamano facilita ejecuciones automatizadas frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M (0,8 GB de pesos mas overhead), ~1,5 GB para Q8_0 y ~2,5-3 GB para f16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen de sobra. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en GPUs integradas con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama (previa importacion del GGUF), servidores compatibles con la API de OpenAI (por la etiqueta `endpoints_compatible`), y transformers para el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hospital-advice-ai-Chat-v1.0 (GGUF) | ~1,1B | no disponible | no disponible | Hugging Face (GGUF) | Especializado por nombre en dominio hospitalario; solo ingles |
| TinyLlama-1.1B-Chat | ~1,1B | 2.048 tokens | Apache 2.0 | Hugging Face, GGUF, Ollama | Modelo generalista ampliamente adoptado, con benchmarks publicos |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, GGUF, Ollama | Contexto largo, multilingue, con evaluaciones oficiales |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face, GGUF, Ollama | Multilingue, buen rendimiento en codigo y matematicas |

La comparativa se ofrece como referencia de categoria (modelos ~1B); no se dispone de datos de rendimiento del modelo evaluado para contrastar resultados.

## Limitaciones y advertencias

- Ausencia total de informacion sobre licencia: no se puede confirmar si se permite uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Modelo unicamente en ingles: no apto para usuarios en castellano sin traduccion intermedia.
- Riesgo elevado de alucinacion en un dominio sensible como el sanitario: las respuestas no deben presentarse como consejo medico ni sustituir la orientacion de profesionales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas del mismo tamano.
- Longitud de contexto desconocida: limita el diseno de conversaciones multi-turno largas.
- Modelo de 1,1B parametros: capacidad de razonamiento y conocimiento factual limitados en comparacion con modelos de mayor escala.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No hay garantia de que el modelo base haya sido sometido a filtros de seguridad o alineacion; requiere moderacion adicional en produccion.
- Procedencia y trazabilidad del modelo base no verificadas mas alla de los metadatos de Hugging Face.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hospital-advice-ai-Chat-v1.0-GGUF
- Modelo base: https://huggingface.co/GodX777/hospital-advice-ai-Chat-v1.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#hospital-advice-ai-Chat-v1.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
