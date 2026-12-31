# Helsinki-NLP/opus-mt-tc-big-itc-ar

## Resumen

opus-mt-tc-big-itc-ar es un modelo de traduccion automatica neuronal (NMT) desarrollado por el grupo de investigacion en tecnologias del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde lenguas italicas (catalan, frances, gallego, italiano, latin, portugues, rumano y espanol) hacia arabe, con soporte para cinco variantes dialectales de arabe como etiqueta de destino.

El modelo pertenece a la generacion "big" del Tatoeba Translation Challenge (2021-08-07) y se entreno originalmente con el framework Marian NMT, en C++ puro, para despues convertirse a PyTorch y distribuirse a traves de la libreria transformers de Hugging Face. Cuenta con 239.397.951 parametros y un repositorio de 3,1 GB de pesos en safetensors.

Su relevancia actual radica en que cubre un par de lenguas de gran demanda (espanol-ara, frances-ara) con una arquitectura transformer-big entrenada sobre datos de OPUS, con licencia dual Apache 2.0 / CC-BY 4.0 que permite uso comercial, lo que lo convierte en una alternativa ligera y autoalojable frente a APIs de traduccion propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (tipo Marian, variante "big") |
| Parametros totales | 239.397.951 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos originales en safetensors; admitiria conversion a otros formatos) |
| Idiomas soportados | Origen: ca, fr, gl, it, la (latin, lat_Latn), pt, ro, es. Destino: ara, con etiquetas validas >>ajp<<, >>apc<<, >>ara<<, >>arq<<, >>ary<<, >>arz<< |
| Licencia | Apache 2.0 o CC-BY 4.0 (dual) |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de arquitectura Marian, en su variante "big", con 239,4 millones de parametros. Se entrenó con el framework Marian NMT (implementacion en C++) siguiendo los procedimientos y canalizaciones de OPUS-MT-train, y posteriormente se convirtio a PyTorch para su uso en transformers. Al ser un modelo de traduccion, no es autoregresivo en el sentido de un LLM: es un seq2seq especializado con token de prefijo para indicar el idioma de destino.

Los datos de entrenamiento provienen de OPUS (opus.nlpl.eu), el repositorio abierto de corpus paralelos, con la composicion exacta derivada del Tatoeba Translation Challenge (version 2021-08-07). El modelo es multilingue en el lado origen (ocho lenguas italicas) y usa una etiqueta inicial del tipo `>>id<<` para seleccionar el idioma destino o variante dialectal (`>>ara<<` para arabe estandar, `>>ary<<` para arabe marroqui, `>>arz<<` para arabe egipcio, etc.). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de tecnicas de alineacion, RLHF o DPO, dado que no son aplicables a un modelo NMT clasico.

## Capacidades

- Traduccion automatica multilingue en la direccion italico (ca, fr, gl, it, la, pt, ro, es) hacia arabe, con control del dialecto destino mediante etiqueta inicial.
- Generacion de texto seq2seq (text-to-text) para tareas de normalizacion o parafraseo en las lenguas cubiertas.
- Soporte de traduccion con etiquetas explicitas de variante dialectal: `>>ajp<<`, `>>apc<<`, `>>ara<<`, `>>arq<<`, `>>ary<<`, `>>arz<<`.
- Capacidad de procesar frases o documentos completos siempre que se respete el limite de secuencia de la arquitectura Marian.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo NMT puro.
- Compatible con el pipeline `translation` de transformers y con endpoints gestionados (tag `endpoints_compatible`).

## Casos de uso

- Traduccion de documentacion tecnica al arabe: el modelo permite traducir guias, manuales y notas de version desde espanol, frances o italiano hacia arabe, integrándose en un pipeline de CI que procese ficheros Markdown o HTML y llame al modelo por lotes mediante transformers.
- Atencion al cliente multilingue: para empresas con clientes en el Magreb o Medio Oriente, el modelo actua como capa de traduccion en flujos de soporte por chat o correo, convirtiendo la respuesta en espanol o frances al arabe estandar o a una variante dialectal mediante la etiqueta `>>ary<<` o `>>arz<<`.
- Localizacion de catalogos de producto: un e-commerce con catalogo en espanol, portugues o italiano puede generar versiones arabes de fichas de producto de forma masiva en local con inferencia por lotes, reduciendo costes frente a APIs comerciales.
- Subtitulado y transcripcion con traduccion: integrado en un pipeline de ASR (por ejemplo, Whisper) que produce texto en espanol o frances, el modelo traduce los segmentos al arabe para generar subtitulos en un formato SRT/TTML.
- Traduccion de prensa y boletines: redacciones que publiquen en varias lenguas romanicas pueden generar boletines en arabe a partir de la version original, usando lotes de frases cortas para mantener la calidad.
- Investigacion en traduccion automatica de bajo recurso: el modelo sirve como linea base para experimentos academicos sobre lenguas italicas hacia arabe, con pesos y metricas publicas que facilitan la reproducibilidad.
- Traduccion de contenido legal o administrativo con revisión humana: por su licencia Apache 2.0 / CC-BY 4.0 y despliegue autoalojado, es adecuado en entornos con requisitos de privacidad donde los documentos no pueden salir a servicios externos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre FLORES-101 devtest y Tatoeba test v2021-08-07.

| Par de idiomas | Dataset | BLEU | chr-F |
|---|---|---|---|
| cat-ara | FLORES-101 devtest | 18,9 | 0,52029 |
| fra-ara | FLORES-101 devtest | 19,5 | 0,52573 |
| glg-ara | FLORES-101 devtest | 19,2 | 0,51181 |
| ita-ara | FLORES-101 devtest | 15,0 | 0,49401 |
| por-ara | FLORES-101 devtest | 20,2 | 0,53356 |
| ron-ara | FLORES-101 devtest | 18,4 | 0,51849 |
| spa-ara | FLORES-101 devtest | 14,3 | 0,47872 |
| ita-ara | Tatoeba-test v2021-08-07 | 25,7 | 0,53797 |
| spa-ara | Tatoeba-test v2021-08-07 | 26,6 | 0,55520 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de LLM: al tratarse de un modelo de traduccion, las metricas relevantes son BLEU y chr-F. Todos los valores son declarados por el autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB para los 239 M de parametros, mas overhead de activaciones; con secuencias largas (512 tokens) puede requerir entre 1,5 y 2,5 GB.
- VRAM estimada en fp16/bf16: entre 0,5 y 1,5 GB, suficiente para caber en cualquier GPU consumer moderna.
- GPUs recomendadas: cualquier GPU consumer (RTX 3060, 4070, 4090) o incluso CPU; tambien A100 o H100 para procesamiento masivo por lotes.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050 y superiores, e incluso en CPU con tiempos de inferencia aceptables para lotes medios.
- Opciones de despliegue: transformers (PyTorch), exportacion a ONNX, servidores de inferencia de tipo TGI o vLLM (vLLM soporta modelos encoder-decoder Marian aunque con soporte limitado), y pipelines de traduccion en FastAPI o Triton.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un modelo de 239 M en GPU consumer suele procesar cientos de frases por segundo en lotes grandes; se recomienda medir en el entorno de destino.

## Comparativa con modelos similares

| Modelo | Parametros | Direccion | Idiomas origen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-itc-ar (este) | 239,4 M | itc -> ara | ca, fr, gl, it, la, pt, ro, es | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| opus-mt-tc-big-ar-itc | No disponible | ara -> itc | ar | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| opus-mt-es-ar | No disponible | es -> ar | es | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| NLLB-200 (Meta) | Hasta 54,5 B | Multilingue 200 lenguas | Muchas | CC-BY-NC 4.0 (no comercial) | Hugging Face |

La ventaja de este modelo frente a alternativas NLLB es su licencia permisiva para uso comercial (Apache 2.0 o CC-BY 4.0) y un tamano mucho menor, lo que reduce costes de despliegue. Frente a otros opus-mt de la misma familia, aporta cobertura multilingue en el lado origen con un unico modelo y control del dialecto arabe destino.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena sobre corpus publicos (OPUS) que pueden contener contenido ofensivo, estereotipos historicos y sesgos. La propia model card incluye una advertencia explicita al respecto.
- Riesgo de alucinacion: en NMT, el riesgo se manifiesta como omisiones, repeticiones o traducciones creativas en segmentos largos o ruidosos; conviene limitar la longitud de las secuencias de entrada.
- Limitaciones de contexto y formato: la ventana de contexto no esta documentada en la informacion disponible; los documentos largos deben dividirse en frases o parrafos.
- Cobertura linguistica: solo traduce desde lenguas italicas hacia arabe. No funciona en la direccion inversa; para ello hay que usar el modelo ar-itc correspondiente. El rendimiento varía por par (BLEU 14,3 en spa-ara frente a 20,2 en por-ara en FLORES).
- Etiqueta obligatoria de idioma destino: si se omite `>>ara<<` o la variante dialectal, el modelo puede producir salidas degradadas.
- Licencia: Apache 2.0 o CC-BY 4.0, ambas permiten uso comercial, pero conviene revisar la obligacion de atribucion en el caso de CC-BY.
- Caveats de produccion: los valores de BLEU no son muy altos en algunos pares (especialmente spa-ara), por lo que se recomienda post-edicion o validacion humana en contenido sensible; el modelo no tiene verificacion automatica de calidad ni deteccion de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-ar
- Modelo original (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/itc-ara/opusTCv20210807_transformer-big_2022-08-09.zip
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README OPUS-MT itc-ara (Tatoeba Challenge): https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/itc-ara/README.md
- Documentacion Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Corpus OPUS: https://opus.nlpl.eu/
- Framework Marian NMT: https://marian-nmt.github.io/
