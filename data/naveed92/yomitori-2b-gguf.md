# naveed92/yomitori-2b-GGUF

## Resumen

Yomitori-2B es un modelo de extraccion de informacion desarrollado por el usuario naveed92 (Hugging Face) y orientado a la conversion de paginas web japonesas limpias y un JSON Schema en salida JSON estructurada. Esta ficha corresponde a la version cuantizada en formato GGUF para llama.cpp, derivada del modelo base `naveed92/yomitori-2b`.

El modelo resuelve un problema muy concreto: extraer datos estructurados (JSON, HTML) de contenido web en japones de forma fiable siguiendo un esquema definido por el usuario. Su nombre (yomitori, "lectura" en japones) y sus etiquetas confirman un enfoque de information extraction y structured output.

Con 1.881.825.088 parametros (aproximadamente 2B), el modelo esta disenado para ejecutarse en entornos con recursos moderados mediante llama.cpp. Su relevancia actual radica en la combinacion de licencia Apache 2.0 permisiva, soporte nativo de japones y cuantizaciones listas para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; no detallada en la informacion disponible |
| Parametros totales | 1.881.825.088 (aproximadamente 2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Ficheros disponibles:

| Fichero | Tamano | SHA-256 |
|---|---:|---|
| `yomitori-2b-f16.gguf` | 3.78 GB | `80955144530b0f102a0effd85baec2e9dfcbc151213beeeeae9099656d25f171` |
| `yomitori-2b-Q8_0.gguf` | 2.01 GB | `c8ddc2fbbaca138e17216056d87c8dc4b4b15946fbc72bdad05afdf1c36539a1` |
| `yomitori-2b-Q4_K_M.gguf` | 1.29 GB | `391656c5835860fd43fb624ea31e709a55a856f87d9f92283975b514bed8029d` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de transformer, capas, atencion o innovaciones tecnicas). Los metadatos del Hub indican un modelo base `naveed92/yomitori-2b` con aproximadamente 1.881.825.088 parametros, del que esta ficha es una conversion cuantizada a GGUF.

La model card indica que el modelo fue entrenado con un prompt especifico publicado en la pagina del modelo base, junto con los resultados por fichero y las limitaciones. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni procesos de reinforcement learning. Las cuantizaciones GGUF se generaron con llama.cpp v1.2.0 (commit `7b923e60af99239b876f33c192b736623ab573cf`), y se advierte de que versiones anteriores de llama.cpp podrian no reconocer la arquitectura.

## Capacidades

- Extraccion de informacion estructurada: convierte una pagina web japonesa limpia junto con un JSON Schema en una salida JSON valida conforme al esquema.
- Generacion de salida estructurada en JSON y HTML.
- Procesamiento de texto en japones como idioma principal.
- Soporte conversacional mediante el chat template incluido en los ficheros GGUF (el modelo se distribuye con `endpoints_compatible` y tag `conversational`).
- Recomendacion de decodificacion determinista (temperatura 0) para extraccion fiable.
- El chat template incluido no permite activar el modo de razonamiento (thinking); las etiquetas think pueden mencionarse en la documentacion del modelo base, pero no son conmutables en estos ficheros.
- No se documentan capacidades de tool calling, funciones de agente, vision, audio ni matematicas avanzadas.

## Casos de uso

- Extraccion de fichas de producto desde e-commerce japones: se pasa el HTML limpio de una ficha de producto junto con un JSON Schema (nombre, precio, stock, variantes) y el modelo devuelve un JSON conforme al esquema, apto para ingesta directa en bases de datos.
- Scraping estructurado de noticias y articulos japoneses: dado un cuerpo de articulo limpio y un esquema (titular, fecha, autor, secciones), el modelo normaliza la informacion en campos tipados, evitando parsers basados en expresiones regulares.
- Enriquecimiento de datos en pipelines ETL: integrado en un pipeline de procesamiento batch, el modelo extrae entidades (empresas, direcciones, telefonos) de paginas corporativas japonesas y las convierte a registros JSON para CRM.
- Indexacion de conocimiento: extraccion de metadatos estructurados (categorias, etiquetas, referencias) de paginas internas en japones para alimentar un indice de busqueda documental.
- Automatizacion de back-office: conversion de formularios o anuncios inmobiliarios japoneses en JSON con campos como direccion, superficie, precio y condiciones, usando temperatura 0 para garantizar reproducibilidad.
- Data entry asistido desde HTML erratico: el modelo acepta HTML limpio y un esquema, reduciendo la necesidad de reglas de extraccion especificas por sitio y simplificando el mantenimiento de scrapers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card del modelo base menciona que incluye los resultados por fichero, pero no se han proporcionado en la informacion disponible los valores concretos de dichos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.3 a 1.5 GB para `Q4_K_M`, alrededor de 2.1 a 2.3 GB para `Q8_0` y aproximadamente 3.9 a 4.1 GB para `F16` (incluyendo overhead de contexto moderado).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para las cuantizaciones Q8_0 y Q4_K_M; `F16` requiere alrededor de 4 GB o mas. No se requieren A100/H100; el modelo cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB de VRAM o mas, y tambien en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server` (ejemplo oficial `llama-server -m yomitori-2b-Q4_K_M.gguf -c 8192`), y, por compatibilidad GGUF, herramientas derivadas de llama.cpp si soportan la arquitectura; es necesario llama.cpp v1.2.0 o superior.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La decodificacion a temperatura 0 sugiere inferencia determinista; el contexto de ejemplo es de 8192 tokens.
- Advertencia: enviar los mensajes system y user tal y como se describen en la pagina del modelo base al endpoint de chat; versiones anteriores de llama.cpp podrian fallar al no reconocer la arquitectura.

## Comparativa con modelos similares

No es posible ofrecer numeros de rendimiento comparativos porque no se han publicado benchmarks en la informacion disponible. Se incluye una comparativa estructural aproximada:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Yomitori-2B GGUF (este) | aprox. 1.88B | No disponible (ejemplo con -c 8192) | Japones | Apache 2.0 | GGUF |
| Modelo base Yomitori-2B | aprox. 1.88B | No disponible | Japones | Apache 2.0 | No disponible (original) |
| Otros modelos de extraccion japonesa | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa funcional o de calidad frente a modelos equivalentes no puede establecerse sin datos de benchmarks.

## Limitaciones y advertencias

- Modelo especializado en japones; no documenta capacidades multilingues ni otras lenguas.
- Uso previsto para extraccion JSON/HTML a partir de paginas web limpias, no como modelo generalista de conversacion; su calidad en otras tareas no esta evaluada.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia publica de su rendimiento frente a alternativas.
- Riesgo de alucinacion no cuantificado; la recomendacion de temperatura 0 y de respetar el prompt oficial del modelo base reduce la variabilidad, pero no garantiza esquemas validos en todos los casos.
- El chat template incluido no permite activar el modo de razonamiento (etiquetas think); no se debe esperar soporte de thinking en estos ficheros.
- Posible incompatibilidad con versiones antiguas de llama.cpp anteriores a v1.2.0.
- Licencia Apache 2.0 permite uso comercial y modificaciones, siempre con atribucion y aviso de cambios; no se han identificado restricciones adicionales en la informacion disponible.
- El numero de descargas y likes es 0 en la fecha de creacion del registro, y el repositorio es reciente (creado el 2026-12-27), por lo que no existen senales de adopcion de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/naveed92/yomitori-2b-GGUF
- Modelo base: https://huggingface.co/naveed92/yomitori-2b
- README en japones: `README_ja.md` (referenciado en la model card del repositorio)
- Otros enlaces (paper, blog, demo): no disponibles.
