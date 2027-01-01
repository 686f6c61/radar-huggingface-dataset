# Helsinki-NLP/opus-mt-tc-big-itc-he

## Resumen

opus-mt-tc-big-itc-he es un modelo de traduccion automatica neuronal desarrollado por el grupo de tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde varias lenguas italicas (catalan, frances, gallego, italiano, portugues, rumano y espanol, ademas de ladino en latin) hacia hebreo, cubriendo por tanto pares como es-he, fr-he, ca-he, it-he, pt-he, gl-he y ro-he. Forma parte de la rama de modelos "big" de la variante OPUS-MT-tc, entrenada con el dataset OPUSTCv20210807 en agosto de 2022.

El modelo emplea la arquitectura transformer encoder-decoder de Marian NMT, implementada originalmente en C++ y convertida a PyTorch mediante la libreria transformers de Hugging Face. Cuenta con aproximadamente 239 millones de parametros (segun los metadatos del Hub) y un repositorio de 2,5 GB en formato safetensors, e incorpora etiquetas de idioma de origen para enrutar las ocho lenguas fuente hacia el hebreo como destino. Su relevancia practica radica en que ofrece una alternativa madura, ligera y con licencia permisiva (Apache 2.0 o CC-BY 4.0) para traducir hacia hebreo desde las principales lenguas ibericas e italicas, un par con cobertura relativamente escasa en otros sistemas abiertos.

La evaluacion publicada por el autor, sobre FLORES-101 devtest y Tatoeba, situa los mejores resultados en la direccion portugues-hebreo (BLEU 24,4) y frances-hebreo (BLEU 23,2), mientras que espanol-hebreo obtiene el BLEU mas bajo en FLORES (16,5), aunque en Tatoeba alcanza 44,5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 239.000.251 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Fuente: ca, es, fr, gl, it, pt, ro (y lad en latin); destino: he |
| Licencia | Apache 2.0 y CC-BY 4.0 |
| Formato de pesos | safetensors (tambien pytorch y tf) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder completa (no Mixture of Experts ni SSM) del tipo "transformer-big" de Marian NMT. Marian es una implementacion de traduccion automatica neuronal en C++ eficiente, y estos pesos se han convertido a PyTorch para su uso con la clase MarianMT de transformers. El modelo utiliza etiquetas de idioma de origen (entre las ocho lenguas italicas disponibles) para seleccionar la direccion de traduccion hacia hebreo, de modo que un unico checkpoint cubre todos los pares itc-he.

El entrenamiento se construyo a partir de los corpus paralelos del proyecto OPUS, con datos del dataset OPUSTCv20210807 y el pipeline OPUS-MT-train. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de refinamiento como RLHF o DPO; en la informacion disponible esos detalles figuran como no disponibles. El modelo se publico el 3 de agosto de 2022 y la ficha del Hub se actualizo el 28 de diciembre de 2026.

## Capacidades

- Traduccion de texto de ca, es, fr, gl, it, pt y ro hacia hebreo (tambien reconoce ladino en latin).
- Generacion de texto mediante el pipeline text2text-generation: recibe texto fuente y devuelve la traduccion.
- Enrutamiento multilingue por etiquetas de idioma de origen, lo que permite usar un solo checkpoint para los ocho pares de idiomas.
- Uso directo con la libreria transformers (clases MarianMT) y compatibilidad con endpoints de Hugging Face.
- No dispone de capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento con etiquetas think; es un modelo puramente dedicado a la traduccion.

## Casos de uso

- Localizacion de contenidos para mercado israeli: traducir articulos, documentacion de producto o interfaces de usuario desde catalan, frances, italiano, portugues o espanol hacia hebreo con un unico modelo desplegado, aprovechando que el par espanol-hebreo y frances-hebreo tienen resultados razonables en Tatoeba (BLEU 44,5 y 39,6 respectivamente).
- Atencion al cliente multilingue: traducir automaticamente mensajes de usuarios hispanohablantes, catalanohablantes o portuguesohablantes al hebreo para que un agente o un flujo de soporte los procese, dado que el modelo mantiene un rendimiento estable en frases cortas (Tatoeba) aunque menor en texto de dominio abierto (FLORES).
- Traduccion de documentacion tecnica y legal de bajo riesgo: procesar manuales, fichas regulatorias o correspondencia interna de las lenguas romances hacia hebreo, con revision humana posterior, usando un modelo de 239 millones de parametros que cabe en una sola GPU comercial.
- Pipelines batch de traduccion masiva: integrar el modelo en scripts de procesamiento offline para traducir grandes volumenes de correos, ticketes o registros a hebreo, aprovechando su licencia permisiva y su formato safetensors compatible con transformers.
- Investigacion en traduccion automatica de bajos recursos: usar opus-mt-tc-big-itc-he como linea base de referencia para el par itc-hebreo, con resultados publicados en FLORES-101 y Tatoeba que permiten reproducir comparaciones.
- Traduccion inversa asistida en herramientas de transcripcion: cuando se dispone de un sistema que deba devolver contenido en hebreo a usuarios europeos, este modelo actua como componente de traduccion dentro de una cadena mas amplia (por ejemplo, transcripcion en hebreo seguida de traduccion a espanol mediante el checkpoint complementario he-itc).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados) en la model card:

| Direccion | Dataset | BLEU | chr-F |
|---|---|---|---|
| cat-heb | flores101-devtest | 23,0 | 0,52457 |
| fra-heb | flores101-devtest | 23,2 | 0,52953 |
| glg-heb | flores101-devtest | 20,8 | 0,50918 |
| ita-heb | flores101-devtest | 18,3 | 0,49007 |
| por-heb | flores101-devtest | 24,4 | 0,53906 |
| ron-heb | flores101-devtest | 22,1 | 0,52103 |
| spa-heb | flores101-devtest | 16,5 | 0,47646 |
| fra-heb | tatoeba-test-v2021-08-07 | 39,6 | 0,60539 |
| ita-heb | tatoeba-test-v2021-08-07 | 40,0 | 0,60264 |
| por-heb | tatoeba-test-v2021-08-07 | 44,4 | 0,63087 |
| spa-heb | tatoeba-test-v2021-08-07 | 44,5 | 0,63883 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo dedicado exclusivamente a traduccion.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 2,5 GB en safetensors; con pesos en precision completa (fp32) se rondan los 3-4 GB durante la inferencia, y en fp16 requiere aproximadamente 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM, incluidas RTX 3060, RTX 4070, RTX 4090, A10, A100 o H100; tambien funciona en CPU para cargas batch moderadas.
- Cabe en GPU de consumo: si, el modelo es apto para GPUs de consumo actuales (16 GB o mas sobran; 8 GB son suficientes).
- Opciones de despliegue: transformers (MarianMT) en Python, endpoints de Hugging Face, exportacion a ONNX y despliegue con servidores de inferencia que soporten modelos Marian; llama.cpp, Ollama o vLLM no estan indicados en la informacion disponible para este modelo.
- Latencia y throughput: no disponibles; al ser un modelo de 239 millones de parametros se espera una inferencia rapida por secuencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas fuente -> destino | Contexto | BLEU (FLORES) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| opus-mt-tc-big-itc-he | 239 M | ca, es, fr, gl, it, pt, ro -> he | No disponible | 16,5-24,4 | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| opus-mt-tc-big-he-itc (presunto modelo inverso del proyecto) | No disponible | he -> lenguas italicas | No disponible | No disponible | No disponible | No disponible |
| Otros modelos neurales de traduccion al hebreo | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos suficientes para comparar con modelos de terceros; la comparativa se limita al propio proyecto OPUS-MT, y los datos del modelo inverso no estan disponibles en la informacion disponible.

## Limitaciones y advertencias

- Sesgo y calidad desigual por idioma: los resultados en FLORES varian desde BLEU 16,5 en espanol-hebreo hasta 24,4 en portugues-hebreo, lo que muestra un rendimiento claramente inferior en espanol de dominio abierto y en italiano (18,3). Debe considerarse como limitacion al elegir el par de idiomas.
- Riesgo de alucinacion y errores en dominios especializados: al ser un modelo pequeno (239 millones de parametros) entrenado sobre OPUS, la terminologia tecnica, juridica o medica puede traducirse de forma imprecisa; se recomienda revision humana.
- Limitaciones de contexto: la longitud maxima de contexto no esta documentada en la informacion disponible, por lo que no se garantiza el procesamiento fiable de textos muy largos sin segmentacion previa.
- Cobertura limitada: el modelo solo traduce hacia hebreo y desde las lenguas italicas listadas; no traduce otros idiomas, ni direcciones distintas (por ejemplo, hebreo hacia espanol) sin un modelo complementario.
- Restricciones de licencia: Apache 2.0 o CC-BY 4.0 permiten uso comercial, pero debe cumplirse la condicion de atribucion de la licencia CC-BY 4.0 cuando se use bajo esa opcion.
- Datos de evaluacion declarados por el autor y no verificados (columna verified: false en el model-index); los resultados de Tatoeba corresponden a frases cortas y no reflejan el comportamiento en documentos largos.
- Fecha del modelo: el entrenamiento es de agosto de 2022; pueden existir modelos mas recientes con mejor rendimiento para estos pares de idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-he
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Pipeline OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
- Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Documentacion de MarianMT en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- README del par itc-heb: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/itc-heb/README.md
- Peso original: https://object.pouta.csc.fi/Tatoeba-MT-models/itc-heb/opusTCv20210807_transformer-big_2022-08-03.zip
