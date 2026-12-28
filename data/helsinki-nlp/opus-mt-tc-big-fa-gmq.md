# Helsinki-NLP/opus-mt-tc-big-fa-gmq

## Resumen

opus-mt-tc-big-fa-gmq es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce de persa (fas) a lenguas nordicas o escandinavas (gmq), con el danes (dan) como lengua destino principal documentada en la model card.

El modelo emplea una arquitectura transformer-big de tipo Marian NMT, con 236.580.226 parametros y pesos disponibles en formato safetensors, PyTorch y TensorFlow. Es un modelo de texto a texto (text2text-generation) disenado para traduccion y generacion de texto, con una ventana de contexto corta propia de los modelos de traduccion por frases.

Su relevancia practica radica en que cubre un par de lenguas poco representado en los sistemas comerciales, como es el persa a danes, con una licencia permisiva (Apache 2.0 o CC-BY 4.0) y una integracion directa en transformers como MarianMTModel. Los resultados publicados en el conjunto flores101-devtest son de 22,7 BLEU y 0,50857 chr-F.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-big (Marian NMT), encoder-decoder |
| Parametros totales | 236.580.226 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (modelo de traduccion por frases; la model card no especifica un maximo de tokens) |
| Tipos de cuantizacion | no disponible (no se documentan en la informacion proporcionada) |
| Idiomas soportados | persa (fas) como origen; danes (dan) como destino (par fas-dan, familia destino gmq) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow (conversion a transformers desde Marian NMT) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, una implementacion de traduccion automatica neuronal escrita en C++, posteriormente convertida a PyTorch para su uso con la libreria transformers de Hugging Face. Es un modelo denso encoder-decoder, sin mezcla de expertos ni mecanismos de atencion lineal, entrenado especificamente para la tarea de traduccion.

Los datos de entrenamiento provienen del corpus opusTCv20210807, recopilado en el marco del Tatoeba Translation Challenge a partir de los recursos publicos de OPUS. El preprocesado utiliza tokenizacion SentencePiece con vocabularios de 32k en origen y destino (spm32k,spm32k). Las tuberias de entrenamiento siguen los procedimientos de OPUS-MT-train. La model card no documenta el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Como caracteristica practica relevante, es un modelo multilingue respecto a las lenguas destino: requiere un token inicial de idioma destino con el formato `>>id<<` (donde id es el identificador valido de la lengua destino) para fijar la salida, algo habitual en los modelos de la serie opus-mt-tc.

## Capacidades

- Traduccion automatica de persa (fas) a danes (dan) con precision de frases.
- Traduccion y generacion de texto en un formato text2text-generation.
- Modelo multilingue en la familia destino gmq, dirigido mediante token inicial de idioma `>>id<<`.
- Inferencia integrable en la libreria transformers mediante MarianMTModel y MarianTokenizer.
- Uso con la tuberia `pipeline("translation")` de transformers.
- No documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No documenta capacidades de vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Traduccion de documentacion tecnica de persa a danes: el modelo puede traducir articulos, manuales o guias del persa al danes en lotes, aprovechando la integracion directa en transformers.
- Localizacion de interfaces y contenidos web: permite traducir cadenas de texto y parrafos de un sitio en persa a danes dentro de un pipeline de publicacion, con la licencia permisiva como ventaja para uso comercial.
- Traduccion de contenido editorial y noticias: util para generar versiones en danes de contenidos redactados en persa, siempre con revision humana posterior por el riesgo de error en nombres propios.
- Procesamiento de corpus para investigacion en linguistica computacional: al ser open source y estar en el marco OPUS-MT, sirve para reproducir experimentos y construir corpus paralelos fas-dan.
- Atencion al cliente multilingue: puede traducir consultas o respuestas entre persa y danes en un flujo de soporte, como paso previo a un sistema de respuesta.
- Integracion en plataformas de traduccion asistida: el modelo puede actuar como motor base en herramientas CAT, donde el traductor humano revisa y corrige las salidas.
- Traduccion de contenido en redes sociales o foros: permite procesar mensajes en persa para audiencia danesa en tareas de moderacion o analisis.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Tarea | Dataset | BLEU | chr-F | Frases | Palabras |
|---|---|---|---|---|---|
| Translation fas-dan | flores101-devtest | 22,7 | 0,50857 | 1012 | 24638 |

En la model card se documenta una tabla adicional con el mismo par de lenguas en flores101-devtest (chr-F 0,50857 y BLEU 22,7). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP16: alrededor de 0,5-1 GB solo para los pesos (236,6 millones de parametros), mas el overhead de activaciones y tokenizador; en la practica suele ejecutarse en 1-2 GB de VRAM.
- Cabe holgadamente en GPU consumer: RTX 2060, RTX 3060, RTX 4060, RTX 4090, y tambien en CPU para lotes pequenos.
- GPU recomendadas para despliegue de produccion con alto throughput: A100, H100 o L40S, aunque el modelo es pequeno para ese tipo de tarjetas.
- Opciones de despliegue: transformers (MarianMTModel), Hugging Face Inference Endpoints (endpoints_compatible), vLLM (soporte de modelos encoder-decoder segun version), TGI y servidores de traduccion propios; no se documenta conversion a GGUF ni soporte en llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repositorio en el Hub: 3,1 GB, que incluye los pesos en varios formatos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con otros modelos de traduccion fas-dan ni con modelos opus-mt-tc de otros pares de lenguas, por lo que la comparativa concreta figura como no disponible. Como referencia de categoria, los modelos de la serie OPUS-MT son encoder-decoder de Marian NMT y esta variante "big" se distingue por su tamano (236,6 millones de parametros) frente a otros modelos mas pequenos de la misma familia, aunque no se aportan cifras comparativas verificadas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con conjuntos de datos publicos que pueden contener contenido perturbador, ofensivo y estereotipos historicos y actuales (advertencia explicitada por el autor).
- Riesgo de alucinacion y errores de traduccion: al ser un modelo de traduccion por frases, puede producir traducciones incorrectas o inventadas en textos tecnicos, nombres propios o contenido fuera de dominio.
- Limitaciones de contexto e idioma: el par documentado es fas-dan; aunque es multilingue en destino (gmq), la model card solo aporta evaluacion y ejemplo en danes. No se especifica longitud maxima de secuencia.
- Restricciones de licencia: licencia dual Apache 2.0 o CC-BY 4.0; en uso comercial conviene revisar las condiciones de atribucion de CC-BY 4.0 y elegir Apache 2.0 cuando aplique.
- Caveat para produccion: la salida depende del token inicial de idioma `>>id<<` para fijar el destino; omitirlo puede degradar la calidad. No hay datos publicados de latencia ni de throughput para dimensionar un despliegue.
- El modelo no documenta capacidades de razonamiento, tool calling ni agentes; no debe usarse como modelo generalista de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fa-gmq
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- README del par fas-gmq: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/fas-gmq/README.md
- Framework Marian NMT: https://marian-nmt.github.io/
- OPUS corpus: https://opus.nlpl.eu/
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/fas-gmq/opusTCv20210807_transformer-big_2022-07-23.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/fas-gmq/opusTCv20210807_transformer-big_2022-07-23.test.txt
- Puntuaciones de evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/fas-gmq/opusTCv20210807_transformer-big_2022-07-23.eval.txt
- Publicacion OPUS-MT: https://aclanthology.org/2020.eamt-1.61/
- Publicacion Tatoeba Translation Challenge: https://aclanthology.org/2020.wmt-1.139/
- Referencia sobre sesgos en modelos de lenguaje (Sheng et al., 2021): https://aclanthology.org/2021.acl-long.330.pdf
- Referencia sobre riesgos de modelos de lenguaje (Bender et al., 2021): https://dl.acm.org/doi/pdf/10.1145/3442188.3445922
