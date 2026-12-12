# gatito-labs/gatita-z2-GGUF

## Resumen

Gatita-Z2 es un modelo de lenguaje compacto de 4.319.009.280 parametros (~4,3B) desarrollado por Gatito Labs, orientado a razonamiento creativo, generacion de codigo y diseno de frontend. Se distribuye en este repositorio exclusivamente en formato GGUF, con cuantizaciones pensadas para ejecucion local en GPU de consumo, y esta construido sobre una arquitectura compatible con `llama` de 36 capas con una ventana de contexto nativa de 256K tokens (262.144).

Su propuesta diferencial no es tanto la capacidad bruta como la eficiencia de tokens: el autor declara un promedio de 193 tokens por tarea en modo por defecto y 96 tokens por tarea en modo sin razonamiento, frente a 1.545 tokens por tarea de Qwen 3.5 4B o 1.911 de Nanbeige 4.1 3B en su propia evaluacion. Incorpora tres niveles de razonamiento controlables (`none`, `low`, `max`) mediante etiquetas think y un scratchpad conciso, ademas de ChatML nativo.

El modelo es relevante ahora por su encaje en el segmento de 3-5B parametros para despliegue local: el archivo recomendado Q6_K ocupa 3,55 GB y el Q4_K_M baja a 2,67 GB, lo que permite inferencia en portatiles y GPU de gama media. La licencia Apache 2.0 facilita su adopcion comercial. La informacion disponible procede integramente de la model card del autor, sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compatible con `llama`, 36 capas |
| Parametros totales | 4.319.009.280 (~4,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K nativo) |
| Tipos de cuantizacion | Q4_K_M (2,67 GB), Q5_K_M (3,10 GB), Q6_K (3,55 GB), Q8_0 (4,59 GB) |
| Idiomas soportados | en, es, fr, de, zh, ja, ko, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio solo GGUF; no se listan safetensors en este repo) |

## Arquitectura y entrenamiento

La model card describe una arquitectura `llama`-compatible de 36 capas con plantilla de chat ChatML nativa (`<|im_start|>`, `<|im_end|>`, etiquetas think). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similar.

La innovacion tecnica destacada por el autor es el control de esfuerzo de razonamiento en tres niveles (`none`, `low`, `max`), conmutables por prompt de sistema (`reasoning: none`, `reasoning: low`, `reasoning: max`) o por prefijo en linea (`/no_think`, `/think max`). El modo `max` realiza multiples borradores de razonamiento y verificacion; el modo `none` responde de forma directa sin scratchpad. El autor tambien menciona conocimiento actualizado a 2025-2026 y un enfasis explicito en "anti-slop" para interfaces y copywriting, aunque no se aportan detalles sobre el procedimiento de entrenamiento que lo sustenta.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto nativo de 256K tokens.
- Razonamiento controlable en tres niveles de esfuerzo (`none`, `low`, `max`).
- Generacion de codigo, evaluada por el autor con tests unitarios de Python ejecutados en vivo.
- Razonamiento matematico y logico (75,0% en la categoria Math & Logic segun la model card).
- Diseno de interfaz y redaccion de copy con criterios "anti-slop".
- Cumplimiento de instrucciones con multiples restricciones estrictas (categoria Constraints, estilo IFEval).
- Capacidades multilingues en ocho idiomas: ingles, espanol, frances, aleman, chino, japones, coreano y portugues.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo `max` plantea multiples borradores y verificacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo en local: con cuantizacion Q4_K_M (2,67 GB) puede ejecutarse en portatiles y GPU de 4-6 GB, generando codigo Python y respondiendo en modo `low` con un consumo medio declarado de 193 tokens por tarea, lo que reduce coste y latencia frente a modelos que gastan mas de 1.500 tokens por respuesta.
- Generacion de interfaces y copy en frontend: el modelo esta entrenado explicitamente para diseno de UI y redaccion "anti-slop", por lo que encaja en flujos de prototipado rapido de componentes y textos de producto donde se busca evitar salidas genericas.
- Atencion al cliente multilingue: al cubrir ocho idiomas y soportar conversaciones multi-turno con contexto largo, puede gestionar historiales extensos de soporte sin truncar, desplegado via Ollama o llama.cpp en servidores modestos.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir, extraer y responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada, sin necesidad de chunking agresivo.
- Razonamiento profundo bajo demanda: el modo `max` con multiples borradores y verificacion sirve para tareas de matematicas y logica donde se prioriza precision sobre velocidad, activable por turno mediante `/think max`.
- Respuestas instantaneas de baja latencia: el modo `none` (96 tokens por tarea de media) es adecuado para autocompletado, clasificacion o respuestas directas en aplicaciones interactivas donde el tiempo de respuesta es critico.
- Despliegue en entornos con recursos limitados: con Q6_K (3,55 GB) o Q8_0 (4,59 GB) cabe en GPU de consumo de 6-8 GB, lo que permite prototipado e inferencia local sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluados de forma determinista (`temperature = 0.0`, `num_predict = 2048`) sobre 32 tareas no vistas. No hay verificacion independiente en la informacion disponible.

| Modelo | Tamano | Overall | Core 4-pillar | Coding (exec) | Math & Logic | UI & Craft | Constraints | 2025-26 | Tok/tarea |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gatita-Z2 `:latest` (Q6_K) | 3,55 GB | 56,7% | 61,5% | 62,5% | 75,0% | 58,3% | 50,0% | 37,5% | 193 |
| Gatita-Z2 `:max` (Q6_K) | 3,55 GB | 58,3% | 63,5% | 62,5% | 75,0% | 66,7% | 50,0% | 37,5% | 204 |
| Gatita-Z2 `:none` (Q6_K) | 3,55 GB | 35,8% | 38,5% | 37,5% | 50,0% | 50,0% | 16,7% | 25,0% | 96 |
| Gatita-Z1 (8B) | 4,50 GB | 53,3% | 60,4% | 75,0% | 50,0% | 66,7% | 50,0% | 25,0% | 281 |
| Qwen 3.5 (4B) | 3,30 GB | 50,0% | 56,2% | 87,5% | 37,5% | 50,0% | 50,0% | 25,0% | 1.545 |
| Gemma 4 (E4B) | 9,60 GB | 49,2% | 61,5% | 37,5% | 75,0% | 83,3% | 50,0% | 0,0% | 963 |
| Mistral (7B) | 4,40 GB | 48,3% | 57,3% | 62,5% | 50,0% | 83,3% | 33,3% | 12,5% | 264 |
| Llama 3.2 (3B) | 2,00 GB | 45,8% | 57,3% | 75,0% | 62,5% | 58,3% | 33,3% | 0,0% | 159 |
| Qwen 3 (4B) | 2,50 GB | 30,8% | 35,4% | 12,5% | 62,5% | 16,7% | 50,0% | 12,5% | 1.657 |
| Nanbeige 4.1 (3B) | 2,50 GB | 12,5% | 15,6% | 0,0% | 62,5% | 0,0% | 0,0% | 0,0% | 1.911 |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~2,67 GB, Q5_K_M ~3,10 GB, Q6_K ~3,55 GB, Q8_0 ~4,59 GB, mas overhead de contexto KV. Con 256K de contexto el KV cache crece de forma significativa y exige mas memoria que el peso del modelo.
- GPU recomendadas: cualquier GPU de consumo con 6-8 GB o mas (RTX 3060, RTX 4060 Ti, RTX 4090) para Q6_K/Q8_0; GPU profesionales (A100, H100) no son necesarias para este tamano y solo tendrian sentido para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si. Q4_K_M en GPU de 4-6 GB y portatiles; Q6_K recomendado en 6-8 GB.
- Opciones de despliegue: Ollama (`gatitolabs/gatita-z2`, `:none`, `:max`), llama.cpp (formato GGUF nativo). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no se publican cifras de tokens por segundo en la informacion disponible. El autor reporta eficiencia de tokens (193 tokens/tarea en `low`, 96 en `none`), lo que reduce tiempo total de generacion frente a modelos que emiten miles de tokens por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (autor) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Gatita-Z2 | ~4,3B | 256K | 56,7% (`low`) / 58,3% (`max`) | Apache 2.0 | GGUF |
| Qwen 3.5 4B | 4B | no disponible | 50,0% | no disponible | no disponible |
| Gemma 4 (E4B) | no disponible | no disponible | 49,2% | no disponible | no disponible |
| Llama 3.2 3B | 3B | no disponible | 45,8% | no disponible | no disponible |
| Mistral 7B | 7B | no disponible | 48,3% | no disponible | no disponible |

Los datos de los modelos comparados provienen exclusivamente de la tabla del autor; los detalles de contexto, licencia y formato de las alternativas no figuran en la informacion disponible y deberian verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor del modelo, sobre 32 tareas propias y con protocolo definido por el propio desarrollador; no hay evaluacion independiente en la informacion disponible.
- No se documentan sesgos conocidos, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar riesgos de sesgo y toxicidad.
- Riesgo de alucinacion inherente a modelos de este tamano; el conocimiento "2025-2026" declarado no esta verificado y puede contener errores o datos desactualizados.
- El modo `none` degrada notablemente el rendimiento (35,8% overall frente a 56,7% en `low`), por lo que no es adecuado para tareas que requieran razonamiento.
- El contexto nativo de 256K exige memoria KV considerable; en GPU de consumo habra que limitar la ventana practica segun VRAM disponible.
- Aunque cubre ocho idiomas, no se aportan metricas por idioma; el rendimiento fuera del ingles puede ser inferior al reportado globalmente.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los terminos del repositorio por si el autor anade condiciones.
- Repositorio con solo 325 descargas y 2 likes en el momento de la consulta: ecosistema y validacion comunitaria muy limitados.
- El repositorio solo distribuye GGUF; no se ofrecen pesos safetensors en este repo, lo que limita el fine-tuning directo.

## Enlaces

- Hugging Face: https://huggingface.co/gatito-labs/gatita-z2-GGUF
- Gatito Labs: https://gatito.tech
- Gatita Ask: https://gatita.tech
- Gatita Search: https://search.gatita.tech
- Gatita News: https://news.gatita.tech
- Gatita API: https://gatita.tech/api
