# mangaba-ai/Mangaba-Flash-Ferramentas-1B

## Resumen

Mangaba-Flash-Ferramentas-1B es un adaptador LoRA de Mangaba AI (Brasil) sobre el modelo base ibm-granite/granite-4.0-1b. Está especializado en llamada de herramientas (function calling): selecciona la herramienta adecuada, rellena los argumentos y se abstiene de invocar ninguna cuando la petición no encaja con las disponibles en el esquema.

Su relevancia radica en dos puntos. Primero, sustituye a la versión anterior de la línea (Mangaba-Flash-Ferramentas-1.2B, base LFM2.5) cuya licencia restringía el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares; esta versión, al partir de Granite 4.0 1B bajo Apache-2.0, elimina esa restricción. Segundo, mejora los resultados de la base sin ajuste en la tarea de abstención: pasa del 86 % al 100 % de casos en los que no debe llamar a ninguna herramienta.

El adaptador ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache-2.0, con soporte de inglés y portugués (usado principalmente en el ajuste para portugués de Brasil).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Granite 4.0 1B); LoRA rank 16, alpha 32, aplicado a atención y MLP |
| Parámetros totales | 1B en el modelo base; no disponible el número exacto de parámetros del adaptador |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos se publican en safetensors; el modelo base admite cuantización estándar del ecosistema transformers) |
| Idiomas soportados | Inglés y portugués (etiquetas en, pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se usa en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado a ibm-granite/granite-4.0-1b, un transformer decoder-only de 1B parámetros de IBM bajo Apache-2.0. El ajuste emplea LoRA con rango 16 y alpha 32 sobre las capas de atención y MLP, durante 2 épocas con tasa de aprendizaje 2e-4 en precisión fp32, ejecutado en una única GPU T4.

Los datos de entrenamiento son 7.844 ejemplos de llamada a herramienta, no llamada y casos de irrelevancia, construidos por Mangaba AI a partir de conjuntos abiertos de licencia permisiva: Hermes Function Calling (Apache-2.0) y ejemplos de irrelevancia procedentes de xLAM (CC BY 4.0). No se mencionan fases de RLHF o DPO. El formato de salida enseñado es una llamada JSON embebida entre las etiquetas delimitadoras del autor (etiquetas `tool_call`), con los campos `name` y `arguments`.

## Capacidades

- Llamada de herramientas (function calling) en un paso: selecciona la herramienta correcta a partir del esquema facilitado y genera sus argumentos en JSON.
- Abstención: no emite llamada cuando ninguna herramienta del esquema resuelve la petición, comportamiento medido en el 100 % de los 50 casos de prueba de no llamada.
- Generación de texto y conversación en inglés y portugués.
- Capacidad de agentes en un único paso de llamada; no consta soporte de razonamiento multi-paso con planificación persistente.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento explícito.

## Casos de uso

- Automatización de atención al cliente: el modelo actúa como capa de enrutamiento entre la consulta del usuario y un conjunto de funciones de backend (consulta de pedidos, apertura de tickets, agendamiento), rellenando parámetros y evitando llamadas espurias cuando la consulta es conversacional.
- Integración en pipelines de agentes con LangChain, LlamaIndex o UnityAI/OpenAI Functions: sustituye al modelo de llamada de herramientas en entornos con restricciones de licencia comercial, al ser Apache-2.0 sin tope de ingresos.
- Asistentes internos para empresas brasileñas: el soporte de portugués de Brasil permite desplegar copilotos en intranet que resuelvan consultas sobre catálogos o sistemas internos por medio de APIs declaradas como esquemas.
- Enrutamiento de intenciones a microservicios: en arquitecturas con API Gateway, el modelo clasifica y transforma una entrada en lenguaje natural en la llamada HTTP concreta y sus parámetros.
- Validación de definitiva de abstención: al tener un 100 % de no llamada en casos sin herramienta adecuada, es útil como guardarraíl en sistemas donde una llamada incorrecta tiene coste (facturación, operaciones sobre datos).
- Ejecución en vivo sin GPU de gran tamaño: con 1B parámetros y un adaptador de ~0,1 GB, puede corrierse en instancias CPU o GPU de consumo para prototipado y demos, con latencia asumible en cargas ligeras.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 150 casos fuera del conjunto de entrenamiento (100 con llamada, 50 sin herramienta adecuada), generación voraz:

| Modelo | Herramienta correcta | Llamada exacta | No llamó cuando no debía |
|---|---|---|---|
| Versión anterior (LFM2.5 1.2B) | 93 % | 79 % | 80 % |
| Base sin ajuste (Granite 4.0 1B) | 96 % | 87 % | 86 % |
| Mangaba-Flash-Ferramentas-1B (adaptador) | 96 % | 88 % | 100 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base más adaptador: en torno a 2-3 GB en fp16 (1B parámetros), menor aún en 8 bits o 4 bits; cifra aproximada, no publicada por el autor.
- GPU recomendadas: el autor entrenó en una GPU T4; para inferencia sirve cualquier GPU con 4 GB o más (T4, RTX 3060 6 GB, RTX 4090, A100, H100 según la escala de concurrencia).
- Cabe en GPU de consumo: sí, con margen amplio en RTX 3060/4060/4090.
- Opciones de despliegue: transformers + PEFT (formato principal); conversión posible a vLLM, llama.cpp u Ollama si se fusiona el adaptador con la base y se convierte a GGUF, aunque el autor no documenta rutas alternativas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Llamada exacta (benchmark del autor) | Licencia | Notas |
|---|---|---|---|---|---|
| Mangaba-Flash-Ferramentas-1B | 1B (+ adaptador LoRA) | No disponible | 88 % (96 % herramienta correcta, 100 % abstención) | Apache-2.0 | Base Granite 4.0 1B, sin límite comercial |
| Mangaba-Flash-Ferramentas-1.2B | 1.2B | No disponible | 79 % (93 % herramienta correcta, 80 % abstención) | Restringida (tope de ingresos con LFM2.5) | Versión anterior, base LFM2.5 |
| ibm-granite/granite-4.0-1b (base sin ajuste) | 1B | No disponible | 87 % (96 % herramienta correcta, 86 % abstención) | Apache-2.0 | Modelo base, no especializado en tool calling |
| xLAM (Generación de datos de irrelevancia) | Variable | No disponible | No disponible | CC BY 4.0 (datos) | Usado solo como fuente de ejemplos de irrelevancia |

Las comparativas con otros modelos de tool calling de tamaño similar no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: requiere cargar también el modelo base ibm-granite/granite-4.0-1b, y su rendimiento depende de la versión y del formato en que se use PE F T.
- La evaluación procede del propio autor sobre 150 casos propios fuera de entrenamiento; no hay validación independiente ni benchmarks generales publicados.
- La ventana de contexto no está documentada en la model card; no es posible dimensionar cargas con historial largo ni esquemas muy extensos.
- El formato de salida concreto de las etiquetas `tool_call` o el formato de argumentos JSON debe respetarse en el parseo; errores de formato no están medidos.
- Idiomas limitados a inglés y portugués; el comportamiento fuera de esos idiomas no está documentado.
- Riesgo de alucinación en argumentos no validados: el modelo rellena valores que conviene validar contra el esquema JSON en el servidor.
- La propiedad intelectual del adaptador se atribuye a Mangaba AI, con titularidad provisional en el fundador hasta la constitución de la empresa; la licencia Apache-2.0 declarada en el repositorio rige el uso de los pesos, pero conviene verificar la compatibilidad de ese texto con la atribución del autor antes de usos comerciales.
- Los datos de terceros usados en el entrenamiento (Hermes Function Calling, xLAM) imponen atribución en los términos CC BY 4.0 para parte de ellos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/mangaba-ai/Mangaba-Flash-Ferramentas-1B
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Colección de la línea de agentes y llamada de herramientas: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft
- Perfil de la organización: https://huggingface.co/mangaba-ai
- Sitio web del autor: https://mangaba.ia.br y https://www.mangaba.ia.br
