# Helsinki-NLP/opus-mt-tc-big-itc-tr

## Resumen

`opus-mt-tc-big-itc-tr` es un modelo de traducción automática neuronal desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde nueve variantes de lenguas itálicas (catalán, español, francés, gallego, italiano, occitano, portugués, rumano y ladino) hacia turco, actuando como un único modelo multilingüe de origen múltiple con destino fijo.

Se trata de un transformer encoder-decoder de tipo "big" (configuración grande de Marian NMT) con 236.366.001 parámetros y pesos publicados en formato PyTorch/TensorFlow/safetensors. Su relevancia práctica radica en que cubre un par de baja disponibilidad como es el itálico-turco con un solo checkpoint, lo que simplifica el despliegue frente a mantener ocho modelos separados, y se distribuye con licencia Apache 2.0 o CC-BY 4.0.

El modelo fue publicado el 28 de julio de 2022 y su repositorio ocupa 3,1 GB. Está orientado exclusivamente a traducción texto a texto, sin capacidades generativas generales ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante "big") |
| Parametros totales | 236.366.001 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en precisión completa; compatible con cuantización posterior mediante herramientas de terceros) |
| Idiomas soportados | Origen: catalán, español, francés, gallego, italiano, occitano, portugués, rumano, ladino (lad). Destino: turco |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | PyTorch, TensorFlow y safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder de Marian NMT, una implementación de traducción automática neuronal escrita en C++ puro. Se corresponde con la configuración "big" del proyecto OPUS-MT, que emplea un número de capas y dimensiones mayor que las variantes "base". Los pesos originales de Marian se convirtieron a PyTorch para su uso con la librería `transformers` de Hugging Face.

Los datos de entrenamiento proceden del corpus OPUS y los pipelines de entrenamiento siguen los procedimientos de OPUS-MT-train. El número exacto de tokens de entrenamiento, la composición del dataset y el posible uso de técnicas de ajuste como RLHF o DPO no están disponibles en la información proporcionada. El identificador del modelo original (`opusTCv20210807_transformer-big_2022-07-28`) indica que el entrenamiento se realizó sobre la versión del corpus OPUS de agosto de 2021.

## Capacidades

- Traducción automática de texto desde catalán, español, francés, gallego, italiano, occitano, portugués, rumano y ladino hacia turco.
- Modelo multilingüe de origen único con destino fijo: un solo checkpoint cubre ocho pares de idiomas.
- Generación texto a texto mediante la tarea `translation` del pipeline de `transformers`.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento explícito ni de capacidades de visión o audio.
- No es un modelo de propósito general: no genera texto libre, código ni matemáticas fuera del contexto de traducción.

## Casos de uso

- Localización de documentación técnica al turco: el modelo traduce contenido en español, francés o italiano a turco en un único paso, lo que permite integrarlo en pipelines de localización que reciben material de varias filiales europeas.
- Atención al cliente multilingüe en turco: se puede usar como capa de traducción entre agentes que escriben en catalán, español, italiano o portugués y clientes turcos, normalizando el idioma antes de pasar el texto a un sistema de gestión de tickets.
- Traducción de catálogos de comercio electrónico: el modelo procesa descripciones de producto en varios idiomas itálicos y las convierte a turco para mercados de exportación, con un único modelo que reduce la complejidad operativa.
- Subtitulado y doblaje de contenido audiovisual: traducción de guiones y subtítulos desde lenguas romances hacia turco, aprovechando que el modelo cubre ocho idiomas de origen sin cambiar de checkpoint.
- Procesamiento de reseñas y feedback de usuarios: traducción de opiniones escritas en portugués, italiano o rumano a turco para análisis de sentimiento y moderación en plataformas con audiencia turca.
- Traducción de documentación legal o administrativa entre socios comerciales: el modelo sirve como primera pasada de traducción que un revisor humano valida después, reduciendo el coste frente a la traducción manual desde cero.
- Investigación en traducción automática de bajos recursos: el par itálico-turco tiene menos cobertura que los pares con inglés, y este checkpoint sirve como línea base reproducible evaluada sobre FLORES-101 y Tatoeba.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Par | Dataset | BLEU | chr-F |
|---|---|---|---|
| cat-tur | flores101-devtest | 21,7 | 0,54892 |
| fra-tur | flores101-devtest | 21,7 | 0,55342 |
| glg-tur | flores101-devtest | 20,6 | 0,53936 |
| ita-tur | flores101-devtest | 18,4 | 0,52842 |
| oci-tur | flores101-devtest | 17,6 | 0,50618 |
| por-tur | flores101-devtest | 23,5 | 0,56396 |
| ron-tur | flores101-devtest | 21,5 | 0,55409 |
| spa-tur | flores101-devtest | 16,5 | 0,51066 |
| fra-tur | tatoeba-test-v2021-08-07 | 34,8 | 0,63006 |
| ita-tur | tatoeba-test-v2021-08-07 | 34,9 | 0,59991 |
| por-tur | tatoeba-test-v2021-08-07 | 40,1 | 0,67836 |
| ron-tur | tatoeba-test-v2021-08-07 | 35,5 | 0,64031 |
| spa-tur | tatoeba-test-v2021-08-07 | 45,2 | 0,71524 |

No se han publicado resultados para el par catalán-turco, gallego-turco, occitano-turco ni ladino-turco sobre Tatoeba en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en FP32 (236 millones de parámetros) se requieren aproximadamente 1 GB solo para los pesos, más memoria para el mecanismo de atención y el estado del decodificador. En la práctica, un despliegue con lotes pequeños cabe en 2-4 GB de VRAM en FP32 o en torno a 0,5-1 GB con cuantización a 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente. Para despliegues de alto rendimiento con lotes grandes, A100 o H100 con vLLM o TGI permiten explotar el paralelismo de lotes.
- Cabe en GPU consumer: sí, sin problema, incluso en GPUs con 4 GB de VRAM. También puede ejecutarse en CPU con latencias aceptables para uso interactivo de baja concurrencia.
- Opciones de despliegue: `transformers` (pipeline de traducción), vLLM, TGI (Text Generation Inference), por conversión a GGUF mediante llama.cpp o ctranslate2 para inferencia optimizada en CPU/GPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 236 millones de parámetros, se espera una latencia baja (decenas de milisegundos por frase en GPU consumer), pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas origen | Destino | Licencia |
|---|---|---|---|---|---|
| opus-mt-tc-big-itc-tr | 236.366.001 | No disponible | itc (9 lenguas) | tr | Apache 2.0 / CC-BY 4.0 |
| opus-mt-tc-big-en-tr (familia OPUS-MT) | No disponible | No disponible | en | tr | Apache 2.0 / CC-BY 4.0 |
| NLLB-200 (Meta) | Hasta 54.500 millones | Hasta 512 tokens | 200 lenguas | 200 lenguas | CC-BY-NC (no comercial) |
| M2M-100 (Meta) | Hasta 12.000 millones | No disponible | 100 lenguas | 100 lenguas | MIT |

Los modelos comparables de la misma familia OPUS-MT (por ejemplo, los modelos `tc-big` con destino distinto) comparten arquitectura y licencia, pero no se dispone de sus cifras concretas en la información proporcionada. NLLB-200 y M2M-100 son alternativas multilingües más grandes y con mayor cobertura, pero con requisitos de hardware muy superiores y licencias más restrictivas en el caso de NLLB-200.

## Limitaciones y advertencias

- Sesgos conocidos: los modelos OPUS-MT heredan los sesgos de los corpus de entrenamiento, que proceden de fuentes heterogéneas (texto parlamentario, subtítulos, documentación web). El modelo puede reproducir estereotipos o terminología sesgada presente en OPUS.
- Riesgo de alucinación: como todo modelo de traducción neuronal, puede generar traducciones fluidas pero incorrectas en contextos técnicos, nombres propios o terminología especializada.
- Limitaciones de contexto: la longitud máxima de contexto no está publicada; los modelos Marian suelen manejar frases o párrafos cortos, y el rendimiento puede degradarse en documentos muy largos que requieran dividir el texto.
- Limitaciones de idioma: el ladino (lad) solo aparece como idioma de origen; el destino es exclusivamente turco. El modelo no traduce ni genera texto en ladino como destino.
- Restricciones de licencia: la licencia dual es Apache 2.0 o CC-BY 4.0, ambas permisivas para uso comercial; en caso de uso comercial conviene elegir Apache 2.0 para evitar obligaciones de atribución estrictas.
- Caveats para producción: los resultados de benchmarks declarados por el autor están marcados como `verified: false`; conviene validar el modelo con un conjunto de evaluación propio antes de desplegarlo en producción. El modelo no soporta tool calling ni agentes, por lo que debe integrarse como un componente específico de un pipeline de traducción.
- Advertencia de calidad: los BLEU en FLORES-101 para varios pares (especialmente spa-tur con 16,5 y oci-tur con 17,6) son moderados; para aplicaciones críticas se recomienda revisión humana o modelos de mayor tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-tr
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Pipeline de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
- Marco Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Modelo original (zip): https://object.pouta.csc.fi/Ta (enlace truncado en la model card; se recomienda consultar la model card completa para la URL íntegra)
