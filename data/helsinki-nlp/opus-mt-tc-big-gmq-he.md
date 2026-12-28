# Helsinki-NLP/opus-mt-tc-big-gmq-he

## Resumen

opus-mt-tc-big-gmq-he es un modelo de traducción automática neuronal (NMT) desarrollado por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde lenguas nórdicas septentrionales —danés, noruego e islandés, además del sueco que aparece en los resultados de evaluación— hacia hebreo. El modelo resuelve el problema de la traducción multilingüe de origen hacia un único idioma destino mediante un modelo compartido, en lugar de mantener un sistema independiente por cada par de lenguas.

Se trata de un transformer de tipo "big" de Marian NMT, con 237.870.701 parámetros y entrenado sobre el corpus opusTCv20210807 con tokenización SentencePiece de 32.000 unidades por lado. Fue publicado el 28 de julio de 2022 y convertido a PyTorch para la librería transformers, con pesos en safetensors y licencia dual Apache 2.0 / CC-BY 4.0. Su relevancia actual reside en que ofrece una alternativa ligera, de código abierto y desplegable en hardware modesto para un par de lenguas poco cubierto por los modelos generativos generalistas, con métricas publicadas sobre el conjunto de evaluación FLORES-101.

Es un modelo exclusivamente de traducción texto a texto: no incorpora razonamiento, tool calling ni capacidades multimodales, y su utilidad debe evaluarse frente a traductores neuronales especializados o modelos de propósito general con mayor ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 237.870.701 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la documentación; los modelos Marian están limitados típicamente a secuencias cortas por oración |
| Tipos de cuantizacion | no disponible (pesos publicados en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | Origen: danés (dan), noruego (nor/nob), sueco (swe), islandés (isl); destino: hebreo (heb) |
| Licencia | Apache 2.0 o CC-BY 4.0 (licencia dual) |
| Formato de pesos | safetensors, PyTorch y TensorFlow; modelo original en formato Marian |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian NMT, implementado originalmente en C++ y convertido posteriormente a PyTorch mediante la librería transformers de Hugging Face. Corresponde a la variante transformer-big del proyecto OPUS-MT, con tokenización SentencePiece de vocabulario de 32.000 tokens tanto en origen como en destino (spm32k, spm32k). La arquitectura comparte un único modelo para varios idiomas de origen hacia el hebreo, lo que reduce el coste de mantenimiento frente a sistemas por par de lenguas.

El entrenamiento se realizó con los datos de opusTCv20210807, un corpus agregado a partir de OPUS (opus.nlpl.eu) y de los conjuntos del Tatoeba Translation Challenge, siguiendo los procedimientos de OPUS-MT-train. No se documenta en la información disponible si hubo ajuste fino con RLHF o DPO, ni el número exacto de tokens de entrenamiento, la composición detallada del dataset ni la proporción de datos por par de lenguas. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Traducción automática neuronal multi-origen hacia hebreo desde danés, noruego, sueco e islandés.
- Generación de texto a texto en el sentido de la traducción (pipeline translation / text2text-generation).
- Manejo de un modelo compartido para varios idiomas de origen, con selección implícita de la lengua fuente a partir del texto de entrada.
- Compatible con la API de transformers (MarianMTModel, MarianTokenizer) y con el pipeline de traducción.
- No dispone de tool calling ni function calling.
- No incorpora capacidades de agente, razonamiento multi-paso ni etiquetas think.
- No soporta visión, audio ni modalidades distintas del texto.
- El multilingüismo se limita a las lenguas de origen y destino indicadas; no es un modelo multilingüe general.

## Casos de uso

- Traducción de contenido editorial escandinavo a hebreo: artículos, notas de prensa y documentación corporativa en danés, noruego o sueco se pueden traducir en lote con un modelo de 237 millones de parámetros desplegable en una única GPU, lo que abarata el procesamiento de grandes volúmenes frente a APIs comerciales.
- Localización de documentación técnica interna: para equipos que mantienen manuales en sueco o noruego y necesitan una versión en hebreo, el modelo permite una primera pasada automática que después se revisa por un traductor humano, reduciendo el coste de traducción manual.
- Traducción de atención al cliente: mensajes cortos y conversaciones de soporte en danés, noruego o sueco pueden traducirse a hebreo en tiempo casi real; al ser un modelo pequeño y sin ventana de contexto extendida, es adecuado para mensajes individuales o hilos troceados por turnos.
- Enriquecimiento de corpus bilingües: investigadores que necesitan generar alineaciones gmq-hebre pueden usar el modelo para traducir un corpus monolítico y construir pares sintéticos para entrenamiento o evaluación de sistemas de recuperación.
- Sistemas de búsqueda y clasificación en hebreo: para pipelines que ingieren documentos daneses o suecos y necesitan indexarlos en hebreo, el modelo sirve como etapa de normalización lingüística antes del indexado.
- Evaluación comparativa de sistemas de traducción: al publicar métricas BLEU y chr-F sobre FLORES-101, el modelo sirve como línea base de referencia frente a traductores neuronales más grandes o modelos generativos generalistas en el par de lenguas alemán-hebreo.
- Traducción en entornos sin conexión o con requisitos de privacidad: al ser un modelo de 2,5 GB con pesos abiertos, puede desplegarse en infraestructura propia sin enviar datos a servicios externos, algo relevante para documentos sensibles.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluación FLORES-101 devtest (métricas no verificadas):

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| Traducción danés-hebreo (dan-heb) | flores101-devtest | 22.9 | 0.52815 |
| Traducción islandés-hebreo (isl-heb) | flores101-devtest | 14.2 | 0.42284 |
| Traducción noruego-hebreo (nob-heb) | flores101-devtest | 19.2 | 0.49492 |
| Traducción sueco-hebreo (swe-heb) | flores101-devtest | 23.0 | 0.52408 |

No se han publicado otros resultados de benchmarks en la información disponible; los valores anteriores son los únicos datos declarados por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 237,87 millones de parámetros en punto flotante de 16 bits, el peso del modelo ronda los 0,5 GB; en punto flotante de 32 bits, alrededor de 1 GB. Sumando memoria para el estado del decodificador y el batch, se puede inferir cómodamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: funciona en GPUs de consumo como RTX 3060, RTX 4070, RTX 4090 y en GPUs de centro de datos como A100 o H100, donde quedará sobredimensionada. También puede ejecutarse en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM, y también en CPU.
- Opciones de despliegue: librería transformers (MarianMTModel), pipeline de traducción de Hugging Face, endpoints compatibles según los tags del modelo; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI en la información disponible, al ser un modelo encoder-decoder Marian y no un modelo de tipo decoder-only.
- Latencia y throughput estimados: no disponible en la documentación proporcionada. El tamaño del modelo sugiere latencias bajas por oración en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas origen-destino | Contexto | BLEU FLORES-101 | Licencia |
|---|---|---|---|---|---|
| opus-mt-tc-big-gmq-he | 237,9 M | dan, nor, swe, isl a hebreo | no disponible | 14.2-23.0 según par | Apache 2.0 / CC-BY 4.0 |
| Otros modelos OPUS-MT gmq-heb | no disponible | dan, nor, swe, isl a hebreo | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 |
| NLLB-200 (Meta) | no disponible | multilingüe, 200 lenguas | no disponible | no disponible | CC-BY-NC 4.0 |
| M2M-100 (Meta) | no disponible | multilingüe, 100 lenguas | no disponible | no disponible | MIT |

La comparación con alternativas multilingües como NLLB-200 o M2M-100 es cualitativa, ya que no se dispone en la información proporcionada de métricas de esos modelos sobre los mismos pares de lenguas. La ventaja de opus-mt-tc-big-gmq-he es su tamaño reducido, su licencia permisiva y su despliegue sencillo; su desventaja es la falta de contexto largo y de capacidades generativas generales.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó sobre conjuntos públicos de OPUS que pueden contener contenido ofensivo, estereotipos históricos y sesgos de género o culturales. El autor incluye una advertencia explícita de contenido en la model card.
- Riesgo de alucinación: aunque es un sistema de traducción y no de generación abierta, puede producir traducciones incorrectas, omisiones o inventar detalles cuando el texto fuente es ambiguo o poco representado en el corpus de entrenamiento.
- Limitaciones de contexto e idioma: el modelo no documenta una longitud de contexto explícita y los transformers Marian suelen procesar oraciones individuales, por lo que textos largos deben trocearse; el islandés obtiene resultados notablemente inferiores (BLEU 14,2) frente a sueco o danés (23,0 y 22,9), lo que indica menor cobertura de datos en ese par.
- El modelo traduce hacia hebreo únicamente; no es reversible a gmq ni traduce entre las lenguas nórdicas.
- Restricciones de licencia: licencia dual Apache 2.0 o CC-BY 4.0, ambas compatibles con uso comercial; CC-BY 4.0 exige atribución, por lo que conviene revisar los términos de la licencia elegida.
- Caveats para producción: las métricas de la model card están marcadas como no verificadas; conviene validar el rendimiento en el dominio propio antes de desplegar. No hay, en la información disponible, soporte documentado para servidores de inferencia de alto rendimiento ni para cuantización, lo que limita el control fino del throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-he
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README del par gmq-heb en Tatoeba Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/gmq-heb/README.md
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- OPUS: https://opus.nlpl.eu/
