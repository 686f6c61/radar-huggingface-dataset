# facincanitech/ARES-Nano-SLM

## Resumen

ARES-Nano SLM es un modelo de lenguaje causal de tipo Llama, desarrollado por André Luiz Facincani (facincanitech) como parte del ecosistema ARES 2.0. Con tan solo 9,37 millones de parámetros, se posiciona como un Small Language Model (SLM) extremadamente compacto disenado especificamente para actuar como extractor de intención sintáctica dentro de sistemas de agentes autónomos locales.

Su propósito no es mantener conversaciones abiertas, sino convertir el habla humana en comandos estructurados de hardware y API con el formato `intencao|parametro` (por ejemplo, `nav|youtube.com` o `busca|preço do btc`). El modelo emplea una arquitectura basada en Llama con 4 capas, 4 cabezas de atención, dimensión oculta de 128 y un vocabulario de 32.768 tokens mediante un tokenizador BPE entrenado desde cero para portugués de Brasil sobre el corpus CulturaX/Wikipedia.

La relevancia del modelo reside en su enfoque hacia la soberanía tecnológica y la ejecución 100 % local: sin dependencia de APIs externas, sin llamadas a frameworks de terceros y con capacidad de ejecutarse en GPUs de gama de entrada o incluso CPU. Su licencia MIT y su reducido tamaño lo convierten en una pieza interesante para arquitecturas de agentes que requieran un componente de enrutamiento de intenciones de baja latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (causal LM), 4 capas, 4 cabezas de atención, dimensión oculta 128 |
| Parámetros totales | 9.372.800 (9,37 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones derivadas como GGUF no publicadas) |
| Idiomas soportados | Portugués de Brasil (pt-BR) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer causal basada en Llama, con una configuración muy reducida: 4 capas, 4 cabezas de atención, dimensión oculta de 128 y un vocabulario de 32.768 tokens. El tokenizador BPE fue entrenado desde cero para portugués de Brasil utilizando el corpus CulturaX/Wikipedia, lo que refuerza la orientación lingüística del modelo hacia el PT-BR sin herencia de tokenizadores multilingües genéricos.

El entrenamiento está orientado a una tarea concreta: la extracción de intenciones sintácticas en formato `intencao|parametro`. Según la model card, el modelo se entrenó sin el sesgo de "asistente prestativo" presente en modelos comerciales, priorizando la salida estructurada de comandos de hardware y API. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF, DPO o supervisión específica más allá de la mención al dataset Wikipedia/CulturaX.

## Capacidades

- Generación de texto causal en portugués de Brasil.
- Extracción de intención sintáctica en formato `intencao|parametro` (por ejemplo, `nav|youtube.com`, `busca|preço do btc`, `visao|objeto`, `leitura|dom`).
- Conversión de lenguaje natural en comandos de hardware y API para agentes autónomos locales.
- Ejecución 100 % local sin dependencias de APIs, internet o frameworks de terceros.
- Integración con el ecosistema ARES 2.0 como "córtex motor" de agentes.
- Soporte de tool calling / function calling: no disponible de forma explícita; la funcionalidad se aproxima mediante el formato de salida estructurado `intencao|parametro`.
- Capacidades multilingües: limitadas al portugués de Brasil.
- Modo de razonamiento extendido (thinking mode): no disponible.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Enrutamiento de comandos en asistentes de voz locales: el modelo convierte transcripciones en portugués de Brasil en acciones estructuradas (`nav|...`, `busca|...`), permitiendo que un agente ejecute operaciones sin depender de servicios en la nube.
- Automatización de escritorio y control de aplicaciones: con salidas como `nav|youtube.com`, un agente puede abrir URLs, lanzar aplicaciones o ejecutar scripts a partir de órdenes habladas, gracias a su formato de salida determinista.
- Sistemas de agentes autónomos embebidos: al ser un SLM de 9,37 M de parámetros, puede ejecutarse en dispositivos con recursos limitados (Raspberry Pi, mini-PC, GPU de entrada) para gestionar el bucle de percepción-acción de un agente sin conexión.
- Prototipado de pipelines de intención en investigación: sirve como componente base para estudiar extracción de intenciones sintácticas y comparar con modelos mayores sin coste de infraestructura.
- Clasificación y normalización de consultas en portugués de Brasil: el modelo puede transformar frases coloquiales en etiquetas de intención y parámetros normalizados, útil en sistemas de búsqueda interna o asistentes de dominio cerrado.
- Integración en pipelines de CI/CD para pruebas de agentes: su tamaño reducido permite incluirlo en tests automatizados que validen el comportamiento de un agente completo (detección de intención, enrutamiento y ejecución) sin requerir GPU dedicada.
- Despliegue en entornos con requisitos de soberanía de datos: al ser MIT y ejecutarse localmente, encaja en escenarios donde no se permite enviar datos a APIs externas, como administración pública o entornos industriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la métrica `accuracy` en los metadatos, pero no se proporcionan valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 9,37 M de parámetros en safetensors, los pesos en FP32 ocupan aproximadamente 37 MB; en FP16, unos 19 MB; en cuantizaciones de 8 bits o 4 bits, por debajo de 10 MB (estimación basada en el tamaño de parámetros, no en datos oficiales del autor).
- GPU recomendadas: la model card indica que funciona en GPUs de entrada como la RTX 3050; por su tamaño, cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU; también en CPU modesta.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se mencionan integraciones con vLLM, llama.cpp u Ollama; la model card descarta explícitamente el uso de Ollama.
- Latencia y throughput estimados: la model card afirma latencia "casi cero" en GPUs de entrada y CPUs modestas, pero no se aportan cifras concretas de tokens por segundo ni de latencia medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| ARES-Nano SLM | 9,37 M | No disponible | pt-BR | MIT | Extracción de intención sintáctica para agentes locales |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 tokens (referencia pública) | Inglés principalmente | Apache 2.0 | LM causal generalista de pequeño tamaño |
| Qwen2.5-0.5B | 0,5 B | 32.768 tokens (referencia pública) | Multilingüe | Apache 2.0 | LM causal generalista |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens (referencia pública) | Inglés | Apache 2.0 | LM causal generalista |

Nota: los datos de los modelos comparables provienen de conocimiento público general y no de la información proporcionada en esta búsqueda; se incluyen como referencia orientativa. ARES-Nano SLM se distingue por su tamaño extremadamente reducido y su especialización en una tarea concreta (enrutamiento de intenciones en PT-BR), frente a los modelos generalistas de mayor tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre CulturaX/Wikipedia en PT-BR, puede heredar los sesgos de dichas fuentes.
- Riesgo de alucinación: al ser un modelo de 9,37 M de parámetros orientado a extracción de intenciones, su capacidad de generar texto libre coherente es muy limitada; fuera de su dominio de tarea, las salidas pueden ser erróneas o incoherentes.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte lingüístico se limita al portugués de Brasil y no hay evidencia de capacidades multilingües.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el modelo tiene 43 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada; no hay benchmarks publicados ni documentación de evaluación; el formato de salida `intencao|parametro` requiere un parser robusto en el sistema consumidor; la model card descarta explícitamente el uso con Ollama y no documenta cuantizaciones GGUF, por lo que el despliegue en entornos ligeros debe hacerse vía transformers o TGI.
- La fecha de creación y actualización del repositorio (2026-12-21) es posterior a la fecha actual en algunos contextos; conviene verificar la vigencia de los artefactos antes de integrarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/facincanitech/ARES-Nano-SLM
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
