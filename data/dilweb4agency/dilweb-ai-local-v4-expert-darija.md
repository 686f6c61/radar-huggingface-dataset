# DilWeb4Agency/dilweb-ai-local-v4-expert-darija

## Resumen

DilWeb AI Local v4 — Expert Darija es un modelo de lenguaje compacto publicado por DilWeb Agency (desarrollado por Adil) y especializado en conversación en dariya marroquí. Se distribuye exclusivamente en formato GGUF con cuantización Q8_0 y está pensado para ejecutarse de forma totalmente local y offline dentro de la aplicación DIL Studio o en cualquier runtime compatible con llama.cpp, sin necesidad de API key ni conexión a internet.

El modelo cuenta con aproximadamente 1.543 millones de parámetros (1,54 B) según los pesos en safetensors del repositorio, y se ha ajustado finamente sobre 581 ejemplos curados de dariya en su versión v4. Su enfoque es deliberadamente acotado: conversación cotidiana, respuestas directas y ligeras en dariya, con soporte secundario de francés y árabe. No está orientado a razonamiento complejo ni a tareas de código o matemáticas.

Su relevancia actual radica en la escasez de modelos abiertos especializados en dariya marroquí y en la demanda de asistentes privados que funcionen en hardware modesto sin depender de la nube. La licencia Apache-2.0 facilita su integración comercial, aunque el volumen de datos de ajuste (581 ejemplos) limita la profundidad de sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se especifica la familia base en la model card) |
| Parametros totales | 1.543.714.304 (aprox. 1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Dariya marroquí, francés, árabe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`dilweb-ai-local-v4-q8_0.gguf`, 1,65 GB); safetensors en el repo (4,9 GB totales) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de tratarse de un modelo de generación de texto en formato GGUF. Por el recuento de parámetros (1,54 B) y el tamaño del archivo Q8_0 (1,65 GB), es coherente con un transformer decoder-only de escala pequeña, probablemente derivado de una base abierta de tamaño similar, aunque la familia base no se indica.

El ajuste se realizó sobre 581 ejemplos curados de dariya marroquí (versión v4), según declara el autor. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El modelo se distribuye con un system prompt recomendado en dariya que define su identidad y estilo de respuesta.

## Capacidades

- Generación de texto conversacional en dariya marroquí, con respuestas directas y breves.
- Comprensión y respuesta en francés y árabe como idiomas secundarios.
- Conversación multi-turno de tipo asistente local (chat).
- Ejecución 100% offline, sin dependencia de red ni de servicios externos.
- Integración nativa con DIL Studio (descarga con un clic) y con runtimes basados en llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en dariya: el modelo puede mantener diálogos cotidianos con usuarios marroquíes dentro de DIL Studio, sin enviar datos a la nube, lo que encaja con su diseño offline y su ajuste específico en dariya.
- Atención al cliente de proximidad en pequeños negocios: respuestas rápidas en dariya para consultas frecuentes (horarios, precios, disponibilidad), ejecutándose en un PC modesto sin coste de API.
- Privacidad en entornos sensibles: al no requerir conexión, es adecuado para conversaciones donde no se quiere que el contenido salga del equipo, como consultas personales o internas.
- Prototipado rápido de chatbots regionales: su tamaño de 1,65 GB en Q8_0 permite iterar y desplegar demos en portátiles sin GPU dedicada.
- Educación y práctica de idioma: puede servir como interlocutor básico para practicar dariya escrita en alfabeto latino.
- Integración embebida en aplicaciones de escritorio: al ser GGUF compatible con llama.cpp, se puede incrustar en herramientas locales que necesiten un asistente ligero en dariya o francés.
- Filtrado y respuestas de primer nivel en soporte multilingüe (dariya/francés): útil como capa inicial antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para el archivo Q8_0 (1,65 GB) más overhead de contexto; con contexto corto cabe en 2-3 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; también en iGPU y CPU gracias a su tamaño reducido.
- Opciones de despliegue: llama.cpp, DIL Studio (runtime propio basado en llama.cpp), Ollama (previa conversión/importación del GGUF) y otros runtimes compatibles con GGUF.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera baja latencia en hardware de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DilWeb AI Local v4 — Expert Darija | ~1,54 B | no disponible | Dariya, francés, árabe | Apache-2.0 | GGUF (Q8_0) |
| Modelos multilingües pequeños tipo Qwen2.5-1.5B | ~1,5 B | 32 K (tipico) | Multilingüe amplio | Apache-2.0 (segun variante) | safetensors, GGUF |
| Modelos tipo Llama 3.2 1B | ~1,2 B | 128 K (tipico) | Multilingüe | Llama Community License | safetensors, GGUF |

No se dispone de datos de benchmarks del modelo de DilWeb que permitan una comparación cuantitativa con estas alternativas; la comparación es estructural (tamaño, licencia y formato). Los modelos genéricos de 1-1,5 B ofrecen contextos documentados y ecosistema más amplio, mientras que DilWeb aporta especialización en dariya a costa de un ajuste con muy pocos ejemplos.

## Limitaciones y advertencias

- Ajuste fino con solo 581 ejemplos: cobertura limitada de temas y riesgo de respuestas superficiales o repetitivas fuera del dominio conversacional.
- Riesgo de alucinación elevado en preguntas factuales, complejas o fuera de la dariya cotidiana, dado su tamaño y volumen de entrenamiento.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Rendimiento inferior a modelos en la nube en razonamiento complejo, según reconoce el propio autor.
- Idiomas: el foco es la dariya en alfabeto latino; el soporte de francés y árabe es secundario y no se detalla su calidad.
- Sin documentación sobre sesgos: no hay evaluación publicada de sesgos sociales, religiosos o de género.
- Licencia Apache-2.0 permite uso comercial, pero no hay garantías del autor sobre exactitud o idoneidad para producción.
- El ecosistema es muy reducido (247 descargas, 1 like): poca validación externa y escasa comunidad para soporte.

## Enlaces

- Hugging Face: https://huggingface.co/DilWeb4Agency/dilweb-ai-local-v4-expert-darija
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
