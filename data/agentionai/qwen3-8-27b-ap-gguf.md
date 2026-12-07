# agentionai/Qwen3.8-27B-AP-GGUF

## Resumen

Qwen3.8-27B-AP-GGUF es un paquete de cuantizaciones GGUF del modelo Qwen3.8-27B de Qwen, publicado por agentionai bajo licencia Apache 2.0. No se trata de un modelo nuevo, sino de una redistribucion optimizada del modelo base con cuantizaciones propias (denominadas "AP", Agention Precision) construidas con un encoder personalizado que asigna bits de forma no uniforme y aplica correccion de errores de baja perdida. El objetivo declarado es reducir la divergencia respecto al modelo BF16 original en comparacion con otras cuantizaciones publicas del mismo tamano.

El modelo base es multimodal (pipeline image-text-to-text), con 27.320.697.856 parametros totales, y el paquete incluye tanto el proyector de vision (mmproj-BF16.gguf) como una cabeza de borrador MTP (multi-token prediction) para decodificacion especulativa. Se distribuyen ocho tamanos de cuantizacion entre 8,95 GiB y 16,35 GiB, pensados para tarjetas de 12, 16 y 24 GB de VRAM.

Su relevancia practica es que funciona con llama.cpp estandar, LM Studio y Ollama sin forks ni flags especiales, lo que permite desplegar un modelo de 27B con vision y contexto de 32k en hardware de consumo. El repositorio acumula 940.839 descargas y 103 likes, lo que indica una adopcion amplia dentro de la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen/Qwen3.8-27B); atencion completa solo en una cuarta parte de las capas |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en la model card; ~1 GiB de KV en q8_0) |
| Tipos de cuantizacion | AP-Q4_K_XL, AP-Q4_K_M, AP-IQ4_XS, AP-Q3_K_XL, AP-IQ3_S, AP-IQ3_XS, AP-IQ3_XXS, AP-IQ2_S, mas mmproj-BF16 para vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repo | 195,7 GB |
| Tamano de los ficheros | 8,95 GiB (IQ2_S) a 16,35 GiB (Q4_K_XL); proyector de vision 0,87 GiB |
| Pipeline | image-text-to-text |
| Creado / actualizado | 2026-09-22 / 2026-12-06 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer multimodal de Qwen que procesa texto e imagenes. La model card de la cuantizacion indica que solo una cuarta parte de las capas emplea atencion completa, lo que reduce el coste de la cache KV: a 32k de contexto el KV en q8_0 ocupa aproximadamente 1 GiB. El paquete incluye una cabeza MTP (multi-token prediction) que actua como borrador para decodificacion especulativa, y el proyector de vision se distribuye en BF16 sin cuantizar.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF o DPO) en la informacion proporcionada. La innovacion tecnica del paquete es el proceso de cuantizacion: agentionai emplea un encoder propio que genera asignaciones de bits no uniformes con correccion de errores de baja perdida, y afirma que en texto retenido y web sus ficheros quedan mas cerca de la distribucion next-token del BF16 que las cuantizaciones publicas lideres del mismo tamano. Segun sus mediciones, AP-IQ3_S es un 20 % mas cercano a BF16 en texto retenido y un 24 % mas cercano en el 1 % de tokens mas dificiles frente al fichero de Unsloth del mismo tamano.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activado por defecto; se puede desactivar por peticion con `"chat_template_kwargs": {"enable_thinking": false}`.
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj-BF16.
- Generacion de codigo; la model card reporta pruebas de escritura de paginas web funcionales a la primera en 4 de 5 ejecuciones con AP-IQ2_S.
- Uso como agente de codificacion en terminal a traves de Marshall (planner, coder y reviewer), con aprobacion de acciones por defecto.
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Compatibilidad con el ecosistema llama.cpp, LM Studio y Ollama sin modificaciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso

- Asistencia de codificacion en local: con AP-IQ4_XS (13,27 GiB) cabe en una GPU de 16 GB y permite autocompletado, refactorizacion y explicacion de codigo sin enviar el codigo a un servicio externo, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Agente de terminal con Marshall: el modelo se integra en el agente open source de agentionai con roles de planificador, programador y revisor, y cada accion requiere aprobacion, lo que lo hace util para automatizar tareas de repositorio con supervision humana.
- Procesamiento de documentos con imagenes: gracias al proyector de vision en BF16 y a los 32k de contexto, se pueden pasar capturas, diagramas o paginas escaneadas junto con instrucciones de extraccion o resumen.
- Despliegue en estaciones de trabajo de 12 GB: AP-IQ2_S (8,95 GiB) o AP-IQ3_XS (10,70 GiB) permiten ejecutar un 27B con contexto de 8 a 16k en tarjetas de 12 GB, habilitando prototipado y demos locales.
- Razonamiento con trazas largas: el modo thinking por defecto y la recomendacion de mantener la cache KV en q8_0 o f16 lo hacen apto para tareas de analisis paso a paso, con la advertencia de no usar cache de valores a 4 bits.
- Servicio de inferencia con llama-server: el comando documentado (`llama-server -hf ... --jinja -ngl 999 -fa on -c 32768 -ctk q8_0 -ctv q8_0`) permite levantar un endpoint compatible con clientes OpenAI para integrarlo en aplicaciones existentes.
- Evaluacion comparativa de cuantizaciones: los ocho niveles de tamano permiten ajustar el compromiso entre VRAM y fidelidad al BF16 segun el hardware disponible, con datos de divergencia publicados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion frente al BF16:

| Metrica | Resultado declarado |
|---|---|
| AP-IQ3_S vs cuantizacion lider del mismo tamano, texto tecnico no visto | 17-20 % mas cercano a BF16 |
| AP-IQ3_S vs cuantizacion lider, texto web | 5 % mas cercano |
| AP-IQ3_S vs cuantizacion lider, 1 % de tokens mas dificiles | 24 % mas cercano |
| AP-IQ3_XS (10,70 GiB) vs ISTA IQ3_S (11,29 GiB) | Nivel similar con 0,6 GiB menos |
| AP-IQ3_XS vs AtomicChat (10,38 GiB) | 49 % mas cercano |
| AP-IQ3_XXS vs mejor cuantizacion de ~10 GiB | 26 % mas cercano en texto tecnico, 18 % en web y wikitext-2 |
| AP-IQ2_S vs mejor cuantizacion del mismo tamano | 22 % mas cercano en texto tecnico, 14 % en web, 18 % en wikitext-2 |
| AP-Q4_K_M vs cuantizacion lider, texto tecnico no visto | 5 % mas cercano; 9 % en el 1 % de tokens mas dificiles |
| Prueba de codificacion (pagina web funcional a la primera) | AP-IQ2_S: 4 de 5; fichero ISTA del mismo tamano: 2 de 5 |

## Requisitos de hardware

- VRAM estimada (pesos + KV q8_0 + buffers de llama.cpp): de ~10,9 GiB para AP-IQ2_S a ~18 GiB para AP-Q4_K_XL a 32k de contexto.
- GPU de 24 GB (RTX 3090, RTX 4090, A10G): AP-Q4_K_XL (16,35 GiB) o AP-Q4_K_M (15,33 GiB) con contexto completo de 32k.
- GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, A4000): AP-IQ4_XS (13,27 GiB, ~15 GiB con KV) como opcion por defecto; AP-Q3_K_XL (12,24 GiB) si se necesita contexto mas largo.
- GPU de 12 GB (RTX 3060 12 GB, RTX 4070): AP-IQ3_XS (10,70 GiB) o AP-IQ2_S (8,95 GiB) con contexto de 8 a 16k.
- Vision: anade ~0,9 GiB de VRAM en cualquier nivel.
- Despliegue: llama.cpp estandar (llama-server), LM Studio, Ollama (`ollama run hf.co/agentionai/Qwen3.8-27B-AP-GGUF:IQ4_XS`). No requiere forks ni flags adicionales.
- Cache KV: mantener en q8_0 o f16; una cache de valores a 4 bits provoca degeneracion en repeticiones con trazas de razonamiento largas en esta familia de modelos.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card afirma que la velocidad en tokens por segundo es identica a la de otras cuantizaciones del mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| agentionai/Qwen3.8-27B-AP-GGUF | 27,32B | 32k | GGUF | Apache 2.0 | Cuantizacion optimizada con vision y MTP incluidos |
| Qwen/Qwen3.8-27B (BF16) | 27,32B | no disponible | safetensors | Apache 2.0 | Modelo base de referencia; requiere ~54 GB en BF16, no cabe en GPU de consumo |
| Cuantizaciones publicas de Qwen3.8-27B (Unsloth, ISTA, AtomicChat) | 27,32B | 32k | GGUF | Apache 2.0 | Mismo tamano de fichero; segun el autor, entre un 5 % y un 49 % mas lejos del BF16 en las metricas medidas |
| agentionai/Signal-3.8-27B-GGUF | no disponible | no disponible | GGUF | no disponible | Otro paquete del mismo autor, enlazado desde la model card |

## Limitaciones y advertencias

- Las metricas de fidelidad frente al BF16 las publica el propio autor de la cuantizacion; no hay una evaluacion independiente en la informacion disponible.
- No hay resultados de benchmarks de capacidad (razonamiento, codigo, matematicas) para el modelo base en la informacion proporcionada, por lo que el rendimiento real en tareas no esta cuantificado aqui.
- Riesgo de alucinacion inherente a los modelos generativos; no se documenta ninguna mitigacion especifica.
- El modo thinking esta activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explicitamente por peticion.
- Una cache KV de 4 bits degrada las trazas de razonamiento largas hacia repeticiones; es una restriccion documentada de esta familia de modelos.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Soporte de tool calling no confirmado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B por si hubiera terminos adicionales.
- El repositorio ocupa 195,7 GB; descargar solo el fichero de cuantizacion necesario en lugar del repo completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen3.8-27B-AP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Resultados completos (Fieldwork Ledger): https://share.fieldworkledger.com/tTkQDHijE_Anj0yv79bsIw
- Web de agentionai: https://www.agention.ai/
- Agente de codificacion Marshall: https://marshall.agention.ai
- Paquete Signal 27B del mismo autor: https://huggingface.co/agentionai/Signal-3.8-27B-GGUF
