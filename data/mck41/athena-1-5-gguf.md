# McK41/athena-1.5-GGUF

## Resumen

Athena 1.5 (GGUF) es una cuantización en formato GGUF del modelo Athena 1.5, un ajuste fino mediante LoRA del modelo base Qwen3-1.7B de Qwen. Lo publica el usuario McK41 en Hugging Face bajo el identificador `McK41/athena-1.5-GGUF`, y la model card atribuye el modelo original a Neumann AI. El ajuste se realizó sobre código web, conversación general y datos factuales.

El repositorio contiene un único archivo `athena-1.5-Q8_0.gguf` de 1,8 GB, pensado para su uso con llama.cpp y aplicaciones construidas sobre él. Un detalle relevante para evaluar su calidad: la conversión parte de la versión ONNX en 4 bits del modelo (`McK41/athena-1.5`), no de los pesos originales en precisión completa, por lo que el autor advierte que la calidad esperada es equivalente a la de esa versión de 4 bits y no a la del modelo base sin cuantizar.

Con 1.720.574.976 parámetros de pesos completos según los metadatos del Hub, se trata de un modelo pequeño de generación de texto, orientado a entornos con recursos limitados y a despliegues locales. Su licencia Apache 2.0 facilita el uso comercial, aunque el autor recomienda verificar hechos y código por el riesgo de error propio de un modelo de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B; detalles específicos de la arquitectura no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única incluida en el repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-1.7B de Qwen, realizado con LoRA según la model card. El autor indica que el ajuste se hizo sobre código web, conversación general y datos factuales, pero no se proporcionan cifras de tokens de entrenamiento, composición detallada del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable en este repositorio no está en el entrenamiento, sino en el proceso de conversión: el GGUF Q8_0 se generó a partir de la versión ONNX en 4 bits del modelo, no de los pesos en precisión completa. Esto implica que la cuantización Q8_0 no recupera la precisión perdida en el paso previo a 4 bits. Además, la plantilla de chat añade automáticamente el system prompt de Athena cuando el usuario no proporciona uno.

## Capacidades

- Generación de texto y conversación general, con plantilla de chat que inyecta un system prompt propio de Athena.
- Generación de código, dado que el ajuste incluyó código web entre sus datos de entrenamiento.
- Respuestas sobre hechos y conocimiento general, según los datos factuales usados en el ajuste.
- Compatible con endpoints y con el ecosistema llama.cpp, lo que permite integrarlo en aplicaciones locales.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de chat local en portátil o equipo de escritorio: con 1,8 GB en Q8_0 y arquitectura de 1,7B, el modelo cabe en CPU con llama.cpp y ofrece conversación general sin depender de la nube, adecuado para prototipos y uso personal.
- Autocompletado y asistencia de código en editor: el ajuste incluye código web, por lo que puede usarse como asistente de snippets y explicaciones en entornos de desarrollo con recursos limitados, siempre con revisión humana del código generado.
- Chatbot de soporte para consultas factuales sencillas: su tamaño permite respuestas rápidas en hardware modesto; conviene acotar el dominio y añadir verificación de hechos por el riesgo de alucinación.
- Integración en aplicaciones de escritorio o móviles mediante llama.cpp: el formato GGUF y la API de llama.cpp permiten incrustar el modelo en apps nativas sin infraestructura de servidor.
- Generación de texto en pipelines de pruebas y CI: al ser ligero, sirve para testear plantillas de chat, prompts y flujos de integración con modelos de lenguaje antes de pasar a modelos mayores.
- Experimentación académica con ajustes LoRA de bajo coste: el repositorio sirve como referencia de un pipeline completo (base Qwen3-1.7B, LoRA, exportación ONNX 4 bits y conversión GGUF) para estudiar el impacto de la cuantización en cadena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con el archivo Q8_0 de 1,8 GB, más overhead de contexto y runtime; el tamaño exacto depende de la longitud de contexto configurada en llama.cpp.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores, así como en Apple Silicon mediante Metal.
- Opciones de despliegue: llama.cpp y aplicaciones basadas en él (por ejemplo, Ollama o LM Studio si aceptan el GGUF), además de servidores compatibles con endpoints según los tags del repositorio.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,7B en Q8_0, se espera una generación fluida en GPU de consumo y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Athena 1.5 GGUF (este) | 1,72B | No disponible | Apache 2.0 | GGUF Q8_0 | Ajuste LoRA de Qwen3-1.7B convertido desde ONNX 4 bits |
| Qwen3-1.7B | 1,7B | No disponible en esta ficha | Apache 2.0 | Safetensors y GGUF oficiales | Modelo base sin ajuste; referencia directa |
| Llama 3.2 1B | 1,2B | No disponible en esta ficha | Licencia Llama | Safetensors y GGUF | Alternativa de tamaño similar de Meta |
| Gemma 3 1B | 1B | No disponible en esta ficha | Licencia Gemma | Safetensors y GGUF | Alternativa de Google de tamaño similar |

La comparativa se limita a parámetros, licencia y formato porque no hay datos de benchmarks ni de contexto en la información proporcionada. Frente a Qwen3-1.7B, Athena 1.5 añade un ajuste LoRA específico, pero parte de una versión 4 bits, por lo que no cabe esperar mejoras de precisión respecto al base.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un modelo pequeño y puede equivocarse; recomienda verificar hechos y código importantes.
- La conversión parte de la versión ONNX en 4 bits, no de los pesos originales en precisión completa, por lo que la calidad es la de esa versión 4 bits y no la del modelo base.
- Riesgo de alucinación en datos factuales y en código, agravado por el tamaño de 1,7B y por la cuantización en cadena.
- No se documentan sesgos conocidos ni idiomas soportados; la información multilingüe no está disponible.
- La longitud de contexto no está documentada en el repositorio; conviene consultar la del modelo base Qwen3-1.7B antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3-1.7B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni benchmarks publicados; para producción conviene evaluarlo internamente.
- La plantilla de chat añade un system prompt propio si el usuario no indica ninguno, lo que puede alterar el comportamiento esperado en integraciones que gestionan sus propios prompts.

## Enlaces

- Repositorio GGUF: https://huggingface.co/McK41/athena-1.5-GGUF
- Modelo original en ONNX 4 bits: https://huggingface.co/McK41/athena-1.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
