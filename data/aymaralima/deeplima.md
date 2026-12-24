# aymaralima/deeplima

## Resumen

DeepLima (v0.7.0) es un conjunto de modelos de procesamiento del lenguaje natural para la librería LIMA y su paquete Python `aymara`, desarrollado por el usuario aymaralima. No es un modelo generativo: agrupa tokenizadores, expansores de tokens multi-palabra, etiquetadores POS y morfológicos, lematizadores, analizadores de dependencias y reconocedores de entidades nombradas (NER) entrenados sobre Universal Dependencies 2.18 con embeddings fastText entrenados en C4.

El paquete cubre 52 idiomas con 73 modelos, con hiperparámetros optimizados mediante Optuna buscando un equilibrio entre precisión y velocidad. Cada idioma dispone de un modelo por defecto (normalmente un `-MERGE` entrenado con todos los treebanks del idioma) y, en algunos casos, modelos específicos por treebank para dominios concretos (ficción, redes sociales, textos legales, etc.).

Su relevancia radica en que ofrece un pipeline lingüístico completo y multilingüe para tareas de análisis estructural (tokenización, POS, lematización, parsing y NER) sin depender de modelos generativos grandes, lo que facilita su despliegue en entornos con recursos limitados y en flujos de procesamiento clásicos de PLN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de PLN especializados: tokenizadores, etiquetadores POS/morfológicos, lematizadores, parsers de dependencias y NER; no se especifica la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 52 idiomas: af, am, ar, bg, bn, ca, cs, cy, da, de, el, en, es, et, eu, fa, fr, ga, gd, gl, hi, hu, hy, is, it, ja, la, lt, lv, mr, mt, nl, no, pl, pt, ro, ru, sk, sq, sr, sv, ta, te, th, tr, ur, vi, fi, ko, sl, uk, zh |
| Licencia | per-treebank (varía según el treebank: CC BY-SA 4.0, CC BY-NC-SA 3.0/4.0, CC BY 4.0, LGPL-LR, WikiNER sin licencia declarada) |
| Formato de pesos | Archivos `.zip` por modelo y embeddings fastText `.ftz` (directorio `models/`, `models-accurate/`, `embeddings/`) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de los componentes (tokenizador, tagger, lematizador, parser, NER). Se indica que están entrenados sobre Universal Dependencies 2.18 y que utilizan embeddings fastText entrenados sobre C4. Los hiperparámetros se optimizaron con Optuna priorizando precisión y velocidad.

Los modelos se organizan en dos variantes: `models/` (modelos por defecto, con equilibrio entre precisión y velocidad) y `models-accurate/` (los más precisos cuando difieren). Los modelos `-MERGE` se entrenan con todos los treebanks de un idioma y se recomiendan para texto general; los modelos por treebank conservan el tagger y el parser de un treebank concreto cuando superan al modelo fusionado en su conjunto de desarrollo, y deben usarse solo con texto del mismo género (por ejemplo, UD_French-ALTS es francés medio). No se especifica el número de tokens de entrenamiento ni si hubo técnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelos).

## Capacidades

- Tokenización y segmentación de palabras, con expansores de tokens multi-palabra.
- Etiquetado POS (part-of-speech) y etiquetado morfológico.
- Lematización.
- Análisis de dependencias (dependency parsing).
- Reconocimiento de entidades nombradas (NER), disponible en algunos idiomas (inglés, neerlandés, francés, alemán, italiano) mediante WikiNER.
- Cobertura multilingüe en 52 idiomas, con modelos específicos por treebank para dominios como ficción, redes sociales, textos legales o poesía.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- El tailandés se marca como experimental: la segmentación de frases o palabras aún no es fiable.

## Casos de uso

- Análisis lingüístico de corpus multilingües: aplicar tokenización, POS, lematización y parsing sobre textos en cualquiera de los 52 idiomas para construir anotaciones estructuradas reutilizables en investigación.
- Extracción de entidades en inglés, francés, alemán, italiano o neerlandés: usar los modelos con NER (WikiNER) para detectar personas, organizaciones y lugares en pipelines de extracción de información.
- Preprocesamiento para búsqueda y recuperación: la lematización y el etiquetado POS permiten normalizar consultas y documentos antes de indexarlos en motores de búsqueda.
- Análisis de opiniones y redes sociales: los modelos específicos por treebank (por ejemplo, UD_Italian-PoSTWITA o UD_English-EWT) están entrenados con texto de blogs, reseñas y redes sociales, adecuados para analizar ese tipo de contenido.
- Procesamiento de textos históricos o literarios: modelos como UD_French-ALTS (francés medio) o UD_Italian-Old (poesía) permiten analizar textos de épocas o géneros concretos.
- Enriquecimiento de datos para entrenamiento de modelos: generar anotaciones POS, lemas y dependencias sobre grandes volúmenes de texto para construir datasets supervisados.
- Análisis gramatical en educación o herramientas de escritura: el parser de dependencias y el etiquetador POS pueden alimentar correctores o asistentes que expliquen la estructura de una frase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el tamaño de cada componente individual; el repositorio completo ocupa 53,5 GB, pero incluye 73 modelos y embeddings).
- GPU recomendadas: no disponible. Al tratarse de modelos de PLN especializados y no generativos, es plausible que funcionen en CPU, pero no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete Python `aymara` (PyPI) y el script `lima_models.py` de LIMA; también instalación manual descomprimiendo los `.zip` en el directorio de recursos de LIMA (`~/.local/share/lima/resources` por defecto) y copiando los embeddings `.ftz` en el subdirectorio `embd/`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas suficientes para establecer una comparativa cuantitativa con alternativas como spaCy, Stanza o UDPipe. La información disponible no permite confirmar parámetros, contexto ni resultados de benchmarks de DeepLima frente a esos sistemas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepLima v0.7.0 | No disponible | No disponible | No disponible | per-treebank | Hugging Face (aymaralima/deeplima) |
| Alternativas (spaCy, Stanza, UDPipe) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia variable por treebank: algunos modelos tienen licencias no comerciales (CC BY-NC-SA 3.0/4.0) y otros incluyen componentes WikiNER sin licencia declarada; es necesario revisar la licencia de cada modelo antes de usarlo en producción.
- El tailandés es experimental: la segmentación de frases o palabras no es fiable.
- Los modelos por treebank solo deben usarse con texto del mismo género que el treebank de entrenamiento; para texto general se recomienda el modelo `-MERGE`.
- No es un modelo generativo: no produce texto ni mantiene conversaciones; solo realiza análisis estructural.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplicable en sentido generativo) ni límites de longitud de entrada.
- El repositorio ocupa 53,5 GB, lo que puede dificultar su descarga y almacenamiento en entornos con espacio limitado.
- No se especifican requisitos de hardware ni rendimiento, por lo que la planificación de despliegue requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/aymaralima/deeplima
- Repositorio LIMA: https://github.com/aymara/lima
- Paquete Python aymara: https://pypi.org/project/aymara/
- Enlace de licencias: https://huggingface.co/aymaralima/deeplima#licenses
- Universal Dependencies: https://universaldependencies.org/
- WikiNER (referencia citada): doi:10.6084/m9.figshare.5462500
