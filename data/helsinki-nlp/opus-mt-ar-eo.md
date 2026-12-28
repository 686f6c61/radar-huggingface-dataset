# Helsinki-NLP/opus-mt-ar-eo

## Resumen

Helsinki-NLP/opus-mt-ar-eo es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion Language Technology de la Universidad de Helsinki. Traduce de arabe (con cobertura de las variedades `apc`, `ara`, `arq`, `arz` y sus variantes en escritura latina `apc_Latn` y `arq_Latn`) a esperanto (`epo`), en direccion unica.

Se trata de un modelo transformer de tipo encoder-decoder con atencion ("transformer-align") entrenado sobre corpus paralelos del ecosistema OPUS y publicado en 2020 en el marco del Tatoeba Challenge (fecha de entrenamiento: 2020-06-16; subida a Hugging Face: 2022-03-02). Su relevancia radica en ser una pieza ligera y desplegable de la matriz de traduccion OPUS-MT, util como referencia para combinaciones de bajos recursos como arabe-esperanto, con licencia Apache 2.0 y pesos de apenas 0,6 GB en el repositorio.

El modelo resuelve una necesidad muy concreta: traduccion unidireccional de calidad moderada entre un par de idiomas poco cubierto por los grandes modelos multilingues, con requisitos de hardware minimos y sin restricciones de licencia para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con atencion (transformer-align) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tokenizador SentencePiece spm4k; el modelo esta disenado para frases u oraciones) |
| Tipos de cuantizacion | no disponible (pesos PyTorch/TensorFlow originales; cuantizaciones a GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | arabe (apc, ara, arq, arz, y variantes Latin) como origen; esperanto (epo) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors/bin), TensorFlow y Marian; repo de 0,6 GB |

## Arquitectura y entrenamiento

Arquitectura transformer encoder-decoder de tipo "align" (variante de Marian NMT desarrollada por Helsinki-NLP), con normalizacion previa a la tokenizacion y tokenizacion SentencePiece de vocabulario 4k para origen y destino (spm4k, spm4k). Pertenece a la familia OPUS-MT, entrenada con corpus paralelos del ecosistema OPUS de la Universidad de Helsinki.

Fecha de entrenamiento registrada: 2020-06-16 (modelo `opus-2020-06-16`). No se dispone en la informacion facilitada de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset, uso de RLHF/DPO (tratandose de un modelo NMT clasico de 2020, es improbable que se aplicara) ni otras innovaciones tecnicas. El modelo fue portado a `transformers` desde el formato original de Marian/OPUS y es compatible con `text2text-generation`.

## Capacidades

- Traduccion de texto de arabe a esperanto (unica direccion; no es multilingue en el sentido de traducir a varios destinos).
- Acepta las variedades `apc`, `ara`, `arq`, `arz` como origen, incluyendo variantes en escritura latina (`apc_Latn`, `arq_Latn`).
- Normalizacion de entrada y tokenizacion SentencePiece integradas en el pipeline de `transformers`.
- Compatible con la API de endpoints (`endpoints_compatible`) y con los clientes de `transformers` (`pipeline("translation")`).
- Capacidades de paisaje: no es un modelo conversacional, no soporta tool calling, agentes, modo razonamiento ni generacion de codigo. Es un traductor puro.

## Casos de uso

- **Traduccion de documentos breves de arabe a esperanto** (articulos divulgativos, noticias, correspondencia): el modelo esta disenado para frases; puede emplearse en pipelines en lote mediante `transformers` o Marian y, al ser una direccion unica, la integracion es simple y determinista.
- **Preprocesamiento en proyectos de corpus** (por ejemplo, compilacion de corpus paralelos arabe-esperanto): util para revisar muestras, generar traducciones preliminares o como baseline de comparacion en experimentos de evaluacion de traduccion.
- **Investigacion en NMT de bajos recursos**: el par arabe-esperanto es un caso interesante de estudio; el modelo sirve como modelo de referencia reproducible con licencia Apache 2.0 y checkpoint disponible publiquen.
- **Aplicaciones de traduccion offline** en entornos con recursos limitados: al pesar 0,6 GB y soportar inferencia en CPU, puede incrustarse en herramientas locales como Obsidian/plugins o scripts de escritorio.
- **Prototipado rapido de servicios de traduccion**: su compatibilidad con el pipeline de `transformers` y con la API de endpoints permite levantar un servicio HTTP en minutos para pruebas internas.
- **Herramientas educativas y de divulgacion** sobre el esperanto: permite mostrar al alumnado la traduccion automatica entre arabe y esperanto en un contexto no comercial y sin ataduras de licencia.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el set de test Tatoeba (ara -> epo):

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.ara.epo | 18.9 | 0.376 |

Datos adicionales que acompanan la evaluacion: brevity penalty de 0,948 y longitud de referencia de 4.506 tokens. No se han publicado resultados comparativos frente a modelos tiernos o frente a otros sistemas en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: muy baja; el repo pesa 0,6 GB, por lo que es esperable que el modelo cargue en < 1 GB en precision FP32 (estimacion). No se dispone de cifras oficiales de VRAM.
- **GPU recomendadas**: cualquier GPU moderna (T4, V100, A10, L4) es sobradamente suficiente; incluso modelos de gama baja como GTX 1650 pueden ejecutarlo.
- **¿Cabe en consumer GPU?**: si, cabe holgadamente en cualquier GPU consumidora, y tambien puede ejecutarse en CPU para lotes pequenos.
- **Opciones de despliegue**: `transformers` (PyTorch/TensorFlow), Marian NMT (formato original), API de endpoints de Hugging Face; no se han publicado pesos GGUF/Ollama en la informacion disponible, aunque es tecnicamente posible convertirlos.
- **Latencia y throughput**: no disponibles; al ser un modelo de 0,6 GB y transformer pequeno, se espera latencia de milisegundos a centenas de milisegundos por frase en GPU y de segundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de comparativas oficiales publicadas en la informacion facilitada. Como referencia de contexto dentro de la familia OPUS-MT (modelos del mismo autor, mismo pipeline y misma licencia Apache 2.0):

| Modelo | Direccion | Arquitectura | Licencia | Repo | BLEU Tatoeba |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-ar-eo (este) | ara -> eo | transformer-align | Apache 2.0 | 0,6 GB | 18,9 |
| Otros modelos OPUS-MT ara-X | ara -> X | transformer-align | Apache 2.0 | ~0,6 GB | no disponible |
| Modelos NLLB/M2M-100 | multilingue | transformer | CC-BY-NC (NLLB) | >1 GB | no disponible |

No se han encontrado en la informacion proporcionada resultados de benchmarks de estos alternativos para poder comparar de forma rigurosa.

## Limitaciones y advertencias

- **Direccion unica**: solo traduce arabe -> esperanto; no soporta la direccion inversa (eo -> ar).
- **Calidad moderada**: BLEU de 18,9 en Tatoeba indica calidad aceptable pero lejos de sistemas estado del arte; no es apta para traduccion profesional sin revision humana.
- **Contexto limitado**: modelo entrenado a nivel de frase; textos largos deben segmentarse previamente.
- **Riesgo de alucinacion**: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas; conviene validacion en dominios tecnicos o legales.
- **Sesgos**: entrenado con corpus OPUS, que pueden reflejar sesgos de las fuentes; no hay documentacion especifica sobre mitigacion.
- **Licencia**: Apache 2.0 permite uso comercial y modificacion; no obstante, el usuario debe cumplir la atribucion correspondiente (citacion del articulo OPUS-MT).
- **Mantenimiento**: modelo fechado en 2020; no se esperan actualizaciones del autor.
- **Idiomas de origen**: aunque se listan multiples variedades del arabe, la cobertura real de dialectos (`apc`, `arq`, `arz`) puede ser desigual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ar-eo
- README OPUS Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/ara-epo/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-epo/opus-2020-06-16.zip
- Test set: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-epo/opus-2020-06-16.test.txt
- Resultados de evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-epo/opus-2020-06-16.eval.txt
- Paper OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
- Repositorio Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
