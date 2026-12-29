# d0rj/Kroha-summ

## Resumen

Kroha-summ es un modelo de generacion de texto especializado en resumen (summarization) y resumen de dialogo (dialogue-summarization), desarrollado por el usuario d0rj y publicado en Hugging Face. Se presenta como un fine-tuning de d0rj/Kroha-it-general, un modelo base conversacional de la misma familia, orientado a tareas de condensacion de texto en ingles y ruso.

El modelo emplea una arquitectura de mezcla de expertos (mixture-of-experts) con un mecanismo propio denominado kroha_routed_norm y codigo personalizado (custom_code), lo que implica que su carga requiere confiar en codigo del repositorio (trust_remote_code). Los pesos completos suman 71.685.904 parametros (aproximadamente 71,7 millones), lo que lo situa en la categoria de modelos pequenos optimizados para despliegue en hardware modesto. El repositorio ocupa unos 0,3 GB.

Su relevancia actual radica en que ofrece un modelo compacto y bilingue (ingles y ruso) para tareas de resumen, con evaluaciones declaradas por el autor sobre multiples conjuntos de datos rusos (Gazeta, WikiLingua, SAMSum RU, RuDialogSum, MLSUM) y algunos en ingles (XSum, BillSum). Se distribuye bajo licencia CC-BY-4.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (mixture-of-experts) con normalizacion enrutada propia (kroha_routed_norm) y codigo personalizado |
| Parametros totales | 71.685.904 (aproximadamente 71,7 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors sin cuantizacion declarada) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kroha-summ se construye como un fine-tuning del modelo base d0rj/Kroha-it-general, y se etiqueta como una mezcla de expertos (mixture-of-experts) con un componente de normalizacion enrutada llamado kroha_routed_norm. Al declararse como custom_code, el modelo no es un transformer estandar cargable sin codigo adicional: su definicion de capas y enrutamiento reside en el repositorio y debe habilitarse trust_remote_code en transformers. El numero de expertos, la estrategia de enrutamiento y el numero de parametros activos por token no estan documentados en la informacion disponible.

El entrenamiento de ajuste fino utiliza una coleccion amplia de conjuntos de datos de resumen en ingles y ruso. En ingles aparecen XSum, BillSum, CNN-DailyMail, DialogSum, SAMSum y QMSum; en ruso destacan Gazeta, WikiLingua, XL-Sum, SAMSum RU (d0rj/samsum-ru), RuDialogSum v2, MLSUM, Curation Corpus RU y Reviews Russian, entre otros. Tambien figuran corpus conversacionales como Dolly 15k en sus versiones inglesa y rusa. La model card no detalla el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; la informacion disponible no permite confirmarlo.

## Capacidades

- Generacion de texto orientada a resumen abstractivo y extractivo en ingles y ruso.
- Resumen de dialogos conversacionales, incluidos ejemplos de turnos estilo SAMSum (intercambios entre dos hablantes).
- Formato de chat mediante plantillas con etiquetas de mensaje del tipo im_start/im_end, tal como muestran los ejemplos de la model card.
- Capacidad multilingue limitada a en y ru, sin cobertura declarada de otros idiomas.
- Capacidad general de generacion de texto (pipeline text-generation) heredada del modelo base conversacional Kroha-it-general.
- No se documenta soporte de tool calling, function calling, agentes, modo razonamiento (thinking), vision ni audio.

## Casos de uso

- Resumen de reuniones y actas en ruso: el modelo puede condensar transcripciones o dialogos de reunion en un resumen breve; los resultados declarados sobre RuDialogSum v2 (ROUGE-1 de 30,93) lo hacen apto para esa tarea cuando el dialogo esta en ruso.
- Resumen de chats de atencion al cliente: su especializacion en dialogue-summarization permite convertir conversaciones de soporte en notas de caso concisas, por ejemplo para registrar incidencias en un CRM.
- Condensacion de noticias periodisticas en ruso: los datos declarados sobre Gazeta (ROUGE-1 de 23,24) indican utilidad para generar titulares o entradillas de articulos.
- Resumen de articulos y notas internas: puede usarse en pipelines de documentacion para resumir informes extensos en ruso o ingles antes de almacenar el texto completo.
- Resumen de resenas y opiniones de usuarios: aunque los valores declarados en Reviews Russian son bajos (ROUGE-1 de 10,29), el modelo puede extraer la idea principal de conjuntos de opiniones para paneles de analitica.
- Generacion de resumenes en ingles de texto general: con resultados en XSum (ROUGE-1 de 29,00) y BillSum, es util para resumir noticias y documentos legislativos en ingles.
- Preprocesado para sistemas RAG: puede actuar como compresor de contexto, reduciendo la longitud de documentos antes de pasarlos a un modelo mayor y abaratando el coste de inferencia.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor del modelo (model-index de la model card), no verificados de forma independiente.

| Dataset | Idioma | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|---|
| WikiLingua (local test) | RU | 11,30 | 2,79 | 10,30 |
| Gazeta (local test) | RU | 23,24 | 7,76 | 17,02 |
| Mixed Summarization (local test) | RU | 18,83 | 7,07 | 14,75 |
| XL-Sum (local test) | RU | 17,39 | 4,89 | 14,40 |
| Curation Corpus RU (local test) | RU | 26,17 | 11,10 | 19,83 |
| SAMSum RU (local test) | RU | 30,25 | 9,88 | 25,31 |
| RuDialogSum v2 (local test) | RU | 30,93 | 10,60 | 26,56 |
| MLSUM (local test) | RU | 8,06 | 1,22 | 7,36 |
| HumArticles (local test) | RU | 21,50 | 14,78 | 19,52 |
| Reviews Russian (local test) | RU | 10,29 | 1,55 | 8,51 |
| XSum (local test) | EN | 29,00 | 8,45 | 22,62 |

Para BillSum (EN) el model-index aparece truncado en la informacion disponible y no se recogen sus valores. No hay comparacion con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: al tratarse de aproximadamente 71,7 millones de parametros en precision float32, el modelo requiere en torno a 300 MB de memoria para los pesos (coherente con el tamano de repositorio de 0,3 GB); en float16 o bfloat16 bajaría a unos 150 MB, y en cuantizacion de 8 o 4 bits a menos de 100 MB. No hay cuantizaciones GGUF publicadas, por lo que la inferencia con llama.cpp u Ollama no esta soportada de forma directa en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe en tarjetas de gama baja y en CPU.
- Cabe en GPU de consumo: si, incluida cualquier RTX de gama de entrada, y en portatiles con GPU integrada o incluso solo CPU.
- Opciones de despliegue: transformers con trust_remote_code por el uso de custom_code; vLLM u otras librerias de servicio necesitan soporte explicito para la arquitectura kroha_routed_norm, que no esta confirmado. No se dispone de versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponible; por el tamano reducido se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

La informacion disponible no incluye modelos comparables ni datos cuantitativos de alternativas de la misma categoria y tamano. A modo de referencia de categoria y tamano, existen modelos de resumen compactos en la familia de 70-80 millones de parametros (base de Kroha-it-general, modelos tipo T5-small o mT5-small, por ejemplo), pero no se dispone de sus resultados en los mismos datasets para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento en estos benchmarks |
|---|---|---|---|---|---|
| Kroha-summ | ~71,7 M | no disponible | CC-BY-4.0 | en, ru | Ver tabla de benchmarks declarada por el autor |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere custom_code y, por tanto, habilitar trust_remote_code: ejecuta codigo Python del repositorio al cargar el modelo, lo que exige auditar el codigo antes de usarlo en produccion.
- Cobertura bilingue limitada a ingles y ruso; cualquier otro idioma carece de evaluacion y probablemente degrade la calidad.
- Ausencia de datos sobre longitud de contexto, numero de expertos, parametros activos y regimen de entrenamiento: no se puede dimensionar con precision el coste por token en despliegue.
- Riesgo de alucinacion en resumenes: como cualquier modelo generativo de ~71,7 M de parametros, puede introducir informacion ausente del texto original, especialmente con documentos largos o fuera de dominio.
- Los resultados de benchmarks son declarados por el autor, no verificados (marcados como verified: false), y corresponden a splits locales test-compare-ru y test-compare-en de evaluacion propia, lo que impide compararlos directamente con cifras publicadas por terceros en los splits oficiales.
- Rendimiento muy heterogeneo segun dataset: MLSUM (ROUGE-1 de 8,06) y Reviews Russian (10,29) son muy por debajo de SAMSum RU o RuDialogSum (alrededor de 30), lo que sugiere que el modelo no funciona igual de bien en todos los dominios.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribucion al autor y no incluye garantia de aptitud para usos criticos.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para tareas que dependan de esas capacidades.
- Sin cuantizaciones GGUF/publicadas en la informacion disponible, lo que limita el despliegue en entornos que no usen transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d0rj/Kroha-summ
- Repositorio en Hugging Face: https://huggingface.co/d0rj/Kroha-summ/tree/main
- Modelo base: https://huggingface.co/d0rj/Kroha-it-general
- Datasets asociados (segun la model card): https://huggingface.co/datasets/IlyaGusev/gazeta, https://huggingface.co/datasets/IlyaGusev/gazeta, https://huggingface.co/datasets/d0rj/samsum-ru, https://huggingface.co/datasets/rcp-meetings/rudialogsum_v2, https://huggingface.co/datasets/reciTAL/mlsum, https://huggingface.co/datasets/GEM/wiki_lingua, https://huggingface.co/datasets/csebuetnlp/xlsum, https://huggingface.co/datasets/EdinburghNLP/xsum, https://huggingface.co/datasets/FiscalNote/billsum
- Perfil del autor: https://huggingface.co/d0rj
