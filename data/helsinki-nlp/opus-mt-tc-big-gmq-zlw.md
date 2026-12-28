# Helsinki-NLP/opus-mt-tc-big-gmq-zlw

## Resumen

opus-mt-tc-big-gmq-zlw es un modelo de traduccion automatica neuronal (NMT) desarrollado por el Grupo de Tecnologia del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde lenguas nordicas (danes, noruego bokmal y sueco) hacia lenguas eslavas occidentales (checo y polaco), e incluye el islandes como lengua fuente en las evaluaciones publicadas. El modelo forma parte de la familia "tc-big" (Tatoeba Challenge, variante grande), entrenada con Marian NMT y convertida a PyTorch para su uso con la libreria transformers.

Con 236.341.401 parametros (unos 236 millones) y un repositorio de 2,5 GB, es un modelo encoder-decoder de traduccion de tipo transformer-big, de tamano moderado pero superior a las variantes "base" de OPUS-MT. Su relevancia radica en que cubre combinaciones de lenguas poco representadas en modelos comerciales (danes-checo, noruego-checo, sueco-polaco, islandes-checo) con licencia permisiva (Apache 2.0 o CC-BY 4.0) y pesos abiertos en safetensors, lo que permite desplegarlo en infraestructura propia sin dependencias de APIs de terceros.

La model card no especifica la longitud de contexto soportada ni los datos exactos de entrenamiento; se trata de un modelo especializado en traduccion frase a frase, no de un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 236.341.401 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en punto flotante; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Lenguas fuente: danes (dan), noruego bokmal (nob), sueco (swe); en evaluacion tambien islandes (isl). Lenguas destino: checo (ces) y polaco (pol) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch; el repositorio tambien declara compatibilidad con TensorFlow (tf) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder de Marian NMT, configuracion "big" (mayor numero de capas y dimension de modelo que las variantes base de OPUS-MT). Fue entrenado originalmente con el framework Marian, implementado en C++, y posteriormente convertido a PyTorch para integrarse en la libreria transformers de Hugging Face bajo la clase MarianMT. Emplea etiquetas de idioma destino al inicio del texto fuente con el formato `>>id<<` (por ejemplo, `>>ces<<` o `>>pol<<`) para seleccionar el idioma de salida, una tecnica estandar en los modelos multilingues de OPUS-MT.

Los datos de entrenamiento proceden del corpus OPUS (https://opus.nlpl.eu/) y las tuberias de entrenamiento de OPUS-MT-train. La model card no detalla el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO; tampoco documenta innovaciones como decodificacion especulativa o atencion lineal. El entrenamiento corresponde a la version `opusTCv20210807_transformer-big_2022-08-03`, publicada el 3 de agosto de 2022.

## Capacidades

- Traduccion automatica de texto entre lenguas nordicas (danes, noruego bokmal, sueco; islandes en evaluacion) y eslavas occidentales (checo, polaco).
- Generacion de texto tipo text-to-text, orientada exclusivamente a tareas de traduccion.
- Seleccion de idioma destino mediante etiquetas `>>id<<` al inicio de la frase fuente; la model card lista como etiquetas destino validas `>>ces<<`, `>>csb<<`, `>>czk<<`, `>>dsb<<`, `>>hsb<<`, `>>pol<<`, `>>pox<<`, `>>slk<<` y `>>szl<<`.
- Uso multilingue en un unico modelo (varias lenguas fuente y dos lenguas destino principales), lo que evita mantener un checkpoint por par de idiomas.
- No dispone de tool calling, function calling, soporte de agentes, modo de razonamiento, vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica nordica a checo o polaco: util en equipos de producto que mantienen manuales en danes o sueco y necesitan versiones en lenguas eslavas sin coste de API.
- Localizacion de sitios web y tiendas electronicas: el modelo traduce cadenas cortas de interfaz y descripciones de producto entre los pares cubiertos, con inferencia local y licencia permisiva.
- Procesamiento de corpus de investigacion: investigadores en linguistica comparada o estudios de traduccion pueden traducir muestras de corpus nordicos al checo o polaco con un modelo abierto y reproducible (Marian/transformers).
- Traduccion de correspondencia y soporte interno: empresas con sedes en paises nordicos y eslavos pueden integrar el modelo en pipelines de atencion interna para pre-traducir tickets o correos antes de la revision humana.
- Subtitulado y transcripcion localizados: como paso intermedio en pipelines de video, traduciendo guiones o transcripciones del danes, noruego o sueco al checo y al polaco.
- Evaluacion comparativa de sistemas NMT: por su inclusion en Tatoeba Challenge y OPUS-MT, sirve como linea base abierta frente a modelos comerciales en pares de lenguas de bajos recursos.
- Traduccion por lotes sin conexion: al ser un modelo de 236 millones de parametros y pesos abiertos, puede ejecutarse en infraestructura propia sin salida de datos, algo relevante para documentos sensibles.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index de la model card (no verificados) son:

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| dan-ces | flores101-devtest | 26,7 | 0,54065 |
| dan-pol | flores101-devtest | 18,8 | 0,48389 |
| isl-ces | flores101-devtest | 17,7 | 0,43582 |
| isl-pol | flores101-devtest | 13,9 | 0,41929 |
| nob-ces | flores101-devtest | 22,3 | 0,50336 |
| nob-pol | flores101-devtest | 16,3 | 0,46130 |
| swe-ces | flores101-devtest | 25,7 | 0,53188 |
| swe-pol | flores101-devtest | 18,6 | 0,48163 |
| swe-pol | tatoeba-test-v2021-08-07 | 46,2 | 0,66326 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), ya que el modelo es exclusivamente de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 236 millones de parametros en punto flotante de 32 bits, el modelo ocupa aproximadamente 1 GB de pesos; en FP16, en torno a 0,5 GB. Sumando estados de atencion y buffers, cabe comodamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: funciona en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y tambien en GPUs de datacenter (A100, H100) donde el coste principal sera el throughput, no la memoria.
- Cabe en GPU consumer y tambien en CPU: al tratarse de un modelo de ~236M de parametros, es viable la inferencia en CPU para cargas por lotes.
- Opciones de despliegue: transformers (clase MarianMT), servidores de inferencia compatibles con transformers; el repo declara `endpoints_compatible`. No se documentan en la informacion disponible recetas especificas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma familia o pares de idiomas (por ejemplo, otras variantes OPUS-MT gmq-zlw o modelos comerciales de traduccion), por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, dentro del propio proyecto OPUS-MT existen variantes "base" y "big" para el mismo par gmq-zlw; este checkpoint corresponde a la variante "big".

## Limitaciones y advertencias

- Sesgos y contenido: la model card advierte de que el modelo se entrena con conjuntos de datos publicos que pueden contener contenido perturbador, ofensivo y estereotipos historicos y actuales; no se documentan mitigaciones especificas.
- Riesgo de alucinacion y errores de traduccion: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas, especialmente en frases largas o dominios especializados; se recomienda revision humana en contextos criticos.
- Limitaciones de idioma: solo cubre las lenguas fuente y destino indicadas; el islandes aparece en las evaluaciones pero no se lista entre las lenguas fuente declaradas en la model card, por lo que su soporte puede ser menos fiable. La model card no detalla el comportamiento fuera de dominio ni la calidad en texto con ruido.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0 o CC-BY 4.0; en ambos casos se permite uso comercial, pero CC-BY 4.0 exige atribucion. Conviene verificar cual de las dos licencias se aplica al uso previsto.
- Caveats para produccion: no se documenta la longitud maxima de secuencia, la estrategia de tokenizacion ni el rendimiento en textos muy largos; para documentos extensos sera necesario segmentar. El modelo esta orientado a traduccion y no debe usarse para generacion libre, razonamiento ni tareas de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-zlw
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README de OPUS-MT gmq-zlw (Tatoeba Challenge): https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/gmq-zlw/README.md
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Marian NMT: https://marian-nmt.github.io/
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Corpus OPUS: https://opus.nlpl.eu/
- Modelo original (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/gmq-zlw/opusTCv20210807_transformer-big_2022-08-03.zip
