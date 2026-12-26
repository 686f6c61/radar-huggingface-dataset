# LCSE/LowCodeLLM-Beta-1

## Resumen

LowCodeLLM Beta 1 es un modelo de lenguaje especializado en desarrollo Mendix y generacion de MDL (Mendix Definition Language), distribuido en formato GGUF para ejecucion local con Ollama o llama.cpp. Lo desarrolla LCSE y esta construido sobre Qwen4-35B-A3B (licencia Apache-2.0), un modelo MoE del que se han podado 96 de los 256 expertos por capa, reteniendo 160, y al que se ha fusionado un adaptador LoRA entrenado con datos de Mendix/MDL.

El problema que resuelve es la generacion de scripts MDL validos y la actuacion como cerebro de agentes que usan herramientas de Mendix (`mxcli`, `mx check`) sin enviar proyectos ni prompts a la nube. Segun la model card, en pruebas con la toolchain real (Mendix 11.17.0) el build de 24 GB resolvio 33/48 tareas Mendix con finalizacion limpia en 48/48 ejecuciones, consumio un 49% menos de tokens y fue 1,85 veces mas rapido que el base podado; en tareas dificiles resolvio 17/24 frente a 13/24 del base, y sin hoja de referencia genero MDL valido en 22/37 tareas one-shot frente a 10/37 del base.

Los pesos completos en metadatos del Hub suman 43.987.044.224 parametros; el repositorio ocupa 41,7 GB y se ofrecen dos cuantizaciones del mismo modelo (Q4_K_XL y IQ4_XS) orientadas a GPU de 24 GB y 16 GB respectivamente. Es una version beta, no apta para produccion sin revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de Qwen4-35B-A3B con 160 de 256 expertos por capa |
| Parametros totales | 43.987.044.224 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 65.536 tokens por defecto; IQ4_XS verificado hasta 98.304 (96k) con llama.cpp; en Strata se probo hasta 131.072 |
| Tipos de cuantizacion | GGUF: UD-Q4_K_XL-k160e (variante 24 GB) e IQ4_XS-k160e (variante 16 GB) |
| Idiomas soportados | en, pl |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), en dos shards por variante; perfil binario adicional `expert-profile-40x256.bin` para Strata |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B (Apache-2.0), una arquitectura MoE, y aplica una poda de expertos que reduce de 256 a 160 expertos por capa. Sobre esa base se fusiona un adaptador LoRA entrenado con material de Mendix/MDL, de modo que el resultado es un unico modelo con conocimiento especifico del dominio. La distribucion GGUF usa hashing imatrix (sufijo `-k160e`) compatible con llama.cpp build b13034 o superior.

El shard `-00002-of-00002` contiene embeddings de token por capa (PLE/engram) y, con los flags recomendados (`-ot per_layer_token_embd=CPU`), se descarga a memoria de host en lugar de VRAM. El despliegue recomendado usa contexto de 65.536 tokens, cache KV cuantizada a q8_0, flash attention y un presupuesto de razonamiento de 2048 tokens; Ollama incrusta decodificacion especulativa MTP (`draft_num_predict 1`). No se detalla en la informacion disponible el numero de tokens de entrenamiento del LoRA, la composicion del dataset ni si hubo RLHF o DPO sobre esta variante.

## Capacidades

- Generacion de scripts MDL (Mendix Definition Language) y comprension de conceptos Mendix.
- Iteracion y validacion de proyectos Mendix 11.17.0 junto a herramientas `mx check` y `mxcli`.
- Capacidad de actuacion como modelo de un agente que hace llamadas a herramientas (tool calling / function calling).
- Razonamiento multi-paso con modo thinking, controlable mediante `--think=false` o presupuesto de razonamiento (`--reasoning-budget`).
- Generacion de texto conversacional y one-shot.
- Capacidad multilingue limitada a ingles y polaco.
- Longitud de contexto amplia: 65.536 tokens por defecto y hasta ~131k en runtime Strata.

## Casos de uso

- Asistente de desarrollo Mendix local: el modelo genera o corrige scripts MDL dentro del IDE o de un agente que ejecuta `mx check` tras cada cambio, manteniendo el codigo del cliente en maquina local (no hay envio a la nube).
- Migracion y refactorizacion de modulos Mendix: con 65k de contexto puede cargar varios archivos del proyecto en una sola pasada y proponer cambios estructurales que despues se validan con `mx check` y con diffs manuales.
- Automatizacion en CI/CD de proyectos Mendix: integrado como servidor OpenAI-compatible de llama-server, puede generar y comprobar parches en un pipeline controlado, dado que la iteracion con herramientas externas queda fuera del paquete.
- Generacion de scripts MDL one-shot en tareas repetitivas: la model card reporta 22/37 resultados validos sin hoja de referencia, lo que permite plantillas de generacion de entidades, paginas o microflujos.
- Agentes de codificacion con tool calling: llama-server expone API compatible con OpenAI y soporta llamadas a funciones, de modo que encaja como backend en frameworks de agentes existentes.
- Ejecucion local en portatiles o estaciones de trabajo con GPU de 16 GB: la variante IQ4_XS funciona con 65.536 tokens en una tarjeta de 16 GB (verificado con una RTX 5060 Ti en Strata y con llama.cpp en b13356 a 96k).
- Analisis de codigo Mendix en entornos con restricciones de privacidad: al no requerir servicios externos, permite procesar modulos comerciales que no pueden salir de la red interna.

## Benchmarks y rendimiento

Resultados aportados por la model card en tareas Mendix (no son benchmarks estandar como MMLU o HumanEval):

| Tarea | LowCodeLLM Beta 1 (24 GB) | Qwen4-35B-A3B podado (base) |
|---|---|---|
| Tareas Mendix resueltas (suite de 48) | 33/48 | no disponible |
| Ejecuciones con finalizacion limpia | 48/48 | no disponible |
| Tareas dificiles resueltas | 17/24 | 13/24 |
| MDL valido one-shot sin hoja de referencia | 22/37 | 10/37 |
| Tokens consumidos | -49% frente al base | referencia |
| Velocidad | 1,85x frente al base | referencia |

La model card indica tambien que el 16 GB IQ4_XS ofrece resultados ligeramente distintos a la variante de 24 GB, pero no publica tabla comparativa detallada entre ambas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: variante Q4_K_XL para GPU de 24 GB (descarga combinada 27,98 GB); variante IQ4_XS para GPU de 16 GB (descarga combinada 25,26 GB).
- Memoria de host: los embeddings por capa (PLE/engram) del segundo shard residen en CPU con `-ot per_layer_token_embd=CPU`; hay que prever RAM adicional para el SO y el runtime.
- GPU verificadas en la documentacion: RTX 5060 Ti 16 GB (con Strata, Ubuntu 24.04, 16 GB de RAM); no se enumeran otras GPU probadas.
- Contexto: 65.536 tokens en el arranque recomendado; en la variante de 16 GB se verifico 98.304 con llama.cpp b13356 y hasta 131.072 en Strata (bajo un perfil concreto).
- Despliegue: Ollama (`llama run lcse/lowcodellm:beta-1-iq4-xs` o `beta-1-q4-k-xl`), llama.cpp b13034+ (`llama-server` con API compatible con OpenAI), Strata 0.2.38 / engine 0.1.89 (experimental, solo variante 16 GB).
- Latencia y throughput: la model card reporta un 1,85x de mejora frente al modelo base podado en la suite de pruebas, sin publicar numeros absolutos de tokens por segundo ni latencias concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LowCodeLLM Beta 1 | 43.987.044.224 (MoE, 160/256 expertos) | 65.536 por defecto; hasta ~131k en Strata | Mendix / MDL, agentes con tool calling | apache-2.0 | Hugging Face (GGUF) y Ollama |
| Qwen4-35B-A3B | 35B A3B (MoE) | no disponible | proposito general | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B podado (base de pruebas) | 160 de 256 expertos | no disponible | proposito general | apache-2.0 | no disponible como release |

El unico comparable directo con datos es el modelo base y su version podada, ambos citados en la model card. No se dispone de informacion sobre otros modelos especializados en Mendix para triangulacion.

## Limitaciones y advertencias

- Es una version beta, no software de produccion: la documentacion avisa de que puede declarar exito con un problema aun abierto, detenerse antes de comprobar un detalle, cometer errores de logica de negocio o modificar elementos no deseados.
- Riesgo de alucinacion en la generacion de MDL: sin hoja de referencia solo 22 de 37 tareas produjeron MDL valido, de modo que se recomienda proporcionar ejemplos de contexto.
- Riesgo de alucinacion en afirmaciones sobre el proyecto: ejecutar siempre `mx check` y pruebas de comportamiento antes de aplicar cambios y revisar los diffs.
- Cobertura de idiomas limitada a ingles y polaco; no se garantiza castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card se limita a avisos tecnicos y no ofrece garantias de correccion.
- El entorno de herramientas no viene incluido: el release solo ofrece inferencia; la inspeccion, edicion y validacion del proyecto Mendix requieren herramientas externas (`mxcli`, `mx check`).
- Limitaciones de runtime: perfil de Strata experimental, sin soporte verificado aun en Windows, ni con MTP, ni con la variante de 24 GB, ni en sesiones largas de agente; la primera carga descarga ~0,6 GB y genera ~14 GB de ficheros preparados.
- Posibles sesgos derivados de los datos de entrenamiento del LoRA y del modelo base; no se documenta ningun analisis de sesgos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LCSE/LowCodeLLM-Beta-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de Ollama: https://ollama.com/lcse/lowcodellm
- Descarga de Ollama: https://ollama.com/download
- Runtime Strata: https://github.com/Niko1221/Strata
