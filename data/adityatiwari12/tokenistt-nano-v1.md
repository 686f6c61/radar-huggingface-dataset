# adityatiwari12/tokenistt-nano-v1

## Resumen

Tokenistt Nano V1 es un perfil de despliegue local publicado por el desarrollador adityatiwari12 sobre los pesos de IBM Granite 4.0 Hybrid 350M Instruct. No se trata de un modelo entrenado desde cero ni de un ajuste fino: el archivo GGUF Q8_0 incluido es, según la model card, idéntico byte a byte a la release Q8_0 oficial de IBM, y lo que anade Tokenistt es una configuración de Ollama (Modelfile) con la plantilla de chat de Granite 4, una ventana de contexto configurada de 131.072 tokens y temperatura 0.

El modelo resuelve un problema acotado: servir como perfil local para que la herramienta Tokenistt seleccione contexto de repositorio y asista en revisiones de estándares de código. La arquitectura subyacente es la de Granite 4.0 Hybrid, un modelo hibrido de 340.332.224 parámetros totales (unos 350M), lo que lo situa en la gama ultra-ligera y permite ejecutarlo en CPU o en GPU de consumo con requisitos mínimos.

Su relevancia es limitada y muy específica: es un artefacto de integración para un flujo de trabajo concreto (CLI y MCP de Tokenistt), con licencia Apache 2.0 y formato GGUF listo para Ollama. No aporta innovaciones de entrenamiento propias y su valor depende enteramente del modelo base de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (base: IBM Granite 4.0 Hybrid 350M Instruct) |
| Parametros totales | 340.332.224 |
| Parametros activos | no disponible (no se indica configuracion MoE en la informacion) |
| Longitud de contexto | 131.072 tokens (ventana configurada en el Modelfile) |
| Tipos de cuantizacion | Q8_0 (unico archivo incluido) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0), con Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo base es IBM Granite 4.0 Hybrid 350M Instruct, un transformer hibrido de aproximadamente 350M parámetros. La model card de Tokenistt no detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO; esos datos remiten a la model card original de IBM, que no forma parte de la información proporcionada.

La contribución propia de Tokenistt es exclusivamente de empaquetado: aplica un perfil de Ollama sobre los pesos originales sin entrenamiento adicional, usa la plantilla de chat de Granite 4 publicada por Ollama y fija temperatura 0 para hacer la salida determinista. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal más allá de las que pueda incorporar el modelo de IBM.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Granite 4.0 Hybrid 350M Instruct.
- Selección de contexto de repositorio y asistencia en revisión de estándares de código dentro del flujo de Tokenistt.
- Integración con la CLI y el servidor MCP de Tokenistt para recuperar memoria de proyecto, evidencia de grafo y convenciones del repositorio.
- Ejecución local mediante Ollama, sin dependencia de API remota.
- Salida determinista por configuración de temperatura 0, útil para tareas de clasificación o selección repetible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes multi-paso, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Revisión de estándares de código en local: el modelo actúa como perfil de Tokenistt para evaluar convenciones de repositorio y señalar desviaciones, aprovechando la temperatura 0 para obtener veredictos reproducibles.
- Selección de contexto en asistentes de código: dado un repositorio, el modelo ayuda a decidir qué fragmentos son relevantes antes de pasarlos a un modelo mayor, reduciendo coste y latencia en pipelines de dos etapas.
- Despliegue en entornos sin conectividad: al ser un GGUF de 0,4 GB ejecutable con Ollama, encaja en estaciones de trabajo aisladas o CI con recursos limitados donde no se permite llamar a APIs externas.
- Integración vía MCP: conectado al servidor MCP de Tokenistt, sirve como capa de recuperación de memoria de proyecto y evidencia de grafo en herramientas compatibles con el protocolo.
- Prototipado rápido de asistentes conversacionales: con `ollama create` y `ollama run` se levanta un chat local en minutos, útil para validar plantillas de prompt antes de migrar a modelos mayores.
- Filtrado previo en pipelines de documentación: con contexto configurado de 131.072 tokens puede procesar bloques largos de texto para tareas de selección o etiquetado simple, aunque su calidad en generación abierta no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos; remite a la model card de IBM Granite 4.0 Hybrid 350M para los detalles de evaluación del modelo base.

## Requisitos de hardware

- VRAM estimada: con Q8_0 y 340M parámetros, el archivo ronda los 0,4 GB, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria, más el espacio para la caché KV según la longitud de contexto utilizada.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una RTX 3060 van sobradas.
- CPU: al ser un modelo de 350M en Q8_0, es viable en CPU sola con llama.cpp u Ollama, aunque el throughput dependerá del número de núcleos.
- Despliegue: Ollama es la vía documentada (`ollama create` con el Modelfile incluido). llama.cpp es compatible por el formato GGUF. vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tokenistt Nano V1 | 340M | 131.072 (configurado) | GGUF Q8_0 + Modelfile | Apache 2.0 | Perfil de Ollama sobre Granite 4.0 Hybrid 350M, sin entrenamiento propio |
| IBM Granite 4.0 Hybrid 350M Instruct | ~350M | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 | Modelo base original; misma calidad de pesos |
| Qwen2.5-0.5B-Instruct | ~500M | 32.768 | safetensors, GGUF | Apache 2.0 | Alternativa de gama similar con contexto menor |
| SmolLM2-360M-Instruct | ~360M | 8.192 | safetensors, GGUF | Apache 2.0 | Alternativa ultra-ligera con ventana de contexto muy inferior |

La comparativa se limita a parámetros, contexto y licencia porque no hay benchmarks publicados para este artefacto. Frente a Granite 4.0 Hybrid 350M, la única diferencia práctica es el empaquetado para Ollama y la configuración de contexto y temperatura.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son idénticos a la release Q8_0 de IBM, por lo que hereda todas las limitaciones del modelo base de 350M, incluida una capacidad de razonamiento y generación muy inferior a modelos de mayor tamaño.
- La ventana de 131.072 tokens es una configuración del Modelfile, no una garantía de calidad en contextos largos; en un modelo de 350M la degradación con contextos extensos es esperable.
- Riesgo de alucinación alto en tareas de generación abierta, típico de modelos de esta escala; el uso previsto (selección de contexto y revisión de estándares) es más acotado.
- Idiomas soportados no documentados; no se debe asumir un rendimiento multilingüe sólido en castellano.
- Sesgos conocidos: no documentados en la información proporcionada; se remiten a la model card de IBM.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar el archivo `SHA256SUMS` para confirmar la integridad del GGUF antes de desplegarlo.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, y su mantenimiento depende de un único autor; no hay garantía de soporte a largo plazo.
- La utilidad práctica está ligada a la herramienta Tokenistt; fuera de ese flujo, es simplemente una copia empaquetada de Granite 4.0 Hybrid 350M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityatiwari12/tokenistt-nano-v1
- Modelo base (IBM Granite 4.0 Hybrid 350M): https://huggingface.co/ibm-granite/granite-4.0-h-350m
- GGUF oficial de IBM (Q8_0): https://huggingface.co/ibm-granite/granite-4.0-h-350m-GGUF
- Modelo Granite 4 en Ollama: https://ollama.com/library/granite4
- Repositorio Tokenistt (CLI y MCP): https://github.com/Complete-tokenistt/tokenistt/tree/ba1ca4a04aba8ad8cc373e60cfbd70501ba6c19a/models/tokenistt-nano-v1
