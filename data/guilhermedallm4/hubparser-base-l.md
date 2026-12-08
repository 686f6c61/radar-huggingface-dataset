# guilhermedallm4/HubParser-Base-L

## Resumen

HubParser-Base-L es un parser sintactico completo para Universal Dependencies (UD) en portugues brasileiro, desarrollado por Guilherme Dallmann Lima como parte de su dissertacion de master en el PPGC/UFPel (2026). Se trata de un modelo de token-classification basado en el encoder BERTimbau Base (neuralmind/bert-base-portuguese-cased, 110 millones de parametros, 12 capas) con un cabezal de analisis lineal (la "L" del nombre). A partir de frases ya tokenizadas en palabras, predice conjuntamente UPOS, LEMMA, FEATS, HEAD y DEPREL, generando salida directamente convertible a formato CoNLL-U.

Su relevancia radica en que ofrece un pipeline completo de analisis morfosintactico (POS-tagging, lematizacion, etiquetado morfologico y parsing de dependencias) en un unico modelo compacto, entrenado sobre el corpus Porttinari-base. Ademas, se distribuye en formato ONNX de media precision (209 MB), lo que permite ejecutarlo integramente en el navegador via ONNX Runtime Web, sin necesidad de servidor. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BERTimbau Base) + cabezal de parsing lineal con cinco clasificadores por subtoken |
| Parametros totales | 109.450.670 |
| Parametros activos | no disponible (no es MoE; arquitectura densa) |
| Longitud de contexto | 512 tokens (limite de BERT; entrada con [CLS] y [SEP], una frase por vez) |
| Tipos de cuantizacion | fp16 (export ONNX, model_fp16.onnx de 209 MB) |
| Idiomas soportados | portugues (portugues brasileiro) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp16) |

## Arquitectura y entrenamiento

El modelo sigue el patron de nomenclatura `HubParser-<encoder>-<cabezal>`: "Base" indica el tamano de BERTimbau y "L" el cabezal Linear. Sobre las representaciones de BERTimbau Base se colocan cinco clasificadores lineales por subtoken: uno para UPOS (16 clases), uno para HEAD (clasificacion sobre la posicion absoluta de la palabra padre, donde 0 es la raiz y 1-199 el indice de palabra), uno para DEPREL (44 clases), uno para LEMMA (clasificacion sobre 252 reglas de edicion compuestas por caja, caracteres cortados del final y sufijo anadido) y uno para FEATS (174 conjuntos completos de rasgos morfologicos). La prediccion se realiza en el primer subtoken de cada palabra. La decodificacion de arboles admite tres modos seleccionables en inferencia: greedy, Eisner (arbol proyectivo) y MST/Chu-Liu-Edmonds (arbol no proyectivo).

El entrenamiento se realizo sobre el corpus Porttinari-base (8.418 frases, con un split propio de la dissertacion), con LEMMA y FEATS provenientes de UD_Portuguese-Porttinari r2.18 alineado frase a frase. La busqueda de hiperparametros uso train + validacion y el modelo final se entreno solo con train. El objetivo de entrenamiento es la suma de las entropias cruzadas de las cinco salidas. No hay informacion disponible sobre el numero total de pasos, el tamano de batch ni el hardware de entrenamiento.

## Capacidades

- POS-tagging Universal (UPOS) con 16 etiquetas
- Lematizacion mediante clasificacion sobre 252 reglas de edicion
- Etiquetado morfologico completo (FEATS) con 174 conjuntos de rasgos
- Parsing de dependencias: prediccion conjunta de HEAD y DEPREL (44 relaciones), con decodificacion greedy, Eisner o MST
- Generacion de salida en formato CoNLL-U via `model.to_conllu()`
- Export ONNX fp16 para ejecucion en navegador (WebGPU o WebAssembly)
- Etiquetas de configuracion accesibles en `model.config.upos_labels`, `deprel_labels`, `lemma_rules` y `feats_labels`

No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo especializado en analisis linguistico.

## Casos de uso

- Anotacion de corpus linguisticos: permite producir automaticamente arboles de dependencias en formato CoNLL-U para corpus de portugues brasileiro, con revision manual posterior solo de los casos de menor confianza.
- Preprocesamiento para NLP en portugues: integracion como componente de analisis morfosintactico en pipelines de extraccion de informacion, resumen o traduccion automatica que requieran lemas, rasgos morfologicos y dependencias.
- Herramientas linguisticas en navegador: gracias a la version ONNX fp16 de 209 MB, puede integrarse en aplicaciones web (diccionarios interactivos, correctores gramaticales, visualizadores de sintaxis) sin backend, usando ONNX Runtime Web con WebGPU o WASM.
- Sistemas de pregunta-respuesta o chatbots en portugues que necesiten analisis sintactico de las consultas del usuario para extraer sujetos, objetos o modificadores.
- Investigacion en NLP: como baseline reproducible y comparacion frente a los cabezales biaffine de la misma familia (HubParser-Base-B, Large-B) en estudios sobre arquitecturas de parsing.
- Ensenanza de linguistica computacional: demo interactiva en el Space de Hugging Face para visualizar analisis UD de frases en portugues en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de Porttinari-base (1.683 frases, 33.580 palabras), con decodificacion Eisner y prediccion en el primer subtoken de cada palabra:

| Metrica | Valor |
|---|---|
| UPOS accuracy | 99.20 |
| LEMMA accuracy | 98.96 |
| FEATS accuracy | 98.90 |
| UAS (Eisner) | 94.18 |
| LAS (Eisner) | 92.77 |
| MLAS (CoNLL 2018, salida MST) | 86.55 |

Comparativa con el resto de la familia HubParser (mismo protocolo de entrenamiento, decodificacion Eisner):

| Modelo | UPOS | LEMMA | FEATS | UAS | LAS | MLAS |
|---|---|---|---|---|---|---|
| HubParser-Base-L (este modelo) | 99.20 | 98.96 | 98.90 | 94.18 | 92.77 | 86.55 |
| HubParser-Base-B | 99.33 | 99.11 | 99.07 | 96.96 | 95.94 | 92.12 |
| HubParser-Large-L | 99.28 | 99.00 | 99.01 | 95.15 | 93.79 | 88.14 |
| HubParser-Large-B | 99.38 | 99.09 | 99.10 | 97.20 | 96.16 | 92.69 |

Por decodificacion (UPOS, LEMMA y FEATS no dependen del modo): greedy UAS 92.76 / LAS 91.41; Eisner UAS 94.18 / LAS 92.77; MST UAS 93.34 / LAS 91.95. Evaluacion oficial CoNLL 2018 (`conll18_ud_eval.py`) sobre la salida MST: UFeats 98.95, AllTags 98.57, Lemmas 98.96, UAS 93.34, LAS 92.11, CLAS 89.47, MLAS 86.55, BLEX 87.94. La version ONNX fp16 difiere del modelo PyTorch en maximo 0.003 puntos porcentuales en cualquier metrica y decodificacion.

## Requisitos de hardware

- VRAM para inferencia: minima; con 109 millones de parametros en fp32 ocupa unos 440 MB, y en fp16 (ONNX) unos 220 MB. Cualquier GPU moderna es suficiente; tambien funciona en CPU.
- Entra con holgura en GPUs de consumo (RTX 3060, RTX 4090 o superiores) e incluso puede ejecutarse integramente en el navegador via WebGPU o WebAssembly sin GPU dedicada.
- Carga en PyTorch con `AutoModel.from_pretrained(repo, trust_remote_code=True)` (requiere codigo remoto por usar una clase propia); opcionalmente `.to("cuda")` si hay GPU disponible.
- Despliegue: ONNX Runtime Web (navegador, como en el Space oficial), biblioteca transformers; no hay informacion disponible sobre compatibilidad con vLLM, TGI, Ollama o llama.cpp (no aplicable al no ser un modelo generativo).
- La entrada es una frase por vez, sin padding, con [CLS] y [SEP], longitud maxima 512 tokens; no hay datos de latencia o throughput publicados.

## Comparativa con modelos similares

| Caracteristica | HubParser-Base-L | HubParser-Base-B | HubParser-Large-B |
|---|---|---|---|
| Encoder | BERTimbau Base (110 M) | BERTimbau Base (110 M) | BERTimbau Large (no disponible en ficha) |
| Cabezal | Linear | Biaffine | Biaffine |
| UAS / LAS | 94.18 / 92.77 | 96.96 / 95.94 | 97.20 / 96.16 |
| MLAS | 86.55 | 92.12 | 92.69 |
| Licencia | MIT | MIT | MIT |
| Disponibilidad | Hugging Face (este repo y H2IA/HubParser-Base-L) | H2IA/HubParser-Base-B | H2IA/HubParser-Large-B |

El cabezal biaffine supera claramente al lineal en parsing (hasta +3,2 puntos de LAS), pero el cabezal lineal es mas simple y ligero. El modelo es comparable en enfoque a otros parsers UD basados en BERT para portugues; no hay datos de comparacion directa con herramientas como UDPipe o Stanza en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con Porttinari-base (8.418 frases de portugues brasileiro): el rendimiento fuera de este dominio o en portugues europeo no esta documentado.
- Requiere frases ya tokenizadas en palabras (como la columna FORM de CoNLL-U); no incluye tokenizador de palabras propio.
- Limitacion de contexto de 512 tokens propia de BERT; procesa una frase por vez.
- La metrica MAS/MLAS (86.55) muestra un margen de mejora notable frente a los cabezales biaffine (92.12-92.69), senal de que el cabezal lineal es mas debil en parsing.
- Los benchmarks son declarados por el autor y no estan verificados por Hugging Face.
- Al usar `trust_remote_code=True` se ejecuta codigo personalizado del repo: revisar el codigo antes de usarlo en entornos de produccion.
- Licencia MIT sin restricciones de uso comercial conocidas.
- Dado el bajo numero de descargas (46) y que forma parte de una dissertacion, la madurez para produccion no esta contrastada por la comunidad.

## Enlaces

- Modelo: https://huggingface.co/guilhermedallm4/HubParser-Base-L
- Modelo alternativo (organizacion H2IA): https://huggingface.co/H2IA/HubParser-Base-L
- Encoder base: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Familia HubParser: https://huggingface.co/H2IA/HubParser-Base-B, https://huggingface.co/H2IA/HubParser-Large-L, https://huggingface.co/H2IA/HubParser-Large-B
- Demo en Space (ONNX en navegador): https://huggingface.co/spaces/H2IA/HubParser
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Corpus: Porttinari-base (UD_Portuguese-Porttinari r2.18); enlace directo no disponible
