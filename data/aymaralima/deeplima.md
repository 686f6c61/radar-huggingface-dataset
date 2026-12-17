# aymaralima/deeplima

## Resumen

DeepLima (v0.5.1) es un conjunto de 73 modelos de procesamiento lingüístico para 52 idiomas, desarrollado por aymaralima para la plataforma LIMA y su paquete Python `aymara`. No es un modelo generativo de lenguaje, sino una colección de componentes especializados: tokenizadores, expansores de tokenizadores multi-palabra (multiword-token expanders), etiquetadores POS y morfológicos, lematizadores, analizadores de dependencias y reconocedores de entidades nombradas (NER).

Los modelos están entrenados sobre Universal Dependencies 2.18 con embeddings fastText entrenados en C4, y sus hiperparámetros se optimizaron con Optuna buscando un equilibrio entre precisión y velocidad. La colección cubre 52 idiomas con 73 modelos, incluyendo modelos combinados (`-MERGE`) entrenados sobre todos los treebanks de un idioma y modelos específicos por treebank para dominios concretos.

Su relevancia radica en ofrecer un pipeline lingüístico completo, multilingüe y de código abierto para tareas de análisis sintáctico y morfológico, con licencias heredadas de los treebanks de Universal Dependencies (en su mayoría CC BY-SA, con algunas restricciones no comerciales).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (componentes de tokenización, POS/morfología, lematización, parsing de dependencias y NER sobre embeddings fastText) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (embeddings fastText en formato `.ftz`) |
| Idiomas soportados | 52: af, am, ar, bg, bn, ca, cs, cy, da, de, el, en, es, et, eu, fa, fr, ga, gd, gl, hi, hu, hy, is, it, ja, la, lt, lv, mr, mt, nl, no, pl, pt, ro, ru, sk, sq, sr, sv, ta, te, th, tr, ur, vi, fi, ko, sl, uk, zh |
| Licencia | per-treebank (varía por idioma: CC BY-SA, CC BY-NC-SA, CC BY 4.0, LGPL-LR, WikiNER) |
| Formato de pesos | ZIP con modelos por componente y embeddings fastText `.ftz` |

## Arquitectura y entrenamiento

DeepLima no es un transformer generativo, sino un conjunto de modelos de deep learning especializados por tarea lingüística. Cada idioma dispone de componentes independientes: tokenizador, etiquetador POS y morfológico, lematizador, analizador de dependencias y, en algunos idiomas (inglés, neerlandés, francés, alemán, italiano), un componente NER adicional. Los modelos se entrenan sobre los treebanks de Universal Dependencies 2.18, con embeddings fastText preentrenados sobre el corpus C4.

La optimización de hiperparámetros se realizó con Optuna, priorizando el equilibrio entre precisión y velocidad. Existen dos variantes por idioma: `models/` (modelos por defecto, elegidos por equilibrio precisión/velocidad) y `models-accurate/` (los más precisos cuando difieren). Los modelos `-MERGE` se entrenan sobre todos los treebanks de un idioma y se recomiendan para texto general; los modelos por treebank conservan tagger y parser específicos cuando superan a los combinados en su conjunto de desarrollo, y deben usarse solo con texto del mismo género (por ejemplo, UD_French-ALTS para francés medio).

## Capacidades

- Tokenización y segmentación de palabras, incluyendo expansión de tokenizadores multi-palabra.
- Etiquetado POS (part-of-speech) y morfológico.
- Lematización.
- Análisis de dependencias sintácticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER) en inglés, neerlandés, francés, alemán e italiano.
- Soporte multilingüe para 52 idiomas.
- Modelos específicos por dominio/género (ficción, noticias, redes sociales, legal, etc.) mediante treebanks concretos.
- Integración con la plataforma LIMA y el paquete Python `aymara`.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código ni tool calling.

## Casos de uso

- Análisis sintáctico de corpus multilingües: usar los modelos `-MERGE` de cada idioma para obtener árboles de dependencias y etiquetas POS sobre textos generales en 52 idiomas, aprovechando que cada modelo combinado cubre todos los treebanks disponibles del idioma.
- Pipeline de preprocesamiento para NLP: integrar los tokenizadores y lematizadores en flujos de análisis de texto (búsqueda, indexación, extracción de términos) mediante el paquete `aymara` o el comando `lima_models`.
- Extracción de entidades nombradas en inglés, neerlandés, francés, alemán e italiano: emplear el componente NER de esos idiomas para tareas de anonimización, extracción de información o enriquecimiento de datos.
- Análisis de texto histórico o de género específico: usar modelos por treebank como UD_French-ALTS (francés medio) o UD_Italian-Old (poesía) para textos cuyo registro coincide con el del treebank.
- Investigación lingüística comparada: aprovechar la cobertura de 52 idiomas y la alineación con Universal Dependencies 2.18 para estudios morfosintácticos cross-lingüísticos.
- Sistemas de corrección gramatical o asistencia a la escritura: combinar POS, lematización y parsing de dependencias para detectar errores sintácticos o generar sugerencias basadas en estructura.
- Procesamiento de textos legales o administrativos: emplear modelos de treebank específicos (por ejemplo, UD_Icelandic-GC para noticias y gobierno) cuando el dominio esté bien representado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación para el tailandés (modelo experimental) indicando que su segmentación de frases o palabras sigue siendo poco fiable, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 53,0 GB, pero el tamaño de cada modelo individual y de los embeddings fastText no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete Python `aymara` (`lima_models`), plataforma LIMA, o despliegue manual descomprimiendo los ZIP en el directorio de recursos de LIMA (`~/.local/share/lima/resources` por defecto) y copiando los embeddings `.ftz` en el subdirectorio `embd/`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepLima (aymaralima) | Pipeline lingüístico (tokenización, POS, lematización, parsing, NER) | 52 | no disponible | per-treebank | Hugging Face |
| spaCy | Pipeline lingüístico | ~20+ | no disponible | MIT / comercial | pip, GitHub |
| Stanza (Stanford) | Pipeline lingüístico sobre UD | 70+ | no disponible | Apache 2.0 | pip, GitHub |
| UDPipe | Pipeline lingüístico sobre UD | 50+ | no disponible | Mozilla 2.0 / varias | GitHub, pip |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a cobertura de idiomas, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencias variables por treebank: muchos modelos tienen licencias no comerciales (CC BY-NC-SA), lo que restringe su uso comercial en varios idiomas (por ejemplo, árabe, vasco, búlgaro, checo, estonio, gallego, hindi, húngaro, entre otros). Es imprescindible revisar la licencia de cada modelo concreto antes de usarlo en producción.
- El modelo tailandés es experimental y su segmentación de frases o palabras es poco fiable.
- Los modelos por treebank solo son adecuados para textos del mismo género que el treebank; usarlos con otros dominios puede degradar la precisión.
- No es un modelo generativo: no sirve para generación de texto, razonamiento, código ni tareas conversacionales.
- Los modelos NER solo están disponibles para inglés, neerlandés, francés, alemán e italiano.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber errores de etiquetado o segmentación en dominios no representados.
- No hay información sobre sesgos, latencia ni requisitos de hardware en la documentación disponible.
- El componente NER de varios idiomas usa WikiNER sin licencia declarada (doi:10.6084/m9.figshare.5462500) y texto de Wikipedia bajo CC BY-SA, lo que añade incertidumbre legal.

## Enlaces

- Hugging Face: https://huggingface.co/aymaralima/deeplima
- Repositorio LIMA: https://github.com/aymara/lima
- Paquete Python aymara: https://pypi.org/project/aymara/
- Universal Dependencies: https://universaldependencies.org/
- Licencias (sección en la model card): https://huggingface.co/aymaralima/deeplima#licenses
- WikiNER (doi): https://doi.org/10.6084/m9.figshare.5462500
