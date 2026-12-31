# Helsinki-NLP/opus-mt-tc-big-gmq-gmq

## Resumen

opus-mt-tc-big-gmq-gmq es un modelo de traducción automática neuronal desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) como parte de la familia OPUS-MT. Cubre la traducción multilingüe entre las lenguas germánicas del norte: danés (da), islandés (is), noruego bokmål (nb), noruego nynorsk (nn) y sueco (sv), en cualquier combinación de pares dentro de ese conjunto. El sufijo "gmq" corresponde al código ISO de las lenguas germánicas septentrionales.

El modelo se basa en la arquitectura Marian (transformer encoder-decoder para text2text), con aproximadamente 212 millones de parámetros, y se publica bajo licencia Apache 2.0 en formato PyTorch, TensorFlow y safetensors. La relevancia de este modelo radica en que un único checkpoint maneja las 20 combinaciones entre las cinco lenguas, evitando desplegar un modelo distinto por cada par, y ofrece resultados especialmente sólidos en pares cercanos como danés-sueco o noruego bokmål-nynorsk, donde el dominio de la morfosintaxis compartida es alta.

Está pensado para desarrolladores que necesitan traducción de alta calidad entre lenguas nórdicas en pipelines locales o de investigación, donde el bajo coste computacional (modelo de 212M parámetros, ejecutable en CPU) y la licencia permisiva son factores decisivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parámetros totales | 212.120.651 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en fp32; convertibles a GGUF/ONNX por la comunidad) |
| Idiomas soportados | da, is, nb, nn, sv |
| Licencia | Apache 2.0 (y CC-BY-4.0 en la metadata) |
| Formato de pesos | safetensors, PyTorch (.bin), TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer estándar encoder-decoder orientado a secuencia a secuencia, entrenado en el marco del proyecto OPUS-MT de la Universidad de Helsinki. La nomenclatura "big" indica una variante de mayor capacidad dentro de la familia tc (transformer cross-lingual), con 212 millones de parámetros, que multiplica el tamaño de las variantes base. Es un modelo entrenado con datos paralelos multilingües compilados de OPUS, con un esquema "many-to-many" dentro del subconjunto de lenguas germánicas septentrionales, de modo que un mismo modelo traduce entre cualquiera de los cinco idiomas.

No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. No se documentan innovaciones específicas más allá de las propias de la familia OPUS-MT: tokenización compartida entre lenguas y entrenamiento conjunto de todos los pares. El modelo no incorpora modos de razonamiento ni decodificación especulativa.

## Capacidades

- Traducción de texto entre las 20 combinaciones de pares de danés, islandés, noruego bokmål, noruego nynorsk y sueco.
- Generación de texto de salida en la lengua destino mediante pipeline `translation` de transformers.
- Uso directo con la librería `transformers` (clases MarianMTModel y MarianTokenizer).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No soporta tool calling, function calling ni agentes.
- No es un modelo multimodal ni de razonamiento multi-paso; es exclusivamente un traductor seq2seq.
- Sin capacidades multilingües fuera del conjunto de cinco lenguas germánicas septentrionales.

## Casos de uso

- Traducción localizada de contenido editorial entre lenguas nórdicas: el modelo puede traducir artículos, documentación o descripciones de producto entre danés, sueco y noruego bokmål, y es especialmente adecuado para pares cercanos como danés-sueco (BLEU 39,0 en FLORES) ya que captura las correspondencias morfosintácticas compartidas.
- Localización de interfaces de aplicaciones nórdicas: con un único modelo se cubren los 20 pares, simplificando el despliegue de una app para los cinco mercados lingüísticos sin necesidad de orquestar múltiples checkpoints ni motores de terceros.
- Traducción de documentación técnica y legal para administraciones nórdicas: aunque el islandés presenta peor rendimiento por su menor disponibilidad de datos paralelos, el modelo permite pipelines internos en infraestructura propia con licencia permisiva, importante para datos sensibles.
- Subtitulado y transcripción traducida: la baja huella computacional (212M parámetros) permite ejecutar la traducción en CPU o en GPUs modestas junto a un ASR, integrando subtítulos traducidos entre sueco y noruego en tiempo casi real.
- Análisis comparativo de corpus multilingües en investigación: investigadores pueden traducir al inglés o entre lenguas nórdicas corpus foréticos de historia o filología para equiparar fuentes y aplicar análisis de tema o sentimiento de forma consistente.
- Normalización de datos para entrenamiento de modelos: el modelo puede usarse como componente previo de limpieza y armonización lingüística en proyectos que construyen corpus paralelos a partir de fuentes heterogéneas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card). No verificados.

| Par de traducción | Dataset | BLEU | chr-F |
|---|---|---|---|
| isl-swe | europeana2021 | 22,2 | 0,45562 |
| nob-isl | europeana2021 | 29,7 | 0,54171 |
| nob-swe | europeana2021 | 54,0 | 0,73891 |
| dan-isl | flores101-devtest | 22,2 | 0,50227 |
| dan-nob | flores101-devtest | 28,6 | 0,58445 |
| dan-swe | flores101-devtest | 38,5 | 0,65000 |
| isl-dan | flores101-devtest | 27,2 | 0,53630 |
| isl-nob | flores101-devtest | 20,5 | 0,49434 |
| isl-swe | flores101-devtest | 26,0 | 0,53373 |
| nob-dan | flores101-devtest | 31,7 | 0,59657 |
| nob-isl | flores101-devtest | 18,9 | 0,47432 |
| nob-swe | flores101-devtest | 31,3 | 0,60030 |
| swe-dan | flores101-devtest | 39,0 | 0,64340 |
| swe-isl | flores101-devtest | 21,7 | 0,49590 |
| swe-nob | flores101-devtest | 28,9 | 0,58336 |
| dan-nob | tatoeba-test-v2021-08-07 | 78,2 | 0,87556 |
| dan-swe | tatoeba-test-v2021-08-07 | 72,5 | 0,83556 |
| nno-nob | tatoeba-test-v2021-08-07 | 78,9 | 0,88349 |
| nob-dan | tatoeba-test-v2021-08-07 | (no disponible) | (no disponible) |

## Requisitos de hardware

- VRAM estimada en fp32: en torno a 0,9 GB para los pesos (212M × 4 bytes) más overhead de activaciones; con fp16/bf16 baja a ~0,5 GB.
- Cabe en CPU con inferencia aceptable para traducción de texto; no requiere GPU obligatoriamente.
- En GPU: cualquier tarjeta con 2 GB o más de VRAM, incluidas RTX 3060, RTX 4090, A100 y H100 (estos últimos muy sobredimensionados para el tamaño del modelo).
- Cabe en GPUs de consumo máximas y en sistemas integrados con suficiente RAM.
- Opciones de despliegue: `transformers` (MarianMTModel) nativo, vLLM no aplica directamente (no es un modelo causal), llama.cpp puede convertirse a GGUF para inferencia local; TensorFlow Serving con el formato TF exportado.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| opus-mt-tc-big-gmq-gmq | 212M | da, is, nb, nn, sv | Apache 2.0 | no disponible | Modelo único many-to-many para lenguas nórdicas |
| opus-mt-tc-big-en-gmq (familia) | similar | en → da/is/nb/nn/sv | Apache 2.0 | no disponible | Variante de traducción inglés → nórdicas |
| MarianMT base (Helsinki) | 77M aprox. | pares individuales | Apache 2.0 | no disponible | Variantes más pequeñas, una por par |
| M2M-100 (Meta) | 418M / 1,2B | 100 idiomas | MIT | no disponible | Multilingüe amplio, pero menos especializado en nórdicas |

No hay en la información disponible comparativas directas con modelos como NLLB de Meta (600M–54B), aunque cabría situarlo como alternativa más pequeña y especializada.

## Limitaciones y advertencias

- El rendimiento en islandés es notablemente inferior al de los pares entre lenguas escandinavas continentales (BLEU 18,9 en nob-isl frente a 39,0 en swe-dan), debido a la menor cantidad de datos paralelos disponibles; las traducciones hacia o desde islandés deben revisarse con más cuidado.
- Como modelo exclusivamente seq2seq y sin mecanismos de razonamiento, puede producir traducciones literalmente incorrectas si el texto fuente incluye jerga, errores o construcciones no vistas en entrenamiento.
- Riesgo de alucinación/invención en segmentos cortos o ambiguos: los modelos Marian tienden a omitir o duplicar contenido en oraciones muy largas.
- No debe utilizarse para traducción en dominios muy especializados (médico, legal) sin datos de ajuste o revisión experta, ya que no se documenta ajuste específico por dominio.
- El modelo no gestiona más idiomas que los cinco indicados; introducir texto en inglés u otras lenguas produce salidas degradadas.
- La licencia dual indicada (Apache-2.0 y CC-BY-4.0) conviene revisarla antes de uso comercial exigente: aunque el proyecto OPUS-MT suele publicar bajo Apache-2.0, la metadata lista ambas licencias.
- No se garantiza soporte actualizado del framework en el futuro; el modelo se creó en 2022 y la model card tiene fecha de actualización reciente en metadatos pero no documenta cambios de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-gmq
- Proyecto OPUS-MT del grupo de la Universidad de Helsinki: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://github.com/marian-nmt/marian
- Dataset FLORES-101: https://github.com/facebookresearch/flores
- Dataset Tatoeba: https://tatoeba.org
- Dataset Europeana: https://www.europeana.eu
