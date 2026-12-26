# Asadbuilds/Bayaan-4B-GGUF

## Resumen

Bayaan-4B-GGUF es la version cuantizada en formato GGUF de Bayaan-4B, un modelo de lenguaje bilingue urdu-ingles de 4.022.468.096 parametros publicado por Asad (Asadbuilds) bajo licencia Apache-2.0. El modelo original esta disenado para fluidez en urdu Nastaliq canonico, traduccion ingles-urdu, preguntas y respuestas generales y poesia urdu en el formato Mushaira, y esta entrenado sobre el corpus Ganjina-Urdu del mismo autor.

Este repositorio no contiene los pesos originales, sino cuatro variantes cuantizadas (IQ4_XS, Q4_K_M, Q5_K_M y Q8_0) generadas con una importance matrix (imatrix) calibrada especificamente con datos de urdu Nastaliq e ingles, lo que preserva la fidelidad en 4 bits mejor que una cuantizacion estandar. Incluye ademas un Modelfile listo para Ollama y es compatible con LM Studio y llama.cpp mediante plantilla ChatML.

Su relevancia practica es doble: por un lado, cubre un nicho poco atendido por los modelos abiertos (urdu de alta calidad tipografica y poetica); por otro, ofrece un peso de 4B que cabe en portatiles y GPUs de consumo, con descarga directa mediante `ollama run hf.co/Asadbuilds/Bayaan-4B-GGUF:Q4_K_M`. El repositorio acumula 790 descargas desde su creacion el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de capas, atencion y activaciones: no disponible) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 (con imatrix urdu-ingles) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos originales del modelo base en bf16, segun la model card) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (numero de capas, cabezas de atencion, tipo de normalizacion, funcion de activacion ni si emplea alguna tecnica de atencion eficiente); solo indica que Bayaan-4B es un modelo de lenguaje bilingue urdu-ingles de 4.022 millones de parametros con pesos originales en bf16 y que usa plantilla de chat ChatML (`<|im_start|>` / `<|im_end|>`). No se especifica si hubo RLHF, DPO u otra fase de alineacion posterior al preentrenamiento.

El entrenamiento se apoya en el corpus Ganjina-Urdu (Asadbuilds/GanjinaUrdu), descrito en la model card como un corpus de preentrenamiento e instrucciones de urdu Nastaliq canonico, con DOI 10.5281/zenodo.25624359. No se publica el numero de tokens, la composicion del dataset ni la mezcla entre urdu e ingles.

La innovacion tecnica destacable de este repositorio concreto es el proceso de cuantizacion: las matrices de importancia se calcularon con datos de urdu Nastaliq e ingles, de modo que las capas mas sensibles a la morfologia y la caligrafia urdu reciben mas precision en los niveles de 4 bits. La model card recomienda `Q4_K_M` como opcion por defecto, `Q5_K_M` para poesia, traduccion y textos largos en urdu, y `Q8_0` como opcion casi sin perdida respecto a bf16.

## Capacidades

- Generacion de texto conversacional bilingue urdu-ingles, con foco en fluidez en urdu Nastaliq canonico.
- Traduccion ingles-urdu.
- Preguntas y respuestas generales en ambos idiomas.
- Composicion y continuacion de poesia urdu en el formato Mushaira.
- Plantilla de chat ChatML y soporte de despliegue en Ollama, LM Studio y llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada; las etiquetas del Hub no indican vision ni audio.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Traduccion ingles-urdu en produccion editorial: el modelo traduce textos manteniendo registro y ortografia Nastaliq; la variante `Q5_K_M` es la recomendada por el autor para traduccion.
- Generacion de poesia urdu para aplicaciones culturales: composicion de versos y continuacion de ghazal en el formato Mushaira, tarea para la que el corpus Ganjina-Urdu fue construido.
- Chatbot de atencion al usuario en urdu para mercados de Pakistan y comunidades de la diaspora: despliegue en Ollama con el Modelfile incluido, con un footprint de 4B apto para servidores modestos.
- Asistente de escritura para periodismo o redes sociales en urdu: correccion de estilo y reformulacion de borradores con la variante `Q8_0` cuando se busca maxima fidelidad.
- Inferencia local en portatiles de bajos recursos: la variante `IQ4_XS` es la mas ligera de las cuatro y esta calibrada con imatrix urdu.
- Evaluacion e investigacion sobre modelos abiertos de bajo recurso: el par modelo + dataset (Ganjina-Urdu) permite reproducir estudios de cuantizacion y de calidad linguistica en urdu.
- Integracion en pipelines de aplicaciones de escritorio mediante LM Studio o llama.cpp con plantilla ChatML, `temperature=0.6` y `repeat_penalty=1.08` (valores recomendados por el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni evaluaciones especificas de urdu; solo ofrece una guia cualitativa de que cuantizacion elegir segun el caso de uso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Como referencia por tamano de parametros (4.022 millones), Q8_0 requiere aproximadamente 4-5 GB de memoria; Q4_K_M ronda 2,5-3 GB; IQ4_XS es la variante mas pequena. Estas estimaciones son orientativas y no las proporciona el autor.
- El propio autor indica que `IQ4_XS` esta pensado para portatiles de bajos recursos y que `Q4_K_M` es el equilibrio recomendado entre velocidad, tamano y fluidez en urdu.
- GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor, pero por tamano de pesos las variantes de 4 bits estan dentro del rango tipico de GPUs de consumo; no se dan modelos concretos.
- Opciones de despliegue: Ollama (`ollama run hf.co/Asadbuilds/Bayaan-4B-GGUF:Q4_K_M`), LM Studio y llama.cpp (`llama-cli`, plantilla ChatML).
- Latencia y throughput: no disponible.
- Tamano total del repositorio: 23,9 GB (incluye las cuatro cuantizaciones).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables del mismo autor ni de evaluaciones frente a alternativas bilingues urdu-ingles. La comparativa se limita a las propias variantes del repositorio:

| Variante | Uso recomendado segun el autor | Notas |
|---|---|---|
| IQ4_XS | Portatiles de bajos recursos / RAM reducida | Menor huella, calibrada con imatrix urdu |
| Q4_K_M | Opcion por defecto | Mejor equilibrio velocidad, tamano y fluidez en urdu |
| Q5_K_M | Mayor precision | Para poesia, traduccion y textos largos en urdu |
| Q8_0 | Inferencia local casi sin perdida | Lo mas cercano a los pesos bf16 originales |

Frente a modelos genericos multilingues de 4B (por ejemplo, familias orientadas a 100+ idiomas): no disponible, no hay datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alucinacion: no se cuantifica; al ser un modelo de 4B, conviene validar hechos en usos de produccion.
- Cobertura de idiomas restringida a urdu e ingles; no hay informacion sobre castellano ni otros idiomas.
- Longitud de contexto no publicada, lo que impide planificar usos con prompts largos o conversaciones multi-turno extensas.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no asumirlo en produccion.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; no obstante, el autor pide citar tanto Bayaan-4B como el dataset Ganjina-Urdu, lo que constituye una peticion academica, no una restriccion legal de la licencia.
- Los pesos publicados aqui son cuantizaciones de tercer nivel de precision; para tareas criticas de calidad linguistica el autor recomienda `Q5_K_M` o `Q8_0` en lugar de los niveles de 4 bits.
- Los parametros recomendados de muestreo (`temperature=0.6`, `repeat_penalty=1.08`) son indicaciones del autor sin justificacion empirica publicada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Asadbuilds/Bayaan-4B-GGUF
- Modelo base: https://huggingface.co/Asadbuilds/Bayaan-4B
- Dataset Ganjina-Urdu: https://huggingface.co/datasets/Asadbuilds/GanjinaUrdu
- DOI del dataset: https://doi.org/10.5281/zenodo.25624359
- Perfil del autor: https://huggingface.co/Asadbuilds
