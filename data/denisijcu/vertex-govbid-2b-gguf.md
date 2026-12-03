# Denisijcu/vertex-govbid-2b-gguf

## Resumen

Vertex-GovBid-2B es un modelo de lenguaje especializado en inteligencia de contratos federales estadounidenses (GovCon) y estrategia de captura o subcontratación sobre datos públicos de USAspending.gov. Lo desarrolla Vertex Coders LLC mediante ajuste fino QLoRA sobre google/gemma-2-2b-it, y se distribuye empaquetado en formato GGUF con cuantización Q4_K_M, pensado para ejecución totalmente offline en hardware local modesto.

El modelo resuelve un problema muy acotado: transformar registros crudos de adjudicaciones federales en un objeto JSON estricto, validado con Pydantic, que incluye puntuación de oportunidad, clasificación por nivel de contrato, vía de entrada recomendada (Prime, Joint Venture o subcontratación con SBLO) y un playbook táctico de tres pasos. Frente a un modelo generalista, la ventaja es la consistencia del esquema de salida y el conocimiento del dominio NAICS y de agencias federales.

Es relevante para equipos que necesitan automatizar prospección comercial sobre contratos públicos sin depender de APIs en la nube ni de modelos de gran tamaño. Con 2.614.341.888 parámetros totales y un repositorio de 1,7 GB, está diseñado para caber en 6 GB de VRAM o ejecutarse en CPU mediante LM Studio, Ollama o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), ajuste fino QLoRA |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 2 2B: 8192 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor no documenta otras variantes en el repo |
| Idiomas soportados | Espanol, ingles |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-2-2b-it, un transformer decoder-only denso de aproximadamente 2.600 millones de parametros. El ajuste se realizo con QLoRA sobre la variante cuantizada en 4 bits `unsloth/gemma-2-2b-it-bnb-4bit`, con rango `r=16` y `lora_alpha=16`, usando la libreria Unsloth. El entrenamiento consistio en 2 epocas (250 pasos) sobre una GPU T4 de Kaggle.

El dataset de ajuste supervisado (SFT) contiene 1.000 contratos sanitizados extraidos de USAspending.gov, restringidos a los codigos NAICS 541511, 541512, 541519 y 541715, que en conjunto representan mas de 337.000 millones de dolares en 27 agencias federales. La innovacion tecnica no esta en la arquitectura, sino en el formato de salida: el modelo se entrena para emitir exclusivamente un objeto JSON estricto validado con Pydantic, con campos fijos como `award_id`, `agency`, `contract_tier`, `opportunity_score`, `entry_strategy`, `naics_code`, `end_date`, `scope_summary` y `capture_protocol`. No se documenta en la informacion disponible el uso de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, heredada del modelo base instruido.
- Extraccion estructurada: convierte descripciones de contratos federales en JSON estricto conforme a un esquema fijo.
- Puntuacion de oportunidad: asigna un `opportunity_score` numerico a partir de agencia, importe, incumbente y NAICS.
- Clasificacion por nivel de contrato (por ejemplo, Mid-Market entre 1 y 10 millones de dolares).
- Recomendacion de via de entrada: Prime, Joint Venture o subcontratacion con SBLO.
- Generacion de un playbook tactico de tres pasos orientado a captura o subcontratacion.
- Conocimiento de dominio sobre agencias federales, codigos NAICS y contratistas incumbentes presentes en el dataset.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Prospeccion comercial automatizada: un integrador introduce registros de USAspending.gov y obtiene un JSON con puntuacion de oportunidad y estrategia de entrada, lo que permite filtrar cientos de adjudicaciones sin revision manual.
- Monitorizacion de renovaciones: el campo `end_date` y el protocolo tactico permiten construir alertas cuando un contrato del incumbente se acerca a su vencimiento, con pasos concretos para posicionarse.
- Generacion de capability statements: el `scope_summary` y el NAICS extraidos alimentan plantillas de declaracion de capacidades alineadas con la agencia y el codigo industrial.
- Analisis de subcontratacion: para pymes sin capacidad de competir como Prime, el modelo recomienda la via de subcontratacion con SBLO y sugiere al incumbente a investigar.
- Enriquecimiento de CRM o pipelines de datos: al devolver JSON validado con Pydantic, la salida se ingesta directamente en bases de datos o herramientas de ventas sin post-procesado.
- Despliegue en entornos con requisitos de confidencialidad: al ejecutarse 100% offline en 6 GB de VRAM o CPU, permite analizar carteras de contratos sin enviar datos a APIs externas.
- Formacion interna: sirve como asistente de consulta para equipos de desarrollo de negocio que necesitan entender rapidamente la estructura de una adjudicacion federal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como MMLU, HumanEval o GSM8K, ni evaluaciones especificas de exactitud del JSON generado o de validez del esquema Pydantic.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para la variante Q4_K_M, segun indica el autor; el repositorio ocupa 1,7 GB, por lo que en la practica el peso de los pesos es de ese orden y el resto corresponde a cache KV y overhead.
- Ejecucion en CPU: viable segun el autor mediante llama.cpp, Ollama o LM Studio, aunque con latencia mayor.
- GPU consumer: cabe en tarjetas con 6 GB o mas de VRAM, como RTX 3060, RTX 4060, RTX 2070 o superiores.
- GPU de datacenter: A100, H100 o L4 no son necesarias; el modelo esta pensado para hardware de gama baja.
- Opciones de despliegue: LM Studio, Ollama, llama.cpp y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints.
- Parametros de inferencia recomendados por el autor: temperature 0.1, repeat penalty 1.15, max tokens 512 y system prompt vacio, inyectando las instrucciones en el mensaje de usuario para respetar la plantilla nativa de Gemma 2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Vertex-GovBid-2B | 2,6 B | No disponible (heredado de Gemma 2 2B) | GovCon y USAspending | Gemma | GGUF Q4_K_M |
| google/gemma-2-2b-it | 2,6 B | 8192 tokens | Proposito general, instruido | Gemma | Safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32768 tokens | Proposito general, multilingue | Apache 2.0 | Safetensors, GGUF |
| Llama-3.2-1B-Instruct | 1,2 B | 128000 tokens | Proposito general, instruido | Llama 3.2 | Safetensors, GGUF |

La comparativa se limita a modelos de tamano similar y proposito general, ya que no se dispone de informacion sobre otros modelos especializados en GovCon. Frente a ellos, Vertex-GovBid-2B ofrece salida JSON especifica de dominio, pero carece de las ventanas de contexto ampliadas de Qwen2.5 o Llama 3.2 y de sus licencias permisivas para uso comercial sin restricciones adicionales.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre contratos de cuatro codigos NAICS (541511, 541512, 541519, 541715); su rendimiento fuera de ese dominio no esta validado.
- El dataset de ajuste es reducido (1.000 contratos) y el entrenamiento fue de solo 250 pasos en una T4, lo que limita la generalizacion.
- Riesgo de alucinacion en campos como `incumbent_vendor`, importes o fechas si la entrada no los contiene de forma explicita; conviene validar la salida contra la fuente original.
- La salida esta constrenida a JSON, lo que dificulta su uso como asistente conversacional general.
- Idiomas limitados a espanol e ingles; no se documenta soporte de otros idiomas.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de integrarlo en un producto.
- El autor advierte que el modelo no constituye asesoria legal de contratacion federal ni sustituye la revision oficial de pliegos en SAM.gov.
- No se han publicado evaluaciones de sesgo, robustez ni exactitud del esquema, por lo que en produccion conviene anadir validacion Pydantic y fallback a revision humana.
- El repositorio tiene 0 likes y 452 descargas, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denisijcu/vertex-govbid-2b-gguf
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Variante base cuantizada: https://huggingface.co/unsloth/gemma-2-2b-it-bnb-4bit
- Repositorio GitHub del autor: https://github.com/Denisijcu/vertex-govbid
- Sitio del autor: https://vertexcoders.com
- Fuente de datos: https://www.usaspending.gov
- Portal oficial de licitaciones: https://sam.gov
