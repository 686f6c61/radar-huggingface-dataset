# bahaztariq/qwen2.5-1.5b-customer-support

## Resumen

`bahaztariq/qwen2.5-1.5b-customer-support` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario bahaztariq en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`) y se ha entrenado con la librería Unsloth junto con TRL de Hugging Face, según indica la model card. El resultado se distribuye como pesos en FP16 (16 bits) listos para `transformers`.

La finalidad declarada es el soporte al cliente (customer support), aunque la model card no incluye detalles sobre el conjunto de datos de entrenamiento, el número de pasos ni la metodología de ajuste más allá de la mención a Unsloth y TRL. El modelo conserva la arquitectura Qwen2 de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) del modelo base, con licencia Apache 2.0 y soporte declarado únicamente para inglés.

Su relevancia práctica radica en que ofrece un modelo pequeño, desplegable en hardware de consumo, especializado (presuntamente) en conversaciones de atención al cliente. No obstante, la ausencia de benchmarks, de documentación del dataset y de métricas de evaluación hace que deba tratarse como un experimento comunitario y no como un modelo listo para producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | pesos publicados en FP16; el modelo base se entreno desde una version bnb-4bit; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.543.714.304 parametros. El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, partiendo de la version del modelo base cuantizada en 4 bits (bnb-4bit). Segun la model card, el entrenamiento fue "2x mas rapido" gracias a Unsloth, aunque no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT convencional.

No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) ni detalles sobre el proceso de ajuste mas alla de las herramientas empleadas. La model card es generica y parece derivada de la plantilla automatica de Unsloth.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano del modelo (1,5B parametros).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base (no verificadas en este ajuste).
- Soporte de conversaciones multi-turno en formato chat (heredado del modelo Instruct).
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en este ajuste concreto.
- Especializacion declarada en soporte al cliente, sin metricas que la respalden.

## Casos de uso

- Prototipado de chatbots de atencion al cliente: al ser un modelo de 1,5B parametros, puede desplegarse en una GPU de consumo para validar flujos conversacionales de soporte antes de invertir en modelos mayores.
- Respuestas a preguntas frecuentes (FAQ): el ajuste esta orientado a conversaciones de soporte, por lo que puede emplearse para responder consultas repetitivas de usuarios en ingles.
- Clasificacion y enrutado de tickets: con un prompt adecuado, puede categorizar consultas de clientes y derivarlas al departamento correspondiente.
- Generacion de borradores de respuesta para agentes humanos: el modelo puede proponer respuestas que un operador revise y edite antes de enviarlas.
- Entornos con recursos limitados: su tamano permite ejecutarlo en estaciones de trabajo sin GPU dedicada de gama alta (ver seccion de hardware), lo que facilita pruebas locales.
- Base para nuevos ajustes finos: al estar bajo licencia Apache 2.0 y en formato safetensors, sirve como punto de partida para especializaciones adicionales con Unsloth o TRL.
- Educacion e investigacion: util para estudiar el efecto del fine-tuning en modelos pequenos sobre dominios concretos, aunque sin dataset documentado la reproducibilidad es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para los pesos (1.543.714.304 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion 4 bits (si se genera con herramientas como bitsandbytes o GGUF): en torno a 1-1,5 GB para los pesos, con un total practico de 2-3 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para FP16; para 4 bits, basta con 4 GB.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer con 6 GB o mas en FP16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: `transformers` (formato nativo), vLLM y TGI (el tag `text-generation-inference` sugiere compatibilidad), llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| bahaztariq/qwen2.5-1.5b-customer-support | 1,54B | no disponible | Apache 2.0 | Hugging Face | Ajuste comunitario sin benchmarks ni dataset documentado |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens (segun documentacion del modelo base) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial con evaluaciones publicadas |
| Meta Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Requiere aceptar licencia; no Apache 2.0 |
| Google Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Mayor tamano; licencia con restricciones de uso |

La comparativa se basa en caracteristicas generales de los modelos citados; no hay datos de rendimiento de este ajuste que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentacion del dataset de entrenamiento: no es posible verificar la calidad ni la especializacion real en soporte al cliente.
- Riesgo de alucinacion inherente a un modelo de 1,5B parametros, especialmente en dominios especializados.
- Soporte declarado unicamente en ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La model card indica que el autor del modelo es "Moussa-Mohammed" mientras que el repositorio pertenece a "bahaztariq"; esta discrepancia conviene tenerla en cuenta para trazabilidad.
- Al derivar de una version cuantizada en 4 bits del modelo base, es posible cierta perdida de calidad respecto al Qwen2.5-1.5B-Instruct original, aunque el ajuste se publica en FP16.
- Licencia Apache 2.0 permite uso comercial, pero al ser un ajuste comunitario sin evaluacion, se recomienda validacion exhaustiva antes de cualquier despliegue en produccion.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto sin adopcion ni soporte.
- No se documentan sesgos especificos, pero hereda los del modelo base y los del dataset de ajuste (desconocido).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bahaztariq/qwen2.5-1.5b-customer-support
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
