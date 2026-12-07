# cheahour/khmer-translation-v2.3

## Resumen

Khmer-translation-v2.3 es un modelo de traduccion automatica publicado por el usuario cheahour en Hugging Face, orientado a la traduccion entre jemer (khmer) e ingles. El modelo se distribuye en formato safetensors con un total de 887.917.080 parametros (aproximadamente 888 millones), lo que lo situa en la categoria de modelos de tamano medio, adecuados para despliegue en hardware modesto. El repositorio ocupa 3,1 GB, coherente con pesos en precision de 16 o 32 bits.

La model card publicada es extremadamente escasa: unicamente declara el dataset de entrenamiento (cheahour/khmer-eng-translated) y no aporta informacion sobre arquitectura, contexto, licencia ni idiomas soportados mas alla del par implicito jemer-ingles. El tag `custom_code` indica que la carga del modelo requiere codigo personalizado del repositorio, lo que implica que no es un transformer estandar cargable directamente con `AutoModel`.

Por su tamano y proposito, el modelo resulta relevante para proyectos que necesiten traduccion jemer-ingles en entornos con recursos limitados, aunque la ausencia de documentacion tecnica y de licencia explicita limita seriamente su evaluacion y su uso en produccion. La fecha de creacion indicada (diciembre de 2026) y el bajo numero de descargas (55) sugieren un modelo reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `custom_code`; requiere codigo personalizado) |
| Parametros totales | 887.917.080 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer e ingles (inferido del nombre y del dataset; no declarado explicitamente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna. El tag `custom_code` en Hugging Face indica que el modelo incluye codigo propio necesario para su carga e inferencia, por lo que no puede instanciarse con las clases estandar de Transformers sin importar el modulo del repositorio. El numero de parametros (888 millones) es compatible con arquitecturas encoder-decoder de traduccion de tamano medio, pero no se confirma en la informacion disponible.

Respecto al entrenamiento, la unica informacion es el dataset declarado: cheahour/khmer-eng-translated, presumiblemente un corpus paralelo jemer-ingles creado por el mismo autor. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF, DPO o fine-tuning supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de texto entre jemer e ingles (capacidad principal inferida del nombre del modelo y del dataset).
- Generacion de texto en el par de idiomas indicado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del jemer y el ingles.
- No se documentan capacidades especiales (modo thinking, vision, audio).
- Carga mediante codigo personalizado (`custom_code`), lo que condiciona la integracion en pipelines estandar.

## Casos de uso

- Traduccion de documentacion oficial jemer-ingles: el modelo puede traducir textos administrativos o legales del jemer al ingles para su publicacion bilingue, aprovechando su entrenamiento en un corpus paralelo especifico.
- Localizacion de interfaces y contenido web: integrado en un pipeline de preprocesado, permite generar versiones en ingles de contenido web redactado en jemer para mercados internacionales.
- Atencion al cliente en jemer con escalado a ingles: traduccion de consultas de usuarios jemer a ingles para que un equipo angloparlante las gestione, y traduccion de las respuestas de vuelta al jemer.
- Procesamiento de corpus para investigacion linguistica: alineacion y traduccion de textos jemer para construir o ampliar corpus paralelos en proyectos de NLP de bajos recursos.
- Traduccion de contenido periodistico: conversion de noticias locales en jemer a ingles para su difusion en medios internacionales, con revision humana posterior.
- Preprocesado para busqueda y recuperacion: traduccion de consultas en jemer a ingles para consultar indices o bases de datos en ingles, ampliando la cobertura de sistemas de busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 888 millones de parametros, en fp16 requiere aproximadamente 1,8 GB solo para los pesos; en fp32, unos 3,5 GB. El repositorio de 3,1 GB sugiere pesos en fp32 o fp16 con artefactos adicionales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16, como una GTX 1650, RTX 3050 o superiores. Para mayor throughput, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, siempre que el codigo personalizado del repositorio sea compatible.
- Opciones de despliegue: al requerir `custom_code`, la integracion con vLLM, llama.cpp, Ollama o TGI no esta garantizada y no se documenta. La via mas segura es cargar el modelo con el codigo del propio repositorio mediante `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cheahour/khmer-translation-v2.3 | 887,9 M | no disponible | no disponible | Hugging Face |
| Helsinki-NLP/opus-mt-km-en | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Modelos NLLB de Meta (variantes pequenas) | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento del modelo analizado ni de comparaciones publicadas en la informacion proporcionada, por lo que la comparativa se limita a la disponibilidad y al tamano.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; como modelo entrenado en un corpus paralelo de origen no verificado, puede reproducir sesgos presentes en dicho corpus.
- Riesgo de alucinacion en traducciones de textos largos o especializados, sin datos de evaluacion que lo cuantifiquen.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento con documentos largos.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de usarlo en produccion.
- Requiere codigo personalizado (`custom_code`), lo que anade riesgo de seguridad al ejecutar codigo de terceros con `trust_remote_code=True` y complica el despliegue en infraestructuras estandar.
- Documentacion tecnica minima: sin informacion sobre datos de entrenamiento, evaluacion ni limitaciones, la validacion en produccion recae enteramente en el usuario.
- Modelo de nicho con muy pocas descargas (55) y sin likes, lo que reduce la probabilidad de que los problemas esten documentados por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cheahour/khmer-translation-v2.3
- Dataset de entrenamiento: https://huggingface.co/datasets/cheahour/khmer-eng-translated
