# Helsinki-NLP/opus-mt-tc-big-zle-itc

## Resumen

`Helsinki-NLP/opus-mt-tc-big-zle-itc` es un modelo de traduccion automatica neuronal desarrollado por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP) dentro de la familia OPUS-MT. Forma parte de la coleccion `tc-big`, una linea de modelos Marian de mayor capacidad entrenados con corpus multilingues masivos del proyecto OPUS. El modelo traduce entre lenguas eslavas orientales (belaruso, ruso, ucraniano) y lenguas italo-romances (catalan, espanol, frances, gallego, italiano, portugues, rumano), ademas de variantes como asturiano y occitano en el lado romance.

El modelo resuelve el problema de la traduccion multilingue de muchos a muchos en un unico checkpoint, evitando desplegar un modelo separado por par de idiomas. Con 239 millones de parametros y una arquitectura transformer encoder-decoder de tipo Marian, ofrece un equilibrio entre calidad (es la variante "big" frente a las variantes base de OPUS-MT) y coste de inferencia. La ficha se actualizo en diciembre de 2026 y el modelo acumula 107 descargas en el Hub.

Su relevancia practica radica en que cubre pares de idiomas con recursos limitados (belaruso, gallego, asturiano, occitano) que rara vez tienen modelos dedicados de calidad, y lo hace con licencia Apache 2.0 en los pesos, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), con atencion y embeddings posicionales sinusoidales |
| Parametros totales | 239.360.026 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (los modelos Marian trabajan tipicamente a nivel de frase; la model card no declara longitud de contexto) |
| Tipos de cuantizacion | No disponible de forma oficial; al ser safetensors/PyTorch es convertible a int8 y cuantizacion dinamica con herramientas estandar |
| Idiomas soportados | Belaruso (be), catalan (ca), espanol (es), frances (fr), gallego (gl), italiano (it), portugues (pt), rumano (ro), ruso (ru), ucraniano (uk); la model card declara resultados adicionales hacia asturiano y occitano |
| Licencia | Apache 2.0 (pesos); la model card declara tambien CC-BY-4.0 sobre los datos/salidas |
| Formato de pesos | safetensors, PyTorch (bin), TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estandar optimizado para traduccion automatica neuronal. Cuenta con 239,4 millones de parametros, lo que lo situa en la gama "big" de OPUS-MT. La traduccion se controla mediante tokens de idioma origen y destino en la entrada (`>>id<<`), lo que permite usar un unico checkpoint para todos los pares eslavo-oriental a italo-romance.

El entrenamiento se realizo con datos del proyecto OPUS, un agregador de corpus paralelos de multiples fuentes (entre ellas OpenSubtitles, Europarl, TED, JW300 y otros). La nomenclatura `tc-big` indica que se trata de un entrenamiento con transferencia a nivel de transformador y mayor presupuesto computacional que las variantes base. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion final del dataset, ni si se aplico RLHF o DPO (con modelos de traduccion clasicos se usa habitualmente entrenamiento supervisado, pero no se confirma en la model card).

## Capacidades

- Traduccion automatica de muchos a muchos entre lenguas eslavas orientales (be, ru, uk) y lenguas italo-romances (ca, es, fr, gl, it, pt, ro), con resultados adicionales hacia asturiano y occitano.
- Traduccion bidireccional: permite eslavo-oriental hacia italo-romance y viceversa dentro de los pares cubiertos.
- Generacion de texto por secuencias (task `text2text-generation`), lo que permite usarlo tambien para tareas relacionadas como parafraseo controlado o normalizacion de texto.
- Diarizacion de idioma de entrada/salida via tokens `>>id<<`, incluyendo pares directos e indirectos mediante pivote.
- No soporta tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (no utiliza etiquetas think).
- No soporta vision, audio ni multimodalidad.
- Capacidad multilingue restringida a los 10 idiomas declarados (mas asturiano y occitano en evaluacion; ojo: el modelo puede no estar entrenado formalmente para estos dos ultimos).

## Casos de uso

- Traduccion de documentacion tecnica entre rusas, ucraniano o belaruso y espanol, catalan, portugues o italiano: el modelo permite un pipeline unico para todos los pares, evitando mantener N checkpoints por idioma.
- Subtitulado y localizacion de audiovisual: la cobertura de pares eslavo-romance y la naturaleza de los datos OPUS (dominados por OpenSubtitles) hacen al modelo adecuado para traducir dialogos con registro coloquial.
- Soporte multilingue en aplicaciones de comercio electronico de Europa del Este hacia Europa Occidental: permite traducir fichas de producto, resenas y consultas de clientes desde un solo endpoint.
- Traduccion de contenido para ONG y organizaciones humanitarias que gestionan informacion en ucraniano o ruso hacia idiomas de la UE (espanol, frances, italiano, portugues): el modelo reduce el coste frente a APIs comerciales y permite ejecucion on-premise por la licencia Apache 2.0.
- Procesamiento por lotes en corpus de investigacion o analisis de opinion: combinado con SentencePiece para tokenizacion y generacion por lotes, permite traducir grandes volumenes en CPU o GPU de forma economicamente eficiente.
- Normalizacion de texto y preprocesado en pipelines de NLP: al ser un encoder-decoder seq2seq, puede usarse para reescritura o normalizacion linguistica controlada antes de pasar a otros modelos (clasificacion, resumen, RAG).
- Traduccion de contenido de bajo recurso (gallego, asturiano, occitano): pares poco cubiertos por APIs comerciales que pueden resolverse con este checkpoint.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `flores101-devtest` (BLEU / chr-F):

| Par | BLEU | chr-F |
|---|---|---|
| bel-cat | 16,8 | 0,48374 |
| bel-fra | 19,4 | 0,51278 |
| bel-glg | 15,3 | 0,45665 |
| bel-ita | 14,6 | 0,47204 |
| bel-por | 17,3 | 0,49561 |
| bel-ron | 14,9 | 0,46315 |
| bel-spa | 15,3 | 0,46011 |
| rus-ast | 13,6 | 0,45411 |
| rus-cat | 28,3 | 0,55262 |
| rus-fra | 32,9 | 0,59498 |
| rus-glg | 23,5 | 0,51668 |
| rus-ita | 22,7 | 0,52402 |
| rus-oci | 12,9 | 0,42301 |
| rus-por | 31,4 | 0,58045 |
| rus-ron | 24,7 | 0,52560 |
| rus-spa | 21,8 | 0,50622 |
| ukr-ast | 14,1 | 0,45629 |
| ukr-cat | 29,5 | 0,56383 |

El corte de los datos proporcionados termina en `ukr-fra`; el resto de pares ukr-* no estan disponibles en la informacion entregada. No se han publicado en la informacion disponible comparativas con modelos similares dentro de la model card.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 960 MB de pesos (239M parametros x 4 bytes), con overhead de activaciones para secuencias de frases tipicas; cabe comodamente en GPU consumer.
- Inferencia en FP16/BF16: aproximadamente 480 MB de pesos; recomendado en GPU.
- Inferencia cuantizada a int8: aproximadamente 240-300 MB, viable en CPU con buenas tasas de frases por segundo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). En la practica el cuello de botella es el throughput de proceso, no la memoria.
- Cabe en GPU consumer (RTX 3060, RTX 4060, RTX 4090) y en CPU moderna con AVX2 para lotes pequenos o medianos.
- Opciones de despliegue: `transformers` (con `MarianMTModel` y `MarianTokenizer`), servidores de inferencia con `optimum` / ONNX Runtime, y contenedores de `text-generation-inference` no aplicables (es text2text, usar `vLLM` no aplica; usar `transformers` server o `Optimum` + `FastAPI`). Convertible a CTranslate2 para optimizacion de inferencia.
- Latencia y throughput: no disponible en la informacion proporcionada. Como referencia general para modelos Marian de ~240M en GPU consumer, el throughput suele situarse en cientos a miles de frases cortas por segundo, pero este dato no esta verificado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | Licencia | Contexto |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-zle-itc | 239M | be, ru, uk <-> ca, es, fr, gl, it, pt, ro (+ast, oci) | Apache 2.0 / CC-BY-4.0 | No disponible |
| Helsinki-NLP/opus-mt-tc-big-zle-zle | No disponible en esta ficha | eslavo oriental <-> eslavo | Apache 2.0 | No disponible |
| Helsinki-NLP/opus-mt-tc-big-itc-itc | No disponible en esta ficha | italo-romance <-> italo-romance | Apache 2.0 | No disponible |
| NLLB-200-distilled-600M (Meta) | 600M | 200 idiomas | CC-BY-NC 4.0 (no comercial) | ~512 tokens |
| No disponible para comparativa directa con benchmarks | - | - | - | - |

El modelo se distingue de otros OPUS-MT por cubrir dos familias linguisticas (eslava oriental e italo-romance) en un unico checkpoint, lo que reduce la infraestructura frente a usar modelos `zle-*` e `itc-*` por separado. Frente a NLLB, la licencia Apache 2.0 del OPUS-MT es mas permisiva para produccion comercial, a costa de una cobertura linguistica mucho menor.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre corpus OPUS (dominados por subtitulos y textos institucionales), puede heredar sesgos de genero, nacionalidad y registro de esas fuentes.
- Riesgo de alucinacion: aunque menor que en LLM generativos, los modelos NMT pueden omitir, duplicar o inventar fragmentos en frases muy largas o ruidosas; conviene segmentar por frase.
- Contexto: Marian trabaja tipicamente a nivel de frase. No hay longitud de contexto declarada; los textos largos deben trocearse.
- Cobertura: solo los 10 idiomas declarados estan cubiertos oficialmente; asturiano y occitano aparecen en los benchmarks pero no en la lista de idiomas del modelo, por lo que su soporte no esta garantizado.
- Licencia: Apache 2.0 en pesos y CC-BY-4.0 declarada en la model card; revisar la atribucion requerida para los datos/salidas.
- Produccion: la model card no documenta calidad por registro, ni evaluacion en dominios tecnicos o juridicos; validar con conjunto de test propio.
- El modelo se actualizo en diciembre de 2026 pero fue creado en agosto de 2022: revisar si el tokenizador o las dependencias de transformers han cambiado.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zle-itc
- Repositorio OPUS-MT de Helsinki-NLP: https://github.com/Helsinki-NLP/OPUS-MT
- Proyecto OPUS: https://opus.nlpl.eu/
- Paper Marian: Junczys-Dowmunt et al., "Marian: Fast Neural Machine Translation in C++" (arXiv:1804.00344)
- Paper OPUS-MT: Tiedemann y Thottingal, "OPUS-MT - Building open translation services for the World" (EAMT 2020)
- Dataset FLORES-101: https://github.com/facebookresearch/flores
