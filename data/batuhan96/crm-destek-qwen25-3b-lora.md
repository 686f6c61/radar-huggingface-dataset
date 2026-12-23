# batuhan96/crm-destek-qwen25-3b-lora

## Resumen

`batuhan96/crm-destek-qwen25-3b-lora` es un adaptador LoRA (PEFT) entrenado con QLoRA de 4 bits sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`, orientado a triaje y generacion de respuestas de atencion al cliente en entornos CRM. Dado un mensaje entrante de un cliente, el adaptador predice una cabecera estructurada de enrutamiento con el formato `[CATEGORY: <CATEGORIA> | INTENT: <INTENT>]` seguida de una respuesta de soporte en ingles, sin necesidad de system prompt.

El adaptador cubre 11 categorias (`ACCOUNT`, `CANCEL`, `CONTACT`, `DELIVERY`, `FEEDBACK`, `INVOICE`, `ORDER`, `PAYMENT`, `REFUND`, `SHIPPING`, `SUBSCRIPTION`) y 27 intenciones, y se entreno sobre un subconjunto de 350 ejemplos del dataset Bitext de soporte al cliente. Su relevancia es principalmente metodologica: demuestra un flujo completo de ajuste fino QLoRA de 4 bits en GPU de gama consumer o de nivel gratuito en la nube, con un adaptador de apenas 0,1 GB en el repositorio.

Se trata de un artefacto de prototipo academico, no de un modelo listo para produccion: el conjunto de evaluacion es muy reducido (30 ejemplos) y la licencia heredada del modelo base es la Qwen Research License, con restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con adaptador LoRA (PEFT) sobre Qwen2.5-3B-Instruct |
| Parametros totales | 3B en el modelo base (adaptador LoRA de tamano no disponible; repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | QLoRA de 4 bits con `nf4` y doble cuantizacion (`bnb_4bit_use_double_quant=True`), `compute_dtype=float16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / `qwen-research` (Qwen Research License Agreement, heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango montado sobre `Qwen/Qwen2.5-3B-Instruct`, un transformer causal de 3.000 millones de parametros. El adaptador se entreno mediante QLoRA de 4 bits (cuantizacion NF4 con doble cuantizacion y calculo en float16), una tecnica que reduce la huella de memoria del modelo base durante el ajuste fino y permite entrenar en GPU de gama consumer o en instancias gratuitas de la nube.

Los datos de entrenamiento proceden de `bitext/Bitext-customer-support-llm-chatbot-training-dataset` (26.872 registros totales), del que se muestreo un subconjunto pequeno con `seed=42` y sin solapamiento: 350 ejemplos de entrenamiento que cubren las 11 categorias y 27 intenciones, 40 de validacion y 30 de test reservado. Cada registro se formateo con el chat template del modelo base. No se informa del numero de tokens de entrenamiento, de la composicion detallada del dataset ni de si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan hiperparametros como rango LoRA, alpha, tasa de aprendizaje o numero de epocas en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con salida estructurada: cabecera de enrutamiento `[CATEGORY: ... | INTENT: ...]` seguida de respuesta de soporte.
- Clasificacion de intenciones en 27 categorias de atencion al cliente y enrutamiento en 11 categorias de cola.
- Generacion de borradores de respuesta de soporte sin system prompt.
- Reproduccion de plantillas con marcadores de posicion (por ejemplo `{{Order Number}}`, `{{Account Type}}`) que deben resolverse aguas abajo.
- Conversacion de un solo turno en el formato de chat del modelo base; no se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles (el adaptador se ajusto estrictamente con datos en ingles).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje automatico de tickets CRM: el modelo genera la cabecera `[CATEGORY | INTENT]` a partir del mensaje del cliente y un parser por regex extrae ambos campos para enrutar el ticket a la cola correspondiente entre las 11 categorias definidas.
- Borrador de primera respuesta para agentes humanos: el modelo produce una respuesta en ingles que el agente revisa y envia, reduciendo el tiempo de redaccion en consultas frecuentes de `ORDER`, `SHIPPING` o `PAYMENT`.
- Clasificacion de intenciones en pipelines de analitica: las 27 intenciones predichas pueden agregarse para medir volumen de consultas por tipo y priorizar mejoras de producto o base de conocimiento.
- Prueba de concepto de ajuste fino QLoRA: sirve como referencia reproducible para equipos que quieran validar un flujo de entrenamiento de 4 bits en GPU consumer antes de invertir en un modelo mayor.
- Enrutamiento asistido con resolucion de plantillas: los marcadores `{{Order Number}}` o `{{Account Type}}` se rellenan programaticamente desde la base de datos empresarial antes de mostrar la respuesta al cliente.
- Evaluacion comparativa de adaptadores: al ser un adaptador pequeno (0,1 GB) sobre un modelo base publico, es util como linea base para comparar estrategias de ajuste fino en tareas de soporte al cliente.
- Docencia y demostracion: ejemplo didactico de formateo de dataset, entrenamiento QLoRA y evaluacion de cumplimiento de formato en un caso de negocio concreto.

## Benchmarks y rendimiento

La model card informa de una evaluacion sobre 30 ejemplos reservados con un 100 % de precision en formato de etiquetas, categoria e intencion. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Resultado | Conjunto |
|---|---|---|
| Cumplimiento de formato de etiquetas | 100 % | 30 ejemplos de test reservado |
| Precision de categoria | 100 % | 30 ejemplos de test reservado |
| Precision de intencion | 100 % | 30 ejemplos de test reservado |
| Calidad de texto libre (tono, fundamentacion) | Inspeccion cualitativa, sin puntuacion automatica | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con el modelo base cargado en 4 bits (NF4) y el adaptador LoRA; el repositorio del adaptador ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la configuracion de 4 bits documentada; en precision completa (fp16) el modelo base de 3B requiere del orden de 6-7 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares con 8 GB o mas; tambien en instancias gratuitas de la nube segun la propia model card.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` segun el codigo de ejemplo de la model card; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador PEFT no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `batuhan96/crm-destek-qwen25-3b-lora` | 3B (base) + adaptador LoRA | no disponible | Adaptador QLoRA para triaje CRM en ingles | qwen-research | Hugging Face (57 descargas, 1 like) |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | no disponible en la informacion proporcionada | Modelo base instructivo generalista | qwen-research | Hugging Face, ampliamente usado |
| Alternativas de clasificacion de intenciones en soporte al cliente | no disponible | no disponible | Modelos especializados o clasificadores | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de evaluacion muy reducido: 30 ejemplos de test; el 100 % de precision no permite establecer intervalos de confianza estrechos en las 27 intenciones.
- Entrenamiento con solo 350 ejemplos, lo que limita la cobertura de variaciones linguisticas y casos limite.
- El modelo reproduce marcadores de plantilla como `{{Order Number}}` y `{{Account Type}}`, que deben resolverse obligatoriamente aguas abajo antes de enviar cualquier respuesta.
- Riesgo de alucinacion y deriva de politica: no tiene acceso a bases de datos de pedidos, facturacion ni politicas de empresa, por lo que puede generar procedimientos operativos genericos o incorrectos sin RAG ni supervision humana.
- Solo ingles: no debe usarse con consultas en otros idiomas.
- La evaluacion cuantitativa cubre el formato de etiquetas y la precision de categoria e intencion; la calidad, el tono y la fundamentacion del texto libre solo se inspeccionaron cualitativamente.
- Licencia Qwen Research License heredada del modelo base: es necesario revisar y cumplir sus terminos antes de cualquier despliegue comercial.
- No apto para dominios de alto riesgo (legal, medico, cumplimiento financiero) ni para ejecutar pagos o reembolsos de forma autonoma.
- Uso fuera de alcance: despliegue directo a clientes reales sin revision humana ni resolucion de marcadores.
- Recomendacion del autor: tratar el adaptador como asistente academico o prototipo y combinarlo con RAG sobre politicas verificadas, validacion de marcadores y human-in-the-loop para acciones sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/batuhan96/crm-destek-qwen25-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
