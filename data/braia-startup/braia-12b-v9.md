# BRaia-Startup/BRaia-12B-v9

## Resumen

BRaia-12B-v9 es un modelo de lenguaje de 12.000 millones de parámetros desarrollado por BRaia-Startup, especializado en atención al cliente en portugués de Brasil para pequeñas y medianas empresas. Está construido como un fine-tuning con LoRA/QLoRA sobre `google/gemma-4-12b-it` y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: gestionar conversaciones de atención al cliente en canales como WhatsApp, Instagram o web, consultando catálogo, agenda y pedidos mediante llamadas a herramientas (function calling y MCP) sin inventar precios, plazos ni stock. Su entrenamiento cubre 29 sectores comerciales y de servicios (moda, peluquería canina, pizzería, clínica, taller, inmobiliaria, hotel, etc.).

La versión v9 se entrenó desde cero sobre un conjunto de datos revisado conversación a conversación, y publica resultados propios medidos en GGUF Q4_K_M con llama.cpp. El repositorio incluye pesos en GGUF (Q2_K a BF16), MLX (4, 6 y 8 bits) y adaptadores LoRA, lo que permite desplegarlo tanto en GPU de consumo como en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de `google/gemma-4-12b-it`) |
| Parametros totales | 12.000 millones (según denominación del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0, BF16; MLX: 4, 6 y 8 bits; LoRA (PEFT) |
| Idiomas soportados | Portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX, LoRA (PEFT) |

## Arquitectura y entrenamiento

BRaia-12B-v9 parte del modelo base `google/gemma-4-12b-it` y se obtiene mediante fine-tuning con LoRA y QLoRA, según las etiquetas y la documentación del autor. El entrenamiento se realizó con Unsloth, y la v9 se entrenó desde cero con un conjunto de datos reconstruido: la base de la versión v8 se revisó conversación a conversación y se descartaron las conversaciones defectuosas. El dataset cubre 29 sectores de comercio y servicios y está orientado a diálogos de atención al cliente con herramientas externas (catálogo, agenda, pedidos).

El modelo está diseñado para integrarse con sistemas de function calling y MCP, y para desplegarse en flujos de automatización como n8n. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias más allá del fine-tuning sobre Gemma 4.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con estilo breve y propio de atención por WhatsApp.
- Llamada a herramientas (function calling) y soporte de MCP para consultar catálogo, agenda, pedidos y otras fuentes de la empresa.
- Comportamiento orientado a agentes en flujos multi-paso, con integración documentada en n8n.
- Gestión de conversaciones multi-turno con control de saludos según la hora del día.
- Derivación a un agente humano cuando falta el dato solicitado (precio, plazo, stock, horario).
- Cumplimiento de prompts largos y reglas de negocio de la empresa.
- Capacidad de operar sin herramientas definidas en el prompt sin filtrar código de herramienta.
- Capacidades multilingües: limitadas al portugués de Brasil según la model card.

## Casos de uso

- Atención al cliente en WhatsApp: el modelo mantiene conversaciones multi-turno, consulta catálogo y agenda mediante function calling y deriva a un humano cuando falta información, evitando inventar precios o plazos.
- Atención en Instagram y web: el mismo modelo puede gestionar mensajes directos y chats web usando el prompt y las herramientas de cada empresa, sin reentrenamiento.
- Automatización con n8n: integración documentada con flujos de n8n para responder con datos de la tienda, recibir comandos del propietario por WhatsApp y enviar resúmenes diarios.
- Comercio electrónico de moda: consulta de stock y precios reales desde el catálogo de la tienda, con derivación a la equipo en caso de datos ausentes (94,1% de derivación en el test del autor).
- Clínicas y servicios con cita previa: gestión de agenda y horarios mediante herramientas, con control de saludos según la hora y derivación cuando no hay disponibilidad.
- Restauración y pedidos (pizzerías, etc.): toma de pedidos consultando menú y disponibilidad, con escalado a personal cuando el cliente solicita algo fuera de catálogo.
- Atención posventa y reclamaciones: el modelo puede gestionar reclamaciones y consultas posventa, aunque el autor advierte de una caída en la elección de herramienta correcta en estos casos, por lo que conviene reforzar el prompt.
- Despliegue local en PYMES: ejecución en un PC con GPU de 12 GB o en un Mac con 16 GB mediante MLX, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en GGUF Q4_K_M con llama.cpp, mismo template embebido y mismo día de medición:

| Test | v8.1 | v9 |
|---|---|---|
| Acierto general en 120 casos con fuente de datos | 83,3% | 91,7% |
| Derivación a humano al pedir precio sin fuente (tienda de moda real) | 70,6% | 94,1% |
| Saludo correcto según reloj (test de un mensaje) | 90% (136/150) | 93% (147/158) |
| Conversaciones multi-mensaje con saludo incorrecto según reloj | 22/30 | 7/30 |
| Sondaje general (18 preguntas × 3 rondas) | 51/54 | 53/54 |
| Sondaje de comportamientos nuevos de v9 (15 casos × 3) | 44/45 | 42/45 |
| Acción correcta (herramienta × texto), 627 pasos | 86,9% | 86,1% |
| Herramienta correcta, 627 pasos | 88,2% | 81,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 7,4 GB y requiere una GPU de 12 GB o más; el resto de cuantizaciones escala desde Q2_K hasta BF16.
- GPU recomendadas: no se especifican modelos concretos; se indica una GPU de 12 GB como mínimo para Q4_K_M. En Apple Silicon, Mac con 16 GB mediante MLX.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con Q4_K_M; cuantizaciones menores (Q2_K, Q3_K_M) reducen el requisito.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (`ollama run braia-startup/braia:12b-v9`), MLX en Mac (mlx-vlm), y transformers con los adaptadores LoRA sobre Gemma 4 12B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| BRaia-12B-v9 | 12B | No disponible | Apache 2.0 | Atención al cliente en pt-BR con function calling |
| BRaia-4B-v9 | 4B | No disponible | Apache 2.0 | Versión ligera de la misma familia, menor seguimiento de prompts largos |
| google/gemma-4-12b-it | 12B | No disponible | No disponible | Modelo base generalista multilingüe |

El autor indica que la versión 12B sigue mejor los prompts largos y las reglas de negocio que la 4B, a cambio de mayor consumo de memoria y menor velocidad. No hay datos de rendimiento del modelo base Gemma 4 12B en la información disponible para comparar directamente.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para portugués de Brasil y atención al cliente; su rendimiento fuera de ese dominio o idioma no está documentado.
- Riesgo de alucinación en precios, plazos y stock si el prompt o las herramientas no están bien definidos; el autor reporta 0 valores inventados en sus pruebas, pero no hay garantía fuera de ese conjunto.
- Caída en la elección de la herramienta correcta en la v9 (81,0% frente a 88,2% en la v8.1), especialmente en reclamaciones y posventa; en algunos casos el modelo pregunta por el detalle que falta antes de derivar, cuando la conversación de referencia derivaba directamente.
- Para forzar la derivación de reclamaciones conviene reforzar la instrucción en el prompt.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propias condiciones que deben verificarse antes de producción.
- El recuento de parámetros no está verificado y el tamaño del repositorio (95,4 GB) incluye todos los formatos publicados.
- No se dispone de información sobre sesgos, longitud de contexto máxima ni evaluación con benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/BRaia-Startup/BRaia-12B-v9
- Demo en el navegador: https://huggingface.co/spaces/BRaia-Startup/BRaia-demo
- Página en Ollama: https://ollama.com/BRaia-Startup/braia
- Colección BRaia v9: https://huggingface.co/collections/BRaia-Startup/braia-v9-atendimento-em-portugues-com-ferramentas-6b22a1e3ac73c5e0a9abaaf5
- BRaia 4B v9: https://huggingface.co/BRaia-Startup/BRaia-4B-v9
- Sitio del autor: https://braia.ia.br
- Producto atendente BRaia: https://braia.ia.br/braia
