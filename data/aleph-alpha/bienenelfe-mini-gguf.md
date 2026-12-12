# Aleph-Alpha/Bienenelfe-Mini-GGUF

## Resumen

Bienenelfe-Mini GGUF es la distribucion en formato GGUF del modelo Bienenelfe-Mini, desarrollado por Aleph-Alpha. Se trata de un modelo de generacion de texto de aproximadamente 11.900 millones de parametros (11.924.513.024 segun los pesos en safetensors del modelo base), orientado a conversacion y publicado bajo licencia Apache 2.0. El repositorio contiene unicamente las cuantizaciones GGUF del modelo base, pensadas para su ejecucion con llama.cpp, e incluye tecnicas de cuantizacion con imatrix.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de casi 12.000 millones de parametros en entornos locales con llama.cpp, ofreciendo distintos niveles de cuantizacion (Q6_K, Q4_K_M, IQ4_XS, IQ3_XXS) con degradaciones de calidad medidas respecto al modelo original. El modelo esta entrenado y evaluado en aleman e ingles, lo que lo hace especialmente interesante para aplicaciones en esos dos idiomas.

Es importante senalar que el autor indica explicitamente que este repositorio no esta pensado para integracion en sistemas de IA, uso en produccion ni ninguna otra forma de despliegue. La ficha se limita a describir lo que la informacion disponible permite afirmar; muchos datos tecnicos (arquitectura interna, contexto, datos de entrenamiento) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 11.924.513.024 (11,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q4_K_M, IQ4_XS, IQ3_XXS (con imatrix) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, atencion, posible mezcla de expertos, etc.), por lo que este dato debe considerarse no disponible. Lo que si se conoce es el tamano: 11.924.513.024 parametros totales segun los pesos en safetensors del modelo base, lo que situa al modelo en la categoria de aproximadamente 12.000 millones de parametros.

Tampoco se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio GGUF remite al repositorio del modelo base (Aleph-Alpha/Bienenelfe-Mini) para los detalles no incluidos. La unica innovacion tecnica documentada en este repositorio es el uso de cuantizacion asistida por imatrix, que permite generar cuantizaciones de baja precision con una degradacion de calidad medida y tabulada por el autor.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y su pipeline es text-generation.
- Soporte bilingue aleman-ingles, con evaluaciones separadas para ambos idiomas (Overall EN y Overall DE).
- Ejecucion local mediante llama.cpp, con parametros de muestreo recomendados por el autor (temp 1.0, top-p 0.99, top-k 128).
- No hay informacion disponible sobre tool calling, function calling, capacidades de agente, vision, audio, modo de razonamiento extendido ni otras capacidades especiales.
- No se documentan capacidades de codigo o matematicas de forma especifica.

## Casos de uso

- Prototipado local de asistentes conversacionales en aleman e ingles: gracias a las cuantizaciones GGUF, el modelo puede ejecutarse con llama.cpp en hardware de gama media, permitiendo iterar sobre prompts y flujos conversacionales sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye tablas de degradacion de calidad por cuantizacion, lo que facilita experimentar con el equilibrio entre memoria y calidad (por ejemplo, Q4_K_M con una perdida de 2,0 puntos en Overall frente al modelo completo).
- Investigacion sobre cuantizacion con imatrix: util como caso de estudio para analizar como afectan IQ3_XXS e IQ4_XS al rendimiento en dos idiomas distintos.
- Despliegue en entornos con recursos limitados: las variantes IQ3_XXS e IQ4_XS permiten ejecutar el modelo con menor huella de memoria, a costa de una degradacion notable en el caso de IQ3_XXS (hasta -14,1 puntos en Overall DE).
- Procesamiento de texto bilingue aleman-ingles en pipelines offline: el modelo puede integrarse en scripts locales de generacion de texto donde no se requiera conexion a servicios en la nube.
- Docencia y formacion: sirve para demostrar el flujo completo de cuantizacion GGUF y ejecucion con llama-server en un entorno controlado.

## Benchmarks y rendimiento

La model card proporciona una tabla de calidad por cuantizacion, expresada como variacion respecto al modelo Bienenelfe-Mini completo (no como puntuacion absoluta de benchmarks estandar como MMLU o HumanEval, que no se incluyen en la informacion disponible).

| Evaluacion | Bienenelfe-Mini | Q6_K | Q4_K_M | IQ4_XS | IQ3_XXS |
|---|---|---|---|---|---|
| Overall | 65,5 | +0,2 | -2,0 | -2,7 | -13,4 |
| Overall (EN) | 63,0 | -0,2 | -1,6 | -2,4 | -12,7 |
| Overall (DE) | 68,0 | +0,7 | -2,4 | -3,1 | -14,1 |

Los valores de las columnas de cuantizacion son diferencias respecto al modelo completo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 30,7 GB, lo que incluye todas las cuantizaciones. Para una sola cuantizacion, el requisito depende del nivel elegido (Q6_K sera la mas pesada y IQ3_XXS la mas ligera).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el uso de llama.cpp sugiere que puede ejecutarse en CPU y en GPU de consumo con las cuantizaciones mas bajas, pero no hay datos oficiales.
- Opciones de despliegue: llama.cpp (llama-server), con el comando documentado `llama-server --temp 1.0 --top-p 0.99 --top-k 128 -hf Aleph-Alpha/Bienenelfe-Mini-GGUF:Q4_K_M`. El tag "endpoints_compatible" sugiere compatibilidad con endpoints, aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables (parametros, contexto, rendimiento, licencia) que permitan establecer una comparativa fiable. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- El autor declara explicitamente que el repositorio no esta pensado para integracion en sistemas de IA, uso en produccion ni ninguna otra forma de despliegue.
- Solo se documentan los idiomas aleman e ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- La cuantizacion IQ3_XXS presenta una degradacion severa de calidad (hasta -14,1 puntos en Overall DE), por lo que no es recomendable cuando se requiere fidelidad al modelo original.
- No hay informacion sobre sesgos conocidos ni sobre tasas de alucinacion.
- No se dispone de informacion sobre la longitud de contexto, lo que impide garantizar conversaciones de contexto largo.
- Aunque la licencia es Apache 2.0, el aviso del autor sobre el uso no productivo debe tenerse en cuenta antes de cualquier despliegue.
- El numero de descargas es 0 y el repositorio es muy reciente (creado en diciembre de 2026), por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- llama.cpp (herramienta de ejecucion): no se proporciona enlace en la informacion disponible.
