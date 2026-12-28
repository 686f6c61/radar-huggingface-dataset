# Helsinki-NLP/opus-mt-caenes-eo_tiny

## Resumen

`Helsinki-NLP/opus-mt-caenes-eo_tiny` es un modelo de traduccion automatica neuronal multilingue de la familia OPUS-MT, desarrollado por el grupo Helsinki-NLP (Language Technology Research Group de la Universidad de Helsinki). Traduce hacia esperanto (eo) desde tres lenguas de origen: catalan (ca), ingles (en) y espanol (es), de modo que un unico checkpoint cubre tres pares de traduccion (ca-eo, es-eo, en-eo).

Se trata de un modelo MarianMT con arquitectura "tiny", lo que implica una reduccion importante de capas y dimensiones frente a los modelos OPUS-MT estandar, con un repositorio de apenas 0,1 GB. Es relevante porque la familia OPUS-MT es una de las referencias abiertas para traduccion de bajo recurso, y las variantes "tiny" permiten ejecutar traduccion en hardware muy limitado (CPU, GPUs modestas) o integrarla en pipelines donde el coste por token es critico.

Un aspecto clave para el desarrollador: el modelo no esta pensado para inferencia directa con `transformers`, sino con el binario `marian-decoder` de Marian NMT, usando los ficheros `model.npz.best-chrf.npz`, `tiny.decoder.yml` y `vocab.spm` incluidos en el repositorio. No se han publicado cifras de benchmarks (BLEU, ChrF) en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, configuracion tiny) |
| Parametros totales | no disponible (repositorio de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato NPZ de Marian; no se documentan cuantizaciones) |
| Idiomas soportados | eo, en, es, ca (direccion: en/es/ca → eo) |
| Licencia | Apache-2.0 (principal) OR CC-BY-4.0 (dual) |
| Formato de pesos | NPZ de Marian (`model.npz.best-chrf.npz`), tokenizador SentencePiece (`vocab.spm`), configuracion YAML (`tiny.decoder.yml`) |

Nota: los tags declaran arquitectura `marian`, pipeline `translation` y metricas evaluadas `bleu` y `chrf`, pero no se publican valores numericos.

## Arquitectura y entrenamiento

El modelo es un Transformer encoder-decoder de tipo Marian, entrenado con el framework Marian NMT. La configuracion se describe como "tiny architecture": el repositorio ocupa 0,1 GB, lo que sugiere un modelo de pocos millones de parametros, aunque no se detalla el numero de capas, dimensiones de modelo ni cabezas de atencion. El tokenizador es SentencePiece (`vocab.spm`), compartido entre fuente y destino (en el script de ejemplo se pasa `--vocabs vocab.spm vocab.spm`).

Los datos de entrenamiento provienen de **Tatoeba** (datos paralelos), con **FLORES-200** como conjunto de desarrollo. El autor documenta tres cifras de pares de frases por idioma origen hacia esperanto: **ca-eo: 672.931**, **es-eo: 4.677.945** y **eo-en: 5.000.000**. No se indica si hubo destilacion, filtrado adicional, backtranslation o tecnicas de regularizacion de datos; el checkpoint se selecciona por ChrF (`best-chrf`). No se mencionan etapas de RLHF ni DPO, algo esperable en un modelo de traduccion.

La inferencia recomendada se realiza con `marian-decoder`, pasando la configuracion `tiny.decoder.yml`, el checkpoint, los vocabularios SentencePiece y la opcion `--normalize`. El repositorio incluye un script de ejemplo `run_model.sh`.

## Capacidades

- Traduccion automatica hacia esperanto desde catalan, ingles y espanol en un solo checkpoint, con normalizacion de texto (`--normalize`).
- Modelo multilingue de origen: comparte parametros entre los tres pares de traduccion hacia eo.
- Tokenizacion SentencePiece integrada.
- Entrenamiento orientado a frases paralelas (Tatoeba) y evaluado en desarrollo con FLORES-200.
- No dispone de tool calling, function calling ni soporte de agentes (no aplicable a un modelo de traduccion).
- No se documentan capacidades de vision, audio, razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte de otros idiomas distintos de ca, en, es y eo.

## Casos de uso

- Traduccion de contenido al esperanto en entornos de bajo recurso: el modelo, al ser "tiny" y ocupar 0,1 GB, puede desplegarse en una CPU modesta o una GPU de gama baja para traducir textos cortos sin infraestructura especializada, gracias a su formato compatible con `marian-decoder` y su bajo peso en disco.
- Normalizacion y localizacion de interfaces multilingues hacia esperanto: al cubrir ca, en y es con un unico checkpoint, se puede integrar en un pipeline que detecte el idioma de origen y enviarlo al mismo modelo, reduciendo el numero de servicios a mantener.
- Procesamiento por lotes de frases de Tatoeba o corpus comparables: el modelo se ha entrenado precisamente con datos de este tipo, por lo que es adecuado para traducir frases cortas y paralelas con la opcion `--normalize`.
- Prototipado e investigacion en traduccion de bajo recurso: util como linea base rapida en experimentos de traduccion hacia esperanto antes de escalar a modelos mayores de la familia OPUS-MT.
- Integracion en herramientas de estudio del esperanto: generar equivalencias en esperanto a partir de textos en catalan, espanol o ingles en aplicaciones educativas, dado el reducido coste de inferencia y el tamaño del artefacto.
- Evaluacion y comparacion de calidad con FLORES-200: al usarse FLORES-200 como conjunto de desarrollo, el modelo encaja en pipelines de evaluacion comparativa junto a otras variantes OPUS-MT.
- Generacion de subtitulos o glosas en proyectos comunitarios de traduccion: su despliegue local sin dependencias de nube lo hace apto para proyectos con presupuestos reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las metricas `bleu` y `chrf` en los metadatos y nombra el checkpoint por ChrF (`best-chrf`), pero no proporciona valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB, lo que indica un modelo muy pequeno en disco.
- VRAM estimada para inferencia: no disponible de forma exacta; dado el tamaño del artefacto, cabe holgadamente en GPUs de consumo e incluso se puede ejecutar en CPU.
- GPU recomendadas: no disponibles en la documentacion. Cualquier GPU con soporte CUDA (incluida una RTX de gama media o baja) deberia ser suficiente para `marian-decoder`; el modelo tambien puede correr en CPU.
- ¿Cabe en GPU de consumo?: si, por el tamaño del artefacto, aunque no se aportan cifras oficiales de memoria.
- Opciones de despliegue: `marian-decoder` (metodo recomendado por el autor); no esta pensado para `transformers`, por lo que no se garantiza su uso directo con vLLM, TGI, llama.cpp u Ollama (no disponibles como opciones documentadas).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Direccion | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Helsinki-NLP/opus-mt-caenes-eo_tiny` | ca/en/es → eo | MarianMT tiny | no disponible | Apache-2.0 OR CC-BY-4.0 | Hugging Face |
| Variantes OPUS-MT "base"/"big" de Helsinki-NLP | varios pares | MarianMT | no disponible | Apache-2.0 / CC-BY-4.0 | Hugging Face, no disponibles como datos especificos en esta ficha |
| Otros modelos dedicados a eo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmark ni de especificaciones comparables de otros modelos en la informacion proporcionada, por lo que la comparativa numerica no esta disponible.

## Limitaciones y advertencias

- El modelo no esta pensado para inferencia directa con `transformers`; debe usarse `marian-decoder` con los ficheros proporcionados. Omitir esto puede provocar errores de carga.
- Solo traduce hacia esperanto; no cubre el sentido inverso (eo → ca/en/es) ni la traduccion directa entre ca, en y es.
- La configuracion "tiny" implica menor capacidad que las variantes estandar de OPUS-MT, con probable perdida de calidad en frases largas o complejas; no se aportan BLEU/ChrF para cuantificar la perdida.
- Entrenado principalmente con Tatoeba (frases cortas y paralelas); el rendimiento fuera de ese dominio (textos tecnicos, legales, conversacionales largos) no esta documentado y puede degradarse.
- No se documentan sesgos ni filtros de contenido; como cualquier modelo entrenado con datos paralelos de la comunidad, puede heredar sesgos de Tatoeba.
- Riesgo de alucinacion o traduccion literal en terminologia especializada; no se documenta ningun mecanismo de salvaguarda.
- Licencia dual: Apache-2.0 como licencia principal y CC-BY-4.0 como alternativa; el uso comercial es posible, pero conviene verificar el cumplimiento de la licencia elegida (en CC-BY-4.0 se exige atribucion).
- Descargas y "likes" registrados en la ficha son 0 en el momento de la consulta, lo que puede indicar un modelo reciente o poco utilizado; la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-caenes-eo_tiny
- Documentacion de Marian NMT: https://marian-nmt.github.io/docs/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper de OPUS-MT / Helsinki-NLP: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
