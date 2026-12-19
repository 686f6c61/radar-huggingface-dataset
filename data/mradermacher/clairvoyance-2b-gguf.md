# mradermacher/Clairvoyance-2b-GGUF

## Resumen

Clairvoyance-2b es un modelo multimodal de 1.728 millones de parametros (aproximadamente 1,73 mil millones) desarrollado por sumergoconicio y cuantizado a GGUF por mradermacher. El modelo esta etiquetado como perteneciente a la familia "liquid" (LFM3) y combina capacidades de procesamiento de texto, imagen, audio y video, con soporte especifico para reconocimiento automatico del habla (ASR) y razonamiento conversacional. Su pipeline principal en Hugging Face es automatic-speech-recognition.

La relevancia de este modelo radica en su enfoque hacia el despliegue en el borde (edge): con solo 1,73 mil millones de parametros y cuantizaciones que van desde 0,9 GB (Q2_K) hasta 3,6 GB (f16), puede ejecutarse en hardware de consumo y dispositivos con recursos limitados. Soporta 16 idiomas, incluyendo espanol, y ofrece una arquitectura multimodal que acepta entradas de audio, imagen y video junto con texto, lo que lo hace adecuado para aplicaciones de asistencia conversacional multimodal en entornos con restricciones de computo.

La licencia es lfm1.0 (licencia propia de Liquid AI), lo que implica restricciones que deben revisarse antes de un uso comercial. El modelo base es sumergoconicio/Clairvoyance-2b y esta disponible en formato GGUF para su uso con llama.cpp y otros runtimes compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (familia LFM3), multimodal (audio, imagen, video y texto) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (licencia "other" con enlace a LICENSE) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base tambien soporta transformers y ONNX/ONNXRuntime |

## Arquitectura y entrenamiento

El modelo se etiqueta como "liquid" y "lfm3", lo que indica que sigue la arquitectura de modelos Liquid (Liquid Foundation Models, generacion 3). La informacion disponible no detalla la arquitectura interna mas alla de estas etiquetas, por lo que no se puede confirmar si se trata de un transformer puro, un modelo de espacio de estados (SSM) o una arquitectura hibrida. El modelo es multimodal y acepta entradas de audio, imagen y video ademas de texto, con capacidades especificas de reconocimiento automatico del habla y razonamiento conversacional.

En cuanto a los datos de entrenamiento, la model card referencia el dataset facebook/voxpopuli, que es un corpus de voz multilingue. No se proporcionan datos sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El modelo base es sumergoconicio/Clairvoyance-2b, y esta version GGUF es una cuantizacion estatica del mismo realizada por mradermacher.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Reconocimiento automatico del habla (ASR) a partir de entradas de audio.
- Procesamiento de imagen a texto (image-text-to-text) y video a texto (video-text-to-text).
- Capacidades multimodales combinadas: audio, imagen, video y texto en un mismo modelo.
- Soporte multilingue en 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Modo de razonamiento (etiqueta "reasoning" en los tags del modelo).
- Orientado a despliegue en el borde (edge) y en dispositivos con recursos limitados.
- Compatible con llama.cpp, ONNX y ONNXRuntime, y con endpoints compatibles de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada (aunque la etiqueta "reasoning" sugiere capacidades de razonamiento, no se detalla el soporte de agentes).

## Casos de uso

- Transcripcion de voz en el borde: el modelo puede ejecutarse con cuantizaciones Q4_K_M (1,2 GB) en dispositivos con poca memoria y transcribir audio en 16 idiomas, lo que lo hace adecuado para aplicaciones de dictado o subtitulado en local sin depender de la nube.
- Asistente conversacional multimodal en dispositivos: gracias a sus capacidades de audio, imagen y texto, puede integrarse en asistentes que reciben una foto o un audio del usuario y responden en lenguaje natural, con un consumo de memoria inferior a 2 GB en cuantizacion Q4.
- Analisis de video en tiempo real o diferido: la capacidad video-text-to-text permite describir o resumir contenido de video en entornos con GPU de gama media, usando la cuantizacion Q8_0 (1,9 GB) para mayor fidelidad.
- Atencion al cliente automatizada con entrada de voz: el modelo puede gestionar conversaciones multi-turno con entrada de audio y texto, adecuado para centros de contacto que necesitan procesamiento local por privacidad o latencia.
- Procesamiento de documentos con imagenes: la capacidad image-text-to-text permite extraer informacion de capturas, formularios o imagenes en un pipeline de automatizacion documental ejecutado en local.
- Aplicaciones de accesibilidad: transcripcion y descripcion de contenido audiovisual para personas con discapacidad auditiva o visual, ejecutandose en hardware de consumo gracias a las cuantizaciones de bajo peso.
- Prototipado rapido de pipelines multimodales: al estar disponible en GGUF y ONNX, permite a desarrolladores probar flujos de audio-imagen-texto en portatiles antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,9 GB (Q2_K) y 3,6 GB (f16) solo para los pesos del modelo; hay que anadir la memoria del contexto y del proyector multimodal (mmproj, 0,3 GB en Q8_0 o 0,5 GB en f16).
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y similares; tambien puede ejecutarse en CPU con llama.cpp gracias a su tamano reducido.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4 o superiores; en cuantizaciones Q2/Q3 puede caber en GPUs con 2 GB.
- Opciones de despliegue: llama.cpp (formato GGUF), ONNXRuntime (formato ONNX), transformers (modelo base), y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairvoyance-2b | 1,73 mil millones | no disponible | Si (audio, imagen, video, texto) | lfm1.0 | GGUF, ONNX, transformers |
| Alternativas de ~2B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa detallada con modelos concretos de la misma categoria. El modelo compite en el segmento de modelos multimodales pequenos (alrededor de 2 mil millones de parametros) orientados al borde, pero no se han facilitado resultados de benchmarks ni especificaciones de modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse parcialmente con facebook/voxpopuli, podria heredar sesgos de ese corpus de voz.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como todo modelo generativo de ~2B, el riesgo de alucinacion es relevante y debe mitigarse en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible, lo que impide planificar aplicaciones que requieran ventanas largas. El soporte de 16 idiomas esta declarado, pero no se detalla la calidad por idioma; el espanol esta incluido.
- Restricciones de licencia: la licencia lfm1.0 (licencia "other" de Liquid AI) puede imponer condiciones al uso comercial; es obligatorio revisar el archivo LICENSE antes de desplegar en produccion.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real. El proyector multimodal (mmproj) es un archivo separado que debe descargarse y cargarse junto con el modelo. No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, segun indica el autor de la cuantizacion.
- El modelo esta etiquetado con "custom_code", lo que implica que puede requerir codigo personalizado para su carga en transformers y no es compatible con todos los runtimes estandar sin adaptaciones.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/mradermacher/Clairvoyance-2b-GGUF
- Modelo base: https://huggingface.co/sumergoconicio/Clairvoyance-2b
- Pagina de descargas del autor de cuantizaciones: https://hf.tst.eu/model#Clairvoyance-2b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset referenciado: https://huggingface.co/datasets/facebook/voxpopuli
