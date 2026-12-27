# BasmaO9/marsa-intent-qwen2.5-1.5b-lora

## Resumen

marsa-intent-qwen2.5-1.5b-lora es un ajuste fino (LoRA) de Qwen2.5-1.5B-Instruct publicado por el usuario BasmaO9 en Hugging Face, orientado a la clasificacion de intenciones en ingles ("intent"). El modelo parte de la variante cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit) y se ha entrenado y empaquetado con el flujo de trabajo de Unsloth y TRL, que el autor declara como 2 veces mas rapido que el entrenamiento convencional.

Con 1.500 millones de parametros y arquitectura transformer derivada de Qwen2.5, esta pensado para desplegarse en entornos con recursos de GPU modestos, donde tareas de enrutamiento, deteccion de intencion y clasificacion de consultas necesitan baja latencia y costes reducidos. Su interes reside en servir como ejemplo de adaptacion ligera (LoRA) de un modelo base pequeno y en la ligereza de los pesos publicados (0,1 GB en el repositorio).

La ficha se apoya solo en los metadatos y la model card disponibles; los detalles de entrenamiento, dataset y evaluacion no estan documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivada de Qwen2.5-1.5B-Instruct), ajuste fino LoRA |
| Parametros totales | 1.500 millones (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | Pesos base entrenados en 4 bits (bnb-4bit de Unsloth); adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, compatible con text-generation-inference) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2, la familia de transformers decoder-only de Alibaba empleada en Qwen2.5. Sobre el modelo base Qwen2.5-1.5B-Instruct, el autor aplica un ajuste fino con LoRA gestionado por Unsloth y TRL, partiendo de la version ya cuantizada en 4 bits del propio Qwen2.5-1.5B-Instruct de Unsloth. El repositorio tiene solo 0,1 GB, lo que confirma que contiene el adaptador y no el modelo completo en precision completa. La etiqueta del modelo sugiere una especializacion en clasificacion/deteccion de intencion, aunque la model card no detalla la tarea exacta.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales. La unica referencia tecnica destacada es el uso de Unsloth para entrenar con aceleracion sobre GPU de consumo.

## Capacidades

- Clasificacion de intenciones en ingles, segun el nombre del modelo.
- Generacion de texto en ingles heredada de Qwen2.5-1.5B-Instruct.
- Compatible con transformers, text-generation-inference y safetensors.
- Aptitude para ajuste fino adicional mediante LoRA.
- Capacidades adicionales de Qwen2.5 (matematicas basicas, generacion de codigo, tool calling) son las del modelo base pero no estan verificadas en esta version.

## Casos de uso

- Enrutamiento de consultas en chatbots: el modelo clasifica la intencion de un mensaje de usuario (por ejemplo, reclamacion, consulta tecnica, info de cuenta) antes de derivar al agente o flujo adecuado, gracias a su bajo tamano que permite inferencia con latencia baja.
- Clasificacion de tickets en atencion al cliente: recibe el asunto y cuerpo de un correo y devuelve una etiqueta de intencion, util en pipelines de triage automatico con gran volumen de mensajes.
- Deteccion de intencion en formularios de registro: analiza respuestas libres y las categoriza para poblar campos estructurados, aprovechando la licencia permisiva Apache-2.0.
- Modulo de preprocesado en sistemas RAG: los documentos o preguntas del usuario se etiquetan por intencion antes de la recuperacion, reduciendo la ambiguedad de las consultas.
- Prototipado rapido con Unsloth: sirve como plantilla de adaptacion LoRA en entornos academicos o de investigacion, ya que el proceso completo se ha ejecutado con librerias abiertas (TRL + Unsloth) sobre un modelo pequeno.
- Analisis de conversaciones en ingles: clasificacion batch de transcripciones para generar informes de motivos de contacto.
- Despliegue en entornos con una sola GPU de consumo para pruebas de concepto de clasificacion semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en 4 bits (1.5B x 4 bits + overhead), 3-4 GB en 8 bits y 4-6 GB en FP16 para el modelo base; el adaptador LoRA anade unos cientos de MB.
- GPU recomendadas: RTX 3060, RTX 4060 Ti, RTX 4090 o superiores para inferencia rapida; A100 y H100 no son necesarias pero funcionan a mayor throughput.
- Cabe en cualquier GPU de consumo con al menos 4-6 GB de VRAM para carga en FP16.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp (requiere fusionar el adaptador con el modelo base y exportar a GGUF), Ollama (misma ruta de conversiones), vLLM (fusionando el adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BasmaO9/marsa-intent-qwen2.5-1.5b-lora | 1.5B | No disponible (base 32K) | Apache-2.0 | Ajuste fino LoRA de Qwen2.5-1.5B-Instruct con cuantizacion 4-bit |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache-2.0 | Modelo base sin especializacion en intenciones |
| unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit | 1.5B | 32.768 tokens | Apache-2.0 | Variante cuantizada del modelo base |
| Llama-3.2-1B-Instruct | 1B | 128.000 tokens | Llama 3.2 Community License | Modelo comparable en tamano pero con licencia restrictiva |

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA (0,1 GB); para inferencia es necesario cargar el modelo base y aplicar el adaptador.
- La clasificacion de intenciones no esta documentada con metricas (precision, recall, F1), por lo que no hay garantia cuantificada de calidad.
- Entrenado unicamente en ingles, por lo que su uso en castellano u otros idiomas no es fiable.
- El ajuste fino se ha realizado sobre un modelo cuantizado en 4 bits; cargar en FP16 puede afectar ligeramente el rendimiento del adaptador.
- Licencia Apache-2.0 del adaptador, pero deben consultarse las condiciones del modelo base Qwen2.5 (tambien Apache-2.0 en esta variante).
- Riesgo de alucinacion y de clasificaciones erroneas en casos ambiguos.
- Sin mantenimiento ni documentacion adicional por parte del autor (0 descargas, 1 like, fecha de creacion reciente).

## Enlaces

- Hugging Face: https://huggingface.co/BasmaO9/marsa-intent-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
