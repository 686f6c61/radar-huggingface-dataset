# Helsinki-NLP/opus-mt-bg-uk

## Resumen
Helsinki-NLP/opus-mt-bg-uk es un modelo de traduccion automatica neuronal especializado en el par de idiomas bulgaro (bg) a ucraniano (uk), desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. El modelo sigue la arquitectura transformer-align de MarianNMT, una familia de modelos encoder-decoder entrenados sobre corpus paralelos multilingues del proyecto OPUS.

El modelo resuelve la traduccion directa bulgaro-ucraniano sin necesidad de pivotar por el ingles, lo que reduce la propagacion de errores y mejora la fidelidad en un par de lenguas eslavas con alfabetos cirilicos y morfologia compleja. Fue entrenado el 17 de junio de 2020 y convertido al formato Hugging Face en agosto de 2020, con una licencia Apache 2.0 que permite uso comercial sin restricciones.

Su relevancia practica radica en que ofrece traduccion de calidad razonable (49.2 BLEU en el conjunto Tatoeba-test.bul.ukr) en un paquete pequeno (0.9 GB) desplegable en CPU o GPU de gama media, util para pipelines de traduccion especializados donde no se justifica un modelo masivo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (transformer-align, MarianNMT) |
| Parametros totales | No disponible (repo de 0.9 GB, tipico de ~77M en modelos OPUS-MT de este par) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos MarianNMT estandar, normalmente 512 tokens) |
| Tipos de cuantizacion | No disponible oficial; compatible con cuantizacion dinámica PyTorch y GGUF via conversiones comunitarias |
| Idiomas soportados | Bulgaro (bg) como origen, ucraniano (uk) como destino |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (safetensors/bin en transformers), TensorFlow; pesos originales opus-2020-06-17.zip |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura transformer-align de MarianNMT: un encoder y un decoder estandar de tipo transformer con atencion multi-cabeza, entrenado con tecnicas de alineacion de atencion supervisada (supervised attention). El preprocesamiento combina normalizacion de texto y tokenizacion SentencePiece con vocabularios independientes de 32.000 tokens para origen y destino (spm32k).

Los datos de entrenamiento proceden de corpus paralelos del proyecto OPUS, ensamblados en el marco del Tatoeba-Challenge especifico bul-ukr. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no es habitual en modelos NMT de este tipo). El modelo se entreno el 17 de junio de 2020 y sus pesos originales se distribuyen en el archivo opus-2020-06-17.zip alojado en los servidores del proyecto OPUS en CSC Finlandia.

## Capacidades
- Traduccion texto a texto del bulgaro al ucraniano en un unico sentido (direccional).
- Normalizacion automatica de entrada (punctuacion, espaciado) integrada en el preprocessing.
- Manejo de texto con alfabeto cirilico en ambos extremos (bulgaro y ucraniano).
- Inferencia por lotes mediante pipelines de transformers o MarianNMT.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No dispone de modo de pensamiento ni capacidades de generacion libre fuera de la traduccion.

## Casos de uso
- Traduccion de documentacion tecnica entre bulgaro y ucraniano: el modelo permite convertir manuales, guias y notas de producto manteniendo fidelidad terminologica en un par de lenguas sin pivotar por el ingles, lo que evita perdida de matices.
- Localizacion de sitios web y aplicaciones: integrable en pipelines de CMS o plataformas de i18n para traducir cadenas y articulos de forma por lotes con latencia baja en CPU o GPU modesta.
- Atencion al cliente multilingue en la region: el modelo puede alimentar un pipeline que traduzca mensajes de usuarios bulgaros a ucraniano para equipos de soporte ucranianos, con coste de inferencia muy reducido.
- Traduccion de contenidos periodisticos y editoriales: util para agencias que cubren actualidad regional europa del este, donde bulgaro y ucraniano son idiomas de trabajo y se necesita un modelo ligero y desplegable on-premise.
- Procesamiento de correspondencia administrativa y legal: el modelo puede traducir comunicaciones formales entre instituciones de ambos paises, con la ventaja de licencia Apache 2.0 sin restricciones de uso comercial.
- Investigacion en NMT: sirve como baseline o punto de partida para estudios de adaptacion de dominio, cuantizacion o destilacion en pares eslavos de bajos recursos, gracias a la disponibilidad de pesos originales y conjuntos de test publicos.
- Subtitulado y transcripcion de video: combinado con un ASR, permite traducir transcripciones bulgaras a ucraniano para archivos audiovisuales, con throughput alto en hardware modesto.

## Benchmarks y rendimiento

| Test set | BLEU | chr-F | Brevity penalty | Longitud de referencia |
|---|---|---|---|---|
| Tatoeba-test.bul.ukr | 49.2 | 0.683 | 0.983 | 4932.0 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) para este modelo, ya que no es aplicable a su tarea.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 1.5-2 GB considerando pesos (~0.9 GB de repositorio) y activaciones de secuencias moderadas.
- VRAM estimada en FP16: alrededor de 0.5-1 GB, apto para practicamente cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1050 Ti, RTX 3060, RTX 4090) o incluso CPU con AVX2 para uso moderado; tambien A100/H100 si se integra en un servidor con multiples pipelines.
- Cabe en GPU consumer y en CPU; es un modelo ligero orientado a despliegue ubicuo.
- Opciones de despliegue: transformers (pipeline de translation), MarianNMT, conversion a GGUF para llama.cpp u Ollama via herramientas comunitarias, TorchScript y exportacion a ONNX.
- Latencia y throughput estimados no disponibles en la documentacion; en GPU consumer se esperan decenas de milisegundos por frase corta y cientos de frases por segundo en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bg-uk | No disponible (~77M tipico) | No disponible (~512) | BLEU 49.2 / chr-F 0.683 en Tatoeba-test.bul.ukr | Apache-2.0 | Hugging Face, MARIAN |
| Helsinki-NLP/opus-mt-bg-ru | No disponible (~77M tipico) | No disponible (~512) | No disponible en esta busqueda | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-uk-ru | No disponible (~77M tipico) | No disponible (~512) | No disponible en esta busqueda | Apache-2.0 | Hugging Face |
| NLLB-200 (meta) | 600M / 1.3B / 3.3B / 54B | Hasta 512 tokens | Multilingue 200 idiomas | CC-BY-NC 4.0 | Hugging Face |

No se dispone en la informacion proporcionada de valores de comparacion directos para los modelos alternativos; la tabla refleja unicamente datos conocidos de la ficha y de la documentacion general de la familia OPUS-MT.

## Limitaciones y advertencias
- Modelo direccional: traduce exclusivamente de bulgaro a ucraniano; no funciona a la inversa sin un modelo complementario.
- Sesgos y errores de dominio: al entrenarse con corpus OPUS (Tatoeba, entre otros), puede degradarse en textos tecnicos, legales o con terminologia especializada no representada en los datos.
- Riesgo de alucinacion y omisiones: como cualquier modelo NMT, puede omitir fragmentos, repetir texto o inventar traducciones cuando la entrada se sale de la distribucion esperada; recomendar revision humana en produccion.
- Limites de contexto: la ventana no consta en la documentacion disponible; los modelos MarianNMT suelen truncar a 512 tokens y fragmentar automaticamente, lo que puede romper coherencia en documentos largos.
- Idiomas: no cubre otras lenguas eslavas ni variantes dialectales; puede fallar con bulgaro en cirilico mixto o con transliteraciones latinas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion citando la licencia; sin embargo, la cita academica recomendada por el autor es el paper Democratizing neural machine translation with OPUS-MT.
- Caveat de produccion: no dispone de filtros de contenido; al desplegarse como servicio es necesario sanitizar entradas y validar salidas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bg-uk
- OPUS readme (bul-ukr): https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bul-ukr/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-ukr/opus-2020-06-17.zip
- Test set: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-ukr/opus-2020-06-17.test.txt
- Scores del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-ukr/opus-2020-06-17.eval.txt
- Paper de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
