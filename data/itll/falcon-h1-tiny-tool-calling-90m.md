# ITLL/Falcon-H1-Tiny-Tool-Calling-90M

## Resumen

Falcon-H1-Tiny-Tool-Calling-90M es un modelo de lenguaje causal decoder-only de 90 millones de parámetros desarrollado por el Falcon-LLM Team del Technology Innovation Institute (TII) de Abu Dabi. Forma parte de la familia Falcon-H1-Tiny, una serie de modelos extremadamente pequeños orientados a despliegue en el borde (edge) y a tareas de llamada a herramientas (tool calling) en entornos con recursos muy limitados. El repositorio concreto que nos ocupa es una variante afinada para conversación y function calling, publicada por el usuario ITLL sobre la base del modelo original de TII.

La arquitectura es híbrida: combina capas de atención transformer con capas Mamba (modelo de espacio de estados), una elección que busca reducir el coste computacional y de memoria en inferencia manteniendo capacidad de modelado de secuencias. Con solo 91.131.072 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 0,2 GB, el modelo está pensado para ejecutarse en CPU, dispositivos móviles, Raspberry Pi y GPUs de consumo muy modestas.

Su relevancia actual radica en la tendencia hacia modelos pequeños especializados que puedan ejecutarse localmente con latencia baja y sin depender de infraestructura cloud. La especialización en tool calling a este tamaño es poco habitual y resulta interesante para pipelines de agentes ligeros, automatización embebida y prototipado rápido. La información pública disponible sobre esta variante concreta es escasa: la model card es prácticamente la plantilla genérica de la familia Falcon-H1-Tiny, sin datos específicos de entrenamiento ni evaluación para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Mamba (causal decoder-only) |
| Parametros totales | 91.131.072 (aproximadamente 90M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q8_0 mencionado en la model card); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (según model card) |
| Licencia | Falcon-LLM License (other) |
| Formato de pesos | safetensors; GGUF disponible para llama.cpp y Ollama |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que intercala bloques de atención transformer con bloques Mamba. Este diseño, popularizado por propuestas como Jamba o Zamba, permite reducir el coste de atención cuadrática en secuencias largas y disminuir el estado KV en memoria, algo crítico en modelos de tamaño reducido que deben operar en hardware limitado. Al ser un decoder-only causal, genera texto autorregresivamente de forma estándar.

Los detalles concretos de entrenamiento de esta variante no están publicados en la información disponible. La model card remite al blogpost técnico de la familia Falcon-H1-Tiny (enlace incluido más abajo) para el protocolo de entrenamiento, pero no aporta cifras de tokens, composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica el proceso de afinado que da lugar a la variante "Tool-Calling". El modelo base declara entrenamiento en inglés.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Llamada a herramientas (tool calling / function calling), que es la especialidad declarada de esta variante.
- Razonamiento de un solo paso adecuado para tareas simples de extracción, clasificación y formateo.
- Integración en pipelines de agentes ligeros donde el modelo actúa como enrutador o selector de herramientas.
- Ejecución local en CPU y dispositivos de borde gracias a su tamaño reducido.
- Compatibilidad con múltiples runtimes de inferencia: transformers, vLLM, SGLang, llama.cpp, Ollama y MLX.
- Capacidades multilingües: no disponibles más allá del inglés declarado.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Enrutador de herramientas en agentes: el modelo recibe la consulta del usuario y el catálogo de funciones disponibles y devuelve la llamada estructurada adecuada. Su tamaño permite ejecutarlo en el mismo dispositivo que el orquestador, sin coste de red.
- Automatización de asistentes embebidos: integrado en aplicaciones de escritorio o móviles mediante llama.cpp u Ollama, gestiona conversaciones cortas y dispara acciones locales (abrir apps, consultar APIs) con latencia de milisegundos en CPU.
- Preprocesado y clasificación de tickets: dado su bajo coste, puede clasificar y etiquetar grandes volúmenes de mensajes de soporte antes de pasarlos a un modelo mayor, actuando como filtro económico.
- Prototipado rápido de pipelines de function calling: sirve para validar esquemas de herramientas y flujos de agente en local antes de escalar a modelos mayores, reduciendo el coste de iteración.
- Dispositivos IoT y edge computing: en una Raspberry Pi o un dispositivo con poca RAM, el modelo puede gestionar comandos de voz transcritos y decidir qué API invocar, sin conexión a internet.
- Generación de texto auxiliar en herramientas de desarrollo: completar campos estructurados, generar JSON de configuración o transformar formatos en editores y scripts de CI, donde un modelo de 90M es suficiente y no requiere GPU.
- Filtrado y moderación ligera: clasificación rápida de contenido en tiempo real en el propio dispositivo, con la ventaja de que los datos no salen del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blogpost técnico de la familia Falcon-H1-Tiny para evaluaciones detalladas, pero no incluye cifras concretas para este checkpoint ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en bf16 (pesos); en torno a 0,1 GB en cuantización Q8_0 y menos en Q4. Cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en todas las GPU modernas e incluso en iGPU y en dispositivos móviles.
- Opciones de despliegue: transformers, vLLM (versión 0.9.0 o superior), SGLang, llama.cpp, Ollama y MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera latencia de pocos milisegundos por token en CPU moderna, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Falcon-H1-Tiny-Tool-Calling-90M | 91M | No disponible | Falcon-LLM License | Híbrido transformer+Mamba, especializado en tool calling |
| Qwen2.5-0.5B-Instruct | 494M | 32K | Apache 2.0 | Transformer denso, multilingüe, ampliamente soportado |
| SmolLM2-135M-Instruct | 135M | 8K | Apache 2.0 | Transformer denso, orientado a edge, con datos de entrenamiento publicados |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community License | Mayor capacidad pero más recursos; soporte de tool calling |

La comparación numérica de rendimiento no está disponible para este checkpoint. Frente a las alternativas, la ventaja principal del Falcon-H1-Tiny-90M es su tamaño mínimo y la arquitectura híbrida, que puede reducir el coste de inferencia en secuencias largas; la desventaja es la falta de documentación pública y de evaluaciones que permitan validar su calidad frente a modelos densos de tamaño similar con licencias más permisivas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse en inglés, es probable que herede sesgos de los corpus angloparlantes.
- Riesgo de alucinación: elevado en un modelo de 90M; no debe usarse para tareas que requieran precisión factual sin verificación externa.
- Limitaciones de contexto e idioma: contexto máximo no publicado; solo se declara inglés, por lo que el rendimiento en castellano u otros idiomas será probablemente deficiente.
- Restricciones de licencia: la Falcon-LLM License no es una licencia de código abierto estándar; es necesario revisar los términos en el enlace oficial antes de un uso comercial, ya que puede incluir condiciones de atribución o restricciones.
- Caveat de producción: la model card es una plantilla genérica de la familia y no documenta el proceso de afinado específico de esta variante "Tool-Calling"; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- El autor del repositorio (ITLL) es distinto del desarrollador original (TII); conviene verificar la procedencia y la integridad de los pesos antes de desplegarlos.
- No apto para razonamiento complejo, matemáticas avanzadas ni generación de código de calidad; su rol es la selección de herramientas y el diálogo simple.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ITLL/Falcon-H1-Tiny-Tool-Calling-90M
- Modelo base original (TII): https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Tool-Calling
- Blogpost técnico de la familia Falcon-H1-Tiny: https://huggingface.co/spaces/tiiuae/tiny-h1-blogpost
- Términos y condiciones de la licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Technology Innovation Institute: https://www.tii.ae
- Servidor de Discord del equipo Falcon-LLM: https://discord.gg/trwMYP9PYm
