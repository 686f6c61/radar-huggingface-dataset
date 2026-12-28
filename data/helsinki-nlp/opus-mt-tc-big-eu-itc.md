# Helsinki-NLP/opus-mt-tc-big-eu-itc

## Resumen
`opus-mt-tc-big-eu-itc` es un modelo de traducción automática neuronal desarrollado por el Grupo de Tecnología del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde euskera (eu) hacia lenguas itálicas, con el par principal euskera-castellano (eus-spa), y fue entrenado en el marco del Tatoeba Translation Challenge con datos de OPUS (opusTCv20210807).

Es un transformer-big de Marian NMT con 234.769.051 parámetros de pesos y 3,1 GB de tamaño de repositorio. Se publicó el 23 de julio de 2022 y está disponible en formato PyTorch/transformers, TensorFlow y safetensors, con licencia doble Apache 2.0 o CC-BY 4.0.

Su relevancia radica en cubrir un par de baja disponibilidad de recursos como el euskera dentro de una familia de modelos multilingües de código abierto, con una puntuación declarada de BLEU 50,3 y chr-F 0,68019 en el conjunto de prueba Tatoeba v2021-08-07 (eus-spa). La longitud de contexto no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-big (Marian NMT) |
| Parametros totales | 234.769.051 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser un modelo PyTorch/safetensors en fp32 puede convertirse a fp16/bf16 e int8 con herramientas estándar |
| Idiomas soportados | Origen: eu (euskera). Destino: fra, ita, spa y muchas otras lenguas itálicas etiquetables con tokens `>>id<<` (acf, ast, cat, glg, lat, oci, por, roh, ron, srd, wln, etc.) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | PyTorch, TensorFlow, safetensors (modelo original Marian en ZIP) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura transformer-big de Marian NMT, una implementación en C++ optimizada para traducción automática neuronal y posteriormente convertida a PyTorch para su uso con la librería transformers. Cuenta con 234.769.051 parámetros y utiliza tokenización SentencePiece con vocabulario de 32k para origen y destino (spm32k, spm32k).

El entrenamiento se realizó sobre el corpus opusTCv20210807, procedente del proyecto OPUS y de los pipelines de OPUS-MT-train. Se trata de un modelo multilingüe en el lado destino: requiere un token inicial que indique el idioma objetivo, por ejemplo `>>spa<<` o `>>fra<<`. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni sobre el uso de RLHF, DPO o técnicas de alineación posteriores. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades
- Traducción automática de euskera a castellano (par principal eus-spa).
- Traducción de euskera a otras lenguas itálicas mediante tokens de idioma destino (`>>fra<<`, `>>ita<<`, `>>cat<<`, `>>glg<<`, `>>por<<`, etc.).
- Generación text2text en general, dentro del marco de uso declarado por el autor.
- Integración con la librería transformers mediante `MarianMTModel`, `MarianTokenizer` y el pipeline `translation`.
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No es un modelo multimodal: no cubre visión, audio ni vídeo.

## Casos de uso
- Traducción institucional euskera-castellano: digitalización de documentación bilingüe de administraciones vascas, donde el BLEU 50,3 declarado en Tatoeba sugiere calidad adecuada para textos generales.
- Traducción de titulares y noticias: integración en CMS para generar versiones en castellano de contenido publicado en euskera, con revisión humana posterior.
- Subtitulado y localización de contenido audiovisual: traducción de guiones y transcripciones euskera-castellano en pipelines por lotes, aprovechando el formato PyTorch para scripts de inferencia por lotes.
- Atención ciudadana: traducción en tiempo real de consultas en euskera a castellano antes de pasarlas a un sistema back-office monolingüe, usando el pipeline `translation` con batching.
- Corpus y análisis lingüístico: normalización y traducción de corpus euskera para investigación, comparación con otros sistemas NMT y evaluación de calidad.
- Traducción multilingüe desde euskera: uso de los tokens `>>fra<<`, `>>ita<<` u otros destinos itálicos para generar versiones en varias lenguas desde una única fuente en euskera, útil en entornos de publicación multilingüe.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (no verificados) para la tarea Translation eus-spa sobre el conjunto Tatoeba v2021-08-07:

| Modelo | Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|---|
| opus-mt-tc-big-eu-itc | Translation eus-spa | tatoeba-test-v2021-08-07 | 50,3 | 0,68019 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no son aplicables a este tipo de modelo) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: con 234.769.051 parámetros en fp32 se requieren aproximadamente 1 GB solo de pesos (unos 0,94 GB); en fp16/bf16 baja a unos 0,47 GB; en int8 aproximadamente 0,23 GB. Sumando activaciones, tokenizador y overhead, el uso real suele quedar por debajo de 2 GB en fp32.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 3090, RTX 4090, A100 o H100 funcionan sin problema. El modelo cabe en GPU consumer de gama media y entrada.
- Es viable en CPU para inferencia por lotes, aunque con mayor latencia; para producción con alto throughput se recomienda GPU.
- Opciones de despliegue: transformers (PyTorch y TensorFlow), Marian NMT original en C++, y servidores compatibles con la API de transformers como Hugging Face Inference Endpoints (el modelo está marcado como endpoints_compatible). La conversión a GGUF es posible con herramientas genéricas de conversión, aunque no está documentada por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada. En GPU modernas, un transformer-big de unos 235 M de parámetros suele traducir decenas de frases por segundo por lotes, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento eus-spa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-eu-itc | 234.769.051 | no disponible | BLEU 50,3 / chr-F 0,68019 en Tatoeba v2021-08-07 | Apache 2.0 / CC-BY 4.0 | Hugging Face, formato Marian |
| Helsinki-NLP/opus-mt-eu-es | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos genéricos eus-spa de Marian (opus-mt) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de otros modelos comparables con especificaciones y benchmarks verificables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo se entrena con datasets públicos que pueden contener contenido perturbador, ofensivo y estereotipos históricos y actuales, según advierte el propio autor.
- Riesgo de alucinación: en traducción automática esto se manifiesta como omisiones, adiciones o traducciones desviadas en dominios no representados; se recomienda revisión humana en contenidos sensibles.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el modelo está diseñado para frases y párrafos, no para documentos extensos sin segmentación. El origen es únicamente euskera; no traduce hacia euskera.
- Restricciones de licencia: doble licencia Apache 2.0 y CC-BY 4.0; en cualquiera de los casos el uso comercial está permitido, pero CC-BY 4.0 exige atribución.
- El modelo requiere el token de idioma destino (`>>spa<<`, `>>fra<<`, etc.) en el texto de entrada; si se omite, la salida puede ser incorrecta o corresponder a otro destino de la familia itálica.
- Es un modelo de 2022; no incorpora técnicas modernas de alineación ni ajustes de seguridad.
- Los resultados de benchmark son autor-declarados y no verificados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-eu-itc
- Modelo original Marian NMT: https://object.pouta.csc.fi/Tatoeba-MT-models/eus-itc/opusTCv20210807_transformer-big_2022-07-23.zip
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README de la pareja eus-itc: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/eus-itc/README.md
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Corpus OPUS: https://opus.nlpl.eu/
- Marian NMT: https://marian-nmt.github.io/
- Salida de evaluación del test: https://object.pouta.csc.fi/Tatoeba-MT-models/eus-itc/opusTCv20210807_transformer-big_2022-07-23.eval.txt
- Traducciones del test: https://object.pouta.csc.fi/Tatoeba-MT-models/eus-itc/opusTCv20210807_transformer-big_2022-07-23.test.txt
