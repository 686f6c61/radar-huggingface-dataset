# jekunz/prelude-9b-magpie-sft-translated

## Resumen

`jekunz/prelude-9b-magpie-sft-translated` es un ajuste fino supervisado (SFT) completo del modelo base `openeurollm/prelude-base`, un modelo denso de 9.093.567.488 parametros (aproximadamente 9,1 mil millones) desarrollado por el consorcio OpenEuroLLM. El autor del ajuste, el usuario jekunz, ha entrenado el modelo sobre la configuracion `translated` del dataset `jekunz/magpie-multilingual-ift-mixes`, que contiene 120.000 pares instruccion-respuesta generados con Gemma-3-27B-it: 100.000 distribuidos equitativamente entre 38 idiomas europeos y 20.000 en ingles.

El modelo resuelve el problema de la instruccion en idiomas europeos de recursos medios y bajos, un ambito tradicionalmente desatendido por los modelos comerciales dominantes, que concentran su calidad en ingles y en un punado de lenguas mayoritarias. La relevancia actual radica en que forma parte del ecosistema OpenEuroLLM, una iniciativa europea que publica modelos abiertos con licencia permisiva y checkpoints intermedios, y en que demuestra una receta de SFT multilingue reproducible con datos sinteticos traducidos automaticamente.

El modelo es de tipo texto unicamente, denso, autoregresivo, con una longitud de contexto de entrenamiento de 4.096 tokens. El autor lo declara explicitamente como un modelo de investigacion, no destinado a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso autoregresivo (familia Qwen3, segun los tags del Hub) |
| Parametros totales | 9.093.567.488 (aproximadamente 9,1 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima durante el entrenamiento SFT) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | 38 idiomas: en, be, bg, bs, ca, cnr, cs, da, de, el, es, et, fi, fo, fr, ga, gl, hr, hu, is, it, lb, lt, lv, mk, mt, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base `openeurollm/prelude-base` es un transformer denso, texto unicamente y autoregresivo, que segun la documentacion de OpenEuroLLM se publica bajo licencia Apache 2.0 junto con checkpoints intermedios y registros de entrenamiento. Los tags del Hub lo etiquetan dentro de la familia Qwen3, lo que sugiere una arquitectura derivada de dicha familia. El ajuste realizado por jekunz es un fine-tuning completo de una epoca, con tasa de aprendizaje de 2e-5, esquema coseno con un 10 % de warm-up, batch global de 128 secuencias, longitud maxima de 4.096 tokens y calculo de la perdida unicamente sobre la respuesta. El entrenamiento se llevo a cabo con TRL y DeepSpeed ZeRO-2 en precision bf16.

Los datos de entrenamiento proceden de la configuracion `translated` del dataset `jekunz/magpie-multilingual-ift-mixes`: 120.000 pares instruccion-respuesta generados con Gemma-3-27B-it, de los cuales 100.000 se reparten de forma equitativa entre 38 idiomas europeos (aproximadamente 2.631 pares por idioma) y 20.000 estan en ingles. La configuracion `translated` corresponde a traducciones automaticas estandar de los datos Magpie originales en ingles. No se aplico ajuste de preferencias (RLHF/DPO) ni entrenamiento de seguridad. La plantilla de chat es minima, con turnos de usuario y asistente y sin prompt de sistema, y viene incluida en el tokenizador.

## Capacidades

- Generacion de texto conversacional en 38 idiomas europeos, con especial enfasis en lenguas de recursos medios y bajos.
- Seguimiento de instrucciones de un solo turno y conversaciones multi-turno basicas mediante la plantilla de chat incluida en el tokenizador.
- Generacion de codigo y matematicas: capacidad heredada del modelo base y de los datos sinteticos de instruccion, aunque no hay evaluacion publicada que la cuantifique.
- Razonamiento basico paso a paso, sin modo de pensamiento explicito ni etiquetas think documentadas.
- Capacidades multilingues: cobertura de 38 idiomas, incluyendo lenguas como el be, bs, cnr, fo, ga, gl, is, lb, mk, mt, sq y sr, poco representadas en modelos abiertos comparables.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de vision, audio ni multimodalidad (modelo texto unicamente).
- No dispone de soporte documentado para agentes o razonamiento multi-paso con uso de herramientas.

## Casos de uso

- Atencion al cliente en lenguas europeas minoritarias: el modelo puede gestionar conversaciones multi-turno en idiomas como el letón, el esloveno o el maltes, donde los modelos comerciales suelen degradar la calidad, usando la plantilla de chat minima incluida en el tokenizador.
- Prototipado de asistentes conversacionales regionales: util para equipos que necesitan un modelo abierto ajustable y con pesos descargables para experimentar con flujos de instruccion en su idioma antes de invertir en un ajuste propio.
- Generacion de contenido multilingue para catalogos y fichas de producto: el modelo puede redactar descripciones y respuestas en varios idiomas europeos a partir de instrucciones, aprovechando los datos sinteticos traducidos con los que fue entrenado.
- Investigacion academica sobre SFT multilingue: sirve como punto de comparacion reproducible frente a checkpoints como `openeurollm/Prelude-9B-EU-Synthetic-SFT`, al compartir modelo base y evaluar el efecto de datos traducidos automaticamente.
- Generacion de codigo en entornos de investigacion: puede asistir en tareas de programacion basicas en un contexto de 4.096 tokens, adecuado para fragmentos de codigo y funciones cortas, aunque sin garantias de calidad en produccion.
- Traduccion y reformulacion de textos entre los 38 idiomas soportados: util como componente de pipelines de preprocesamiento o generacion de datos sinteticos adicionales, siempre con revision humana por el riesgo de alucinacion.
- Educacion y tutoria en idiomas de recursos bajos: el modelo puede explicar conceptos y responder preguntas en lenguas como el irlandes o el gallego, con la advertencia de que la calidad en esos idiomas es limitada segun el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,2 GB solo para los pesos (9,09 mil millones de parametros a 2 bytes por parametro), mas el overhead de la cache KV y activaciones; en la practica se recomienda entre 20 y 24 GB de VRAM para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9 a 10 GB de pesos, con un total practico de 12 a 14 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 4,5 a 5 GB de pesos, con un total practico de 8 a 10 GB.
- GPU recomendadas para bf16: NVIDIA A100 40 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB (esta ultima con margen ajustado).
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en bf16 con secuencias moderadas, y en GPUs de 12 a 16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) mediante cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (tag `text-generation-inference` en el Hub), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados en la informacion disponible, aunque al ser un transformer denso de arquitectura estandar son candidatos razonables.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| jekunz/prelude-9b-magpie-sft-translated | 9,09 mil millones (denso) | 4.096 tokens | 38 europeos | No disponible | Modelo de investigacion, SFT sin RLHF |
| openeurollm/prelude-base | 9,09 mil millones (denso) | No disponible | No disponible | Apache 2.0 | Modelo base, sin instruccion |
| openeurollm/Prelude-9B-EU-Synthetic-SFT | 9,09 mil millones (denso) | No disponible | No disponible | No disponible | SFT oficial del consorcio con datos sinteticos, traducidos o reales |
| Gemma-3-27B-it (generador de los datos) | 27 mil millones | No disponible | Multilingue amplio | No disponible | Modelo comercial de Google usado para generar los datos Magpie |

La comparativa directa mas relevante es con `openeurollm/Prelude-9B-EU-Synthetic-SFT`, que comparte modelo base y objetivo de instruccion multilingue europea, y con `openeurollm/prelude-base`, que carece de ajuste de instruccion. Frente a Gemma-3-27B-it, el modelo de jekunz es tres veces menor en parametros, lo que reduce los requisitos de hardware a costa de capacidad bruta. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El autor declara explicitamente que es un modelo de investigacion no destinado a despliegue en produccion.
- No ha recibido ajuste de preferencias (RLHF/DPO) ni entrenamiento de seguridad, por lo que puede generar contenido inapropiado o danino sin filtros.
- La calidad en idiomas de recursos bajos es probablemente limitada, segun el propio autor, a pesar de la cobertura nominal de 38 idiomas.
- Los datos de entrenamiento son traducciones automaticas de datos Magpie en ingles generados por Gemma-3-27B-it, lo que introduce artefactos de traduccion y sesgos del modelo generador.
- Riesgo de alucinacion presente al no existir ajuste de preferencias ni verificacion factual en el entrenamiento.
- La longitud de contexto de 4.096 tokens limita tareas que requieran documentos largos o conversaciones extensas.
- La licencia no esta disponible en la informacion proporcionada, lo que impide confirmar si se permite el uso comercial; el modelo base se publica bajo Apache 2.0, pero la licencia del ajuste no se especifica.
- No hay soporte documentado de tool calling, function calling ni modo de razonamiento explicito.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin evidencia comunitaria de validacion.
- La plantilla de chat no incluye prompt de sistema, lo que limita el control del comportamiento mediante instrucciones de sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/prelude-9b-magpie-sft-translated
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jekunz/magpie-multilingual-ift-mixes
- Checkpoint SFT oficial del consorcio: https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT
- Pagina de Prelude en OpenEuroLLM: https://www.openeurollm.eu/prelude
- Anuncio de Prelude 9B: https://openeurollm.eu/blog/prelude-announcement
- Articulo tecnico sobre Prelude 9B en HackerNoon: https://hackernoon.com/a-technical-overview-of-openeurollms-prelude-9b-base-model
- Cobertura en Korben: https://korben.info/openeurollm-prelude-9b.html
