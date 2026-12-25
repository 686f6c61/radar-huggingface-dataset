# KumoriAI/Sci-Dive

## Resumen

Sci-Dive es un proyecto de modelo de IA de uso local anunciado por KumoriAI (mencionado en la model card como "Blue Labs") y publicado en Hugging Face bajo licencia CC BY-SA 4.0. Segun la propia model card, el objetivo es desarrollar "herramientas de IA de uso de ordenador local de nueva generacion" y, en concreto, un modelo que "funciona mientras hablas", es decir, orientado a interaccion en tiempo real con el usuario.

En el momento de la publicacion no se han liberado pesos, codigo ni documentacion tecnica: la model card indica explicitamente que el proyecto esta "aun sin terminar" y que las actualizaciones, hallazgos y, eventualmente, los pesos y el harness se publicaran mas adelante. No hay informacion sobre arquitectura, tamano, contexto, datos de entrenamiento ni resultados de evaluacion.

Por tanto, esta ficha documenta el estado actual del repositorio y sus implicaciones practicas, pero no es posible evaluar el modelo tecnicamente ni recomendarlo para produccion. La relevancia actual es meramente informativa: se trata de un anuncio temprano de un proyecto, no de un artefacto desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | no disponible (no se han publicado pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card no menciona si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o un sistema multimodal, ni detalla el numero de parametros, la longitud de contexto o el esquema de atencion.

Tampoco hay datos sobre el proceso de entrenamiento: no se indica el volumen de tokens, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas concretas. La unica referencia funcional es la descripcion del objetivo del proyecto: un modelo que opere "mientras hablas", lo que sugiere una orientacion a entrada/salida en tiempo real (posiblemente voz), pero sin especificaciones que lo confirmen.

## Capacidades

- No hay capacidades verificadas ni documentadas en la informacion disponible.
- La model card sugiere como objetivo del proyecto la interaccion en tiempo real durante el habla, pero no detalla si el modelo procesa audio, texto o ambos.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se indica la existencia de modos especiales como etiquetas think, vision o audio.
- No hay demo, API ni harness publicados para probar el modelo.

## Casos de uso

No es posible proponer casos de uso concretos y realistas porque no existen pesos, API ni documentacion funcional del modelo. Cualquier escenario de aplicacion seria especulativo. Los unicos usos posibles hoy son:

- Seguimiento del repositorio en Hugging Face para estar al tanto de futuras actualizaciones del proyecto.
- Evaluacion de la licencia (CC BY-SA 4.0) para planificar una eventual integracion si se publican pesos compatibles con el caso de uso previsto.
- Referencia para equipos interesados en herramientas de "computer use" local, como contexto de tendencia del sector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos ni arquitectura publicados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Al no existir especificaciones tecnicas ni resultados de evaluacion, no es posible establecer una comparativa fundamentada con modelos de la misma categoria. La unica dimension comparable es la licencia: CC BY-SA 4.0, que exige atribucion y compartir bajo la misma licencia las obras derivadas, a diferencia de licencias permisivas como Apache 2.0 o MIT habituales en modelos abiertos.

## Limitaciones y advertencias

- No hay pesos publicados: el modelo no se puede descargar, ejecutar ni evaluar.
- La model card esta en estado de anuncio y contiene afirmaciones no verificables ("nadie mas ha intentado esto", "estamos aun sin terminar").
- No existe informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- La licencia CC BY-SA 4.0 impone obligaciones de atribucion y de compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial o integracion en productos propietarios; conviene revisarla antes de cualquier despliegue.
- No se debe considerar el repositorio como un modelo listo para produccion: es un proyecto en fase temprana sin garantias de continuidad ni de calidad.
- El autor menciona estar solicitando acceso como proveedor en OpenRouter, lo que sugiere que la distribucion prevista podria depender de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KumoriAI/Sci-Dive
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo, demo) en la informacion proporcionada.
