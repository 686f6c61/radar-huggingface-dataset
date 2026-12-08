# mradermacher/PhoneAgent-1.7B-GGUF

## Resumen

PhoneAgent-1.7B es un modelo de lenguaje de 1.728 millones de parametros (1,7B) desarrollado por alexc09 y especializado en tool calling y function calling para agentes telefonicos y despliegue on-device. La version aqui descrita es la cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en CPU y dispositivos con recursos limitados mediante llama.cpp. El modelo esta disenado especificamente para tareas de agente telefonico, lo que lo hace adecuado para automatizacion de llamadas, gestion de citas y flujos conversacionales estructurados.

El modelo base parte de una arquitectura transformer densa (no MoE) con 1.728.801.600 parametros totales y esta entrenado sobre el dataset alexc09/PhoneAgent-data. Su licencia es lfm1.0 (LFM Open License), lo que impone restricciones para uso comercial que deben revisarse antes de desplegarlo en produccion. La relevancia actual del modelo radica en su tamano reducido, que permite inferencia en dispositivos moviles y entornos edge, combinado con capacidad de tool calling, una combinacion poco frecuente en modelos de menos de 2B parametros.

La cuantizacion GGUF facilita el despliegue en llama.cpp y Ollama, con opciones que van desde 0,9 GB (Q2_K) hasta 3,6 GB (f16), lo que permite ajustar el equilibrio entre calidad y consumo de memoria segun el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (no MoE) |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (LFM Open License) |
| Formato de pesos | GGUF (cuantizado), safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,7B parametros, sin mezcla de expertos. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni numero de tokens de entrenamiento en la informacion proporcionada. El modelo base fue entrenado por alexc09 sobre el dataset alexc09/PhoneAgent-data, orientado a tareas de agente telefonico y tool calling. No se especifica si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion.

La cuantizacion GGUF realizada por mradermacher utiliza cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). El repositorio incluye tanto cuantizaciones estaticas como una version con imatrix (pesos ponderados) disponible en un repositorio separado. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de agente telefonico.
- Tool calling y function calling: el modelo esta especializado en invocar funciones y herramientas externas, lo que permite integrarlo en flujos de automatizacion.
- Soporte para agentes y razonamiento multi-paso, segun los tags del modelo (tool-calling, function-calling).
- Capacidad on-device: el tamano reducido y las cuantizaciones GGUF permiten ejecucion en dispositivos moviles y edge.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servicios de inferencia.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo puede gestionar conversaciones multi-turno en ingles e invocar funciones para consultar datos de clientes, abrir tickets o transferir a un agente humano, gracias a su soporte de tool calling y su tamano reducido para despliegue on-premise.
- Gestion de citas y reservas por telefono: el modelo puede interpretar la intencion del usuario, consultar disponibilidad mediante function calling y confirmar la cita, integrandose con un backend de calendario.
- Automatizacion de llamadas de verificacion: en escenarios de confirmacion de identidad o datos, el modelo puede estructurar el dialogo y llamar a APIs de validacion, reduciendo la carga de agentes humanos.
- Despliegue on-device en dispositivos moviles: gracias a las cuantizaciones Q4_K_S y Q4_K_M (1,2 GB), el modelo puede ejecutarse en telefonos y dispositivos edge con llama.cpp, sin depender de la nube.
- Integracion en pipelines de agentes de voz: el modelo puede actuar como capa de razonamiento y tool calling dentro de un sistema de voice bot, donde transcribe audio, decide la accion y genera la respuesta.
- Prototipado rapido de asistentes telefonicos: su licencia y formato GGUF permiten a desarrolladores experimentar con agentes conversacionales en local antes de escalar a modelos mayores.
- Enrutamiento de llamadas y clasificacion de intenciones: el modelo puede clasificar la solicitud del usuario y decidir la herramienta o el departamento adecuado mediante function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q2_K, 1,2 GB para Q4_K_S/Q4_K_M, 1,5 GB para Q6_K y 1,9 GB para Q8_0. La version f16 requiere unos 3,6 GB.
- GPU recomendadas: al ser un modelo de 1,7B, cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas y dispositivos moviles con cuantizaciones bajas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 2 GB de VRAM para cuantizaciones Q4 o superiores.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PhoneAgent-1.7B (este) | 1,7B | no disponible | lfm1.0 | GGUF, safetensors | Especializado en tool calling telefonico |
| Modelos 1-2B genericos (p. ej. Qwen2.5-1.5B, Llama-3.2-1B) | 1-2B | 32K-128K (segun modelo) | Apache 2.0 / Llama | GGUF, safetensors | Proposito general, no especializados en telefonia |
| Modelos de tool calling de mayor tamano (p. ej. 7B-8B) | 7-8B | 32K+ | variable | GGUF, safetensors | Mayor calidad pero requieren mas VRAM |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa con modelos genericos es orientativa y se basa en categorias de tamano, no en mediciones directas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse en ingles y en un dominio especifico (telefonia), puede presentar sesgos de dominio y de idioma.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar respuestas incorrectas o inventar datos, especialmente en tool calling si las herramientas no estan bien definidas.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun la model card; la longitud de contexto no esta documentada, lo que limita la planificacion de conversaciones largas.
- Restricciones de licencia: la licencia lfm1.0 (LFM Open License) impone condiciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- Caveat para produccion: el modelo tiene solo 1,7B parametros, por lo que su capacidad de razonamiento complejo es limitada en comparacion con modelos mayores; se recomienda validar el tool calling con pruebas exhaustivas.
- La cuantizacion Q3_K_M se marca como de menor calidad en la model card; para produccion se recomiendan Q4_K_M o superiores.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/PhoneAgent-1.7B-GGUF
- Modelo base: https://huggingface.co/alexc09/PhoneAgent-1.7B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/PhoneAgent-1.7B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PhoneAgent-1.7B-GGUF
- Dataset: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
