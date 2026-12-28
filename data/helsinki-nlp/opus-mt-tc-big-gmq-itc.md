# Helsinki-NLP/opus-mt-tc-big-gmq-itc

## Resumen

`opus-mt-tc-big-gmq-itc` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion de lenguaje natural de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS-MT. Forma parte de la familia "tc-big" (transformer con vocabulario compartido de gran tamano) y cubre la direccion de traduccion desde lenguas germanicas nordicas (danés, islandes y noruego bokmal) hacia lenguas italicas y otras lenguas europeas (catalan, frances, gallego, italiano, portugues, rumano y espanol).

El modelo esta basado en la arquitectura MarianMT, una red transformer encoder-decoder, con 235.775.601 parametros y un vocabulario compartido entre todas las lenguas del par. Su relevancia practica radica en que permite traduccion multilingue many-to-many de alta calidad con un unico checkpoint de ~2,5 GB, entrenado sobre datos de OPUS y evaluado en el benchmark FLORES-101.

Se distribuye bajo licencias permisivas (Apache 2.0 y CC-BY 4.0) y esta integrado en la libreria Transformers, por lo que puede desplegarse con codigo estandar de `MarianMTModel` sin dependencias adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder seq2seq) |
| Parametros totales | 235.775.601 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ca, da, es, fr, gl, is, it, nb, pt, ro, sv |
| Licencia | apache-2.0 y cc-by-4.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianMT: un transformer encoder-decoder con atencion multipunto y normalizacion de capas, entrenado de forma supervisada sobre pares de frases paralelas extraidos del corpus OPUS (conjunto de corpus publicos multilingues). La variante "tc-big" indica un vocabulario conjunto compartido para todas las lenguas del modelo, lo que permite codificar la direccion de traduccion mediante un token de fuente y reducir el numero de checkpoints necesarios frente al enfoque clasico de un modelo por par de lenguas.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de ajuste fino con RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica de texto entre danés, islandes, noruego bokmal y las lenguas italicas/espanolas incluidas en su vocabulario (catalan, frances, gallego, italiano, portugues, rumano y espanol).
- Generacion de texto condicionada por token de direccion de traduccion, tipica de modelos seq2seq Marian.
- Procesamiento por lotes de frases o parrafos cortos de forma eficiente con `pipeline("translation")`.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, modo de pensamiento, vision ni audio en la informacion disponible.
- No se documentan capacidades especializadas adicionales mas alla de la traduccion.

## Casos de uso

- Traduccion multilingue automatica de contenidos editoriales: el modelo traduce contenidos en danés, islandes o noruego a espanol, catalan, frances, gallego, italiano, portugues y rumano con un unico pipeline de Transformers.
- Localizacion de documentacion tecnica: integrar el modelo en un flujo de pre-traduccion para acelerar el trabajo de revisores humanos en productos con presencia en mercados nordicos y del sur de Europa.
- Traduccion de titulares y resumenes de noticias en tiempo casi real: aprovechando el checkpoint compacto (2,5 GB) y la inferencia CPU/GPU de MarianMT, se puede servir sobre CPU en infraestructuras modestas.
- Procesamiento de atencion al cliente bilingue: enrutar mensajes de usuarios nordicos hacia agentes hispanohablantes o italicos traduciendo automaticamente cada turno en un chat multi-turno.
- Generacion de subtitulos y traduccion de transcripciones: convertir transcripciones de audio en danés, islandes o noruego a otras lenguas del catalogo, con latencia reducida respecto a modelos generativos de mayor tamano.
- Enriquecimiento de corpus academicos y datasets de investigacion: pre-traducir conjuntos multilingues antes de su anotacion o publicacion, dado que el modelo ha sido entrenado sobre OPUS y evaluado en FLORES-101.
- Traduccion de mensajes en aplicaciones comunitarias o foros: integrar el modelo como endpoint ligero en backends Flask/FastAPI para traduccion bajo demanda de publicaciones de usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| Translation dan-cat | flores101-devtest | 33.4 | 0.59224 |
| Translation dan-fra | flores101-devtest | 38.3 | 0.63387 |
| Translation dan-glg | flores101-devtest | 26.4 | 0.54446 |
| Translation dan-ita | flores101-devtest | 25.7 | 0.55237 |
| Translation dan-por | flores101-devtest | 36.9 | 0.62233 |
| Translation dan-ron | flores101-devtest | 31.8 | 0.58235 |
| Translation dan-spa | flores101-devtest | 24.3 | 0.52453 |
| Translation isl-cat | flores101-devtest | 22.7 | 0.48930 |
| Translation isl-fra | flores101-devtest | 26.2 | 0.52704 |
| Translation isl-glg | flores101-devtest | 18.0 | 0.45387 |
| Translation isl-ita | flores101-devtest | 18.6 | 0.47303 |
| Translation isl-por | flores101-devtest | 24.9 | 0.51381 |
| Translation isl-ron | flores101-devtest | 21.6 | 0.48224 |
| Translation isl-spa | flores101-devtest | 18.1 | 0.45786 |
| Translation nob-cat | flores101-devtest | 28.9 | 0.55984 |
| Translation nob-fra | flores101-devtest | 33.8 | 0.60102 |
| Translation nob-glg | flores101-devtest | 23.4 | 0.52145 |
| Translation nob-ita | flores101-devtest | 22.2 | 0.52619 |

(Los valores son los declarados en el model-index de la model card; la informacion disponible no incluye el resto de direcciones como nob-por.)

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB de pesos; en FP16/BF16 no disponible en la informacion proporcionada, pero por tamano (235 M de parametros, ~2,5 GB de repo) es ejecutable en consumer GPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano cabe con holgura en GPU consumer como RTX 3060, RTX 3090 o RTX 4090 y en GPU de centro de datos como A100 o H100.
- Cabe en consumer GPU con holgura: si, dado el tamano de 235 M de parametros y el repo de 2,5 GB.
- Opciones de despliegue: la libreria Transformers (`MarianMTModel`, `pipeline("translation")`) es la opcion documentada; no se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-gmq-itc | 235.775.601 | no disponible | BLEU 18,0-38,3 en FLORES-101 | apache-2.0 / cc-by-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt (modelos por par) | no disponible | no disponible | no disponible | permisiva (proyecto OPUS) | Hugging Face |
| MarianMT clasico | no disponible | no disponible | no disponible | permisiva | Hugging Face / MarianNMT |
| NLLB-200 (familia) | no disponible | no disponible | no disponible | CC-BY-NC | Hugging Face |

No se dispone de datos concretos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que la comparativa es estructural.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos seq2seq de traduccion; no se documenta una evaluacion especifica.
- Limitaciones de contexto o idioma: el modelo solo cubre el conjunto de lenguas indicado (ca, da, es, fr, gl, is, it, nb, pt, ro, sv); no se documenta la longitud maxima de contexto en la informacion disponible.
- Restricciones de licencia para uso comercial: la licencia dual apache-2.0 / cc-by-4.0 permite uso comercial con atribucion segun los terminos de cada una.
- Caveats para produccion: no se documentan pasos de verificacion humana, evaluacion de calidad en dominios especificos ni analisis de robustez frente a entradas ruidosas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-itc
- Repositorio OPUS-MT (proyecto Helsinki-NLP): https://github.com/Helsinki-NLP/Opus-MT
- Paper de Marian: https://arxiv.org/abs/1804.00344
- Datasets OPUS: https://opus.nlpl.eu/
