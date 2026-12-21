# hanbatu/crm-destek-qwen25-3b-lora

## Resumen

`hanbatu/crm-destek-qwen25-3b-lora` es un adaptador LoRA (entrenado con QLoRA de 4 bits) publicado por el usuario hanbatu sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. Su objetivo es el triaje y la generacion de respuestas de atencion al cliente en un CRM empresarial: dado un mensaje entrante de un cliente, el modelo emite una cabecera estructurada de enrutado (`[CATEGORY: <CATEGORIA> | INTENT: <INTENCION>]`) seguida de un borrador de respuesta.

El adaptador cubre 11 categorias de soporte (`ACCOUNT`, `CANCEL`, `CONTACT`, `DELIVERY`, `FEEDBACK`, `INVOICE`, `ORDER`, `PAYMENT`, `REFUND`, `SHIPPING`, `SUBSCRIPTION`) y 27 intenciones, y se ha ajustado sobre un subconjunto de 350 ejemplos del dataset `bitext/Bitext-customer-support-llm-chatbot-training-dataset`. El repositorio pesa 0,1 GB y contiene unicamente los pesos del adaptador en formato PEFT/safetensors, no el modelo completo.

Es relevante como demostracion practica de ajuste fino QLoRA de bajo coste sobre GPUs de consumo o de nivel gratuito en la nube, y como ejemplo de salida estructurada parseable con regex para integrarla en flujos de ticketing. Su alcance es experimental: el propio autor lo describe como un asistente de CRM academico o de prototipo, no listo para produccion sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model (transformer decoder-only) con adaptador LoRA sobre Qwen2.5-3B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-3B-Instruct tiene 3.000 millones de parametros (dato del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA de 4 bits con `nf4` y doble cuantizacion durante el entrenamiento; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `qwen-research` (hereda la Qwen Research License Agreement del modelo base); datos de entrenamiento bajo CDLA-Sharing-1.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |
| Libreria | `peft` (compatible con `transformers`) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | `Qwen/Qwen2.5-3B-Instruct` |
| Pipeline | `text-generation` |
| Descargas / likes | 40 descargas, 1 like |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-3B-Instruct`, un transformer causal decoder-only de 3.000 millones de parametros. El ajuste se realizo con QLoRA de 4 bits (`load_in_4bit`, tipo `nf4`, doble cuantizacion y computo en `float16`), lo que permite entrenar el adaptador con requisitos de memoria reducidos sobre GPUs de consumo o de nivel gratuito en la nube. El repositorio solo almacena los pesos del adaptador LoRA, que deben cargarse con `PeftModel.from_pretrained` sobre el modelo base cuantizado.

Los datos provienen de `bitext/Bitext-customer-support-llm-chatbot-training-dataset` (26.872 registros totales). El autor tomo un subconjunto de 350 ejemplos para entrenamiento, 40 para validacion y 30 para test, con particion aleatoria (`seed=42`) sin solapamiento y cobertura de las 11 categorias y 27 intenciones. Cada registro se formateo como conversacion con plantilla de chat. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO; el metodo es ajuste supervisado con LoRA. La innovacion principal es la salida estructurada con cabecera de enrutado parseable, disenada para extraer categoria e intencion mediante regex.

## Capacidades

- Generacion de texto en ingles orientada a atencion al cliente.
- Clasificacion de intenciones y enrutado de tickets en 11 categorias y 27 intenciones mediante cabecera estructurada `[CATEGORY: ... | INTENT: ...]`.
- Generacion de borradores de respuesta de soporte sin necesidad de system prompt.
- Salida en formato parseable con regex para integrarla en sistemas de ticketing.
- Reproduccion de marcadores de plantilla (`{{Order Number}}`, `{{Account Type}}`) que deben resolverse aguas abajo.
- Conversacion de un solo turno orientada a triaje; no se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, vision ni audio.
- Capacidad multilingue: no disponible; el adaptador se entreno estrictamente con datos en ingles.

## Casos de uso

- Enrutado automatico de tickets en un CRM: el modelo predice `CATEGORY` e `INTENT` a partir del mensaje del cliente y un parser regex extrae ambos campos para asignar la cola o el equipo correspondiente. Es adecuado porque la salida estructurada esta disenada explicitamente para ese fin.
- Generacion de borradores de primera respuesta: el modelo produce una respuesta inicial en ingles que un agente humano revisa antes de enviarla, reduciendo el tiempo de primera respuesta en colas de soporte.
- Clasificacion de intenciones para analitica: los campos `CATEGORY` e `INTENT` permiten agregar volumen de tickets por tipo y detectar picos en categorias como `PAYMENT` o `REFUND`.
- Prototipado de asistentes de soporte sobre GPU de consumo: al ser un adaptador LoRA de 0,1 GB sobre un modelo de 3B, puede cargarse en 4 bits en GPUs de gama media para pruebas internas.
- Relleno de plantillas con datos empresariales: los marcadores `{{Order Number}}` y `{{Account Type}}` que emite el modelo se sustituyen programaticamente desde la base de datos del CRM antes de enviar la respuesta.
- Demostracion educativa de QLoRA: sirve como ejemplo reproducible de ajuste fino de 4 bits con PEFT sobre un dataset publico de soporte al cliente.
- Preclasificacion en pipelines de RAG: combinado con recuperacion sobre politicas verificadas de la empresa, el modelo puede generar respuestas mas fundamentadas, aunque el adaptador por si solo no tiene acceso a bases de datos operativas.

## Benchmarks y rendimiento

El autor reporta una evaluacion sobre 30 muestras de test retenidas con un 100 % de precision en formato de etiquetas, ademas de metricas de precision de categoria e intencion (sin valores numericos publicados en la informacion disponible). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Resultado | Conjunto |
|---|---|---|
| Precision de formato de etiquetas | 100 % | 30 muestras de test retenidas |
| Precision de categoria | No disponible (medida, sin valor publicado) | 30 muestras de test retenidas |
| Precision de intencion | No disponible (medida, sin valor publicado) | 30 muestras de test retenidas |
| Calidad de texto libre, tono y fundamentacion | Inspeccion cualitativa, sin puntuacion automatica | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en 4 bits ocupa aproximadamente 2-3 GB de VRAM, mas overhead de activaciones y contexto; el adaptador LoRA anade una cantidad minima (repositorio de 0,1 GB).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas para el modelo base en 4 bits; A100, H100 y RTX 4090 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 3070/3080, RTX 4060 Ti (16 GB) o RTX 4090, cargando el modelo base en 4 bits con `BitsAndBytesConfig`.
- Opciones de despliegue: `transformers` + `peft` con cuantizacion de 4 bits (procedimiento documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador PEFT requeriria fusionarlo con el modelo base o usar el soporte de adaptadores de esos servidores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hanbatu/crm-destek-qwen25-3b-lora` | 3B (base) + adaptador LoRA | No disponible | Triaje y respuesta de soporte al cliente en ingles | `qwen-research` | Hugging Face (40 descargas) |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | No disponible en esta informacion | Instrucciones generales | `qwen-research` | Hugging Face (modelo base) |
| Alternativas de mismo tamano o tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores de soporte al cliente en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de evaluacion muy pequeno: 30 muestras de test; el 100 % de precision en formato no permite establecer intervalos de confianza estrechos para las 27 intenciones.
- Entrenamiento con solo 350 ejemplos, lo que limita la generalizacion a dominios o estilos de cliente distintos del dataset Bitext.
- Marcadores de plantilla en las salidas (`{{Order Number}}`, `{{Account Type}}`) que deben resolverse aguas abajo; enviarlos sin resolver produce respuestas incompletas.
- Riesgo de alucinacion y deriva de politicas: el modelo no tiene acceso a bases de datos de pedidos, facturacion ni politicas de empresa y puede generar procedimientos operativos genericos o incorrectos sin RAG o supervision humana.
- Solo ingles: no apto para consultas de clientes en otros idiomas.
- Uso fuera de alcance: despliegue directo a clientes sin revision humana, dominios de alto riesgo (legal, medico, cumplimiento financiero) y ejecucion autonoma de pagos o reembolsos.
- Licencia `qwen-research`: restringe el uso comercial; es necesario revisar y cumplir los terminos de la Qwen Research License Agreement del modelo base antes de cualquier despliegue comercial.
- La evaluacion cuantitativa cubre formato, categoria e intencion; la calidad del texto libre, el tono y la fundamentacion factica solo se inspeccionaron cualitativamente.
- Repositorio con muy poca traccion (40 descargas, 1 like), sin senales de mantenimiento comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanbatu/crm-destek-qwen25-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Repositorio citado en la model card: https://huggingface.co/batuhan96/crm-destek-qwen25-3b-lora
