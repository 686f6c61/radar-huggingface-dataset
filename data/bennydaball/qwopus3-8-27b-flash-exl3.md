# BennyDaBall/Qwopus3.8-27B-Flash-EXL3

## Resumen

Qwopus3.8-27B-Flash-EXL3 es una cuantizacion en formato EXL3 del modelo Jackrong/Qwopus3.8-27B-Flash, un modelo multimodal de 27.000 millones de parametros derivado a su vez de Qwen3.8-27B. La publica BennyDaBall, un autor independiente especializado en cuantizaciones EXL3 para ExLlamaV3 y TabbyAPI, y su proposito es hacer viable el despliegue del modelo original en GPUs de consumo sin renunciar a la torre de vision ni a la cabeza MTP de decodificacion especulativa.

La relevancia de esta publicacion esta en que conserva componentes que habitualmente se pierden en las cuantizaciones: el cabezal de borrador MTP (multi-token prediction) a 4 bits y la torre de vision en BF16, ademas del decoder a 3,50 bits por peso y el LM head a 6 bits. El resultado es un paquete de 15,4 GB en el repositorio que mantiene capacidades de imagen-texto, tool calling y generacion de codigo.

El modelo cubre cinco idiomas (ingles, chino, espanol, ruso y japones) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Esta pensado para servidores de inferencia ExLlamaV3 y TabbyAPI, no para llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza MTP para decodificacion especulativa (derivada de Qwen3.8-27B) |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: decoder 3,50 bpw, LM head 6 bpw, MTP 4 bpw, vision tower BF16 |
| Idiomas soportados | en, zh, es, ru, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3), con tokenizer, chat template y procesador multimodal incluidos |

## Arquitectura y entrenamiento

El modelo subyacente es Qwopus3.8-27B-Flash, construido por Jackrong sobre Qwen3.8-27B de Qwen. La model card de esta cuantizacion no detalla la arquitectura interna del modelo base mas alla de su caracter multimodal (torre de vision y pipeline image-text-to-text) y de la presencia de una cabeza MTP. La MTP permite decodificacion especulativa: un cabezal ligero predice varios tokens por paso y el modelo principal los verifica, lo que reduce la latencia de generacion.

La aportacion de esta ficha es exclusivamente la cuantizacion: un decoder a 3,50 bits por peso, LM head a 6 bpw, MTP a 4 bpw y torre de vision en BF16 sin cuantizar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion de codigo (tag code-generation).
- Tool calling y function calling (tag tool-use).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, torre de vision en BF16).
- Decodificacion especulativa mediante cabeza MTP, con aceleracion de inferencia.
- Capacidades multilingues en ingles, chino, espanol, ruso y japones.
- Integracion con servidores TabbyAPI y ExLlamaV3.
- No se documentan en la informacion disponible modos de razonamiento extendido, audio ni otras capacidades especiales.

## Casos de uso

- Asistente conversacional multilingue: el modelo cubre cinco idiomas y puede atender conversaciones multi-turno en espanol, ingles, chino, ruso y japones desde un unico despliegue.
- Analisis de imagenes en soporte tecnico: gracias a la torre de vision en BF16, puede recibir capturas de pantalla o fotografias y responder preguntas sobre su contenido sin perdida de precision visual por cuantizacion.
- Generacion de codigo en flujos de desarrollo: la cuantizacion a 3,50 bpw reduce los requisitos de VRAM, lo que permite ejecutar el modelo en una sola GPU de consumo para autocompletado y generacion de funciones.
- Agentes con tool calling: el modelo puede invocar funciones externas en pipelines de automatizacion, integrado en TabbyAPI como backend compatible con la API de OpenAI.
- Despliegue en estaciones de trabajo con GPU unica: el paquete de 15,4 GB cabe en GPUs de 24 GB, lo que habilita prototipado local de aplicaciones multimodales sin infraestructura de centro de datos.
- Servicio de inferencia de baja latencia: la cabeza MTP a 4 bpw mantiene la decodificacion especulativa activa, lo que resulta adecuado para aplicaciones interactivas donde la latencia por token es critica.
- Documentacion tecnica con imagenes: extraccion y descripcion de contenido de diagramas, graficos o esquemas en informes, combinando vision y generacion de texto en un solo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 15,4 GB en la variante 3.50bpw; se necesita margen adicional para el contexto KV y el procesador multimodal, por lo que se recomienda al menos 20-24 GB de VRAM.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, A6000, L40S o superiores.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 3090 o la RTX 4090 con cuantizacion 3.50bpw.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI son los entornos soportados oficialmente. No se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa via MTP deberia reducirlos frente a una decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwopus3.8-27B-Flash-EXL3 (esta ficha) | 27B | no disponible | Si (vision BF16) | Apache 2.0 | EXL3 |
| Jackrong/Qwopus3.8-27B-Flash | 27B | no disponible | Si | Apache 2.0 | safetensors (BF16) |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | safetensors |

La comparativa se limita al linaje directo del modelo, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion a 3,50 bpw introduce perdida de precision frente al modelo original en BF16; puede degradar tareas de razonamiento complejo o generacion de codigo exigente.
- El modelo base no documenta sesgos conocidos ni evaluaciones de seguridad en la informacion disponible; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos de evaluacion que lo cuantifiquen.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo base ni sobre su procedencia de datos de entrenamiento.
- Solo es compatible con ExLlamaV3 y TabbyAPI; no funciona en llama.cpp, Ollama o vLLM sin conversion adicional.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas.
- El repositorio tiene un unico branch de pesos (3.50bpw) en el momento de la consulta; no hay alternativas de mayor o menor precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BennyDaBall/Qwopus3.8-27B-Flash-EXL3
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash
- Modelo Qwen original: https://huggingface.co/Qwen
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Perfil del autor en X: https://x.com/BennyDaBall_OG
- Apoyo al autor: https://ko-fi.com/bennydaball
