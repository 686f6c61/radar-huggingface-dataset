# Helsinki-NLP/opus-mt-tc-big-de-gmq

## Resumen

`opus-mt-tc-big-de-gmq` es un modelo de traducción automática neuronal desarrollado por el grupo de tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Convierte texto en alemán hacia lenguas nórdicas (danés, islandés, noruego bokmål y sueco) y forma parte de la familia OPUS-MT-tc, que amplía la cobertura lingüística de los modelos OPUS-MT originales hacia pares de baja disponibilidad de datos. El modelo tiene 234.503.576 parámetros y se publicó en agosto de 2022.

Técnicamente es un transformer tipo Marian entrenado con el framework Marian NMT (C++) y convertido a PyTorch para la librería `transformers`. Su relevancia actual reside en que ofrece traducciones de calidad solida para alemán → nórdico con una infraestructura de pesos ligera (repo de 3,1 GB), licencia permisiva (Apache 2.0 / CC-BY 4.0) y una API estándar del pipeline `translation`, lo que permite desplegarlo sin GPU de gran tamaño.

El modelo es multilingüe en el lado destino: requiere un token de idioma al inicio de la frase (`>>dan<<`, `>>isl<<`, `>>nob<<`, `>>swe<<` y otros objetivos válidos de la rama `gmq`) para seleccionar la lengua de salida. La ventana de contexto y los detalles de preprocesado no están explicitados en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | 234 503 576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser un modelo PyTorch/Safetensors puede cuantizarse a FP16/BF16/INT8 con herramientas estándar |
| Idiomas soportados | Entrada: alemán (deu). Salida: danés, islandés, noruego bokmål, sueco (anotados como `dan`, `isl`, `nob`, `swe`) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | Safetensors, PyTorch y TensorFlow (tags de Hugging Face) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian NMT (transformer encoder-decoder, variante "big") implementada en C++ con Marian NMT y posteriormente convertida a PyTorch para `transformers`. La familia OPUS-MT-tc se entrena con los datos paralelos publicados en OPUS y con las recetas del repositorio `OPUS-MT-train`. La nomenclatura "tc" alude al Tatoeba Translation Challenge, y "big" indica que se trata de la variante de mayor tamaño de la familia.

No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de optimización posteriores como RLHF o DPO (no aplicables a un modelo de traducción discriminativa de encoder-decoder). Tampoco se explicitan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de texto de alemán a danés, islandés, noruego bokmål y sueco mediante el token `>>dan<<`, `>>isl<<`, `>>nob<<` o `>>swe<<` al inicio de la frase.
- Generación texto-a-texto mediante la tarea `text2text-generation` de la librería `transformers`.
- Soporte de tokens de selección de idioma objetivo válidos adicionales declarados en la model card: `>>dan<<`, `>>fao<<`, `>>isl<<`, `>>jut<<`, `>>nno<<`, `>>nob<<`, `>>non<<`, `>>nrn<<`, `>>ovd<<`, `>>qer<<`, `>>rmg<<`, `>>swe<<`.
- Pipeline `translation` de Hugging Face listo para uso con `MarianMTModel` y `MarianTokenizer`.
- Compatibilidad con TensorFlow y PyTorch (tags de Hugging Face).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".

## Casos de uso

- Traducción de documentación técnica alemana al sueco o danés dentro de equipos con documentación multi-idioma: el modelo permite pasar manuales y guías de producto con un único checkpoint y la etiqueta `>>swe<<` o `>>dan<<`, simplificando el mantenimiento del pipeline.
- Localización de aplicaciones para mercados nórdicos: integrar el modelo en un flujo que segmente por frases o párrafos y aplique `>>isdan<<`/`>>sswe<<` según la configuración del usuario, con la ventaja de compartir pesos entre las cuatro lenguas destino.
- Atención al cliente automatizada en alemán con respuestas localizadas: enrutar el mensaje a la traducción de salida apropiada (`>>dan<<`, `>>nob<<`, `>>swe<<`) y así atender consultas de usuarios nórdicos sin un servicio de traducción externo.
- Traducción de subtítulos o contenido editorial: aplicar al texto en bruto y revisión humana posterior, aprovechando los BLEU de 34-36 en FLORES-101 hacia danés y sueco, que indican calidad suficiente para borradores.
- Análisis de contenido audiovisual o registros de soporte: normalizar texto alemán a sueco o noruego bokmål antes de pasar un pipeline de análisis (clasificación, resumen) que solo dispone de recursos en esas lenguas.
- Traducción de correos y notificaciones internas hacia islandés: el modelo es uno de los pocos recursos permisivos que cubre `deu-isl`, útil cuando hay que localizar comunicaciones al islandés sin depender de servicios de pago.
- Generación multilingüe de datos sintéticos: usar el modelo para generar paralelos de alemán → danés/sueco/noruego que alimenten modelos posteriores o evaluación de sistemas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos `verified: false`):

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| deu-dan | flores101-devtest | 35,6 | 0,62363 |
| deu-isl | flores101-devtest | 20,6 | 0,48691 |
| deu-nob | flores101-devtest | 25,3 | 0,55765 |
| deu-swe | flores101-devtest | 34,7 | 0,62323 |
| deu-dan | tatoeba-test-v2021-08-07 | 58,7 | 0,74306 |
| deu-isl | tatoeba-test-v2021-08-07 | 47,1 | 0,65180 |
| deu-nob | tatoeba-test-v2021-08-07 | 52,5 | 0,71062 |
| deu-swe | tatoeba-test-v2021-08-07 | 58,3 | 0,72658 |

No se publican en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks ajenos a la traducción. Tampoco se aportan cifras comparativas con modelos similares dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no explicitada en la información disponible. Con 234,5 M de parámetros, el peso del modelo ocupa aproximadamente 0,9 GB en FP32 y 0,45 GB en FP16, a lo que hay que sumar activaciones y buffers de decodificación; estimaciones razonables se sitúan en 1-2 GB de VRAM en FP16 para secuencias moderadas.
- GPU recomendadas: no se indican en la model card. Por tamaño, el modelo es viable en GPUs de gama consumer como RTX 3060, RTX 4070 o RTX 4090; también cabe en GPUs de centro de datos como A100 o H100, aunque estas están sobreespecificadas para 234 M de parámetros.
- Cabe en GPU consumer: sí, por las dimensiones de los pesos; no se documenta una recomendación oficial.
- Opciones de despliegue: pipeline `translation` de `transformers` con `MarianMTModel` y `MarianTokenizer`; también puede servirse con TGI o con llama.cpp si se convierte a GGUF (no documentado en la model card). No se documenta compatibilidad con vLLM ni con Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas destino | Rendimiento publicado |
|---|---|---|---|---|---|
| `opus-mt-tc-big-de-gmq` | 234,5 M | No disponible | Apache 2.0 / CC-BY 4.0 | dan, isl, nob, swe (+ otros gmq) | BLEU 20,6-35,6 en FLORES-101 |
| Otros modelos OPUS-MT `de-*` (p. ej. `opus-mt-de-en`, `opus-mt-de-fr`) | No disponible en esta información | No disponible | Apache 2.0 / CC-BY 4.0 | Lenguas no nórdicas | No disponible en esta información |
| `Helsinki-NLP/opus-mt-de-sv` (si existe en el catálogo) | No disponible en esta información | No disponible | Apache 2.0 / CC-BY 4.0 | sueco | No disponible en esta información |

No se dispone en la información proporcionada de comparativas con modelos alternativos de la misma categoría (NLLB, M2M-100, modelos comerciales); se indica como no disponible.

## Limitaciones y advertencias

- Sesgos: la model card advierte de que los datos públicos usados en el entrenamiento pueden contener contenido ofensivo o perturbador y propagar estereotipos históricos y actuales.
- Riesgo de alucinación / fidelidad: como todo sistema NMT, puede producir omisiones, adiciones o cambios de sentido en textos largos o ambiguos; los BLEU bajos en `deu-isl` (20,6 en FLORES-101) sugieren calidad notablemente inferior hacia islandés frente a danés y sueco.
- Idioma: el modelo solo acepta alemán como entrada; las lenguas destino válidas deben indicarse con el token `>>id<<` al inicio de la frase o se obtendrán resultados inconsistentes. La lista exacta de etiquetas aceptadas está en la model card.
- Cobertura: `fao`, `non`, `nrn`, `ovd`, `qer`, `rmg`, `jut` y `nno` aparecen como destinos válidos, pero no hay métricas publicadas para ellos en la información disponible.
- Licencia: doble licencia Apache 2.0 o CC-BY 4.0; es necesario atribuir al proyecto OPUS-MT y verificar los términos aplicables en cada caso de uso.
- Contexto y segmentación: la ventana de contexto no se publica; para documentos largos habrá que segmentar en frases o párrafos.
- Reproducibilidad: los BLEU y chr-F del `model-index` figuran como `verified: false`; conviene reproducirlos en el corpus objetivo antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-de-gmq
- Modelo original (Marian): https://object.pouta.csc.fi/Tatoeba-MT-models/deu-gmq/opusTCv20210807_transformer-big_2022-07-25.zip
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README de la familia deu-gmq: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/deu-gmq/README.md
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Marian NMT: https://marian-nmt.github.io/
- OPUS: https://opus.nlpl.eu/
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
