# 42ailab/MiroThinker-1.7-mini-GGUF

## Resumen

MiroThinker-1.7-mini es un modelo de lenguaje de tipo agente orientado a investigación profunda (deep research), desarrollado por MiroMind AI y distribuido bajo licencia Apache 2.0. Se construye sobre una arquitectura Qwen3 de mezcla de expertos (MoE) con 30.532 millones de parámetros totales, de los cuales solo una fracción se activa por token, lo que reduce los requisitos de memoria y cómputo en inferencia. Está diseñado específicamente para tareas que requieren decenas o cientos de pasos de razonamiento con llamadas a herramientas, no para responder en un solo turno.

El repositorio que nos ocupa, `42ailab/MiroThinker-1.7-mini-GGUF`, no es un modelo nuevo: es una conversión a formato GGUF del modelo original de MiroMind AI, publicada por 42ailab para su ejecución local en macOS, Windows y Linux. La cuantización Q4_K_M reduce el peso de 61,1 GB en bf16 a 18,6 GB, aproximadamente el 30 % del original, manteniendo la licencia Apache 2.0 del upstream.

Su relevancia actual radica en que permite ejecutar un agente de investigación multi-paso de forma completamente offline y privada, sin enviar consultas, trazas de búsqueda ni material interno a servicios en la nube. El contexto declarado alcanza los 256 000 tokens, aunque en la práctica está limitado por la memoria de la máquina anfitriona.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen3 |
| Parámetros totales | 30.532.122.624 (≈30,5 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 256 000 tokens (declarado; limitado por memoria local) |
| Tipos de cuantización | Q4_K_M (única incluida en el repo) |
| Idiomas soportados | zh, en (chino verificado empíricamente por el publicador) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `MiroThinker-1.7-mini-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es MiroThinker-1.7-mini, de MiroMind AI, construido sobre la arquitectura Qwen3 en configuración de mezcla de expertos. Con 30,5 B de parámetros totales, activa solo una fracción de ellos por token, de modo que el consumo de memoria y la velocidad en inferencia se aproximan a los de un modelo notablemente más pequeño. El contexto máximo declarado es de 256 000 tokens, suficiente para sostener decenas de rondas de lectura y consulta dentro de una misma tarea.

El entrenamiento está orientado explícitamente al uso multi-paso de herramientas: el upstream lo diseñó para soportar hasta 300 llamadas a herramientas en una sola tarea, en lugar de optimizarlo para respuestas de un solo turno. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La conversión a GGUF realizada por 42ailab no modifica los pesos más allá de la cuantización Q4_K_M y conserva la plantilla de chat original, detectada correctamente por su motor de inferencia.

## Capacidades

- Generación de texto y razonamiento multi-paso con cadenas largas de pensamiento (bloque de razonamiento que se cierra correctamente, según verificación del publicador).
- Uso intensivo de herramientas (tool calling / function calling): diseñado para encadenar hasta 300 llamadas por tarea.
- Comportamiento agéntico: decide qué herramienta invocar a continuación en función de lo leído hasta el momento.
- Investigación profunda (deep research): consulta iterativa, lectura de fuentes y síntesis de información dispersa.
- Capacidades multilingües en chino e inglés; el chino se verificó empíricamente con respuestas fluidas pese a que la model card upstream solo lista inglés.
- Integración con clientes que hablan la API de OpenAI o de Anthropic, actuando como "cerebro local" del cliente.
- No incluye búsqueda web ni navegación integradas: esas capacidades debe aportarlas el cliente.

## Casos de uso

- Investigación competitiva sensible: el modelo razona y decide qué consultar sin que la traza de búsqueda ni los documentos internos salgan de la máquina, algo crítico en due diligence o análisis de mercado.
- Verificación de afirmaciones con fuentes: encadena búsquedas sucesivas para rastrear el origen de una aseveración y contrastarla con varias páginas, aprovechando el contexto de 256K para mantener todo el rastro.
- Construcción de tablas comparativas a partir de información dispersa: recorre una docena de páginas y consolida los datos en una estructura única dentro de una sola sesión.
- Despliegue en intranet o redes restringidas: al ejecutarse offline con llama.cpp, sirve como motor de razonamiento en entornos sin acceso a servicios cloud.
- Automatización de flujos de trabajo agénticos: conectado a un cliente compatible con la API de OpenAI o Anthropic, actúa como planificador que decide la siguiente acción en pipelines de varias etapas.
- Asistencia documental interna: análisis de documentación corporativa extensa con contexto largo, sin exponer el contenido a terceros.
- Prototipado de agentes en estación de trabajo: con 18,6 GB en Q4_K_M cabe en equipos de 24 GB o más, lo que permite iterar localmente antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El publicador indica expresamente que las cifras de deep research de la model card upstream corresponden al flagship MiroThinker-1.7 de 235B y no a esta variante mini de 30B, por lo que no las reproduce. Solo se aportan verificaciones propias:

| Verificación | Resultado |
|---|---|
| Tamaño antes / después de cuantizar (bf16 → Q4_K_M) | 61,1 GB → 18,6 GB (≈30 % del original) |
| Carga y detección por el motor | Arquitectura y plantilla de chat detectadas correctamente |
| Generación en máquina real (Apple M3 Max) | Respuesta normal, bloque de razonamiento cerrado correctamente, chino fluido |

## Requisitos de hardware

- VRAM/RAM estimada: unos 18,6 GB solo para los pesos; se recomienda una máquina con 24 GB o más de memoria unificada o VRAM.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, encajan GPUs de 24 GB o más (RTX 4090, RTX 3090, A100 40/80 GB, H100) y Apple Silicon de gama alta (verificado en M3 Max).
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más de VRAM; en configuraciones menores requeriría offloading parcial a CPU.
- Opciones de despliegue: llama.cpp como motor de referencia; el publicador lo empaqueta para la aplicación 42model, que expone un servicio local compatible con las APIs de OpenAI y Anthropic. No se mencionan vLLM ni TGI para este formato GGUF.
- Latencia y throughput: no disponibles.
- La longitud de contexto utilizable está limitada por la memoria de la máquina; no todos los equipos podrán abrir la ventana completa de 256K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiroThinker-1.7-mini (este, GGUF Q4_K_M) | 30,5 B (MoE) | 256K | GGUF | Apache 2.0 | Cuantizado por 42ailab; ejecución local |
| MiroThinker-1.7-mini (upstream, bf16) | 30,5 B (MoE) | 256K | safetensors | Apache 2.0 | Pesos originales de MiroMind AI, 61,1 GB |
| MiroThinker-1.7 (flagship) | 235 B | no disponible | no disponible | no disponible | Referencia de las cifras de benchmark del upstream |

No se dispone en la información proporcionada de comparaciones con modelos de otros desarrolladores de la misma categoría (agentes de deep research de ~30B).

## Limitaciones y advertencias

- Requiere un cliente que le proporcione herramientas: sin búsqueda ni navegación, su comportamiento como chat convencional resulta deficiente por diseño.
- Riesgo de alucinación inherente a los modelos de lenguaje; la verificación con fuentes externas depende de las herramientas que aporte el cliente.
- El contexto efectivo está acotado por la memoria del equipo, no por el límite teórico de 256K.
- Solo se distribuye la cuantización Q4_K_M; no hay variantes de mayor o menor precisión en este repositorio.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado.
- Los sesgos concretos del modelo no están documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero la atribución corresponde a MiroMind AI como autor del modelo; 42ailab solo realizó la conversión.
- El número de descargas (315) y la ausencia de "likes" sugieren una adopción todavía muy limitada; conviene validar el comportamiento en el caso de uso concreto antes de producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/42ailab/MiroThinker-1.7-mini-GGUF
- Modelo base upstream: https://huggingface.co/miromind-ai/MiroThinker-1.7-mini
- ModelScope: https://modelscope.cn/models/42ailab/MiroThinker-1.7-mini-GGUF
- Sitio del publicador: https://42ailab.com y https://42model.com
- Informe técnico upstream: https://arxiv.org/abs/2603.15726
- Referencia adicional citada en los tags: https://arxiv.org/abs/2511.11793
