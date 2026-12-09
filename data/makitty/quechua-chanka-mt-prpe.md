# makitty/quechua-chanka-mt-prpe

## Resumen

quechua-chanka-mt-prpe es un modelo de traduccion automatica espanol→quechua chanka (variedad de Ayacucho) desarrollado por makitty (Maria Contreras) y publicado como evaluacion extrinseca del articulo QuechuaTok (arXiv:2606.23943). Se trata de un Transformer encoder-decoder de tipo MarianMT entrenado desde cero, con 17,1 millones de parametros, d_model=256 y 4 capas en encoder y decoder. Su particularidad no reside en el tamano, sino en el tokenizador del lado destino: PRPE (Prefix-Root-Postfix Encoding), un segmentador morfologico que sustituye al BPE estandar para lenguas aglutinantes.

El modelo resuelve un problema metodologico concreto: demostrar que la precision en fronteras morfologicas (MorphAcc) de un tokenizador se traduce en ganancias reales de calidad de traduccion, y no solo en metricas intrinsecas como la fertilidad o la perplejidad. Para ello se compara contra un gemelo identico entrenado con BPE (quechua-chanka-mt-bpe), aislando el efecto del tokenizador en un ablation controlado.

Es relevante ahora porque los modelos multilingues grandes siguen teniendo un rendimiento pobre en lenguas de bajos recursos y morfologia aglutinante, y este trabajo aporta evidencia empirica sobre como disenar el preprocesado para esos casos. No obstante, es un modelo de investigacion con BLEU absoluto bajo (7,05) y no esta pensado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (Transformer encoder-decoder), entrenado desde cero |
| Parametros totales | 17.122.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el snippet de uso trunca la entrada a 62 tokens y genera hasta 64) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (espanol) → qu / quy (quechua chanka) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB); tokenizadores en SentencePiece (`source.spm`) y JSON propio (`prpe_vocab.json`) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer encoder-decoder estilo MarianMT con d_model=256 y 4 capas en cada torre, entrenado desde cero (no es un fine-tuning de un modelo preentrenado). El lado fuente emplea un tokenizador SentencePiece de 16k vocabulario para espanol; el lado destino usa PRPE, un segmentador morfologico con vocabulario de 22k piezas que alcanza un 98,3% de cobertura de tokens en entrenamiento. PRPE descompone las palabras quechuas en prefijo, raiz y sufijo, exponiendo la estructura aglutinante en lugar de memorizar formas superficiales.

Los datos de entrenamiento proceden del split `broad_train` del dataset makitty/quechua-chanka-unified-v2, con 91k pares de frases paralelas. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion posteriores, algo coherente con un modelo de traduccion de este tamano. La innovacion tecnica destacable es precisamente el tokenizador PRPE y el diseno experimental: un ablation controlado frente a un gemelo BPE identico en arquitectura y datos, que aisla la contribucion del tokenizador a la calidad final.

## Capacidades

- Traduccion de texto espanol a quechua chanka (variedad de Ayacucho), unica direccion soportada.
- Segmentacion morfologica del lado destino mediante PRPE, con detokenizacion reversible (`tokenize_prpe_sentence` / `detokenize_prpe`).
- Generacion con busqueda por haces (beam search), configurable via `num_beams` en `generate`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Multilingue limitado estrictamente al par es→qu; no hay capacidad de traduccion inversa ni a otras lenguas.
- Incompatible con `AutoTokenizer` y con el widget de inferencia del Hub debido al tokenizador destino personalizado.

## Casos de uso

- Investigacion sobre tokenizacion en lenguas aglutinantes: sirve como referencia reproducible para medir el impacto de PRPE frente a BPE en condiciones controladas, usando el gemelo BPE como linea base.
- Experimentos de linguistica computacional sobre morfologia quechua: el segmentador PRPE y su vocabulario permiten analizar como se descomponen las palabras en prefijo, raiz y sufijo, y correlacionar esa estructura con la calidad de traduccion.
- Generacion de datos sinteticos para aumentar corpus paralelos: traduciendo frases espanolas de dominio controlado se pueden producir candidatos quechuas para revision humana, dado el bajo coste computacional del modelo (17M parametros).
- Prototipado de herramientas de preservacion linguistica: integrable en un pipeline de bajo consumo para explorar traduccion asistida de materiales divulgativos al quechua chanka antes de recurrir a un traductor nativo.
- Evaluacion de metricas de tokenizacion: el modelo y su articulo asociado permiten validar si MorphAcc predice calidad final en otros pares de lenguas de bajos recursos, replicando el diseno experimental.
- Docencia y formacion en NLP de bajos recursos: por su tamano reducido y su codigo de uso explicito, es util para demostrar el flujo completo de un sistema de traduccion con tokenizador morfologico en un entorno de laboratorio.
- Baseline en competiciones o estudios comparativos de MT de bajos recursos: al estar entrenado desde cero y con licencia Apache-2.0, sirve como punto de partida honesto frente a modelos multilingues grandes.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test `broad_test` (n=12.206), comparando el modelo con su gemelo identico entrenado con BPE:

| Tokenizador | MorphAcc (%) | BLEU | chrF | Tokens destino por frase |
|---|---|---|---|---|
| BPE (quechua-chanka-mt-bpe) | 6,67 | 4,18 | 35,13 | 11,4 |
| PRPE (este modelo) | 83,33 | 7,05 | 41,10 | 18,6 |

La mejora relativa es de +68,7% en BLEU y +17,0% en chrF pese a generar secuencias destino mas largas (18,6 frente a 11,4 tokens por frase). No se han publicado en la informacion disponible resultados frente a modelos externos (MMLU, HumanEval, GSM8K u otros) porque no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17,1M parametros, unos 68 MB de pesos) y por debajo de 200 MB en fp16; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en CPU con latencia aceptable para textos cortos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, incluso iGPU con suficiente memoria compartida) y en entornos sin GPU.
- Opciones de despliegue: `transformers` con `MarianMTModel.from_pretrained` es la via documentada. vLLM, TGI y Ollama no estan soportados de forma nativa por el tokenizador destino personalizado; llama.cpp requeriria conversion a GGUF y gestion manual de PRPE. El widget de inferencia del Hub no funciona.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por frase en GPU y de decenas a cientos de milisegundos en CPU con beam search de 4 haces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (test) | chrF (test) | Licencia | Tokenizador destino |
|---|---|---|---|---|---|---|
| quechua-chanka-mt-prpe | 17,1M | no disponible | 7,05 | 41,10 | Apache-2.0 | PRPE (morfologico) |
| quechua-chanka-mt-bpe | mismo backbone | no disponible | 4,18 | 35,13 | Apache-2.0 | BPE estandar |
| Modelos MT multilingues grandes (p. ej. NLLB-200, M2M-100) | cientos de millones a miles de millones | no disponible | no disponible para este par en la informacion proporcionada | no disponible | varía (CC-BY-NC en algunos casos) | SentencePiece |

La comparacion principal disponible es el ablation interno frente al gemelo BPE, que aisla el efecto del tokenizador. No se han publicado en la informacion disponible comparaciones numericas frente a NLLB-200, M2M-100 u otros sistemas multilingues para el par es→qu, por lo que esa fila queda como no disponible.

## Limitaciones y advertencias

- Modelo de investigacion, explicitamente no listo para produccion segun el autor.
- Calidad absoluta baja: BLEU entre 4 y 7 y chrF en torno a 41, insuficiente para traduccion automatica de uso real sin revision humana.
- Entrenado solo con 91k pares paralelos; el conocimiento linguistico y la cobertura lexica son muy limitados.
- Los datos de entrenamiento no han sido validados por hablantes nativos y pueden contener ruido y sesgo tematico (por ejemplo, predominio de textos religiosos).
- Cobertura restringida a la variedad chanka (Ayacucho); no cubre otras variedades del quechua como el cusqueno o el boliviano.
- Tokenizador destino personalizado incompatible con `AutoTokenizer` y con el widget del Hub; requiere cargar `tokenizer_prpe.py` manualmente y gestionar el vocabulario JSON.
- Solo traduce en la direccion es→qu; no hay soporte para qu→es.
- Riesgo de alucinacion y de traducciones morfologicamente plausibles pero semanticamente incorrectas, especialmente en vocabulario fuera del dominio de entrenamiento.
- Licencia Apache-2.0 para modelo y codigo, pero los datos de entrenamiento conservan las licencias de sus fuentes; conviene revisar la dataset card antes de un uso comercial.
- Sin cuantizaciones publicadas ni soporte documentado en motores de inferencia de alto rendimiento (vLLM, TGI, Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makitty/quechua-chanka-mt-prpe
- Gemelo con tokenizador BPE: https://huggingface.co/makitty/quechua-chanka-mt-bpe
- Dataset de entrenamiento: https://huggingface.co/datasets/makitty/quechua-chanka-unified-v2
- DOI del dataset: https://doi.org/10.57967/hf/12211
- Articulo QuechuaTok: https://arxiv.org/abs/2606.23943
- DOI del modelo: https://doi.org/10.57967/hf/12215
- Codigo en GitHub: https://github.com/Disentangle-Lab/QuechuaTok
