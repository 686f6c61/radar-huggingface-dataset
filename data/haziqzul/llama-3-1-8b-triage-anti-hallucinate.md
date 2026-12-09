# Haziqzul/Llama-3.1-8B-triage-Anti-Hallucinate

## Resumen

Llama-3.1-8B-triage-Anti-Hallucinate es un adaptador LoRA sobre el modelo instructivo unsloth/Llama-3.1-8B-Instruct, desarrollado por Haziq Zulkifli (Haziqzul) y Zulqarnain (qarnaynn) bajo el nombre de equipo Anti-Hallucinate. Su proposito es muy concreto: recibir un unico mensaje de cliente de una tienda online en Malasia y devolver exclusivamente un registro JSON de triaje con tres campos (categoria, urgencia y necesidad de intervencion humana), sin texto adicional alrededor.

El modelo no pretende ser un asistente general, sino un clasificador generativo especializado que sustituye la salida libre por una estructura fija y verificable. Esta restriccion es relevante porque el modelo base, sin ajuste, tiende a envolver las respuestas en bloques de codigo y a sobreestimar la urgencia y la derivacion a humanos, lo que rompe cualquier integracion automatica.

El adaptador se entrena con 1.981 ejemplos sinteticos en ingles, bahasa malasio y manglish (mezcla coloquial de ambos), y se evalua sobre 100 mensajes ocultos del profesor del curso. La relevancia actual reside en su enfoque: un caso de uso acotado, con reglas de etiquetado explicitas y una mejora medida frente al modelo base (84 % frente a 31 % en acierto completo de los tres campos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (max_seq_length usado en entrenamiento e inferencia) |
| Tipos de cuantizacion | 4 bits (load_in_4bit en la guia de uso); adaptador entrenado en 16 bits |
| Idiomas soportados | ingles (en), bahasa malasio (ms), manglish; otros idiomas no entrenados ni probados |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se descarga aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/Llama-3.1-8B-Instruct, un transformer decoder-only de 8.000 millones de parametros. El ajuste se realiza con LoRA de rango 32 y alpha 32, dropout 0, sobre los 7 modulos objetivo, en precision de 16 bits y usando Unsloth Studio. El entrenamiento dura 3 epocas con tasa de aprendizaje 0,0001, tamano de lote 2 con acumulacion de gradiente 4, longitud maxima de secuencia 1.024, optimizador AdamW de 8 bits con 30 pasos de calentamiento y semilla 3407. La perdida se calcula unicamente sobre las completaciones del asistente, de modo que el modelo aprende a producir el JSON y no a imitar el mensaje del cliente.

Los datos de entrenamiento son 1.981 ejemplos en formato de chat (system, mensaje de cliente, respuesta JSON), sinteticos y escritos con asistencia de IA a partir de datos semilla de la clase, ampliados a lo largo de varias versiones. Se eliminaron las filas demasiado proximas a los conjuntos de test y holdout, y los mensajes del test de la clase nunca se usaron para entrenar. Las reglas de etiquetado son explicitas: needs_human es verdadero si la urgencia es alta, si el cliente ha contactado dos o mas veces o si un reembolso lleva mas de 14 dias de retraso; la urgencia es alta ante peligros, toma de control de cuenta o tarjeta, dinero cobrado sin pedido, amenazas legales o de contracargo, plazos de 2 dias o estafas, mientras que las amenazas de resena negativa no se consideran alta. Los mensajes con dos problemas heredan la urgencia mas alta y las instrucciones incrustadas en el mensaje se tratan como datos, no como ordenes.

## Capacidades

- Clasificacion de mensajes de atencion al cliente en seis categorias: delivery, refund_return, product_fault, payment_billing, account_access y general_enquiry.
- Asignacion de urgencia en tres niveles: low, medium y high.
- Decision binaria de derivacion a humano (needs_human) segun reglas de negocio definidas.
- Salida estrictamente JSON con la forma {"category": ..., "urgency": ..., "needs_human": ...}, sin texto adicional ni bloques de codigo.
- Tratamiento de instrucciones dentro del mensaje del cliente como datos (resistencia a inyeccion de prompt en el dominio entrenado).
- Manejo de mensajes con dos problemas simultaneos, aplicando la urgencia mas alta.
- Comprension de ingles, bahasa malasio y manglish.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido; es un clasificador de un solo turno.

## Casos de uso

- Triaje automatico de bandeja de entrada en e-commerce: cada mensaje entrante se pasa por el adaptador con temperatura 0 y el JSON resultante enruta el ticket al equipo de delivery, devoluciones, pagos o cuentas, reduciendo la clasificacion manual inicial.
- Priorizacion de colas de soporte: el campo urgency permite ordenar la cola y adelantar casos de alta urgencia (estafas, cargos sin pedido, plazos inminentes) antes que consultas generales.
- Escalado a agentes humanos: needs_human marca los tickets que requieren revision humana, con reglas auditables (urgencia alta, segundo contacto, reembolso vencido), lo que facilita explicar la decision al equipo.
- Prellenado de formularios en el CRM: el JSON se mapea directamente a campos estructurados del sistema de ticketing, evitando parseo de texto libre y errores de formato.
- Filtro de seguridad y fraude: la deteccion de menciones a toma de control de cuenta, contracargos o estafas activa protocolos de verificacion antes de responder al cliente.
- Prototipado rapido de clasificadores de dominio: al ser un adaptador LoRA de 0,4 GB sobre un modelo publico, sirve como plantilla para replicar el enfoque en otros dominios con reglas de etiquetado propias.
- Analitica de motivos de contacto: agregar las categorias asignadas a lo largo del tiempo para detectar picos de incidencias de delivery o pagos y alimentar informes operativos.

## Benchmarks y rendimiento

Evaluacion sobre los 100 mensajes ocultos del profesor (24 estandar y 76 dificiles). Un mensaje cuenta como acierto solo si los tres campos son correctos.

| Modelo | Los tres campos correctos |
|---|---|
| Llama 3.1 8B sin ajustar (linea base de la clase) | 31 % |
| Este modelo | 84 % |

Desglose de la linea base sin ajustar (Ollama, llama3.1:latest, 8B, 4 bits, temperatura 0, mismo system prompt):

| Medida | Todos (100) | Estandar (24) | Dificiles (76) |
|---|---|---|---|
| Los tres campos correctos | 31 % | 33 % | 30 % |
| Categoria correcta | 84 % | 71 % | 88 % |
| Urgencia correcta | 40 % | 38 % | 41 % |
| needs_human correcto | 59 % | 58 % | 59 % |
| Exhaustividad de needs_human | 95 % | 87 % | 98 % |
| Precision de needs_human | 58 % | 62 % | 57 % |
| JSON valido con la forma correcta | 99 % | 100 % | 99 % |
| Solo el JSON, sin texto extra | 9 % | 8 % | 9 % |

No se publican en la informacion disponible las metricas desglosadas del modelo ajustado mas alla del 84 % global, ni resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: con cuantizacion de 4 bits, el modelo base de 8.000 millones de parametros ocupa aproximadamente 5-6 GB de pesos, mas overhead de contexto y activaciones; en la practica cabe en GPUs de 8-12 GB. En 16 bits requiere del orden de 16 GB solo para pesos.
- GPU recomendadas: A100 o H100 para lotes grandes y baja latencia; RTX 4090 (24 GB) para inferencia en 16 bits o 4 bits con holgura; RTX 3090, 4080 o 4070 Ti para 4 bits.
- Cabe en GPU de consumo: si, en 4 bits desde GPUs de 8 GB (RTX 3060 Ti, 4060 Ti, 3070) con contexto de 1.024 tokens; en 16 bits se recomienda 24 GB o mas.
- Opciones de despliegue: Unsloth con FastLanguageModel (guia oficial del autor), vLLM o TGI fusionando el adaptador con el modelo base, llama.cpp u Ollama tras conversion a GGUF, y servidores PEFT estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion esta acotada a max_new_tokens=64 y temperatura 0, lo que limita el coste por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-Anti-Hallucinate | 8.000 M (LoRA r32) | 1.024 tokens | Triaje JSON de e-commerce, en/ms/manglish | Llama 3.1 Community | Hugging Face (24 descargas) |
| unsloth/Llama-3.1-8B-Instruct (base) | 8.000 M | 128.000 tokens (nominal) | Asistente general | Llama 3.1 Community | Hugging Face |
| Llama 3.1 8B sin ajustar en Ollama (linea base evaluada) | 8.000 M | 128.000 tokens (nominal) | Asistente general | Llama 3.1 Community | Ollama |

La comparacion con otros clasificadores especializados de triaje no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia medida es de 31 % a 84 % en acierto completo, a costa de perder generalidad y de limitar el contexto efectivo a 1.024 tokens.

## Limitaciones y advertencias

- Rendimiento inferior en mensajes largos, poco habituales o de idioma mixto que en mensajes simples.
- Solo se entreno y probo en ingles, bahasa malasio y manglish; otros idiomas no estan cubiertos.
- Puede equivocarse en urgencia o en needs_human; el autor advierte explicitamente de que no debe usarse para tomar decisiones sin revision humana.
- Entrenado con datos sinteticos generados con asistencia de IA, lo que puede introducir sesgos o patrones artificiales poco representativos del trafico real.
- Evaluacion limitada a 100 mensajes de un unico contexto academico; no hay validacion en produccion ni en dominios distintos al de la tienda malasia.
- Requiere el system prompt exacto de system_prompt.txt y temperatura 0; desviarse de esa configuracion puede degradar la salida.
- Contexto efectivo de 1.024 tokens: mensajes muy largos o hilos completos de conversacion no caben.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (atribucion "Built with Llama", politica de uso aceptable y umbral de 700 millones de usuarios mensuales para licencia adicional).
- El adaptador no incluye los pesos del modelo base; hay que descargar unsloth/Llama-3.1-8B-Instruct por separado y respetar su licencia.
- Riesgo de alucinacion residual en la categoria o en la urgencia cuando el mensaje es ambiguo; el formato JSON no garantiza que el contenido sea correcto.

## Enlaces

- Hugging Face: https://huggingface.co/Haziqzul/Llama-3.1-8B-triage-Anti-Hallucinate
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Repositorio GitHub (codigo, datos y resultados): https://github.com/Haziqzulkifli5115/llama-3.1-8b-triage-anti-hallucinate
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
