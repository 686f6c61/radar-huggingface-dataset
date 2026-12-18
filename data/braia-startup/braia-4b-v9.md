# BRaia-Startup/BRaia-4B-v9

## Resumen

BRaia-4B-v9 es un modelo de lenguaje especializado en atención al cliente en portugués de Brasil, desarrollado por BRaia-Startup. Está construido como un ajuste fino (finetune) del modelo base google/gemma-4-E4B-it y se distribuye con licencia Apache 2.0. Su propósito es gestionar conversaciones de atención al cliente en canales como WhatsApp, Instagram y sitios web, integrando llamadas a herramientas (function calling y MCP) para consultar catálogos, agendas y pedidos sin inventar precios, plazos ni stock.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 8.000 millones de parámetros totales y 4.000 millones efectivos. Se ha entrenado específicamente sobre 29 sectores de comercio y servicios en portugués de Brasil, con un conjunto de datos revisado conversación a conversación. La versión v9 introduce diez comportamientos nuevos respecto a versiones anteriores, incluyendo resistencia a inyección de instrucciones en resultados de herramientas, gestión de medios sin descripción y cumplimiento horario en conversaciones multi-turno.

Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable localmente (GGUF desde 5,3 GB en Q4_K_M) para pymes brasileñas que necesitan automatizar atención al cliente con integración de herramientas, sin depender de APIs externas ni entrenar modelos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), basada en google/gemma-4-E4B-it |
| Parametros totales | 8.000 millones |
| Parametros activos | 4.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0, BF16), MLX (4, 6 y 8 bits), LoRA (PEFT) |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX, LoRA |

## Arquitectura y entrenamiento

BRaia-4B-v9 es un ajuste fino del modelo base google/gemma-4-E4B-it, que emplea una arquitectura de mezcla de expertos con 8.000 millones de parámetros totales y 4.000 millones activos. El modelo ha sido entrenado desde cero en la versión v9 (no como ajuste incremental sobre la v8.1), con un conjunto de datos revisado conversación a conversación: aproximadamente el 12% de las conversaciones defectuosas de la base v8 fueron eliminadas y se incorporaron diez comportamientos nuevos. El entrenamiento cubre 29 sectores de comercio y servicios en portugués de Brasil.

Entre las innovaciones técnicas destacables se incluye la resistencia a inyección de instrucciones en los resultados de herramientas (si un campo del resultado contiene instrucciones maliciosas, el modelo las ignora y responde con el dato real), la gestión de medios sin descripción (no finge haber visto una imagen que no puede procesar), el cumplimiento horario basado en el reloj en conversaciones multi-turno (30/30 aciertos) y la capacidad de derivar a un agente humano cuando falta información crítica como precios. El modelo soporta llamadas a herramientas (function calling) y el protocolo MCP, y está integrado con plataformas como n8n. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con estilo de atención al cliente por WhatsApp (respuestas cortas, educadas, sin frases hechas).
- Llamadas a herramientas (function calling) y soporte del protocolo MCP para consultar catálogos, agendas, pedidos y stock.
- Razonamiento multi-paso y soporte de agentes, con integración en n8n.
- Capacidad de visión (pipeline image-text-to-text), incluyendo gestión de imágenes sin descripción.
- Resistencia a inyección de instrucciones en resultados de herramientas.
- Cumplimiento horario basado en el reloj (buenos días/tardes/noches según la hora real).
- Derivación a agentes humanos cuando falta información crítica (precios, plazos, stock).
- Gestión de conversaciones largas (7 o más turnos) manteniendo el contexto.
- Lenguaje neutro en cuanto a género cuando no se conoce el género del interlocutor.
- Identidad propia declarada (BRaia, asistente virtual de IA).
- Gestión de días cerrados (no sugiere visitar la tienda en domingo si está cerrada).

## Casos de uso

- Atención al cliente en WhatsApp: el modelo gestiona conversaciones multi-turno consultando catálogo, agenda y pedidos mediante function calling, y deriva a un humano cuando falta el precio. Su formato de respuesta corto y educado encaja con el estilo de WhatsApp.
- Automatización de atención en Instagram y sitios web: integrado mediante n8n o MCP, responde consultas de clientes con datos reales de la empresa sin inventar información.
- Consulta de stock y disponibilidad en comercio electrónico: el modelo llama a la herramienta de inventario y responde con el estado real del producto, ofreciendo alternativas si el artículo está agotado.
- Gestión de citas y reservas: consulta la agenda de la empresa y confirma disponibilidad, sin prometer reservas que no puede ejecutar (deriva a la equipo si no tiene la herramienta adecuada).
- Atención en sectores regulados o con precios variables: al no inventar precios y derivar a un humano cuando falta el dato, es adecuado para negocios donde un error de precio tiene consecuencias legales o económicas.
- Chatbot de bajo coste ejecutado localmente: con el GGUF Q4_K_M (5,3 GB) puede desplegarse en una GPU de 8 GB, en CPU o en un Mac con MLX, lo que permite a pymes sin infraestructura cloud ofrecer atención automatizada.
- Integración en pipelines de agentes con n8n: el modelo actúa como nodo de decisión que selecciona la herramienta correcta (88,2% de acierto en pruebas propias) y ejecuta flujos multi-paso.

## Benchmarks y rendimiento

Los resultados publicados corresponden a pruebas propias del autor sobre la cuantización Q4_K_M:

| Prueba | Resultado (Q4_K_M) | Referencia v8.1 |
|---|---|---|
| Fuente de datos (120 escenarios nuevos) | 91,7% | 85,0% |
| Acción correcta | 87,6% | No disponible |
| Herramienta correcta | 88,2% | 84,1% |
| Derivación a equipo sin precio | 76,5% | 58,8% |
| Cumplimiento horario en conversación larga | 30/30 | No disponible |
| Valor inventado | 0 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 5,3 GB y puede ejecutarse en una GPU de 8 GB. Las cuantizaciones Q2_K y Q3_K_M reducen aún más el requisito; Q8_0 y BF16 requieren más memoria (no se especifican cifras exactas).
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en placas de 8 GB, CPU y Mac con Apple Silicon (MLX).
- Cabe en GPU de consumo: sí, en GPUs con al menos 8 GB de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (`ollama run braia-startup/braia:4b-v9`), MLX en Mac (4, 6 y 8 bits), transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BRaia-4B-v9 | 8B totales / 4B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, Ollama, GGUF, MLX |
| google/gemma-4-E4B-it (base) | 8B totales / 4B activos (MoE) | No disponible | No disponible | Hugging Face |
| Alternativas de atención al cliente en pt-BR | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables específicos de atención al cliente en portugués de Brasil. El modelo base google/gemma-4-E4B-it es la referencia directa, pero no se han publicado comparativas de rendimiento entre ambos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.
- Riesgo de alucinación: el autor declara 0 valores inventados en sus pruebas propias, pero se trata de una evaluación interna sin validación externa.
- Limitaciones de contexto o idioma: el modelo está entrenado únicamente en portugués de Brasil; no se especifica la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución con atribución.
- Caveats para producción: los benchmarks son pruebas propias del autor y no han sido verificados de forma independiente. El modelo está orientado a atención al cliente y puede no rendir bien en tareas generales de razonamiento, código o matemáticas. La dependencia de herramientas externas (function calling, MCP) implica que la calidad final depende de la integración con los sistemas de la empresa. El tamaño del repositorio (66,5 GB) incluye múltiples cuantizaciones y formatos, no un único conjunto de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/BRaia-Startup/BRaia-4B-v9
- Demo en navegador: https://huggingface.co/spaces/BRaia-Startup/BRaia-demo
- Página en Ollama: https://ollama.com/BRaia-Startup/braia
- Colección BRaia v9: https://huggingface.co/collections/BRaia-Startup/braia-v9-atendimento-em-portugues-com-ferramentas-6b22a1e3ac73c5e0a9abaaf5
- Sitio del autor: https://braia.ia.br
- Producto de atención al cliente: https://braia.ia.br/braia
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
