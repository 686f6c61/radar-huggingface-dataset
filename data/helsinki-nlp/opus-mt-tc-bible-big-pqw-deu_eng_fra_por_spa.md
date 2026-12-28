# Helsinki-NLP/opus-mt-tc-bible-big-pqw-deu_eng_fra_por_spa

## Resumen

El modelo `opus-mt-tc-bible-big-pqw-deu_eng_fra_por_spa` es un sistema de traducción automática neuronal desarrollado por el Grupo de Investigación en Tecnología del Lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde un conjunto amplio de lenguas malayo-polinesias occidentales (etiquetadas como `pqw`, que incluye idiomas como el indonesio, javanés, tagalo, cebuano, malayo, acehnés o buginés, entre otros) hacia cinco lenguas de destino: alemán (`deu`), inglés (`eng`), francés (`fra`), portugués (`por`) y español (`spa`).

Técnicamente se trata de un transformer de tipo `transformer-big` entrenado originalmente con Marian NMT y convertido a PyTorch mediante la librería `transformers` de Hugging Face. Cuenta con aproximadamente 237 millones de parámetros y un tamaño de repositorio de 1,9 GB en formato safetensors. Su relevancia radica en que cubre la dirección de traducción menos atendida (lenguas de bajos recursos hacia lenguas europeas de alto recursos) y permite seleccionar el idioma de destino mediante un token inicial explícito.

Este modelo forma parte de la familia OPUS-MT-tc-bible, construida sobre datos paralelos del corpus bíblico multilingüe y del Tatoeba Translation Challenge. La versión publicada en Hugging Face data de octubre de 2024, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante `transformer-big`) |
| Parametros totales | 237.067.101 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizacion no documentada) |
| Idiomas soportados | 56 lenguas de origen (malayo-polinesias occidentales) y 5 de destino (deu, eng, fra, por, spa) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder de tipo `transformer-big`, implementada originalmente en Marian NMT (C++) y posteriormente convertida a PyTorch para su uso con la librería `transformers`. El entrenamiento emplea tokenizadores SentencePiece con vocabulario de 32.000 tokens (`spm32k,spm32k`), uno para el lado fuente y otro para el destino.

Los datos de entrenamiento provienen del conjunto `opusTCv20230926max50+bt+jhubc`, parte del Tatoeba Translation Challenge, que combina datos paralelos de OPUS, el corpus bíblico masivamente paralelo y datos bilinguales de HPLT v1. El sufijo `bt` indica retro-traducción (back-translation) y `jhubc` hace referencia a una fuente de datos paralelos adicional. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO, que no son habituales en modelos NMT de este tipo.

Un rasgo operativo destacable es que el modelo requiere un token inicial explícito de idioma de destino (`>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<`), lo que permite reutilizar un único modelo para cinco direcciones de salida distintas.

## Capacidades

- Traducción automática multilingüe desde 56 lenguas malayo-polinesias occidentales hacia cinco lenguas europeas (alemán, inglés, francés, portugués y español).
- Selección del idioma de destino mediante token inicial (`>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<`).
- Generación de texto a texto en el contexto de tareas de traducción.
- Manejo de texto con tokenización SentencePiece compartida.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación y contenidos hacia español: el modelo permite traducir textos en indonesio, javanés, tagalo o malayo a español en un único paso, útil para localización de contenidos en mercados del sudeste asiático.
- Atención al cliente multilingüe: integrado en un pipeline de soporte, puede traducir consultas de usuarios en lenguas filipinas o indonesias hacia inglés o español para que un agente humano las procese, aprovechando la cobertura de 56 lenguas de origen.
- Traducción de contenidos religiosos y literarios: al estar entrenado sobre el corpus bíblico multilingüe, es especialmente adecuado para traducir textos de dominio religioso entre las lenguas cubiertas.
- Procesamiento de corpus de investigación: investigadores en lingüística computacional pueden usarlo para generar traducciones de referencia en lenguas de bajos recursos hacia inglés o español y evaluar fenómenos morfosintácticos.
- Enriquecimiento de datasets paralelos: sirve para generar pares de traducción sintéticos (por ejemplo, indonesio-español) que alimenten el entrenamiento de otros modelos o sistemas de recuperación multilingüe.
- Traducción de reseñas y contenido generado por usuarios: en plataformas con usuarios de Indonesia, Filipinas o Malasia, puede traducir reseñas y comentarios a inglés o español para análisis de sentimiento y moderación.
- Normalización de datos para búsqueda multilingüe: puede traducir consultas en lenguas locales a inglés para indexarlas en un motor de búsqueda monolingüe.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index son los siguientes:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 30,4 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0,48107 |

No se han publicado en la información disponible resultados desglosados por par de idiomas ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1 GB para los pesos (237 M de parámetros), más memoria para activaciones y buffers; en la práctica, entre 1,5 y 2,5 GB según la longitud de las secuencias.
- En fp16/bf16, la huella de pesos se reduce a unos 475 MB, por lo que cabe con holgura en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. En CPU también es viable para volúmenes moderados.
- Cabe en GPUs de consumo como GTX 1650, RTX 3050 o superiores.
- Opciones de despliegue: `transformers` (MarianMTModel), servidores de inferencia compatibles con Hugging Face (TGI, vLLM), y exportación a ONNX o CTranslate2 para optimización. No se documenta soporte nativo en llama.cpp u Ollama por tratarse de un modelo encoder-decoder Marian.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| opus-mt-tc-bible-big-pqw-deu_eng_fra_por_spa | 237 M | No disponible | NMT multilingüe pqw → 5 lenguas europeas | Apache-2.0 |
| opus-mt-tc-bible-big-pqw-deu_eng_fra_por_spa (variantes OPUS-MT por par) | Variable (menor en modelos por par) | No disponible | NMT por par de idiomas | Apache-2.0 |
| NLLB-200 (Meta) | Hasta 54,5 B (versión 54B); 600 M en versión distilled | 512 tokens (aprox.) | NMT multilingüe 200 lenguas | CC-BY-NC 4.0 (no comercial) |
| M2M-100 (Meta) | 418 M / 1,2 B / 10 B | No disponible | NMT multilingüe 100 lenguas | MIT (código) / licencia de pesos específica |

La comparativa se limita a características estructurales; no se dispone de datos de rendimiento comparativo en la información proporcionada. Frente a NLLB-200, este modelo ofrece licencia Apache-2.0 permisiva para uso comercial, mientras que NLLB-200 restringe el uso comercial. Frente a modelos por par de OPUS-MT, esta variante concentra cinco direcciones de salida en un solo checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: la model card advierte explícitamente de que el modelo se entrenó con datos públicos que pueden contener contenido perturbador, ofensivo y estereotipos históricos y actuales.
- Riesgo de alucinación: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas en segmentos ambiguos o fuera de dominio; no dispone de mecanismos de verificación.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada; los modelos Marian suelen estar limitados a secuencias de unos 512 tokens, pero este dato no se confirma en la información disponible.
- Cobertura lingüística asimétrica: solo traduce desde lenguas malayo-polinesias occidentales hacia las cinco lenguas europeas indicadas; no cubre la dirección inversa ni otros pares.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; no obstante, el contenido de los datos de entrenamiento puede arrastrar obligaciones adicionales según la jurisdicción.
- Caveat para producción: requiere el token inicial de idioma de destino; si se omite o se usa uno no válido, la salida puede ser incorrecta. La model card indica que el pipeline `translation` fue eliminado en `transformers` 5, por lo que en versiones recientes debe usarse `MarianMTModel` directamente.
- El modelo está orientado a traducción y no a generación abierta; no debe emplearse como modelo conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-pqw-deu_eng_fra_por_spa
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/pqw-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30.zip
- OPUS-MT dashboard: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/pqw-deu%2Beng%2Bfra%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-05-30
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Documentación Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus bíblico masivamente paralelo: https://aclanthology.org/L14-1215/
- OPUS: https://opus.nlpl.eu/
- Marian NMT: https://marian-nmt.github.io/
