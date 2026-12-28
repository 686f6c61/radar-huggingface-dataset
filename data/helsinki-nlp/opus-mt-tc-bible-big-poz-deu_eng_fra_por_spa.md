# Helsinki-NLP/opus-mt-tc-bible-big-poz-deu_eng_fra_por_spa

## Resumen

El modelo `opus-mt-tc-bible-big-poz-deu_eng_fra_por_spa` es un sistema de traduccion automatica neuronal desarrollado por el Grupo de Tecnologia del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Es un modelo transformer-big entrenado con Marian NMT y convertido a PyTorch para la libreria transformers de Hugging Face. Resuelve la traduccion desde un amplio conjunto de lenguas malayo-polinesias (codigo `poz`) hacia cinco lenguas europeas de destino: aleman, ingles, frances, portugues y espanol.

El interes principal esta en su cobertura: el modelo maneja mas de 180 codigos de idioma en el lado fuente, la mayoria lenguas de Indonesia, Filipinas, Oceania, el Pacifico y el sudeste asiatico, con recursos muy limitados. La seleccion de lengua destino se controla mediante un token delimitador al inicio de la frase, con etiquetas como la correspondiente a aleman, ingles, frances, portugues o espanol. Es una pieza practica para quienes necesitan traduccion de bajo recurso hacia lenguas de gran difusion sin depender de modelos propietarios.

Con aproximadamente 238 millones de parametros, un tamano de repositorio de 1,9 GB en safetensors y licencia Apache-2.0, el modelo es utilitario y facilmente desplegable en hardware modesto, aunque su calidad esta optimizada para el dominio de datos biblicos y el corpus Tatoeba, no para generacion libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 238.281.726 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales publicadas; el uso habitual con transformers admite conversion a float16/bfloat16, pero no hay datos verificados |
| Idiomas soportados | ~180 idiomas fuente malayo-polinesios (aai, ace, ban, bcl, ceb, fil, haw, iba, ilo, ind, jav, mg, msa, mri, smo, sun, tah, tgl, tot, war, entre otros) hacia 5 idiomas destino: deu, eng, fra, por, spa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tambien disponible en PyTorch para transformers); el modelo original se distribuye como paquete de Marian NMT |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder de tipo transformer-big, la configuracion grande de Marian NMT, una implementacion de traduccion automatica neuronal escrita en C++. Marian emplea atencion multi-cabeza estandar con pre-norm y se entrena tipicamente con learning rate calentado, dropout moderado y puesta en comun de tasas de atencion, aunque los hiperparametros exactos de este entrenamiento concreto no se detallan en la informacion disponible.

Los datos de entrenamiento proceden del corpus OPUS, con un pipeline de OPUS-MT-train. La fuente principal, segun el nombre del modelo, es la coleccion de datos biblicos paralelos usados en el proyecto OPUS y el Tatoeba Translation Challenge, con cobertura de HPLT bilingual data v1. El entrenamiento se realizo sobre la version de datos `opusTCv20230926max50+bt+jhubc` con fecha 2024-05-30, lo que indica un limite maximo de longitud de frases de 50 tokens y el uso de back-translation y de datos de conexion entre mudos (jhubc). No se documenta explicitamente en la informacion disponible si hubo ajuste por RLHF, DPO o aprendizaje por refuerzo.

## Capacidades

- Traduccion automatica desde unas 180 lenguas malayo-polinesias hacia aleman, ingles, frances, portugues y espanol.
- Seleccion de lengua destino mediante token delimitador en el texto fuente (formato `>>xxx<<`, donde `xxx` es el codigo de la lengua destino, por ejemplo el de aleman o espanol).
- Generacion de texto con estructura text-to-text, util para tareas derivadas de traduccion como parafraseo controlado en el par de lenguas soportado.
- Sin capacidad de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de vision ni audio.
- Sin modo de razonamiento explícito (no hay etiquetas think documentadas).
- Idiomas: amplia cobertura en el lado fuente, pero limitada a cinco lenguas destino europeas.

## Casos de uso

- Traduccion de contenido web multilingue hacia espanol: el modelo permite convertir paginas o fichas de producto redactadas en lenguas indonesias o filipinas (bahasa indonesia, javanes, cebuano, ilocano) a espanol mediante una llamada al modelo con el token de espanol al inicio de cada frase.
- Atencion al cliente en mercados del sudeste asiatico: para negocios que reciben consultas en lenguas locales y necesitan derivarlas al equipo en ingles o espanol, el modelo actua como capa de preprocesado de texto antes de pasar los tickets a un sistema de gestion.
- Traduccion de documentos eclesiasticos y textos biblícos: dado que el corpus de entrenamiento es predominantemente biblico, el modelo es especialmente adecuado para proyectos de publicacion religiosa que necesiten traducir contenido en lenguas del Pacifico hacia portugues o frances.
- Digitalizacion de patrimonio linguistico: instituciones que documentan lenguas de bajo recurso pueden usar el modelo para generar borradores de traduccion a ingles como paso previo a la revision humana, reduciendo el trabajo manual en corpus de cientos de miles de frases.
- Pipeline de investigacion en traduccion de bajo recurso: investigadores que trabajan con el Tatoeba Translation Challenge pueden reproducir la evaluacion BLEU 30,8 y chrF 0,48052 y usarlo como linea base contra modelos mas grandes o fine-tuned.
- Traduccion de subtitulos o transcripciones de video en lenguas del Pacifico: en flujos donde el material audiovisual llega en tongano, maori, samoano o fiyiano, el modelo permite obtener una version en ingles o espanol para subtitulado preliminar, con revision posterior.
- Integracion en aplicaciones de e-commerce transfronterizo: fichas de productos y preguntas frecuentes redactadas en tagalo, bahasa malayo o javanes pueden traducirse automaticamente a portugues o aleman para abrir nuevos mercados sin contratar traductores por idioma.

## Benchmarks y rendimiento

Los datos disponibles son los declarados por el autor en el model-index de la model card, evaluados sobre el conjunto `tatoeba-test-v2020-07-28-v2023-09-26` en la tarea de traduccion multi-multi:

| Conjunto | Tarea | Metrica | Valor |
|---|---|---|---|
| tatoeba-test-v2020-07-28-v2023-09-26 | Translation multi-multi | BLEU | 30,8 |
| tatoeba-test-v2020-07-28-v2023-09-26 | Translation multi-multi | chr-F | 0,48052 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los valores anteriores no estan verificados por un tercero (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: con 238 millones de parametros, la inferencia en float32 requiere aproximadamente 1 GB de VRAM; en float16 o bfloat16 alrededor de 500 MB, excluyendo el overhead de tokenizador y cache de atencion.
- GPU recomendadas: cualquier GPU consumer de la ultima decada es suficiente. Una RTX 3060, RTX 4060, RTX 4090, e incluso GPU integradas modernas pueden ejecutar el modelo en float16. Para despliegue por lotes de alto rendimiento se recomiendan A100, H100 o L40S.
- Cabe holgadamente en GPU consumer y en CPU: con cuantizacion a int8 el peso ronda los 250 MB, y en CPU con 8 nucleos se obtienen velocidades de decenas de frases por segundo en lotes pequenos.
- Opciones de despliegue: transformers con `MarianMTModel` y `MarianTokenizer` (soporte nativo), vLLM (no es su formato nativo, pero es posible servirlo como text2text-generation), TGI tambien puede servir modelos transformers con encoder-decoder, y opciones de conversion a ONNX o CTranslate2 para inferencia optimizada en CPU y GPU. llama.cpp y Ollama no soportan nativamente arquitectura Marian encoder-decoder en el momento de redactar esta ficha.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 238 M de parametros, en RTX 4090 se puede esperar procesar lotes de 32 frases en decenas de milisegundos, pero no hay datos verificados.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas fuente | Idiomas destino | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-bible-big-poz-deu_eng_fra_por_spa (este modelo) | 238 M | ~180 malayo-polinesios | 5 (deu, eng, fra, por, spa) | No disponible | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-bible-big-mul-deu_eng_fra_por_spa | No disponible en esta ficha | Multi-multi (mayor cobertura de familias) | 5 | No disponible | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-bible-big-poz-deu_eng_fra_por_spa (variantes pequenas como `poz-...`) | Menor que 238 M | ~180 malayo-polinesios | 5 | No disponible | Apache-2.0 | Hugging Face |
| NLLB-200 (Meta) | 600 M / 1.3 B / 3.3 B / 54 B | 200 idiomas | 200 idiomas | 512 tokens tipicamente | CC-BY-NC 4.0 (no comercial) | Hugging Face |

Las alternativas directas de la misma familia OPUS-MT comparten arquitectura y licencia, diferenciandose en la familia de lenguas fuente cubierta y en el tamano. Frente a NLLB-200, este modelo ofrece licencia permisiva (Apache-2.0) y menor coste de inferencia, a cambio de menor cobertura de idiomas destino y de un conjunto de entrenamiento mas acotado.

## Limitaciones y advertencias

- Sesgos y contenido potencialmente ofensivo: el modelo fue entrenado con datos publicos de OPUS y de la coleccion biblica paralela, que pueden contener contenido perturbador, ofensivo o estereotipos historicos y actuales.
- Riesgo de alucinacion: como todo modelo encoder-decoder entrenado en dominio biblico, puede generar traducciones plausibles pero incorrectas en dominios tecnicos, legales o medicos.
- Limitaciones de contexto: no se documenta el contexto maximo; en los pipelines de entrenamiento se uso un limite de 50 tokens, por lo que las frases largas o parrafos completos pueden degradar la calidad.
- Limitaciones de idioma: el modelo solo traduce hacia 5 lenguas europeas y no soporta direccion inversa (deu/eng/fra/por/spa hacia lenguas poz). Ademas, la seleccion de lengua destino debe realizarse correctamente mediante el token delimitador adecuado; sin el, el modelo puede comportarse de forma impredecible o emitir el token `>>xxx<<`.
- Restricciones de licencia: licencia Apache-2.0, que permite uso comercial, modificacion y redistribucion con atribucion y manteniendo aviso de licencia; no incluye garantias.
- Caveats para produccion: la calidad BLEU 30,8 corresponde a la tarea multi-multi de Tatoeba, un dominio cercano al entrenamiento (corpus biblico y Tatoeba); el rendimiento real sobre textos de negocio, tecnicos o coloquiales puede ser sustancialmente inferior. Se recomienda evaluacion especifica por idioma y dominio antes de desplegar.
- Sin datos publicados de cuantizacion oficial:any uso de int8/int4 implicara una calidad no validada por el autor.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-poz-deu_eng_fra_por_spa
- Modelo original (paquete MarianNMT): https://object.pouta.csc.fi/Tatoeba-MT-models/poz-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30.zip
- Panel OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/poz-deu%2Beng%2Bfra%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-05-30
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- A massively parallel Bible corpus: https://aclanthology.org/L14-1215/
- Framework Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Articulo sobre sesgos en modelos de lenguaje (Sheng et al., 2021): https://aclanthology.org/2021.acl-long.330.pdf
- Articulo sobre riesgos en modelos de lenguaje (Bender et al., 2021): https://dl.acm.org/doi/pdf/10.1145/3442188.3445922
