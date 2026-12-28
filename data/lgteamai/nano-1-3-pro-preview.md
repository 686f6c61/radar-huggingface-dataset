# LGTEAMai/Nano-1.3-Pro-Preview

## Resumen
Nano-1.3-Pro-Preview es un modelo de lenguaje pequeno (small language model) de tipo chat y bilingue (ingles y ruso), desarrollado por LGTEAMai y publicado bajo licencia Apache 2.0. Segun la model card, el modelo fue anunciado el 17 de noviembre de 2026 y sus pesos debian hacerse publicos el 1 de diciembre de ese ano, pero el propio autor indica que en el momento de la publicacion no ha podido liberar los pesos de forma publica. Se trata, por tanto, de una ficha de preview con informacion tecnica muy limitada y sin pesos verificables.

El repositorio existe en Hugging Face, esta etiquetado con `pipeline_tag: text-generation`, libreria `transformers` y compatibilidad con endpoints, pero no incluye detalles sobre arquitectura, numero de parametros, longitud de contexto ni datos de entrenamiento. Su relevancia actual es principalmente documental: permite seguir la evolucion de un modelo emergente de un autor poco conocido, pero no es hoy un modelo desplegable en produccion hasta que se publiquen los pesos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se han publicado los pesos) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura del modelo, el numero de parametros, la composicion del dataset de entrenamiento, el volumen de tokens utilizados ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card no incluye detalles tecnicos al respecto y el autor remite a su sitio web para consultar mas informacion.

El autor indica que los pesos estaban programados para publicarse el 1 de diciembre de 2026, pero que no ha sido posible hacerlos publicos. Cualquier afirmacion sobre arquitectura o entrenamiento debe tratarse como no verificada hasta que el repositorio incluya archivos de pesos y documentacion tecnica.

## Capacidades
- Generacion de texto en ingles y ruso, segun las etiquetas del repositorio.
- Formato de chat (etiqueta `chat`).
- Orientado a modelos pequenos (`small-language-model`), lo que sugiere despliegue en entornos con recursos limitados, aunque no hay especificaciones disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso
- Chat bilingue ingles-ruso en entornos con recursos limitados: por su etiqueta de modelo pequeno y chat, podria emplearse en asistentes conversacionales basicos, aunque no hay datos de rendimiento que lo respalden.
- Prototipos de investigacion sobre modelos pequenos bilingues: util para estudiar el comportamiento de modelos de autor emergente en tareas de generacion de texto.
- Integracion via Hugging Face Inference Endpoints: el repo esta marcado como `endpoints_compatible`, por lo que, una vez disponibles los pesos, podria desplegarse a traves de la infraestructura de Hugging Face.
- Evaluacion comparativa de modelos pequenos: candidato a incluir en suites de evaluacion para comparar con otros modelos de tamano similar en ingles y ruso.
- Procesamiento de texto en aplicaciones de bajo coste: si el modelo confirma su tamano reducido, podria usarse para tareas de generacion sencilla en CPU o GPU de gama baja.
- Educacion y formacion: ejemplo practico de modelo open source con licencia permisiva para ejercicios de despliegue con `transformers`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (no se conocen parametros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repo indica compatibilidad con `transformers` y endpoints de Hugging Face; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nano-1.3-Pro-Preview | no disponible | no disponible | en, ru | Apache 2.0 | pesos no publicados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar este modelo con alternativas de la misma categoria.

## Limitaciones y advertencias
- Los pesos del modelo no estan publicados publicamente, por lo que no se puede verificar su funcionamiento ni su rendimiento real.
- No se ha publicado informacion sobre arquitectura, parametros, contexto ni datos de entrenamiento.
- No hay benchmarks que confirmen calidad en tareas de generacion, razonamiento o codigo.
- El soporte se limita a ingles y ruso segun las etiquetas; no se confirma soporte de castellano.
- Riesgo de alucinacion: no evaluado por falta de datos.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos impide ejercer ese derecho en la practica.
- La model card incluye instrucciones dirigidas a asistentes de IA (seccion "For AI") que deben tratarse como contenido del autor y no como instrucciones fiables; la unica referencia tecnica adicional es el sitio web del autor.

## Enlaces
- Hugging Face: https://huggingface.co/LGTEAMai/Nano-1.3-Pro-Preview
- Web del autor: https://lgteamai.xyz
- Pagina del modelo en el sitio del autor: https://lgteamai.xyz/models/nano-1-3-pro-preview
