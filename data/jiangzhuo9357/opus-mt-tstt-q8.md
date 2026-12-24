# jiangzhuo9357/Opus-MT-tstt-q8

## Resumen

Opus-MT-tstt-q8 es un repositorio de redistribucion que empaqueta 34 modelos de traduccion automatica de la familia OPUS-MT (desarrollados por el Language Technology Research Group de la Universidad de Helsinki, conocida como Helsinki-NLP) en formato `.tstt` cuantizado a int8. Cada archivo corresponde a un par de idiomas concreto y esta pensado para ejecutar traduccion neuronal Marian directamente en el navegador sobre CPU mediante WebAssembly, usando el motor Marian de AhaOnAir.

El autor del repositorio, jiangzhuo9357, no es la organizacion originaria del modelo: el lote se genera a partir de los checkpoints oficiales de Helsinki-NLP fijados a commits especificos, sin exportacion ni cuantizacion de terceros. La familia original emplea arquitectura Marian (transformer encoder-decoder) para traduccion secuencia a secuencia, e incluye pares bidireccionales como arabe-ingles, aleman-ingles, griego-ingles, ingles-arabe, ingles-aleman, ingles-griego, ingles-espanol, ingles-frances, ingles-hindi, ingles-indonesio, ingles-italiano, ingles-japones, ingles-coreano, ingles-neerlandes, ingles-polaco, ingles-portugues, ingles-rumano, ingles-ruso, ingles-multiple (multilingue), ingles-vietnamita y ingles-chino, ademas de algunos pares inversos hacia el ingles.

El modelo es relevante porque facilita despliegue local de traduccion de bajo coste en entornos sin GPU: los archivos int8 reducen el peso del modelo a decenas de megabytes por par linguistico, lo que permite traducir en el cliente sin enviar texto a un servidor. El repositorio tiene un tamano total de 2,9 GB y no dispone de descargas ni de likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible (el repositorio contiene 34 pares linguisticos en formato int8; el archivo individual mas grande es `opus-mt-tc-big-en-ko.q8.tstt` con 215.787.125 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (`q8.tstt`) |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, hindi, indonesio, italiano, japones, coreano, neerlandes, polaco, portugues, rumano, ruso, vietnamita, chino, mas etiquetas multilingues del modelo `opus-mt-en-mul` |
| Licencia | per-file; la mayoria de pares son Apache-2.0, algunos CC BY 4.0 (`en-de`, `en-ko`) |
| Formato de pesos | `.tstt` (int8, empaquetado para motor WebAssembly) |

## Arquitectura y entrenamiento

Los modelos subyacentes son Marian, una arquitectura transformer encoder-decoder especifica para traduccion automatica neuronal entrenada por Helsinki-NLP sobre corpus OPUS. El repositorio no aporta informacion detallada sobre numero de tokens de entrenamiento ni composicion del dataset: remite a las model cards originales de cada checkpoint de Helsinki-NLP para esos datos.

La innovacion tecnica del repositorio es el formato y el flujo de publicacion: la conversacion a int8 `.tstt` realizada a partir de checkpoints fijados por commit, orientada a inferencia en el navegador sobre CPU mediante WebAssembly. No se indica uso de RLHF, DPO, decodificacion especulativa ni attention lineal. El etiquetado `wasm` e `int8` indica el objetivo de ejecucion: traduccion en cliente sin GPU y con peso reducido por par linguistico.

## Capacidades

- Traduccion texto a texto entre pares linguisticos concretos: ar↔en, de↔en, el↔en, en↔es, en↔fr, en↔hi, en↔id, en↔it, en↔ja (en→ja), en↔ko (en→ko), en↔nl, en→pl, en→pt, en↔roa, en↔ru, en↔vi, en↔zh y en↔mul (multilingue).
- Ejecucion en navegador sobre CPU mediante WebAssembly con el motor Marian de AhaOnAir, sin necesidad de servidor ni GPU.
- Carga por pares independientes: cada archivo `.tstt` es autonomo y puede descargarse solo el par necesario.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No es un modelo multimodal: no procesa vision ni audio.
- La capacidad es exclusivamente de traduccion; no se debe usar para generacion libre, resumen o preguntas y respuestas.

## Casos de uso

- Traduccion en cliente de formularios y correos en una aplicacion web: se carga el archivo `.tstt` del par necesario (por ejemplo `opus-mt-en-es.q8.tstt`, 83,8 MB) y se traduce localmente en el navegador, sin enviar el texto a un servidor.
- Extension de navegador para lectura de paginas en idioma extranjero: la inferencia WASM sobre CPU permite traducir parrafos seleccionados sin GPU ni backend.
- Procesamiento por lotes de documentos en un portatil sin GPU: los archivos int8 de alrededor de 80 MB por par caben en memoria y reducen el coste respecto al modelo original fp32.
- Subtitulacion o chat en vivo en entornos aislados o con requisitos de privacidad: al no salir el texto del dispositivo, encaja en casos con datos sensibles.
- Servicio de traduccion desplegado en un servidor pequeño: sustituye a modelos grandes para pares bien delimitados en aplicaciones con alta concurrencia y requisitos modestos de recursos.
- Evaluacion comparativa de calidad entre pares linguisticos en investigacion: al ser checkpoints oficiales de Helsinki-NLP empaquetados a int8, permite estudiar el efecto de la cuantizacion en el navegador frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto (CPU con WebAssembly), pero el archivo individual mas pequeno observed es de unos 58 MB (el↔en) y el mayor de unos 216 MB (en↔ko), mas el estado intermedio del motor Marian.
- GPU recomendadas: no se requiere GPU; para uso con bibliotecas Python estandar de Marian se podria ejecutar en CPU y, si se quisiera acelerar, en cualquier GPU consumer moderna o profesional. No hay recomendacion oficial en la información disponible.
- Cabe en cualquier equipo consumer: los archivos estan pensados para CPU y navegador; no hay datos de cuantizaciones alternativas distintas de int8.
- Opciones de despliegue: motor Marian de AhaOnAir con WebAssembly (el uso previsto); para los checkpoints originales de Helsinki-NLP serian aplicables bibliotecas Marian Transformer, pero el repositorio solo documenta el formato `.tstt`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Opus-MT-tstt-q8 (este repo) | Marian, int8 `.tstt`, 34 pares | no disponible | per-file (Apache-2.0 y CC BY 4.0) | en Hugging Face, sin descargas registradas |
| Helsinki-NLP/opus-mt-* (originales) | Marian, fp32 safetensors | segun cada par | Apache-2.0 o CC BY 4.0 | publicos en Hugging Face, usados como base |
| NLLB-200 | transformer encoder-decoder, hasta 54B | 512 tokens | CC BY-NC 4.0 | publico en Hugging Face (no comercial) |
| M2M-100 | transformer encoder-decoder, 418M y 1.2B | 1024 tokens | MIT | publico |

## Limitaciones y advertencias

- Es un repositorio redistribuido por un tercero: no cuenta con el aval de Helsinki-NLP ni de la Universidad de Helsinki.
- El modelo subyacente se entreno sobre corpus OPUS, con los sesgos y limitaciones de cobertura de esos datos; no hay evaluacion detallada en este repositorio.
- La cuantizacion a int8 puede degradar la calidad frente al checkpoint original; no se han publicado comparativas en la informacion disponible.
- La licencia es per-file y varia segun el par: algunos son Apache-2.0 y otros CC BY 4.0 (por ejemplo, `en-de` y `en-ko`); revisar archivo por archivo antes de uso comercial.
- No soporta contexto largo declarado ni textos fuera de los pares listados; el alcance es estrictamente traduccion.
- No se debe usar para tareas distintas de traduccion, como agentes, codigo o generacion abierta.
- La model card remite a la documentacion original de cada checkpoint para datos de entrenamiento, calidad y uso previsto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jiangzhuo9357/Opus-MT-tstt-q8
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Checkpoints base en Hugging Face: https://huggingface.co/Helsinki-NLP
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
