# Helsinki-NLP/opus-mt-tc-bible-big-tai-deu_eng_fra_por_spa

## Resumen

`opus-mt-tc-bible-big-tai-deu_eng_fra_por_spa` es un modelo de traducción automática neuronal desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde lenguas tai (blt, lao, shn, tha, tts, tyj, zha) hacia cinco lenguas destino europeas (alemán, inglés, francés, portugués y español), seleccionables mediante un token de idioma al inicio de la frase (`>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<`).

El modelo sigue la arquitectura transformer-big de Marian NMT, con 236.666.326 parámetros, y se distribuye en formato PyTorch/safetensors para la librería `transformers`. Se entrenó sobre el corpus `opusTCv20230926max50+bt+jhubc`, que combina datos de OPUS, HPLT y el corpus bíblico masivamente paralelo, con tokenización SentencePiece de 32k.

Su relevancia radica en cubrir pares de traducción de muy bajos recursos (especialmente lenguas tai del sudeste asiático) hacia lenguas europeas de gran uso, con licencia Apache-2.0 y un tamaño (1,9 GB en el repositorio) manejable para despliegue en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Marian NMT, variante transformer-big) |
| Parametros totales | 236.666.326 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors/PyTorch; cuantización no documentada por el autor) |
| Idiomas soportados | Origen: blt, lao, shn, tha, tts, tyj, zha. Destino: deu, eng, fra, por, spa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch, librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo `transformer-big` implementado originalmente en Marian NMT (C++) y convertido a PyTorch para `transformers`. Utiliza tokenización SentencePiece con vocabulario de 32k (`spm32k,spm32k`). El entrenamiento se realizó con los pipelines de OPUS-MT-train sobre el conjunto `opusTCv20230926max50+bt+jhubc`, que integra datos de OPUS, HPLT bilingual data v1 y el corpus bíblico masivamente paralelo, con técnicas de back-translation (`bt`) y filtrado/limpieza (`jhubc`).

No se documentan en la información disponible detalles sobre número exacto de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa. El modelo requiere un token inicial de idioma destino (`>>id<<`) para seleccionar la lengua de salida entre las cinco válidas (`>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<`, además de `>>xxx<<`).

## Capacidades

- Traducción automática multilingüe desde siete lenguas tai hacia cinco lenguas europeas.
- Selección de lengua destino mediante token prefijo (`>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<`).
- Generación de texto text2text (pipeline `translation` en versiones anteriores de transformers).
- Procesamiento por lotes con padding mediante `MarianTokenizer` y `MarianMTModel`.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada a los pares origen-destino indicados; no es un modelo generativo de propósito general.

## Casos de uso

- Traducción de documentación técnica y manuales desde tailandés o lao hacia español, inglés o francés en entornos corporativos con contenido multilingüe del sudeste asiático.
- Localización de contenidos web y aplicaciones para mercados de habla tai (Tailandia, Laos, Shan, Zhuang) hacia los cinco idiomas destino soportados.
- Traducción de atención al cliente: procesamiento por lotes de mensajes en tailandés o lao hacia inglés o español para triaje y enrutamiento en centros de soporte.
- Subtitulado y transcripción traducida: integración en pipelines que reciben texto ASR en lenguas tai y generan subtítulos en español, francés o inglés.
- Investigación en traducción de bajos recursos: evaluación comparativa de sistemas NMT sobre pares tai-europeos usando el modelo como línea base con licencia permisiva.
- Traducción de contenido religioso y humanitario: el entrenamiento sobre el corpus bíblico paralelo lo hace adecuado para textos de organizaciones con material multilingüe de ese dominio.
- Procesamiento de archivos y bases de datos multilingües: normalización de registros en lenguas tai a un idioma común (inglés o español) para análisis posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 41.9 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0.59037 |

No se han publicado en la información disponible resultados desglosados por par de idiomas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,95 GB para los pesos (236,7 M de parámetros × 4 bytes), más overhead de activaciones; en fp16/bf16 alrededor de 0,5 GB.
- Cabe con holgura en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; también en CPU para cargas por lotes moderadas.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4 para servir múltiples instancias; cualquier GPU con más de 2 GB de VRAM es suficiente para una instancia.
- Opciones de despliegue: `transformers` con `MarianMTModel` (recomendado, ya que el pipeline `translation` se eliminó en transformers 5), servidores de inferencia compatibles con `transformers` (TGI, endpoints compatibles), y conversión a otros formatos no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-tai-deu_eng_fra_por_spa | 236,7 M | no disponible | BLEU 41,9 / chr-F 0,590 (multi-multi Tatoeba) | Apache-2.0 | Hugging Face |
| Otros modelos OPUS-MT tai-* (p. ej. variantes `tai-eng` o `tai-spa`) | no disponible en esta ficha | no disponible | no disponible | Apache-2.0 | Hugging Face (proyecto OPUS-MT) |
| Modelos NMT multilingües genéricos (p. ej. NLLB-200) | hasta 54,5 B (versión 54B) | no disponible | no disponible en esta ficha | CC-BY-NC 4.0 (no comercial) | Hugging Face |

La ventaja principal frente a alternativas multilingües de gran tamaño es la licencia Apache-2.0 (permite uso comercial) y un tamaño reducido que facilita el despliegue. No se dispone en la información proporcionada de comparativas numéricas directas con modelos equivalentes.

## Limitaciones y advertencias

- Sesgos: el modelo se entrenó con datasets públicos que pueden contener contenido perturbador, ofensivo y estereotipos históricos y actuales; el autor lo advierte explícitamente.
- Riesgo de alucinación y errores de traducción en pares de muy bajos recursos, especialmente para lenguas tai menos representadas (blt, shn, tts, tyj, zha).
- Requiere obligatoriamente el token de idioma destino (`>>id<<`) al inicio de cada frase; sin él la salida puede ser incorrecta o no corresponder al idioma esperado.
- La longitud de contexto no está documentada; no se recomienda para documentos muy largos sin segmentación previa.
- El pipeline `translation` de `transformers` se eliminó en la versión 5; es necesario usar `MarianMTModel` directamente o fijar `transformers<5`.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad ni sobre derechos de los datos de entrenamiento subyacentes.
- No apto para tareas generativas generales, razonamiento, código ni diálogo; es exclusivamente un modelo de traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-tai-deu_eng_fra_por_spa
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus bíblico masivamente paralelo: https://aclanthology.org/L14-1215/
- OPUS-MT dashboard: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/tai-deu%2Beng%2Bfra%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-05-30
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/tai-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/tai-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-29.test.txt
- Puntuaciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/tai-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-29.eval.txt
