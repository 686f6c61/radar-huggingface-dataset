# ddcnb/Iris-Translate-31B

## Resumen

Iris-Translate-31B es un modelo de traduccion automatica neuronal especializado en el kazajo (kk), desarrollado por el usuario ddcnb como un ajuste fino (fine-tuning) del modelo base google/gemma-4-31B-it. Su proposito es cubrir las combinaciones de traduccion entre kazajo, ruso e ingles (en→kk, kk→en, ru→kk, kk→ru), un par de idiomas con recursos limitados en el ecosistema de modelos abiertos. El modelo se distribuye en Hugging Face con acceso restringido (gated), lo que exige aceptar las condiciones de uso antes de la descarga.

El modelo parte de una arquitectura transformer de 31.000 millones de parametros (heredada de Gemma 4 31B instruct), y se ha especializado mediante fine-tuning supervisado sobre datasets de traduccion como issai/kazparc y HuggingFaceFW/finetranslations. Su relevancia radica en ofrecer una alternativa open source (licencia Apache 2.0) para traduccion de alta calidad en kazajo, un idioma turquico hablado por unos 13 millones de personas, con evaluaciones publicadas en FLORES+ devtest que alcanzan valores de COMET superiores a 0,88 en todas las direcciones evaluadas.

El modelo se publica bajo la libreria transformers con pesos en formato safetensors, y su pipeline declarado es translation. Al estar construido sobre Gemma 4, hereda las capacidades multilingues y de instruccion del modelo base, aunque su uso principal declarado es la traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 31B instruct) |
| Parametros totales | 31.000 millones (31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (kk), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Iris-Translate-31B es un fine-tuning de google/gemma-4-31B-it, un modelo transformer denso de 31.000 millones de parametros. No se dispone de informacion detallada sobre la composicion exacta del dataset de entrenamiento ni sobre el numero de tokens utilizados en el ajuste. Los tags del repositorio indican el uso de dos datasets: issai/kazparc (corpus paralelo kazajo) y HuggingFaceFW/finetranslations (coleccion de datasets de traduccion de Hugging Face). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales en la informacion disponible.

No se han documentado innovaciones tecnicas especificas (como decodificacion especulativa o atencion lineal) en la informacion proporcionada. El modelo se presenta como un ajuste fino estandar sobre el modelo base, orientado a la tarea de traduccion en las direcciones en→kk, kk→en, ru→kk y kk→ru.

## Capacidades

- Traduccion automatica entre kazajo, ruso e ingles en las direcciones en→kk, kk→en, ru→kk y kk→ru.
- Generacion de texto y comprension de instrucciones heredadas del modelo base Gemma 4 31B instruct.
- Soporte multilingue limitado a los tres idiomas declarados (kk, ru, en).
- Capacidad de razonamiento y codigo heredada del modelo base (no evaluada especificamente para este fine-tuning).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modos de razonamiento extendido en la informacion proporcionada.
- No se dispone de informacion sobre capacidades de vision, audio o multimodalidad.

## Casos de uso

- Traduccion de documentacion tecnica y legal del kazajo al ruso o al ingles: el modelo puede traducir textos largos manteniendo terminologia especializada, gracias a su base de 31B parametros y a su entrenamiento sobre corpus paralelos como kazparc.
- Localizacion de interfaces y contenido web para el mercado kazajo: integrado en pipelines de traduccion automatica para convertir contenido en ingles o ruso a kazajo antes de su publicacion.
- Atencion al cliente en kazajo: el modelo puede traducir consultas de usuarios kazajos a ruso o ingles para que un sistema posterior las procese, y traducir las respuestas de vuelta al kazajo.
- Traduccion de noticias y contenidos periodisticos: util para medios que publican en kazajo y necesitan versiones en ruso o ingles, con evaluaciones en FLORES+ que respaldan la calidad en dominios generales.
- Investigacion en procesamiento de lenguas turquicas: el modelo sirve como punto de partida para experimentos de traduccion automatica neuronal en kazajo, con licencia Apache 2.0 que permite uso academico y comercial.
- Generacion de subtitulos y transcripciones multilingues: traduccion de subtitulos entre kazajo, ruso e ingles en flujos de postproduccion.
- Traduccion de documentacion de software open source al kazajo: el modelo puede integrarse en herramientas de localizacion colaborativa para ampliar la cobertura de idiomas minoritarios.

## Benchmarks y rendimiento

Resultados declarados por el autor en FLORES+ devtest (no verificados):

| Direccion | chrF++ | BLEU | COMET |
|---|---|---|---|
| en→kk | 54,8 | 24,03 | 0,9103 |
| kk→en | 62,44 | 39,12 | 0,8887 |
| ru→kk | 49,37 | 18,21 | 0,9000 |
| kk→ru | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de la direccion kk→ru aparecen incompletos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa para un modelo denso de 31B parametros, la inferencia en precision completa (fp16/bf16) requeriria aproximadamente 62 GB de VRAM, y en cuantizacion de 8 bits unos 31 GB; en 4 bits unos 16-18 GB. Estos calculos son estimaciones generales y no datos confirmados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Para un modelo de 31B en precision completa se requeririan GPU de clase A100 80GB, H100 o similares; en cuantizacion 4 bits podria caber en RTX 4090 (24 GB).
- Si cabe en consumer GPU: no confirmado por el autor; en cuantizacion agresiva (4 bits) seria posible en GPU de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: el modelo se distribuye para la libreria transformers con pesos safetensors. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de traduccion kazajo en la informacion proporcionada. Como referencia estructural, el modelo base google/gemma-4-31B-it comparte arquitectura y tamano (31B), pero no esta especializado en traduccion kazajo. No se han identificado en la informacion disponible alternativas comparables con las que establecer una tabla de comparacion.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso automatizado en pipelines.
- Sesgos conocidos: no se dispone de informacion sobre sesgos documentados; al heredar el modelo base Gemma 4, podria presentar los sesgos propios de dicho modelo.
- Riesgo de alucinacion: como modelo generativo basado en un LLM instruct, puede producir traducciones incorrectas o inventar contenido en textos ambiguos o poco representados en el corpus de entrenamiento.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar el rendimiento en documentos extensos.
- Limitaciones de idioma: el modelo esta especializado en kazajo, ruso e ingles; no se garantiza su calidad en otros idiomas.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el acceso gated y las condiciones del modelo base Gemma 4 deben verificarse antes de su uso en produccion.
- Caveat para produccion: los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente (verified: false en todos los casos).
- El tamano del repositorio (0,5 GB) es inferior al esperado para un modelo de 31B en safetensors, lo que sugiere que los pesos podrian estar cuantizados o distribuidos de forma no estandar; no se dispone de informacion adicional al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/ddcnb/Iris-Translate-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset issai/kazparc: https://huggingface.co/datasets/issai/kazparc
- Dataset HuggingFaceFW/finetranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
