# ITLL/granite-4.2-3b

## Resumen

Granite-4.2-3B es un modelo de lenguaje de tipo decoder-only dense transformer desarrollado por el equipo Granite de IBM, publicado el 25 de agosto de 2026 como parte de la familia Granite 4.2. Se trata del miembro compacto de la generación, con aproximadamente 3.660 millones de parámetros (3,66 B reales según los pesos en safetensors), construido sobre el modelo base ibm-granite/granite-4.1-3b-base y afinado para razonamiento. La familia Granite se orienta a uso empresarial e investigación bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La innovación principal de esta generación es el razonamiento nativo mediante cadena de pensamiento integrada (etiquetas think), que el modelo activa antes de emitir la respuesta final. Esto mejora el rendimiento en matemáticas, código, lógica multi-paso y flujos agénticos con tool calling. El modelo permite alternar entre modo de pensamiento completo (por defecto), modo sin pensamiento y modo de esfuerzo bajo, de forma que se puede equilibrar profundidad de razonamiento y latencia por consulta.

El modelo soporta de forma nativa 128K tokens de contexto, con extensión de contexto largo hasta 512K, y está entrenado y probado en doce idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino). Por su tamaño y su licencia permisiva, es un candidato claro para despliegue en una sola GPU, incluido hardware de consumo, y para tareas de razonamiento y agentes en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only dense transformer (GraniteForCausalLM) |
| Parámetros totales | 3.659.737.600 (≈3,66 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K nativo; extensión a 512K |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ/GPTQ no confirmadas) |
| Idiomas soportados | Inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino (otros idiomas pueden funcionar sin validación completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); bfloat16 |

## Arquitectura y entrenamiento

Granite-4.2-3B es un transformer denso decoder-only con los siguientes componentes: atención con Grouped Query Attention (GQA) de 40 cabezas de atención y 8 cabezas KV, tamaño de cabeza de 64, embedding de 2560 dimensiones y 40 capas. Usa Rotary Position Embedding (RoPE) con theta = 10.000.000, MLP con activación SwiGLU y tamaño oculto de 8192, normalización RMSNorm con epsilon 1e-5, y embeddings de entrada y salida separados (no atados). La precisión de los pesos publicados es bfloat16.

El modelo parte del base ibm-granite/granite-4.1-3b-base y se afina para razonamiento con cadena de pensamiento nativa, además de tool calling aumentado por razonamiento. La información proporcionada no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; estos datos figuran como no disponibles. La innovación técnica destacable es el control flexible de los modos de pensamiento (completo, sin pensamiento y esfuerzo bajo) dentro de un único modelo, lo que permite ajustar el coste computacional de la inferencia por consulta.

## Capacidades

- Generación de texto conversacional multi-turno en doce idiomas probados.
- Razonamiento con cadena de pensamiento nativa (etiquetas think) para matemáticas, lógica multi-paso y problemas complejos.
- Generación y comprensión de código.
- Tool calling y function calling, con razonamiento explícito sobre qué herramienta invocar y por qué.
- Flujos agénticos y razonamiento multi-paso orientados a tareas.
- Modos de pensamiento conmutables: completo (por defecto), sin pensamiento y esfuerzo bajo, para equilibrar latencia y profundidad.
- Contexto largo: 128K nativo con extensión hasta 512K para documentos extensos y conversaciones largas.
- Capacidades multilingües en inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.

## Casos de uso

- Razonamiento matemático y analítico: el modelo puede resolver problemas de varios pasos activando el modo de pensamiento completo, útil en asistentes de análisis financiero o educativo donde se requiere trazabilidad del razonamiento.
- Generación de código en producción: con soporte de tool calling y contexto de 128K, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección de errores con contexto de repositorio amplio.
- Agentes autónomos con herramientas: el razonamiento aumentado sobre la elección de herramientas permite construir agentes que deciden qué API invocar y en qué orden, reduciendo llamadas erróneas.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y en doce idiomas, adecuado para soporte internacional en una sola GPU.
- Procesamiento de documentos largos: la ventana de 128K (extensible a 512K) permite resumir contratos, informes o expedientes completos sin fragmentación.
- Asistentes de investigación y extracción de información: el modo de esfuerzo bajo permite respuestas rápidas para consultas simples, reservando el pensamiento completo para preguntas complejas.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3,66 B en bfloat16, cabe en GPUs de consumo, lo que facilita prototipado local y despliegue en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 los pesos ocupan aproximadamente 7,3 GB (tamaño del repo), por lo que se necesitan en torno a 8-10 GB de VRAM incluyendo caché KV para contextos moderados. En cuantización de 8 bits bajaría a unos 4 GB y en 4 bits a unos 2-2,5 GB, aunque estas cuantizaciones no están confirmadas en la información disponible.
- GPU recomendadas: A100 o H100 para contextos largos (128K-512K) y alto throughput; RTX 4090 o L40S para despliegue en una sola GPU con contexto medio.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) para contexto moderado en bfloat16; con cuantización cabría en GPUs de 8 GB.
- Opciones de despliegue: transformers de forma nativa; vLLM, TGI, llama.cpp u Ollama son opciones habituales para modelos de este tamaño, aunque la información proporcionada no confirma soporte específico.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El modo sin pensamiento y el de esfuerzo bajo reducen la latencia frente al modo completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.2-3B | 3,66 B | 128K (512K ext.) | Sí (modos conmutables) | Apache 2.0 | Hugging Face |
| Granite-4.2-8B | 8 B (denso) | 128K (512K ext.) | Sí | Apache 2.0 | Hugging Face |
| Granite-4.2-30B | 30 B (denso) | 128K (512K ext.) | Sí | Apache 2.0 | Hugging Face |
| Alternativas de otros fabricantes de ~3-4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar dentro de la propia familia Granite 4.2 (3B, 8B y 30B densos). No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Los sesgos conocidos del modelo no se detallan en la información proporcionada; como todo modelo entrenado con datos web a gran escala, es previsible que herede sesgos presentes en esos datos.
- Riesgo de alucinación inherente a los modelos generativos; el modo de pensamiento puede aumentar la longitud de la respuesta y no garantiza la veracidad de los pasos intermedios.
- Idiomas no listados pueden funcionar pero no han sido validados completamente; el rendimiento fuera de los doce idiomas probados es incierto.
- La extensión de contexto a 512K requiere técnicas específicas de extensión y puede degradar la calidad frente al contexto nativo de 128K; no se detalla el método de extensión.
- Licencia Apache 2.0: permite uso comercial y académico sin restricciones adicionales, pero no se ofrece garantía alguna por parte de IBM.
- El repositorio ITLL/granite-4.2-3b registra 0 descargas y 0 likes en el momento de la consulta y fue creado el 10 de diciembre de 2026; conviene verificar que se trata de una réplica fiel del modelo oficial de IBM antes de usarlo en producción.
- No hay datos publicados de benchmarks ni de cuantizaciones validadas en la información disponible, lo que limita la evaluación previa al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/granite-4.2-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Colección Granite 4.2: https://huggingface.co/collections/ibm-granite/granite-42-language-models
- Blog técnico: https://huggingface.co/blog/ibm-granite/granite-4-2
- Repositorio GitHub: https://github.com/ibm-granite/granite-4.2-language-models
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
