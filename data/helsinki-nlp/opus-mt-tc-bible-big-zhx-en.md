# Helsinki-NLP/opus-mt-tc-bible-big-zhx-en

## Resumen

`opus-mt-tc-bible-big-zhx-en` es un modelo de traduccion automatica neuronal (NMT) desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde la familia de lenguas chinas (`zhx`: chino mandarin, cantonés, shanghainés, entre otras variantes) hacia ingles. Forma parte de la linea Tatoeba Challenge (TC) con datos biblicos y de OPUS, y se distribuye en formato compatible con la libreria `transformers` de Hugging Face.

El modelo emplea una arquitectura transformer-big (seq2seq encoder-decoder) entrenada originalmente con Marian NMT y convertida a PyTorch. Cuenta con aproximadamente 236,4 millones de parametros y una tokenizacion SentencePiece de 32.000 tokens por lado. Su relevancia radica en ofrecer una alternativa abierta, ligera y con licencia Apache-2.0 para traduccion zhx→en, con un BLEU de 34,7 en el conjunto de test Tatoeba, sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (encoder-decoder), variante transformer-big, Marian NMT |
| Parametros totales | 236.414.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Origen: zhx (cjy, cmn, hsn, wuu, yue); destino: en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch (transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, un encoder-decoder con atencion completa. La tokenizacion emplea SentencePiece con un vocabulario de 32.000 tokens tanto en el lado fuente como en el destino (`spm32k,spm32k`). Los pesos originales de Marian se convirtieron a PyTorch para su uso con `MarianMTModel` y `MarianTokenizer` en `transformers`.

El entrenamiento se realizo sobre el corpus `opusTCv20230926max50+bt+jhubc`, que combina datos de OPUS, el Tatoeba Translation Challenge, datos biblicos paralelos y HPLT bilingual data v1, con back-translation (`bt`) y datos de jhubc. El modelo se publico el 17 de agosto de 2024 y se subio a Hugging Face el 9 de octubre de 2024. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni detalles de ajuste fino con RLHF o DPO.

## Capacidades

- Traduccion de texto zhx→en (mandarin, cantonés, shanghainés y otras variedades chinas hacia ingles).
- Generacion de texto condicionada (text-to-text generation) en el marco seq2seq.
- Manejo de frases cortas y medianas con tokenizacion SentencePiece.
- Uso mediante `MarianMTModel` y `MarianTokenizer` en `transformers` (la pipeline `translation` se elimino en transformers 5).
- No dispone de tool calling, modo de razonamiento, vision ni capacidades de agente.

## Casos de uso

- Traduccion de documentacion tecnica zh→en: el modelo puede procesar parrafos de manuales y notas tecnicas en chino para generar versiones en ingles, aprovechando su entrenamiento en datos OPUS de dominios variados.
- Localizacion de contenido web: integrado en un pipeline que extrae texto en zhx y lo traduce a ingles antes de publicar, con SentencePiece asegurando consistencia en la tokenizacion.
- Subtitulado y transcripcion: traduccion de lineas de dialogo de contenido audiovisual en chino a ingles, adecuado para frases cortas donde el modelo rinde mejor.
- Preprocesado para analisis de datos: traduccion de reseñas o comentarios en chino a ingles para aplicar tecnicas de NLP downstream (clasificacion, analisis de sentimiento) en ingles.
- Traduccion de contenido biblico y religioso: el entrenamiento incluye corpus biblicos paralelos, lo que lo hace especialmente adecuado para textos de ese dominio.
- Sistemas de atencion al cliente multilingues: traduccion de consultas de usuarios en variedades chinas a ingles para enrutarlas a agentes o modelos en ingles.
- Investigacion en NMT de bajo recursos: punto de partida o baseline para experimentos con lenguas zhx y comparacion con otros modelos OPUS-MT.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| langpair | testset | chr-F | BLEU | #sent | #words |
|---|---|---|---|---|---|
| multi-eng | tatoeba-test-v2020-07-28-v2023-09-26 | 0.53317 | 34.7 | 10000 | 83075 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1-2 GB para los 236,4 M de parametros mas overhead de activaciones; en fp16/bf16 se reduce a la mitad.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` (MarianMTModel), conversion a ONNX, y despliegue en servidores con PyTorch; no se documenta soporte nativo en vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (Tatoeba) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-zhx-en | 236,4 M | no disponible | 34,7 | Apache-2.0 | Hugging Face |
| Otros modelos OPUS-MT zh-en | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Modelos NMT propietarios (p. ej. APIs comerciales) | no disponible | no disponible | no disponible | propietaria | API |

No se dispone de datos comparativos detallados de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena con datasets publicos que pueden contener contenido ofensivo, estereotipos historicos y actuales; la model card advierte explicitamente de este riesgo.
- Riesgo de alucinacion: como todo modelo NMT, puede generar traducciones incorrectas o inventar contenido en frases ambiguas o fuera de dominio.
- Limitaciones de idioma: solo traduce desde variedades zhx hacia ingles; no soporta direccion inversa ni otros pares.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias.
- Caveat de produccion: la pipeline `translation` se elimino en transformers 5; es necesario usar `MarianMTModel` directamente o instalar `transformers<5`. No se documenta longitud maxima de contexto, por lo que frases muy largas pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-zhx-en
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- OPUS-MT dashboard: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/zhx-eng/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-17
- Documentacion Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus biblico paralelo: https://aclanthology.org/L14-1215/
- Modelo original Marian: https://object.pouta.csc.fi/Tatoeba-MT-models/zhx-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.zip
- Test set translations: https://object.pouta.csc.fi/Tatoeba-MT-models/zhx-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.test.txt
- Test set scores: https://object.pouta.csc.fi/Tatoeba-MT-models/zhx-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.eval.txt
- Publicacion OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
