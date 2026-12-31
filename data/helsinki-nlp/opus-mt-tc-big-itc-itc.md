# Helsinki-NLP/opus-mt-tc-big-itc-itc

## Resumen

`opus-mt-tc-big-itc-itc` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion Language Technology de la Universidad de Helsinki (Helsinki-NLP). Pertenece a la familia OPUS-MT, en concreto a la variante "tc-big" entrenada con corpora OPUS y con capacidad de traduccion multilingue dentro del grupo de lenguas iberorromances e italorromances (codigo `itc`), incluyendo asturiano, catalan, espanol, frances, gallego, italiano, ladino, occitano, piamontes, portugues y rumano.

El modelo resuelve el problema de la traduccion automatica de alta calidad entre lenguas romances de recursos medios y bajos, un escenario donde los modelos comerciales generalistas suelen rendir peor. Con 212,5 millones de parametros, es lo bastante grande como para competir con sistemas especializados por par de lenguas, pero lo bastante compacto para desplegarse en una unica GPU de consumo.

Su relevancia actual radica en que sigue siendo una referencia reproducible y con licencia permisiva (Apache 2.0 / CC-BY 4.0) para traduccion multilingue entre lenguas ibericas, util en pipelines de localizacion, preservacion linguistica de lenguas minoritarias y evaluacion comparativa frente a modelos neuronales mas recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian NMT) |
| Parametros totales | 212.522.451 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (los modelos Marian suelen trabajar con secuencias de hasta 512 tokens, pero el dato no aparece en la model card) |
| Tipos de cuantizacion | No disponible (pesos en fp32/fp16; cuantizacion a 8 bits o 4 bits es posible con herramientas externas pero no se documenta) |
| Idiomas soportados | ast, ca, es, fr, gl, it, lad, oc, pms, pt, ro |
| Licencia | Apache 2.0 y CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |
| Tarea | Traduccion (text2text-generation) |
| Tamano del repositorio | 2,3 GB |
| Fecha de creacion | 12 de agosto de 2022 |
| Ultima actualizacion | 28 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian NMT, un transformer encoder-decoder estandar para traduccion automatica neuronal, con atencion multi-cabeza y decodificacion autoregresiva. Es la variante `big` de la familia OPUS-MT, lo que implica un mayor numero de capas y dimensiones de embedding que las variantes `base` (de ahi los 212,5 millones de parametros). El sufijo `tc` indica "transformer con copia" o entrenamiento con tecnicas de traduccion condicionada por token de idioma, y `itc-itc` indica que el par de grupos linguisticos de origen y destino es el mismo conjunto italo-iberorromance, permitiendo traduccion cruzada entre los 11 idiomas listados.

El entrenamiento se realizo sobre la coleccion de corpus abiertos OPUS, compuesta por memorias de traduccion de dominios heterogeneos (textos legislativos, subtitulos, documentacion tecnica, textos biblicos y contenidos web). No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (en modelos seq2seq clasicos de Marian no suelen emplearse). El modelo incorpora tokens de idioma en la entrada para condicionar el idioma de destino, lo que permite un unico checkpoint para todos los pares de lenguas.

## Capacidades

- Traduccion automatica multilingue entre los 11 idiomas iberorromances e italorromances soportados, en cualquier direccion.
- Traduccion de secuencias completas con alineacion implicita mediante atencion encoder-decoder.
- Manejo de lenguas de bajos recursos como asturiano, ladino, occitano y piamontes, con cobertura limitada pero presente en los datos de entrenamiento.
- Salida en texto plano; no admite tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento ni capacidades de vision o audio.
- Capacidad multilingue restringida al conjunto de lenguas romance indicado; no traduce a ingles ni a lenguas no romances.
- Capacidad de traduccion bidireccional entre todos los pares cubiertos por los 11 codigos ISO listados.

## Casos de uso

- Localizacion de sitios web y aplicaciones para mercados ibericos: el modelo puede traducir cadenas de interfaz y contenido editorial entre espanol, catalan, gallego, portugues, italiano y frances dentro de un mismo pipeline, usando tokens de idioma para seleccionar el destino.
- Preservacion y difusion de lenguas minoritarias: traduccion de contenidos desde y hacia asturiano, ladino, occitano y piamontes, utiles para proyectos de revitalizacion linguistica, editoriales regionales y administraciones publicas con competencias en lenguas cooficiales.
- Subtitulado y transcripcion de contenido audiovisual: integracion en pipelines de post-produccion para traducir subtitulos entre lenguas romances, aprovechando la calidad en pares como catalan-frances (BLEU 38,4) y catalan-portugues (37,7).
- Atencion al cliente multilingue en la peninsula iberica: generacion de respuestas automatizadas o traduccion de tickets entre espanol, catalan, gallego y portugues en un unico modelo, lo que simplifica el despliegue en comparacion con mantener un modelo por par.
- Traduccion de documentacion tecnica y juridica: uso en pipelines de traduccion asistida por ordenador (CAT) para traducir manuales, contratos y normativa entre las lenguas cubiertas, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Investigacion en traduccion automatica de bajos recursos: benchmark reproducible y de codigo abierto para comparar tecnicas de adaptacion (fine-tuning, cuantizacion, destilacion) sobre pares de lenguas como asturiano-occitano (BLEU 20,6) o asturiano-espanol (BLEU 21,2).
- Traduccion de contenidos en ONG y administraciones: entidades que operan en comunidades bilingues o trilingues pueden desplegar el modelo en infraestructura propia sin depender de APIs externas de pago.

## Benchmarks y rendimiento

Resultados declarados por el autor en `flores101-devtest` (BLEU / chr-F) para los pares documentados:

| Par | BLEU | chr-F |
|---|---|---|
| ast-cat | 31,8 | 0,57870 |
| ast-fra | 31,1 | 0,56761 |
| ast-glg | 27,9 | 0,55161 |
| ast-ita | 22,1 | 0,51764 |
| ast-oci | 20,6 | 0,49545 |
| ast-por | 31,5 | 0,57347 |
| ast-ron | 24,8 | 0,52317 |
| ast-spa | 21,2 | 0,49741 |
| cat-ast | 24,7 | 0,56754 |
| cat-fra | 38,4 | 0,63368 |
| cat-glg | 32,2 | 0,59596 |
| cat-ita | 26,3 | 0,55886 |
| cat-oci | 24,6 | 0,54285 |
| cat-por | 37,7 | 0,62913 |
| cat-ron | 29,5 | 0,56885 |
| cat-spa | 24,6 | 0,53372 |
| fra-ast | 20,7 | 0,52696 |
| fra-cat | 34,6 | 0,60492 |
| fra-glg | resultados truncados en la informacion proporcionada | — |

Los resultados del model-index de Hugging Face estan marcados como `verified: false`. La informacion proporcionada no incluye el resto de pares traducidos por el modelo ni comparaciones con otros sistemas en el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 850 MB para los pesos (212,5 millones de parametros), mas overhead de activaciones y cache de atencion; en la practica entre 1,5 y 2 GB.
- En fp16/bf16: alrededor de 425 MB de pesos, con un uso total tipico de 1-1,5 GB de VRAM.
- Cabe con holgura en GPU de consumo: RTX 3050 8 GB, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, y tambien en GPU integradas con mas de 4 GB o incluso en CPU con llama.cpp o CTranslate2.
- GPU recomendadas para produccion: cualquier GPU con al menos 4 GB de VRAM; para despliegue de alta concurrencia se recomienda A100 40 GB, H100 o L40S.
- Opciones de despliegue: transformers (PyTorch/TensorFlow), CTranslate2 (soporte nativo para modelos Marian, muy eficiente en CPU y GPU), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`), conversiones a GGUF mediante scripts de la comunidad para llama.cpp, y despliegue via `opus-mt` en el ecosistema de Helsinki-NLP.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card no publica mediciones de rendimiento en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| opus-mt-tc-big-itc-itc | 212,5 M | no disponible | 11 lenguas romances | Apache 2.0 / CC-BY 4.0 | Referencia multilingue para el grupo itc; benchmark FLORES 101 publicado |
| Helsinki-NLP/opus-mt-itc-itc | no disponible (variante menor) | no disponible | grupo itc | Apache 2.0 | Variante no "big", menor capacidad y calidad tipicamente inferior |
| NLLB-200 (Meta) | hasta 54,5 B (distribuido en variantes) | 512 tokens | 200 lenguas | CC-BY-NC 4.0 (restriccion comercial) | Cobertura mayor pero licencia no comercial y modelos mucho mas grandes |
| M2M-100 (Meta) | hasta 12,5 B | 1024 tokens | 100 lenguas | MIT | Alternativa multilingue mas grande, requiere mas recursos |
| OPUS-MT por par (ej. opus-mt-es-en) | variable (tipicamente 70-80 M) | no disponible | 2 lenguas | Apache 2.0 | Modelos individuales mas pequenos pero sin cobertura cruzada entre lenguas |

La comparativa con NLLB y M2M-100 es solo orientativa: la informacion proporcionada no incluye resultados directos en los mismos benchmarks. Lo diferencial de `opus-mt-tc-big-itc-itc` es la combinacion de licencia Apache 2.0, tamano reducido y cobertura especifica de lenguas romances de bajos recursos.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con corpora OPUS de dominios muy heterogeneos (legislacion, subtitulos, textos religiosos), lo que puede introducir sesgos de dominio y de registro; no hay analisis de sesgos publicado.
- Riesgo de alucinacion: en modelos seq2seq de traduccion el fallo tipico no es la alucinacion creativa, sino la omision o duplicacion de fragmentos y la deriva en secuencias largas; puede ser especialmente notable en lenguas de bajos recursos como asturiano, ladino, occitano y piamontes.
- Limitaciones de contexto: la longitud maxima de secuencia no se declara en la informacion proporcionada; las secuencias largas pueden requerir fragmentacion y perder coherencia entre segmentos.
- Cobertura linguistica restringida a las 11 lenguas listadas; no admite traduccion a ingles ni a otras lenguas no romances.
- Licencia dual (Apache 2.0 y CC-BY 4.0): para uso comercial conviene revisar bajo cual de las dos se distribuye el checkpoint concreto y las obligaciones de atribucion del corpus OPUS subyacente.
- Resultados de benchmarks marcados como `verified: false` en el model-index; conviene validar en el conjunto de evaluacion propio antes de usarlo en produccion.
- Modelo de 2022: frente a arquitecturas mas recientes (NLLB, SeamlessM4T, modelos LLM con traduccion integrada) puede quedar por detras en calidad absoluta, aunque sigue siendo muy eficiente en recursos.
- El nombre de la licencia listado en tags incluye tanto Apache 2.0 como CC-BY 4.0; no quedan claros los terminos exactos de cada componente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-itc
- Organizacion Helsinki-NLP en Hugging Face: https://huggingface.co/Helsinki-NLP
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Corpus OPUS: https://opus.nlpl.eu/
- Paper OPUS-MT: https://aclanthology.org/2020.eamt-1.61/
- Paper FLORES-101: https://arxiv.org/abs/2106.03193
