# Helsinki-NLP/opus-mt-ber-fr

## Resumen

opus-mt-ber-fr es un modelo de traducción automática neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigación Helsinki-NLP de la Universidad de Helsinki. Traduce de bereber (código de idioma `ber`) a francés (`fr`) y se distribuye a través de Hugging Face dentro de la familia de modelos OPUS-MT, una colección de modelos dedicados a la traducción entre pares de idiomas concretos.

El modelo emplea una arquitectura transformer-align, una variante de transformer seq2seq con atención alineada, y utiliza preprocesado basado en normalización y tokenización SentencePiece. Fue publicado en marzo de 2022 (con pesos originales fechados en enero de 2020) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia actual radica en que cubre un par de idiomas de bajos recursos (bereber-francés) para el que existen pocas alternativas de código abierto, y en que su tamaño reducido (0,7 GB de repositorio) permite desplegarlo en hardware modesto. No obstante, el modelo es antiguo dentro del ecosistema, tiene un uso muy bajo (128 descargas, 0 likes) y su model card no documenta número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer-align (seq2seq con atención alineada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantización estándar de transformers/PyTorch |
| Idiomas soportados | bereber (`ber`) como origen; francés (`fr`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (transformers) y TensorFlow (tag `tf`); no se menciona GGUF |
| Pipeline | translation (text2text-generation) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer seq2seq de la familia OPUS-MT, concretamente una variante `transformer-align`, que incorpora mecanismos de atención alineada para mejorar la calidad en pares de idiomas con datos limitados. El pipeline de preprocesado combina normalización de texto y tokenización SentencePiece, ambos compartidos entre origen y destino según la configuración habitual de OPUS-MT.

El entrenamiento se realizó sobre el corpus OPUS, un agregado de datos paralelos multilingües, mediante entrenamiento supervisado de traducción automática. No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en la familia OPUS-MT). Los pesos originales corresponden al paquete `opus-2020-01-08.zip`.

## Capacidades

- Traducción de texto de bereber a francés en modo texto a texto.
- Tokenización SentencePiece y normalización de entrada incluidas en el flujo de preprocesado del modelo.
- Integración directa con la librería `transformers` (pipeline `translation`) y compatibilidad con endpoints (`endpoints_compatible`).
- Soporte en PyTorch y TensorFlow.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Modelo unidireccional: no traduce de francés a bereber (existen otros modelos OPUS-MT para esa dirección).

## Casos de uso

- Traducción de contenido administrativo para comunidades bereberófonas: el modelo convierte avisos, formularios o comunicados en bereber a francés para su publicación en servicios públicos francófonos.
- Localización de documentación técnica: integrado en un pipeline de traducción batch para convertir manuales en bereber a francés antes de su revisión humana.
- Subtitulado y transcripción de medios: traducción automática de guiones o transcripciones en bereber a francés como paso previo a la edición de subtítulos.
- Investigación lingüística y corpus paralelos: generación de traducciones de referencia en estudios de lenguas de bajos recursos y evaluación de técnicas de traducción automática en pares bereber-francés.
- Atención ciudadana multilingüe: backend de traducción para chats o formularios web que reciben consultas en bereber y las enrutan a agentes francófonos.
- Pipelines de análisis bibliográfico: traducción de resúmenes o registros en bereber a francés para su indexación en bases de conocimiento internas comparables con otros idiomas.
- Prototipado en entornos de bajo hardware: su tamaño de repositorio (0,7 GB) permite desplegarlo en una sola GPU consumer o incluso en CPU para pruebas rápidas.

## Benchmarks y rendimiento

Los únicos datos disponibles en la model card son los del conjunto de test Tatoeba:

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba.ber.fr | 60,2 | 0,754 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que no son aplicables a un modelo de traducción de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repositorio ocupa 0,7 GB, por lo que una GPU con 2 GB de VRAM debería ser suficiente para inferencia en FP32/FP16 con batches moderados.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en modelos de gama baja y media (cualquier GTX/RTX con 2 GB o más).
- Opciones de despliegue: `transformers` (PyTorch o TensorFlow), servidores de inferencia compatibles con modelos seq2seq (por ejemplo, TGI o Inference Endpoints); no se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; se espera latencia baja en GPU por el tamaño reducido del modelo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Dirección | Arquitectura | Contexto | BLEU Tatoeba | Licencia |
|---|---|---|---|---|---|
| opus-mt-ber-fr | ber → fr | transformer-align | no disponible | 60,2 (Tatoeba.ber.fr) | Apache 2.0 |
| opus-mt-fr-ber | fr → ber | transformer-align | no disponible | no disponible | Apache 2.0 |
| Helsinki-NLP opus-mt-*-fr (otros orígenes) | * → fr | transformer-align | no disponible | variable, no disponible | Apache 2.0 |

No se dispone en la información proporcionada de comparativas con modelos de traducción falsos o de modelos de gran escala como NLLB (Meta), que serían alternativas multilingües relevantes; sus cifras no están documentadas aquí, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de bereber a francés; no admite la dirección inversa.
- No se documentan sesgos específicos, pero, como todo modelo entrenado sobre OPUS, hereda los sesgos y la distribución de los datos paralelos extraídos de fuentes web.
- Riesgo de alucinación y errores en frases ambiguas o textos con variantes dialectales del bereber no presentes en el corpus de entrenamiento.
- El bereber agrupa múltiples variantes (cabilio, tashelhit, etc.); el modelo no especifica a qué variedad o variedades cubre, lo que puede afectar a la calidad por variante.
- La calidad de los datos paralelos OPUS en pares de bajos recursos es heterogénea; los BLEU de 60,2 corresponden a Tatoeba (frases cortas y simples), por lo que no se puede extrapolar a textos largos o técnicos.
- La licencia Apache 2.0 permite uso comercial sin restricciones significativas; no obstante, el usuario debe verificar que el uso final cumple también con las licencias de los corpus de origen (OPUS) si redistribuye datos derivados.
- Modelo de 2020/2022: el ecosistema moderno (modelos multilingües NLLB, traducción con LLM, decodificación especulativa) puede ofrecer mejor calidad, aunque con mayores requisitos de hardware.
- Longitud de contexto y parámetros no documentados en la model card; hay que consultar la configuración del tokenizador y el config.json del repositorio para conocer límites prácticos.

## Enlaces

- [Hugging Face: Helsinki-NLP/opus-mt-ber-fr](https://huggingface.co/Helsinki-NLP/opus-mt-ber-fr)
- [OPUS-MT readme ber-fr (GitHub)](https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/ber-fr/README.md)
- [Pesos originales opus-2020-01-08.zip](https://object.pouta.csc.fi/OPUS-MT-models/ber-fr/opus-2020-01-08.zip)
- [Traducciones del testset](https://object.pouta.csc.fi/OPUS-MT-models/ber-fr/opus-2020-01-08.test.txt)
- [Puntuaciones del testset](https://object.pouta.csc.fi/OPUS-MT-models/ber-fr/opus-2020-01-08.eval.txt)
- [Paper: Democratizing neural machine translation with OPUS-MT](https://doi.org/10.1007/s10579-023-09704-w)
