# el7ossiney/masri-sales-qwen3-14b-lora

## Resumen
Masri Universal Sales & Automation Master V6 es un ajuste fino (QLoRA) del modelo Qwen3-14B de Alibaba, publicado por el usuario el7ossiney en Hugging Face. Su objetivo es especializar el modelo base en venta consultiva en arabe egipcio (masri) y en la automatizacion diaria de flujos de CRM y n8n mediante tool calling nativo de Qwen3.

El modelo se entrena sobre 940 dialogos multirrorno verificados que cubren mas de 15 industrias, con un 51 % centrados en inmobiliaria egipcia a partir de consultas reales de compradores en Facebook y YouTube, ademas de casos de SaaS B2B, automocion, clinicas y comercio electronico. Incluye aperturas coloquiales egipcias y escenarios de negociacion de precio con suelo de precio inamovible.

El repositorio ocupa 0,3 GB y se distribuye en formato safetensors, lo que es coherente con un adaptador LoRA o un conjunto de pesos derivado del Qwen3-14B base. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con QLoRA sobre Qwen3-14B |
| Parametros totales | 14 B (modelo base Qwen3-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repositorio de 0,3 GB en safetensors, sugiere adaptador LoRA en precision alta; el modelo base admite cuantizacion estandar de Qwen3) |
| Idiomas soportados | arabe (ar), con enfasis en arabe egipcio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-14B, un transformer decoder-only de 14.000 millones de parametros, y se ajusta mediante QLoRA (identificado en el titulo como "Qwen3-14B QLoRA") con la libreria Unsloth, segun las etiquetas del repositorio. El conjunto de entrenamiento son 940 dialogos multirrorno verificados en arabe egipcio, distribuidos en mas de 15 industrias, con predominio del sector inmobiliario (51 % de los dialogos), seguido de SaaS B2B, automocion, clinicas y comercio electronico. El autor reporta una perdida de entrenamiento de 1,7976 y una perdida de evaluacion en conjunto retenido de 1,6405.

El ajuste preserva el mecanismo de tool calling nativo de Qwen3, con etiquetas tool_call integradas en el dialecto de chat de Qwen3, lo que permite generar llamadas estructuradas a webhooks, CRM y calendarios sin ingenieria adicional. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generacion de texto en arabe egipcio coloquial y arabe estandar.
- Ventas consultivas multirrorno: aperturas, descubrimiento de necesidades, manejo de objeciones y cierre.
- Negociacion de precios con restricciones de suelo de precio (simula un vendedor que no baja de un minimo).
- Tool calling nativo de Qwen3 (etiquetas tool_call) para disparar webhooks, actualizar registros de CRM y agendar eventos en calendario.
- Automatizacion de flujos n8n y RAG sobre fuentes del negocio.
- Escenarios verticales: inmobiliaria, SaaS B2B, automocion, clinicas y comercio electronico.
- Aperturas coloquiales naturales en egipcio (por ejemplo, saludos informales del tipo "إيه الأخبار").
- Capacidad de razonamiento y codigo heredada de Qwen3-14B, aunque no reforzada especificamente en el ajuste.

## Casos de uso
- Atencion comercial inmobiliaria en Egipto: el modelo gestiona conversaciones multirrorno con compradores interesados en vivienda, responde sobre disponibilidad y condiciones y agenda visitas mediante tool calling.
- Cualificacion de leads en WhatsApp o Facebook Messenger: integrado con n8n, clasifica al lead, extrae presupuesto y zona y crea la ficha en el CRM.
- Negociacion de precio con reglas de negocio: aplica un suelo de precio configurable, rechaza contraofertas por debajo del minimo y propone alternativas.
- Automatizacion de agenda en clinicas y concesionarios: interpreta la solicitud del cliente en arabe egipcio y llama a la API de calendario para reservar una cita.
- Soporte comercial de SaaS B2B: responde dudas de producto en dialecto egipcio y escala a un humano registrando una tarea en el CRM.
- Recuperacion aumentada (RAG) sobre catalogos de producto: el modelo consulta la base documental y compone respuestas con precios y referencias.
- Postventa y seguimiento automatico: envia recordatorios personalizados en funcion del historial almacenado en el CRM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado por el autor es la perdida de entrenamiento (1,7976) y la perdida de evaluacion en conjunto retenido (1,6405).

## Requisitos de hardware
- VRAM para inferencia con pesos en BF16/FP16: del orden de 28 a 30 GB, por lo que requiere A100 40 GB, A6000 48 GB o H100.
- VRAM con cuantizacion de 8 bits: aproximadamente 16 a 18 GB; cabe en RTX 4090 (24 GB) y A5000 (24 GB).
- VRAM con cuantizacion de 4 bits (GPTQ/AWQ): aproximadamente 9 a 10 GB; cabe en RTX 4090, RTX 3090 y portatiles con RTX 4080 Laptop.
- Despliegue: vLLM y TGI para servidores con GPU; llama.cpp, Ollama y LM Studio para cuantizaciones GGUF en local; si el artefacto es un adaptador LoRA, es necesario fusionarlo primero con Qwen3-14B o cargarlo con Peft separadamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masri Sales Qwen3-14B LoRA | 14 B | no disponible | Venta consultiva en arabe egipcio + tool calling | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-14B (base) | 14 B | no disponible | Proposito general, tool calling nativo | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Otros ajustes de Qwen3-14B para arabe | 14 B | no disponible | Genericos en arabe estandar | Apache 2.0 | no disponible para comparativa detallada |

Frente al Qwen3-14B base, este ajuste gana especializacion vertical en arabe egipcio comercial, pero no mejora las capacidades generales de razonamiento ni el contexto, y hereda cualquier limitacion del modelo base.

## Limitaciones y advertencias
- Repositorio con 0 descargas y 0 likes: no existe validacion externa ni evaluacion independiente; los unicos datos de calidad son los publicados por el autor.
- 940 dialogos es un conjunto pequeno para un ajuste de 14 B; riesgo de sobreajuste al estilo y al vocabulario del dataset y de degradar capacidades generales del modelo base.
- Sesgos profesionales y culturales derivados del dataset (predominio inmobiliario egipcio, 51 %) y de un posible tono comercial muy marcado.
- Riesgo de alucinacion en precios, disponibilidad de propiedades y datos de producto si no se apoya en RAG o en llamadas a herramientas verificadas.
- Especializacion en arabe egipcio coloquial: el rendimiento en arabe estandar formal, en otros dialectos (golfo, levantino, magrebi) y en castellano no esta validado.
- El uso en produccion requiere fusionar el adaptador si el artefacto es solo LoRA y validar el formato de las llamadas a herramientas en el pipeline que consuma los webhooks.
- Licencia Apache 2.0: uso comercial permitido sin restricciones adicionales, pero debe conservarse la atribucion al modelo base Qwen3-14B.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/el7ossiney/masri-sales-qwen3-14b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Libreria de ajuste (Unsloth): https://github.com/unslothai/unsloth
