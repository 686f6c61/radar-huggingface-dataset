# getwavery/hy-mt3

## Resumen
getwavery/hy-mt3 es un repositorio de cuantizacion GGUF del modelo de traduccion Hy-MT3-1.8B desarrollado por Tencent Hunyuan. El modelo base tiene 1.791.080.448 parametros (aproximadamente 1,8 mil millones) y esta orientado a tareas de traduccion automatica, tal como indica su pipeline tag `translation`. La cuantizacion publicada es Q4_K_M, con un peso de 1.348.432.160 bytes (aproximadamente 1,35 GB), lo que facilita su despliegue en hardware de consumo.

Este repositorio concreto no es un modelo nuevo, sino un espejo byte a byte del archivo GGUF original publicado por Tencent en su repositorio `tencent/Hy-MT3-1.8B-GGUF` (commit `02969629feae`). Lo mantiene Wavery Studio para controlar el origen de descarga de su producto, con la particularidad de que cada archivo es una version inmutable identificada por su nombre. La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo de traduccion pequeno, cuantizado y con licencia permisiva Apache-2.0, adecuado para despliegues locales o en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de traduccion de Tencent Hunyuan; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.791.080.448 (aproximadamente 1,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna del modelo base Hy-MT3-1.8B en la informacion proporcionada. La model card del repositorio espejo no describe si se trata de un transformer denso, MoE o hibrido, ni detalla datos de entrenamiento, numero de tokens, composicion del dataset ni si se empleo RLHF o DPO. El unico dato tecnico disponible es el pipeline tag `translation`, que confirma su proposito especifico para traduccion automatica, y el tamano de 1,8 mil millones de parametros.

La cuantizacion Q4_K_M fue realizada por Tencent (no por el mantenedor del espejo) y el archivo se distribuye sin modificaciones. La model card advierte explicitamente de que los pesos cuantizados pueden traducir de forma distinta a los originales, lo que es un caveat tecnico relevante para evaluaciones de calidad.

## Capacidades
- Traduccion automatica: el pipeline tag del modelo es `translation`, por lo que su capacidad principal es la traduccion entre idiomas (los idiomas concretos no estan disponibles en la informacion).
- Conversacion: el tag `conversational` sugiere soporte para interacciones conversacionales, aunque no se detallan las capacidades exactas.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante infraestructura de inferencia compatible con endpoints.
- Uso con imatrix: el tag `imatrix` indica que la cuantizacion emplea matrices de importancia para preservar calidad.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Traduccion local en aplicaciones de escritorio: gracias a su tamano de 1,8B y cuantizacion Q4_K_M (1,35 GB), el modelo puede ejecutarse en un portatil con GPU de consumo o incluso en CPU, integrandose en herramientas de traduccion offline sin depender de APIs externas.
- Traduccion en pipelines de procesamiento de documentos: puede integrarse en flujos que traduzcan articulos, correos o documentacion tecnica de forma por lotes, aprovechando el formato GGUF para servirse con llama.cpp u Ollama en servidores modestos.
- Extension de navegador o plugin de traduccion: su reducido peso permite empaquetarlo en aplicaciones cliente donde la latencia y la privacidad son criticas, evitando enviar texto a servicios en la nube.
- Servicio de traduccion en el borde (edge): al ser un modelo pequeno y con licencia Apache-2.0, es viable desplegarlo en dispositivos con recursos limitados (Raspberry Pi con suficiente RAM, mini-PC) para traduccion de interfaces o mensajes.
- Traduccion dentro de una aplicacion conversacional: el tag `conversational` permite usarlo como modulo de traduccion en un asistente multilingue, traduciendo entradas y salidas del usuario en tiempo real.
- Evaluacion comparativa de cuantizaciones: al ser un espejo inmutable con SHA-256 documentado, resulta util como referencia reproducible para comparar la calidad de Q4_K_M frente a otras cuantizaciones o al modelo original en experimentos de investigacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con cuantizacion Q4_K_M (el archivo pesa 1,35 GB y hay que anadir overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM; por ejemplo, GTX 1650, RTX 3050, RTX 4060 o superiores. En GPUs de datacenter como A100 o H100 funcionaria sin problemas, aunque es sobredimensionada para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 2 GB o mas de VRAM, y tambien en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (el tag `endpoints_compatible` sugiere soporte en infraestructura de endpoints). vLLM y TGI no son compatibles de forma nativa con GGUF en todas sus versiones, por lo que no se garantiza su uso.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de modelos de traduccion de ~1,8B parametros en formato GGUF, pero no se pueden establecer comparaciones numericas con alternativas sin datos de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| getwavery/hy-mt3 (Hy-MT3-1.8B Q4_K_M) | 1,8B | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Alternativas de traduccion ~2B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones; en tareas de traduccion, los modelos pequenos cuantizados pueden producir omisiones o traducciones incorrectas, especialmente en textos largos o dominios especializados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada, lo que impide confirmar su cobertura linguistica.
- Restricciones de licencia: la licencia Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion. Tencent no respalda a Wavery Studio, y la cuantizacion Q4_K_M puede degradar la calidad respecto al modelo original.
- Caveat para produccion: al ser un espejo de terceros, conviene verificar el SHA-256 documentado (`bae6e591103654ff43ef0de7d1492f6e6df1f955505f6bb2cc52e86fc399a942`) antes de desplegar. La model card indica que cada archivo es una version inmutable y que las nuevas conversiones se publican con otro nombre.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/getwavery/hy-mt3
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Repositorio GGUF original de Tencent: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF/tree/02969629feae5b30a9c084179517a5de188f8862
