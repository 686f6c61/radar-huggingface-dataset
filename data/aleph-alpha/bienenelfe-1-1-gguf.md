# Aleph-Alpha/Bienenelfe-1.1-GGUF

## Resumen

Bienenelfe-1.1-GGUF es la distribucion en formato GGUF del modelo Kolibri 1.1 de Aleph Alpha, un modelo de razonamiento con arquitectura de mezcla de expertos (MoE) disenado especificamente para aleman e ingles. El repositorio, publicado bajo el identificador Aleph-Alpha/Bienenelfe-1.1-GGUF, contiene las cuantizaciones generadas con llama.cpp del modelo base Aleph-Alpha/Kolibri-1.1, que a su vez deriva de Aleph-Alpha/Kolibri-1.1. Con 75.112.665.344 parametros totales y un tamano de repositorio de 416,3 GB, esta pensado para despliegue local en llama.cpp.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano en hardware propio mediante cuantizacion, incluyendo esquemas de baja precision (GSQ-RCO desde 1,75 bpw) que reducen drasticamente los requisitos de memoria. La model card incluye una tabla de degradacion de calidad por cuantizacion, con una puntuacion "Overall" de referencia de 73,2 para el modelo sin cuantizar, lo que facilita elegir el equilibrio entre tamano y fidelidad.

El modelo esta orientado a generacion de texto conversacional y razonamiento multilingue (de/en) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su integracion con el ecosistema llama.cpp y su compatibilidad con endpoints lo convierten en una opcion practica para entornos de inferencia autoalojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun model card del modelo base |
| Parametros totales | 75.112.665.344 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS, Q3_K_M, GSQ-RCO 2.25 bpw, GSQ-RCO 2.00 bpw, GSQ-RCO 1.75 bpw |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repositorio | 416,3 GB |
| Modelo base | Aleph-Alpha/Kolibri-1.1 |
| Libreria | gguf |

## Arquitectura y entrenamiento

La informacion disponible indica que Kolibri 1.1, el modelo del que derivan estas cuantizaciones, es un modelo de mezcla de expertos (MoE) orientado a razonamiento para aleman e ingles. La model card de este repositorio GGUF no detalla la arquitectura interna (numero de expertos, dimension oculta, mecanismo de atencion) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO); esos detalles remiten a la model card de Aleph-Alpha/Kolibri-1.1 y al blog post de Aleph Alpha, que no forman parte de la informacion proporcionada.

En cuanto al proceso de cuantizacion, el repositorio emplea la herramienta llama.cpp y tecnicas de cuantizacion con imatrix (segun los tags del repositorio), lo que permite preservar mejor la calidad en precisiones bajas. La model card incluye graficos de variacion de la puntuacion "Overall" (EN y DE) frente al modelo sin cuantizar por tamano y esquema de cuantizacion, pero los valores numericos completos de esa tabla no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en aleman e ingles, segun la model card y los tags del repositorio.
- Razonamiento: el modelo base se describe como "mixture-of-experts reasoning model" en la model card.
- Soporte multilingue limitado a aleman e ingles (no se documentan otros idiomas).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su exposicion como servicio de inferencia.
- Ejecucion local mediante llama.cpp, con parametros de muestreo recomendados en la model card (temp 1.0, top-p 0.99, top-k 128).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes multi-paso; deben consultarse en la model card del modelo base.

## Casos de uso

- Asistencia conversacional en aleman: el modelo puede gestionar dialogos multi-turno en aleman e ingles, adecuado para chatbots de atencion al cliente en mercados DACH, aunque la longitud de contexto no esta documentada y debe verificarse antes de disenar conversaciones largas.
- Generacion de contenido editorial bilingue: redaccion y resumen de textos en aleman e ingles con un unico modelo, reduciendo la necesidad de mantener dos pipelines separados.
- Razonamiento asistido en documentacion tecnica: el caracter de "reasoning model" del modelo base lo hace util para tareas de analisis y sintesis de documentacion, siempre que se valide la calidad con datos propios.
- Despliegue autoalojado con llama.cpp: gracias a las cuantizaciones Q4_K_M o IQ4_XS, puede ejecutarse en estaciones de trabajo con GPU de gama alta o en servidores con memoria unificada, sin depender de APIs externas.
- Prototipado e investigacion: la licencia Apache 2.0 y la disponibilidad de multiples cuantizaciones permiten experimentar con el modelo en entornos academicos y de I+D sin coste de licencia.
- Evaluacion comparativa de cuantizaciones: la tabla de calidad por cuantizacion de la model card facilita estudios sobre el impacto de la precision en tareas de razonamiento en aleman e ingles.
- Integracion en servicios con endpoints compatibles: el tag endpoints_compatible sugiere su uso detras de servidores de inferencia estandar, util para equipos que ya operan infraestructura compatible con llama.cpp.

## Benchmarks y rendimiento

La model card proporciona una puntuacion "Overall" de referencia de 73,2 para Kolibri 1.1 sin cuantizar, junto con deltas de calidad por cuantizacion en las evaluaciones "Overall (EN)" y "Overall (DE)". La tabla completa de deltas no esta disponible en la informacion proporcionada, por lo que no se presentan resultados por benchmark (MMLU, HumanEval, GSM8K, etc.).

| Evaluacion | Kolibri 1.1 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | Q4_0 | IQ4_XS | Q3_K_M | GSQ-RCO 2.25 bpw | GSQ-RCO 2.00 bpw | GSQ-RCO 1.75 bpw |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Overall | 73,2 | −0,3 | +0,3 | +0,1 | −0,7 | −0,2 | −0,4 | −1,2 | −2,6 | no disponible | no disponible |

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Q8_0 se aproxima al tamano del modelo en precision alta; las cuantizaciones GSQ-RCO de 1,75-2,25 bpw reducen el peso a una fraccion del original. El tamano exacto por archivo no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; la model card solo indica elegir la cuantizacion que quepa en VRAM o memoria unificada.
- Consumer GPU: no se confirma que quepa en GPU de consumo; con cuantizaciones de 1,75-2,25 bpw podria ser viable en GPUs con 24 GB o mas, pero debe verificarse con los tamanos reales de archivo.
- La model card desaconseja explicitamente ejecutar solo en CPU.
- Opciones de despliegue: llama.cpp, con el comando recomendado `llama-server --temp 1.0 --top-p 0.99 --top-k 128 -hf Aleph-Alpha/Kolibri-1.1-GGUF:Q4_K_M`.
- Requisito de version: llama.cpp no puede cargar Kolibri 1.1 hasta que se fusione el PR ggml-org/llama.cpp#32891; hasta entonces hay que compilar desde ese PR.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE bilingue aleman/ingles) ni sus especificaciones, por lo que no se puede elaborar una comparativa fiable sin inventar datos.

## Limitaciones y advertencias

- Idiomas limitados a aleman e ingles; no se documenta soporte para castellano ni otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar conversaciones o documentos largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mecanismos de mitigacion especificos.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La model card advierte de que no se recomienda ejecutar solo en CPU.
- Requiere una version de llama.cpp que aun no ha fusionado el PR necesario (ggml-org/llama.cpp#32891) en el momento de la publicacion; sin ella el modelo no carga.
- Las cuantizaciones de baja precision (GSQ-RCO 1,75 bpw, Q3_K_M) muestran degradacion de calidad (hasta −2,6 en Overall para GSQ-RCO 2.25 bpw), por lo que no son adecuadas para tareas que exijan maxima fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y las condiciones de atribucion.
- El tamano del repositorio (416,3 GB) implica requisitos de almacenamiento considerables si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Model card del modelo base (referenciada): https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Blog post de Aleph Alpha sobre Kolibri 1.1: https://aleph-alpha.com/en/blog/kolibri-1-1/
- PR de llama.cpp necesario: https://github.com/ggml-org/llama.cpp/pull/32891
