# hameduddin/benchwork-claim-parser

## Resumen

`benchwork-claim-parser` es un modelo de analisis sintactico multitarea especializado en reivindicaciones (claims) de patentes en ingles. Lo desarrolla el usuario de Hugging Face `hameduddin` y deriva de `nreimers/MiniLMv2-L6-H384-distilled-from-RoBERTa-Large`, un transformer encoder de 6 capas destilado de RoBERTa-Large con representaciones ocultas de 384 dimensiones. El modelo resuelve un problema muy concreto: dado un claim tokenizado, devuelve de forma conjunta el etiquetado POS, el chunking de frases superficial (shallow parsing) y las dependencias sintacticas con arcos biaffine.

Su relevancia radica en que combina tres tareas sintacticas en una sola pasada con precisiones reportadas muy altas (F1 BIO NP del 99,16% y UAS del 95,34%) y ofrece exportaciones listas para despliegue local en ONNX y Core ML, con latencias p50 de 16 ms a 83 ms en CPU por buckets de 128, 256 y 512 tokens. El repositorio ocupa 0,3 GB y contiene el archivo ONNX autocontenido de 116 MB. La licencia de los pesos es CC BY-SA 4.0, mientras que el codigo y los runtimes usan Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLMv2-L6-H384, destilado de RoBERTa-Large) con cabezas multitarea POS y chunking BIO y cabeza de dependencias biaffine decodificada con MST de Chu-Liu-Edmonds |
| Parametros totales | no disponible (modelo base de 6 capas, 384 dimensiones; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana por bucket de 128, 256 y 512 tokens; con ventana deslizante de preambulo mas elementos para claims arbitrariamente largos |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch, Core ML y ONNX sin cuantizar declarada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Pesos: CC BY-SA 4.0; codigo, scripts y runtimes Swift/Python: Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`), ONNX (`c2_parser.onnx`, 116 MB), Core ML (`c2_parser.mlmodelc`) y tokens/vocabulario |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 6 capas y 384 dimensiones de oculto derivado de MiniLMv2, que a su vez destila RoBERTa-Large. Sobre el encoder se aplican cabezas concurrentes: una de clasificacion de tokens para las 50 etiquetas POS de Penn Treebank, otra de etiquetado BIO para 9 etiquetas de chunk (`O`, `B/I-NP`, `B/I-VP`, `B/I-PP`, `B/I-CLAUSE`) y una cabeza de scoring biaffine que predice 31 relaciones de Universal Dependencies. Las aristas se decodifican con un arbol de expansion minima de raiz unica mediante Chu-Liu-Edmonds, lo que garantiza un parseo sintactico bien formado por oracion.

El entrenamiento se realizo con datos supervisados derivados de Universal Dependencies (`UD-EWT` y `UD-GUM`), con un maestro silver generado por Stanza, segun se indica en la model card y en la seccion de licencias. La evaluacion reportada es sobre el conjunto `c2-minilm-l6-cased-gold` en la epoca 6, con 18 611 tokens. La card menciona un bucle de aprendizaje activo y adjudicacion, asi como un procedimiento de exportacion a Core ML con formas enumeradas para los buckets 128, 256 y 512. No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF o DPO; es un modelo supervisado clasico de etiquetado y parseo.

## Capacidades

- Etiquetado POS con 50 etiquetas Penn Treebank por token.
- Chunking superficial con 9 etiquetas BIO que cubren sintagmas nominales, verbales, preposicionales y clausulas.
- Extraccion de dependencias con 31 relaciones de Universal Dependencies y arcos biaffine decodificados como MST de raiz unica.
- Procesamiento de claims de patente arbitrariamente largos mediante ventana de preambulo mas elementos.
- Inferencia local en Python (PyTorch y ONNX) y en Swift con Core ML.
- Paridad numerica exacta entre PyTorch y las exportaciones Core ML y ONNX: 0 flips por millon en argmax.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis previo de reivindicaciones en pipelines de propiedad industrial: parsear cada claim en tokens con POS, chunking y dependencias para alimentar un motor de extraccion de elementos y relaciones. La F1 de 99,16% en BIO NP y la UAS del 95,34% hacen fiable la extraccion de sintagmas nominales.
- Normalizacion structural de claims largos en procesos ETL: el ventaneo de preambulo mas elementos permite procesar reivindicaciones que exceden 512 tokens sin truncar el preambulo.
- Deteccion de estructuras "comprising" y transiciones de verbos en reclamaciones: la alta exactitud verbo/no-verbo (99,49%) ayuda a identificar el termino transicional y delimitar la parte caracterizadora.
- Busqueda sintactica de patentes: indexar los arcos de dependencias para recuperar claims con un patron de relaciones determinado, por ejemplo "metodo que comprende recibir una senal y procesarla".
- Asistencia a reexaminacion y clasificacion interna: clasificar claims con problemas de claridad o de antecedente a partir de las dependencias detectadas entre terminos.
- Procesado en el dispositivo en aplicaciones de analisis de patentes para portatiles y moviles: la exportacion Core ML con latencias p50 de 16, 36 y 83 ms en CPU permite inferencia local sin servidor.
- Auditoria de calidad de anotaciones linguisticas en corpus juridicos: comparar las predicciones del modelo con anotaciones humanas para localizar discrepancias.

## Benchmarks y rendimiento

Resultados impresos en la model card sobre `c2-minilm-l6-cased-gold` (epoca 6, 18 611 tokens):

| Metrica | Valor |
|---|---:|
| F1 BIO NP | 99,16 % |
| Precision de tokens BIO | 99,60 % |
| Precision POS | 98,65 % |
| Precision verbo / no verbo | 99,49 % |
| UAS (Unlabelled Attachment Score) | 95,34 % |
| LAS (Labelled Attachment Score) | 93,92 % |
| Latencia Core ML CPU (buckets 128 / 256 / 512, p50) | 16 ms / 36 ms / 83 ms |
| Flips argmax PyTorch frente a Core ML/ONNX | 0 ppm, coincidencia exacta |

No se han publicado resultados sobre benchmarks generalistas como MMLU, HumanEval o GSM8K porque el modelo es un parser sintactico especializado y no un modelo generativo general.

## Requisitos de hardware

- Al ser un encoder de 6 capas y 384 dimensiones, la inferencia es muy ligera: el archivo ONNX ocupa 116 MB y el repositorio completo 0,3 GB.
- VRAM estimada: cabe con holgura en cualquier GPU consumer; con el modelo en precision completa no deberia superar unos pocos cientos de MB en funcion del batch y la longitud de secuencia, dado el tamano del checkpoint. No se han publicado cifras exactas de VRAM.
- GPU recomendadas: cualquier RTX 30/40/50 sirve; tambien aceleracion en A100 y H100 para lotes grandes, aunque el cuello de botella tipico es la CPU.
- Cabe en GPU consumer y tambien en CPU. Se documentan latencias p50 de 16 ms, 36 ms y 83 ms en Core ML CPU para buckets 128, 256 y 512.
- Opciones de despliegue: PyTorch (`ClaimParser(..., backend="pytorch")`), ONNX Runtime (`backend="onnx"`), Core ML en macOS/iOS con Swift (`BenchworkClaimParser`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificacion.
- Throughput estimado: no disponible; solo se publica latencia por peticion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `hameduddin/benchwork-claim-parser` | Parser multitarea POS + chunk + dependencias | no disponible (base MiniLMv2-L6-H384) | Buckets 128/256/512 con ventaneo | F1 BIO NP 99,16 %; UAS 95,34 % | CC BY-SA 4.0 (pesos) / Apache 2.0 (codigo) | Hugging Face Hub; ONNX y Core ML |
| Stanza (Stanford NLP) | Suite de analisis sintactico y POS | Variable por pipeline | Oracional | no disponible en la informacion | Apache 2.0 | Distribucion propia; ONNX/PyTorch |
| MiniLMv2-L6-H384 (modelo base) | Encoder generico | ~22 M segun el modelo base | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face Hub |
| spaCy `en_core_web_sm` | Pipeline POS/parser/NER | no disponible | Variable | no disponible en la informacion | MIT | Distribucion de spaCy y GitHub |

La comparativa con Stanza y spaCy es qualitativa: no hay resultados cruzados publicados en la informacion disponible. El valor diferencial del modelo es la especializacion en claims de patente y la exportacion directa a ONNX y Core ML.

## Limitaciones y advertencias

- Es un parser sintactico, no un modelo de generacion: no debe usarse para responder preguntas, redactar texto ni tomar decisiones legales.
- La model card advierte expresamente que los analisis sintacticos son auxiliares linguisticos y no constituyen construccion juridica de reivindicaciones ni opiniones de infraccion o validez.
- Solo cubre ingles; las reivindicaciones en otros idiomas no estan soportadas.
- Las metricas corresponden a un conjunto de desarrollo interno (`c2-minilm-l6-cased-gold`) y a un dominio concreto (claims de patente en ingles). Su generalizacion a otros generos o jurisdictiones no esta documentada.
- Riesgo de alucinacion acotado al parseo: el modelo produce un arbol completo y bien formado por construccion (MST de raiz unica), pero puede asignar arcos incorrectos en estructuras ambiguas o atipicas.
- La licencia CC BY-SA 4.0 de los pesos obliga a mantener la atribucion y la comparticion bajo la misma licencia; el uso comercial esta permitido con esas condiciones. Hay que revisar los avisos de terceros del repositorio (encoder, maestro y corpus).
- Las exportaciones ONNX y Core ML se distribuyen bajo la parte de codigo (Apache 2.0), pero los pesos subyacentes conservan su licencia CC BY-SA 4.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026: no hay un ecosistema de usuarios ni validacion independiente.
- En la card no se documentan sesgos de genero, origen o edad; es un riesgo bajo pero no evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hameduddin/benchwork-claim-parser
- Modelo base: https://huggingface.co/nreimers/MiniLMv2-L6-H384-distilled-from-RoBERTa-Large
- Documentacion de arquitectura y benchmarks (referenciada en la card): `docs/MODEL-CARD.md`
- Guia de anotacion de dependencias: `docs/dependency-guideline.md`
- Avisos de terceros: `THIRD-PARTY-NOTICES.md`
- Repositorio de codigo y scripts de entrenamiento: no disponible como URL en la informacion proporcionada.
