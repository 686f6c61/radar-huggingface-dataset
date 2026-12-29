# antdigital-ai/LingDT-Decision-Fast-1.1-GGUF

## Resumen

LingDT-Decision-Fast-1.1-GGUF es la versión cuantizada en formato GGUF de LingDT-Decision-Fast-1.1, un modelo de decisión orientado a extracción de información desarrollado por antdigital-ai. El repositorio publica los pesos en cuatro precisiones (BF16, Q8_0, Q5_K_M y Q4_K_M) con un total de 7.894.967.459 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de ~8.000 millones de parámetros.

El modelo no es un generador de texto generalista, sino un *decision model*: está diseñado para emitir decisiones estructuradas sobre información extraída de una entrada conversacional. Su distribución en GGUF permite ejecutarlo con llama.cpp en hardware modesto, y el autor indica que se acompaña de cabezas de decisión (*decision heads*), configuración y un directorio `serving/` con un plugin para vLLM y SGLang sobre llama.cpp CUDA.

Su relevancia radica en empaquetar un modelo de decisión de ~8B en cuantizaciones de 4 y 5 bits bajo licencia Apache 2.0, lo que facilita el despliegue en entornos de producción con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de decisión; arquitectura base no detallada en la información proporcionada) |
| Parametros totales | 7.894.967.459 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (sin cuantizar), Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LingDT-Decision-Fast-1.1, ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de alineación como RLHF o DPO. Los metadatos del Hub indican un total de 7.894.967.459 parámetros y el repositorio GGUF ocupa 35,7 GB, coherente con la publicación conjunta de pesos en BF16 (unos 15,8 GB para ~7,9B parámetros a 16 bits) y tres cuantizaciones adicionales.

El elemento diferencial explícito en la model card es el carácter de *decision model* con extracción de información: el modelo no se limita a generar texto, sino que emite decisiones estructuradas. La model card advierte de un requisito operativo concreto: hay que seleccionar un único archivo GGUF y conservar las *decision heads*, la configuración y el directorio `serving/`, lo que indica que la inferencia correcta depende de componentes auxiliares más allá de los pesos cuantizados.

## Capacidades

- Modelo de decisión: emisión de decisiones estructuradas sobre información extraída de la entrada.
- Extracción de información como tarea principal ("information-extraction" en los tags).
- Conversacional ("conversational" en los tags del repositorio).
- Compatible con endpoints (`endpoints_compatible`).
- Cuantización portable vía GGUF para ejecución en llama.cpp.
- Integración declarada con vLLM y SGLang mediante el plugin de `serving/` sobre llama.cpp CUDA.
- Generación de texto libre, razonamiento avanzado, código, matemáticas, visión, audio, tool calling y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación y enrutado de solicitudes en un backend de atención al cliente: el modelo actúa como decisor que asigna cada conversación a la cola o al agente adecuado, al ser un modelo de decisión entrenado para extraer información de la entrada.
- Extracción estructurada de campos en formularios o documentos conversacionales: se usa para decidir qué campos están presentes y completos, y qué información falta por solicitar al usuario.
- Validación de intenciones en flujos de agente: dado un historial de turnos, el modelo decide si el objetivo del usuario está resuelto, si debe llamarse a una herramienta o si hay que repreguntar, integrándose en una máquina de estados.
- Control de calidad en pipelines de extracción automática: el modelo emite la decisión de aceptar, revisar o rechazar un registro extraído, actuando como filtro en un proceso por lotes.
- Despliegue en periferia con llama.cpp: la disponibilidad de Q4_K_M y Q5_K_M permite ejecutar el modelo en servidores con GPU de gama media o incluso CPU, para tareas de decisión de baja latencia.
- Integración en infraestructura existente de serving: el plugin de vLLM y SGLang sobre llama.cpp CUDA permite exponer el modelo como endpoint compatible en una plataforma ya desplegada.
- Filtrado previo de conversaciones en un sistema de analítica: el modelo decide si una conversación es relevante para el conjunto de datos o debe descartarse, con coste mucho menor que un modelo de ~8B en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño de pesos: ~7,9B parámetros. El repo completo ocupa 35,7 GB porque agrupa cuatro variantes.
- BF16 (sin cuantizar): en torno a 15,8 GB de pesos, más memoria para contexto y cabezas de decisión; requiere GPU de 24 GB o superior (RTX 4090, L40S, A100 40 GB).
- Q8_0: aproximadamente 8,4 GB de pesos; entra en GPU de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080).
- Q5_K_M y Q4_K_M: aproximadamente 5,5-4,7 GB de pesos; encajan en GPU consumer de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) y, con Q4_K_M, en configuraciones de 6 GB.
- Aceleradores recomendados para producción: A100 40/80 GB, H100 o L40S para BF16 con lotes grandes; tarjetas consumer sin VRAM de sobra para las versiones cuantizadas.
- Opciones de despliegue: llama.cpp (CUDA) como runtime base; plugin oficial para vLLM y SGLang mediante el directorio `serving/`; ejecución en CPU viable con Q4_K_M/Q5_K_M, a costa de latencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.1-GGUF | 7,9B | No disponible | GGUF (BF16, Q8_0, Q5_K_M, Q4_K_M) | Apache 2.0 | Modelo de decisión con cabezas auxiliares y plugin vLLM/SGLang |
| LingDT-Decision-Fast-1.1 | No disponible | No disponible | No disponible | Apache 2.0 | Versión base sin cuantizar en el Hub |
| Alternativas generalistas de ~8B (p. ej. Llama 3.1 8B, Qwen2.5 7B) | 7-8B | 32K-128K | GGUF, safetensors | Licencias propias | No disponible en la información proporcionada; no son modelos de decisión |

No se dispone de datos de rendimiento comparativo ni de modelos de decisión contemporáneos verificados en la información proporcionada; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- La model card no detalla sesgos, composición del entrenamiento ni evaluación de alucinación; no hay datos disponibles para valorarlos.
- La longitud de contexto no está documentada, lo que impide garantizar el comportamiento en entradas largas.
- Los idiomas soportados no se especifican; no se puede asumir cobertura multilingüe.
- La inferencia requiere conservar las *decision heads*, la configuración y el directorio `serving/`; usar únicamente el archivo GGUF puede producir un modelo incompleto o incorrecto. Esta advertencia figura explícitamente en la model card.
- Las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la precisión de la decisión respecto a BF16; el autor no publica comparativas de exactitud entre precisiones.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligaciones de atribución y conservación del aviso de licencia.
- Fecha de publicación reciente (24 de diciembre de 2026) y ausencia de likes; arquitectura, entrenamiento y benchmarks no documentados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1-GGUF
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Guía de uso mencionada en la model card: `USAGE.md` dentro del repositorio GGUF (no se proporciona URL directa)
