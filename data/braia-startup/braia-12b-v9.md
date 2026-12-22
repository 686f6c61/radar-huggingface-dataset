# BRaia-Startup/BRaia-12B-v9

## Resumen

BRaia-12B-v9 es un modelo de lenguaje de 12.000 millones de parámetros especializado en atención al cliente en portugués de Brasil, desarrollado por BRaia-Startup. Está afinado (fine-tune) sobre el modelo base google/gemma-4-12b-it mediante técnicas de LoRA y QLoRA con Unsloth, y se distribuye bajo licencia Apache 2.0. Su propósito es gestionar conversaciones de atención al cliente en canales como WhatsApp, Instagram y sitios web, integrando llamadas a herramientas (function calling y MCP) para consultar catálogos, agendas y pedidos sin inventar precios, plazos ni disponibilidad.

El modelo está entrenado específicamente para 29 sectores de comercio y servicios (moda, peluquería canina, pizzería, clínica, taller mecánico, inmobiliaria, hotel, etc.) y se presenta como una solución lista para usar con el prompt y las herramientas propias de cada empresa, sin necesidad de reentrenamiento. La versión v9 fue entrenada desde cero con un conjunto de datos revisado conversación por conversación, y muestra mejoras notables en fidelidad a la fuente de datos y en el traspaso a agentes humanos cuando falta información.

La relevancia actual del modelo radica en su enfoque práctico hacia el mercado de pymes brasileñas, con distribución en múltiples formatos (GGUF, MLX, LoRA) que permiten ejecutarlo localmente en hardware de consumo, y con integración específica para flujos de automatización como n8n.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de google/gemma-4-12b-it) |
| Parametros totales | 12B (según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0, BF16; MLX: 4, 6 y 8 bits |
| Idiomas soportados | Portugués de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX, LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12b-it y se afina mediante LoRA y QLoRA con Unsloth. La versión v9 fue entrenada desde cero (a diferencia de la v8.1, que era un ajuste corto sobre la v8), con un conjunto de datos reconstruido: la base de la v8 se revisó conversación por conversación y se descartaron las que contenían defectos. El entrenamiento cubre 29 ramos de comercio y servicios y está orientado a la gestión de conversaciones multi-turno con llamadas a herramientas (function calling y MCP).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni sobre el uso de técnicas como RLHF o DPO. La model card menciona que el modelo está diseñado para seguir prompts largos y reglas de negocio, y que no genera código de herramienta cuando el prompt no define herramientas.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con estilo de atención al cliente (respuestas cortas, educadas, sin frases hechas).
- Llamadas a herramientas (function calling) y soporte de MCP para consultar catálogos, agendas, pedidos y otras fuentes de datos de la empresa.
- Gestión de conversaciones multi-turno con contexto de negocio (reglas de empresa, precios, plazos, stock).
- Traspaso a agentes humanos cuando falta información en la fuente de datos (94,1% en los tests propios de la v9).
- Cumplimiento de reglas temporales (saludos según el reloj) en conversaciones de varios mensajes (7 de 30 errores en tests propios).
- Integración con plataformas de automatización como n8n y canales como WhatsApp e Instagram.
- Capacidad de razonamiento multi-paso para decidir si consultar una herramienta, responder directamente o escalar a un humano.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Atención al cliente en WhatsApp para pymes: el modelo gestiona conversaciones multi-turno consultando catálogo, precios y stock mediante function calling, y escala a un humano cuando no tiene el dato. Su entrenamiento en 29 sectores permite usarlo con el prompt y las herramientas de cada negocio sin reentrenar.
- Automatización de Instagram y sitio web: integrado en flujos de n8n, responde consultas de productos, horarios y pedidos, manteniendo el estilo conversacional de un buen atendente.
- Gestión de reclamaciones y posventa: el modelo puede seguir reglas de negocio para derivar reclamaciones al equipo correspondiente; la model card advierte que en la v9 bajó el acierto en la elección de herramienta para reclamación y posventa, por lo que conviene reforzar el prompt en esos casos.
- Consulta de agenda y reservas: para clínicas, hoteles, talleres y otros servicios, el modelo puede consultar disponibilidad mediante herramientas y confirmar citas sin inventar horarios.
- Soporte a integradores y agencias: el paquete de licencias y el programa de afiliados permiten a agencias desplegar el modelo para múltiples clientes con prompts y herramientas personalizadas.
- Despliegue local en Mac o PC: gracias a los formatos GGUF y MLX, el modelo puede ejecutarse en un Mac con Apple Silicon (16 GB con MLX 4 bits) o en un PC con GPU de 12 GB o más, lo que facilita su uso en entornos con requisitos de privacidad.
- Integración en pipelines de automatización con n8n: el modelo se conecta a flujos de trabajo que reciben mensajes de WhatsApp, consultan sistemas internos mediante MCP y devuelven respuestas o escalan incidencias.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a pruebas propias del autor, en GGUF Q4_K_M con llama.cpp, mismo template embebido y medidos el mismo día:

| Test | v8.1 | v9 |
|---|---|---|
| Acierto general en 120 casos con fuente de datos | 83,3% | 91,7% |
| Traspaso a equipo cuando pidieron precio sin fuente (tienda de moda real) | 70,6% | 94,1% |
| Conversaciones largas con saludo incorrecto | 22/30 | 7/30 |
| Valor inventado | no disponible | 0 |
| Elección de herramienta correcta en replay | 88,2% | 81,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 7,4 GB y requiere una GPU de 12 GB o más; el modelo completo en BF16 no está cuantificado en la model card, pero el repositorio ocupa 95,4 GB.
- GPU recomendadas: no se especifican modelos concretos; se indica una GPU de 12 GB o más para Q4_K_M.
- Compatibilidad con GPU de consumo: sí, con cuantización Q4_K_M en GPUs de 12 GB o más; en Mac con Apple Silicon, MLX de 4 bits requiere 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run braia-startup/braia:12b-v9`), LM Studio, MLX (mlx-vlm) en Mac, y transformers con safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BRaia-12B-v9 | 12B | no disponible | 91,7% en 120 casos con fuente (test propio) | Apache 2.0 | Hugging Face, Ollama, GGUF, MLX |
| BRaia-4B-v9 | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face, Ollama |
| google/gemma-4-12b-it (base) | 12B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento de los modelos alternativos en los mismos tests.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: la model card indica que el modelo no inventa precios, plazos, stock ni horarios en los tests propios (valor inventado: 0), pero no se dispone de evaluación independiente.
- Limitaciones de contexto o idioma: el modelo está entrenado únicamente para portugués de Brasil; no se especifica la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-12b-it puede tener sus propias condiciones que deben verificarse.
- Caveat importante para producción: en la v9 la elección de la herramienta correcta en replay bajó de 88,2% a 81,0%, especialmente en reclamación y posventa; en algunos casos el modelo pregunta el detalle que falta antes de escalar, cuando la conversación de referencia escalaba directamente. Quien necesite que las reclamaciones siempre se deriven debe reforzar esa regla en el prompt.
- El modelo está orientado a atención al cliente; su rendimiento fuera de ese dominio no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/BRaia-Startup/BRaia-12B-v9
- Demo en navegador: https://huggingface.co/spaces/BRaia-Startup/BRaia-demo
- GitHub (guías y ejemplos): https://github.com/BRaia-Startup/braia
- Página del producto: https://braia.ia.br
- Página en Ollama: https://ollama.com/BRaia-Startup/braia
- Colección BRaia v9: https://huggingface.co/collections/BRaia-Startup/braia-v9-atendimento-em-portugues-com-ferramentas-6b22a1e3ac73c5e0a9abaaf5
- Modelo BRaia 4B v9: https://huggingface.co/BRaia-Startup/BRaia-4B-v9
- Encuesta de mejoras: https://braia.ia.br/enquete?origem=hf-12b
- Atendente BRaia para n8n: https://braia.ia.br/braia
