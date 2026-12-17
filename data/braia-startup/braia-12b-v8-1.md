# BRaia-Startup/BRaia-12B-v8.1

## Resumen

BRaia 12B v8.1 es un modelo de lenguaje de 12.000 millones de parámetros especializado en atención al cliente para pequeñas y medianas empresas brasileñas, desarrollado por la startup brasileña BRaia. Está construido como un ajuste fino (fine-tuning) del modelo base google/gemma-4-12b-it mediante técnicas de LoRA y QLoRA, y se distribuye bajo licencia Apache 2.0. Su propósito es conversar en portugués de Brasil con el estilo de un buen agente de WhatsApp: mensajes cortos, educados y sin frases hechas, consultando catálogos, agendas y pedidos a través de herramientas externas.

El modelo está entrenado para 29 sectores de comercio y servicios (moda, peluquería canina, pizzería, clínica, taller mecánico, inmobiliaria, hotel, entre otros) y su rasgo diferencial es que no inventa precios, plazos, stock ni horarios: cuando no dispone de la información en el prompt o mediante una herramienta, solicita el dato y deriva a un humano. Soporta function calling en formato OpenAI y se integra con servidores MCP a través de clientes compatibles.

Esta versión v8.1 es un entrenamiento corto sobre la v8 que corrige un defecto concreto: cuando el sistema no definía herramientas, la v8 filtraba código crudo de llamada a herramienta en la respuesta al cliente (5 de 18 casos); en la v8.1 ese problema desaparece (0 de 18). El modelo se publica en formato GGUF con cuantizaciones desde Q2 hasta BF16, lo que permite ejecutarlo en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de google/gemma-4-12b-it) |
| Parametros totales | 12.000 millones (según nombre del modelo y model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2 a BF16 (Q4_K_M, Q6_K, Q8_0, BF16 publicados) |
| Idiomas soportados | Portugués de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

BRaia 12B v8.1 es un ajuste fino del modelo google/gemma-4-12b-it, un transformer de 12.000 millones de parámetros. El entrenamiento se realizó con técnicas de LoRA y QLoRA (según las etiquetas del repositorio), lo que permite adaptar el modelo base sin reentrenarlo por completo. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La v8.1 añade un entrenamiento corto sobre la v8 con ejemplos de conversaciones sin herramientas definidas, de tablas de precios incluidas en el prompt, de resultados de herramienta vacíos o con error, de saludos según la franja horaria y de identidad del asistente. El objetivo principal fue eliminar la fuga de código de llamada a herramienta cuando el sistema no proporciona herramientas. El template de chat nativo de Gemma 4 se incluye embebido dentro de cada archivo GGUF, de modo que no es necesario pasar un archivo de plantilla de chat por separado.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con registro breve y educado propio de atención al cliente por WhatsApp.
- Comprensión de jerga regional brasileña, abreviaturas de mensajería (vc, qto, blz, pfv) y texto procedente de transcripción de audio.
- Function calling en formato OpenAI (campos `tools` y `tool_calls`), con respeto de tipos, campos obligatorios y listas de valores permitidos.
- Integración con MCP a través de clientes compatibles (n8n MCP Client Tool, LM Studio, SDK de agentes MCP); el modelo no implementa MCP por sí mismo.
- Lectura de tablas de precios y opciones incluidas directamente en el prompt, sin confundir ítems entre sí.
- Gestión de horarios: saluda según el reloj indicado en el prompt y distingue "hoy" de "mañana" según si el negocio ha abierto o cerrado.
- Derivación a un humano con resumen cuando hay reclamaciones, peticiones de descuento o solicitud explícita de atención humana.
- Identidad propia: se presenta como BRaia, asistente virtual de IA desarrollada por la startup brasileña BRaia, y nunca afirma ser humano; si el prompt le asigna un nombre de agente, lo utiliza.
- Política de no invención: sin precio, stock o plazo en el prompt ni herramienta de consulta, pide el detalle y avisa de que la plantilla humana confirmará.
- Restricciones de seguridad conversacional: no confirma que un pago por Pix haya llegado, respeta peticiones de no recibir mensajes y no usa el nombre del cliente si no aparece en el prompt.

## Casos de uso

- Atención al cliente en WhatsApp para comercio minorista: el modelo gestiona conversaciones multiturno en portugués de Brasil, interpreta abreviaturas y jerga, y consulta catálogo, stock y precios mediante herramientas antes de responder, evitando inventar información.
- Gestión de citas y reservas en clínicas, peluquerías y talleres: el modelo consulta la agenda a través de una herramienta y solo confirma "agendado" cuando la herramienta devuelve éxito; si el hueco no está disponible, ofrece alternativas.
- Seguimiento de pedidos en comercio electrónico: integrado en un bot de Instagram o de la web, consulta el estado del pedido por número o teléfono y comunica plazos de entrega reales obtenidos de la herramienta de logística.
- Derivación inteligente a agentes humanos: en reclamaciones, negociaciones de descuento o peticiones explícitas de atención humana, el modelo genera un resumen estructurado del caso y lo envía a la cola de la plantilla mediante una herramienta de escalado.
- Automatización de flujos con n8n o LiteLLM: al ser compatible con la API de OpenAI y con gateways como LiteLLM y OpenRouter, el modelo se puede colocar detrás del nodo AI Agent de n8n para orquestar herramientas de CRM, facturación o envío de fotos de producto.
- Atención en sectores regulados con requisitos de no invención: en inmobiliarias, hoteles u oficinas, el modelo puede responder sobre disponibilidad y tarifas únicamente si las obtiene de una herramienta o de una tabla incluida en el prompt, lo que reduce el riesgo de prometer condiciones inexistentes.
- Asistente de primer nivel en portugués para equipos de soporte interno: el modelo puede atender consultas de empleados sobre procedimientos y catálogo interno, con la misma disciplina de consultar la fuente antes de afirmar datos.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en GGUF Q4_K_M con llama.cpp y el template embebido en el archivo, comparando v8 con v8.1:

| Test | v8 | v8.1 |
|---|---|---|
| Sondaje general (18 preguntas × 3 rondas) | 48/54 | 53/54 |
| Código de herramienta filtrado sin herramienta definida | 5 de 18 | 0 de 18 |
| Acierto general en 120 casos con fuente de datos | 86,7 % | 83,3 % |
| Acción correcta (herramienta × texto) | 84,7 % | 86,9 % |
| Herramienta correcta | 88,2 % | 88,2 % |
| Valor inventado | 0 % | 0 % |
| Derivación a la plantilla cuando pidieron precio sin fuente (tienda de moda real) | 82,4 % | 70,6 % |
| Saludo correcto según el reloj (150 casos) | 80 % | 90 % |

El autor advierte de que estos tests son propios, con conversaciones de empresas brasileñas, y no sustituyen una evaluación con los datos del usuario. La comparación de saludos entre v8 y v8.1 no es completamente homogénea porque la v8 se midió antes de corregir la regla de madrugada (0h–4h59 = "boa noite"). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según los archivos publicados por el autor):
  - Q4_K_M (7,4 GB): recomendado, placa de 12 GB o más.
  - Q6_K (9,8 GB): placa de 16 GB.
  - Q8_0 (12,7 GB): placa de 16 GB o más.
  - BF16 (23,8 GB): precisión total, requiere alrededor de 24 GB de VRAM o más.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño de pesos, encajan tarjetas de 12–16 GB para Q4_K_M/Q6_K y de 24 GB o más para BF16.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con Q4_K_M (por ejemplo, gama RTX 4070/4080/4090 según el presupuesto de VRAM).
- Opciones de despliegue: llama.cpp (formato de referencia para los tests del autor), LM Studio, vLLM, gateways compatibles con OpenAI como LiteLLM y OpenRouter, y el nodo AI Agent de n8n.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BRaia 12B v8.1 | 12.000 M | No disponible | Atención al cliente pt-BR, function calling, MCP | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| BRaia 12B v9 | No disponible | No disponible | Atención al cliente pt-BR, entrenada desde cero | No disponible en la información | Hugging Face |
| BRaia 4B v8.1 | 4.000 M (según nombre) | No disponible | Atención al cliente pt-BR, versión ligera | No disponible en la información | Hugging Face |
| google/gemma-4-12b-it | 12.000 M (modelo base) | No disponible | Modelo generalista multilingüe | No disponible en la información | Hugging Face |

El autor indica que la v9 (entrenada desde cero) es más fiel a la fuente de datos (91,7 % frente a 83,3 %) y deriva mejor a la plantilla cuando falta el precio (94,1 % frente a 70,6 %), pero elige la herramienta correcta con menor frecuencia en replay (81,0 % frente a 88,2 %). La v8.1 es más ligera en requisitos que la 12B pero elige la herramienta correcta con menos frecuencia y sigue peor los prompts largos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar orientado a portugués de Brasil y a 29 sectores concretos, puede tener un comportamiento menos ajustado fuera de esos dominios.
- Riesgo de alucinación: el autor declara 0 % de valores inventados en sus propios tests, pero advierte de que esos tests no sustituyen la evaluación con datos propios; en producción conviene validar con el prompt y las herramientas reales.
- Limitaciones de idioma: solo portugués de Brasil; no se declara soporte para otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está publicada; el autor indica que la 12B sigue mejor los prompts largos que la 4B, pero no cuantifica el límite.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: la v8.1 empeora respecto a la v8 en derivación a la plantilla cuando falta el precio (70,6 % frente a 82,4 %) y en acierto general con fuente de datos (83,3 % frente a 86,7 %); el autor recomienda probar con el prompt y las herramientas propios antes de desplegar. Las acciones como enviar fotos, avisar a la plantilla o agendar deben implementarse como herramientas, no como marcadores en el texto. El modelo no habla MCP por sí mismo: la conexión al servidor MCP la realiza el cliente. No confirma pagos por Pix; la verificación queda en manos de la plantilla humana.

## Enlaces

- Hugging Face: https://huggingface.co/BRaia-Startup/BRaia-12B-v8.1
- Demo en navegador: https://huggingface.co/spaces/BRaia-Startup/BRaia-demo
- Sitio del proyecto: https://braia.ia.br
- Versión v9: https://huggingface.co/BRaia-Startup/BRaia-12B-v9
- Versión 4B: https://huggingface.co/BRaia-Startup/BRaia-4B-v8.1
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
