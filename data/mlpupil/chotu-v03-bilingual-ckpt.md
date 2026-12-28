# mlpupil/chotu-v03-bilingual-ckpt

## Resumen
Chotu-TTS v0.3 Bilingual es un modelo de sintesis de voz (text-to-speech) bilingue mandarin-ingles desarrollado por el usuario mlpupil, compatible a nivel de grafo con la implementacion upstream Chotu-TTS v0.3 de KingNish. Se distribuye como checkpoint en formato ONNX con grafos de streaming, un vocabulario de 179 tokens identico al original (diferencia de 0 bytes en `vocab.json`) y ficheros de voces externos de 896 bytes cada uno para 10 voces predefinidas: 8 en ingles y 2 en mandarin.

El modelo resuelve el problema de sintetizar voz en dos idiomas, incluyendo cambios de idioma dentro de una misma frase (code-switching ZH+EN), manteniendo compatibilidad estricta con el runtime upstream. Se entreno en Rust puro con el framework `tensa` sobre el dataset publico `mlpupil/chotu-v03-bilingual-lance`. Su relevancia actual reside en el tamano extremadamente reducido de los pesos (1,249 MB en int8 y 3,69 MB en fp32), lo que permite despliegues en entornos sin GPU y en dispositivos con memoria muy limitada.

El repositorio ocupa 0,1 GB e incluye tres variantes del grafo de streaming (`int8`, `int8_min` y `fp32`), muestras de audio verificadas y las 10 voces. La ficha refleja unicamente los datos publicados en la model card y en la informacion de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de text-to-speech con grafo ONNX de streaming (detalle interno de capas no disponible) |
| Parametros totales | No disponible (los pesos del grafo fp32 ocupan 3,69 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (`chotu_v0_3_stream_int8.onnx`, 1,249 MB), int8 minimizado (`int8_min`, 0,992 MB), fp32 (`3,69 MB`) |
| Idiomas soportados | Ingles y mandarin (chino); voces separadas por idioma y code-switching ZH+EN |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos de streaming), `vocab.json` y ficheros binarios de voces `voices/*.bin` |

## Arquitectura y entrenamiento
El modelo emplea un grafo ONNX de streaming compatible al 100 % con el grafo upstream de Chotu-TTS v0.3: no se modifica la topologia, el vocabulario (179 entradas, diferencia de 0 bytes en `vocab.json`) ni el mecanismo de streaming. Las voces se cargan como ficheros externos de 896 bytes cada uno, lo que separa los estilos vocales del grafo acustico. La exportacion recomendada (`export_v8b_10spk/`) ofrece un grafo int8 por defecto (`int8_mm`), una variante int8 reducida de 992.423 bytes y un grafo fp32 de 3,69 MB.

El entrenamiento se realizo en Rust puro con el framework `tensa` (repositorio github.com/tyrchen/tensa) sobre el dataset publico `mlpupil/chotu-v03-bilingual-lance`. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en modelos TTS. Las 8 voces en ingles son las oficiales del modelo upstream y las 2 voces en mandarin (`zf_wenjing` y `zm_mingyuan`) son sinteticas.

## Capacidades
- Sintesis de voz (text-to-speech) en ingles y mandarin.
- Code-switching dentro de una misma locucion entre chino y ingles.
- Inferencia en streaming mediante grafo ONNX.
- Multivoz: 10 perfiles vocales precargados (8 en ingles, 2 en mandarin).
- Voces en ingles: `af_heart`, `af_bella`, `af_nicole`, `am_adam`, `am_fenrir`, `am_michael`, `bf_emma` y `bm_lewis`.
- Voces en mandarin: `zf_wenjing` (femenina, estilo estudio) y `zm_mingyuan` (masculina, estilo locucion).
- Variantes cuantizadas int8 y fp32 seleccionables sin cambiar el codigo de integracion.
- No se documentan capacidades de tool calling, razonamiento, vision ni generacion de texto.

## Casos de uso
- Asistentes de voz en dispositivos embebidos: el grafo int8 de 1,249 MB cabe en microcontroladores y Raspberry Pi sin GPU, permitiendo sintesis local con latencia baja y sin conexion.
- Narracion de contenidos bilingues: las 8 voces en ingles y las 2 en mandarin permiten generar audiolibros o noticias con identidad vocal consistente por seccion.
- Atencion al cliente en mercados ZH+EN: el code-switching nativo permite responder a usuarios que mezclan mandarin e ingles en una misma frase sin cambiar de modelo.
- Accesibilidad de interfaz: integrar en aplicaciones web o moviles mediante ONNX Runtime para leer textos de pantalla o avisos, con huella de memoria inferior a 4 MB en fp32.
- Locucion para videos y formacion: usar `zf_wenjing` y `zm_mingyuan` como voces principales en material formativo en chino y las voces `af_*`/`am_*` para versiones en ingles.
- Pruebas de integracion en pipelines de CI: el checkpoint upstream-compatible permite validar cambios en el runtime TTS comparando la salida frente a las muestras verificadas incluidas en `v8b_int8_samples/` y `v8b_int8_min_samples/`.
- Prototipado de doblaje: generar pistas de voz temporales para videos en preproduccion antes de contratar locutores profesionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. La model card incluye unicamente evaluaciones subjetivas a ciegas: las 8 voces en ingles mantienen una puntuacion de 5,0/5 sin regresion frente al upstream, las voces en mandarin se auditaron en 4,7-4,8/5 en mandarin puro y 4,5-4,6/5 en code-switching ZH+EN.

## Requisitos de hardware
- VRAM estimada: inferior a 1 MB para el grafo int8 (0,992 MB en la variante minima) y 3,69 MB en fp32; el consumo real depende del runtime ONNX y de los buffers de audio, no disponibles.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU con ONNX Runtime acelerado (por ejemplo, CUDA o TensorRT) sirve, pero no se documentan configuraciones recomendadas.
- Cabe en cualquier GPU de consumo (RTX 4090, GTX 1060 e inferiores) y tambien en dispositivos sin GPU.
- Opciones de despliegue: ONNX Runtime (principal), integracion en el runtime upstream de Chotu-TTS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS ONNX.
- Latencia y throughput estimados: no disponibles. El diseno en streaming sugiere sintesis incremental, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros / tamano de pesos | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chotu-TTS v0.3 Bilingual (este modelo) | 3,69 MB fp32 / 1,249 MB int8 | Ingles y mandarin, code-switching | No disponible | Apache 2.0 | Hugging Face, ONNX |
| KingNish/Chotu-TTS-v0.3 (upstream) | Mismo grafo y vocabulario | Ingles (8 voces) | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Otros TTS neuronales (p. ej. modelos estilo VITS o Piper) | Habitualmente decenas a centenares de MB | Variable | No disponible | Variable | Variable |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada. El dato objetivo es que este checkpoint replica exactamente el vocabulario y el grafo del upstream y anade dos voces en mandarin y el entrenamiento bilingual.

## Limitaciones y advertencias
- Las voces en mandarin (`zf_wenjing`, `zm_mingyuan`) son sinteticas y se evaluaron solo con audicion a ciegas (4,7-4,8/5 en mandarin puro y 4,5-4,6/5 en code-switching); no hay evaluacion por hablantes nativos ni metricas objetivas como MOS de un tercero.
- No se publican datos de sesgos, calidad en voces fuera de las 10 incluidas, ni comportamiento ante texto con ruido, numeros o simbolos especiales.
- El modelo solo sintetiza voz; errores o ambiguedades del texto de entrada se reproducen tal cual, sin verificado linguistico.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero se debe conservar el aviso de licencia y de cambios.
- El modelo depende de la compatibilidad estricta con el runtime upstream de Chotu-TTS; cualquier divergencia en el `vocab.json` (179 tokens) rompe la integracion.
- No se documentan datos sobre idiomas distintos del ingles y el mandarin, por lo que no se debe asumir soporte multilingue.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no existe validacion comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/mlpupil/chotu-v03-bilingual-ckpt
- Dataset de entrenamiento: https://huggingface.co/datasets/mlpupil/chotu-v03-bilingual-lance
- Framework `tensa`: https://github.com/tyrchen/tensa
- Modelo upstream: https://huggingface.co/KingNish/Chotu-TTS-v0.3
