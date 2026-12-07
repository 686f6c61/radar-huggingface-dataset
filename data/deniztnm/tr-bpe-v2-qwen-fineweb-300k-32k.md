# deniztnm/tr-bpe-v2-qwen-fineweb-300k-32k

## Resumen

`tr-bpe-v2-qwen-fineweb-300k-32k` es un tokenizador BPE (Byte Pair Encoding) de nivel de byte especializado en turco, desarrollado por el usuario de Hugging Face deniztnm. No se trata de un modelo de lenguaje, sino de un componente de tokenizacion disenado para ampliar el vocabulario de Qwen3.5-0.8B con tokens turcos: el 99,94% de sus tokens pasan el pre-tokenizador de Qwen como una sola pieza, lo que permite anadirlos al modelo base sin romper sus reglas de segmentacion.

El tokenizador se entrena sobre 300.000 documentos de FineWeb-2 en turco, sin limpieza previa, con un vocabulario de 32.768 tokens y una frecuencia minima de 9. Su pipeline es NFC, division por regex, ByteLevel y BPE con `ignore_merges=False`. La innovacion principal reside en su regex de division, que adapta la de Qwen3.5 para preservar los sufijos turcos (como `'da`, `'de`, `'dan`) como una sola pieza, manteniendo las marcas combinantes dentro de la palabra y dividiendo los digitos uno a uno.

Es relevante para quienes trabajan en eficiencia de tokenizacion en turco: reduce el numero de tokens por palabra a 1,578 frente a 2,26 de Qwen3.5-0.8B y 1,728 de magibu-3.5, con 5,23 bytes por token frente a 3,65 del modelo base. El proyecto forma parte del trabajo Magibu OpenSource Turkish tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de nivel de byte (NFC, regex split, ByteLevel, BPE con `ignore_merges=False`) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | Tokenizador de Hugging Face (`AutoTokenizer`); ficheros de vocabulario y merges, no disponible el detalle |
| Tamano de vocabulario | 32.768 tokens |
| Frecuencia minima | 9 |
| Tokens especiales | `<\|endoftext\|>` (id 0), `<\|pad\|>` (id 1) |
| Token desconocido | no existe `<unk>` (BPE de nivel de byte cubre todos los bytes) |
| Prefijo de espacio | no |

## Arquitectura y entrenamiento

El tokenizador sigue un pipeline determinista: normalizacion NFC, division mediante una expresion regular, codificacion ByteLevel y entrenamiento BPE con `ignore_merges=False`. La regex de division es una adaptacion de la de Qwen3.5 con tres diferencias clave: las contracciones inglesas solo se dividen cuando no las sigue una letra (de modo que `don't` e `I'd` se comportan como en Qwen, pero sufijos turcos como `'da`, `'de` o `'dan` permanecen en una pieza); las marcas combinantes (`\p{M}`) se mantienen dentro de la palabra; y los digitos se dividen uno a uno, igual que en Qwen3.5.

Los datos de entrenamiento son 300.000 documentos de FineWeb-2 en turco sin limpieza. El conjunto de evaluacion son 1.000 documentos del split de test de FineWeb-2, sin solapamiento con el entrenamiento. No se emplearon tecnicas de RLHF ni DPO, al no tratarse de un modelo generativo. La innovacion tecnica destacable es la compatibilidad con el pre-tokenizador de Qwen3.5: el 99,94% de los tokens se mantienen enteros bajo la regex de Qwen, frente al 98,87% del tokenizador v1 del mismo autor.

## Capacidades

- Segmentacion de texto turco en tokens BPE de nivel de byte.
- Codificacion sin perdida: 1000/1000 documentos reconstruidos correctamente en el conjunto de evaluacion.
- Preservacion de sufijos turcos con apostrofo (`'da`, `'de`, `'dan`) como un solo token en el 91% de los casos (frente al 0% de v1 y el 19% de magibu-3.5 y Qwen3.5-0.8B).
- Compatibilidad con el pre-tokenizador de Qwen3.5-0.8B para anadir tokens al vocabulario del modelo base.
- Manejo de marcas combinantes dentro de la palabra.
- Division de digitos uno a uno (2,97 tokens por numero, igual que Qwen3.5 y magibu-3.5).
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un tokenizador.

## Casos de uso

- Ampliacion del vocabulario de Qwen3.5-0.8B para turco: se anaden los 32.768 tokens al vocabulario del modelo base y se ajustan los embeddings, reduciendo el numero de tokens necesarios para representar texto turco (1,578 tokens por palabra frente a 2,26).
- Reduccion de coste de inferencia en produccion: al disminuir los tokens por palabra, baja el consumo de contexto y el coste por peticion en APIs y despliegues propios para cargas de trabajo en turco.
- Preprocesamiento de corpus turcos para entrenamiento: tokenizacion eficiente de grandes volumenes de texto web (por ejemplo, FineWeb-2) antes de alimentar un modelo.
- Analisis de eficiencia de tokenizacion: comparacion de metricas (tokens por palabra, bytes por token, tokens por numero) entre tokenizadores para decidir cual usar en un pipeline multilingue.
- Investigacion en morfologia turca: la preservacion de sufijos con apostrofo facilita estudios sobre segmentacion de raiz y sufijo, aunque el autor senala que aun no se ha realizado una evaluacion morfologica.
- Integracion en pipelines de Hugging Face: carga directa con `AutoTokenizer.from_pretrained` para sustituir el tokenizador por defecto en tareas de procesamiento de lenguaje natural en turco.

## Benchmarks y rendimiento

Resultados medidos sobre el conjunto de evaluacion de 1.000 documentos (palabras contadas con `\w+`):

| Metrica | Este tokenizador | v1 (mismos datos) | magibu-3.5 | Qwen3.5-0.8B |
|---|---|---|---|---|
| Tamano de vocabulario | 32.768 | 32.122 | 131.072 | 248.077 |
| Tokens totales | 718.683 | 721.313 | 786.876 | 1.029.231 |
| Tokens por palabra | 1,578 | 1,584 | 1,728 | 2,26 |
| Bytes por token | 5,23 | 5,21 | 4,78 | 3,65 |
| Sufijo `’` como un token | 91% | 0% | 19% | 19% |
| Tokens por numero | 2,97 | 2,21 | 2,97 | 2,97 |
| Tokens enteros bajo regex de Qwen3.5 | 99,94% | 98,87% | 99,89% | 99,99% |
| Documentos sin perdida | 1000/1000 | 1000/1000 | 1000/1000 | 1000/1000 |

## Requisitos de hardware

- No aplica VRAM para inferencia: es un tokenizador, no un modelo de lenguaje.
- El consumo en CPU y memoria es minimo; puede ejecutarse en cualquier maquina capaz de cargar un vocabulario de 32.768 tokens.
- No requiere GPU para su uso; la GPU solo seria necesaria para el modelo de lenguaje al que se anadan los tokens (Qwen3.5-0.8B).
- Despliegue mediante la libreria `transformers` (`AutoTokenizer`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput no disponibles; al ser un tokenizador, el coste dominante sera el del modelo base.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tokens por palabra | Bytes por token | Sufijo `’` como un token | Compatibilidad con Qwen3.5 |
|---|---|---|---|---|---|
| tr-bpe-v2-qwen-fineweb-300k-32k | 32.768 | 1,578 | 5,23 | 91% | 99,94% |
| v1 (mismos datos) | 32.122 | 1,584 | 5,21 | 0% | 98,87% |
| magibu-3.5 | 131.072 | 1,728 | 4,78 | 19% | 99,89% |
| Qwen3.5-0.8B | 248.077 | 2,26 | 3,65 | 19% | 99,99% |

## Limitaciones y advertencias

- El conjunto de evaluacion procede de la misma fuente que los datos de entrenamiento (texto web turco); Qwen3.5 y magibu-3.5 son tokenizadores multilingues, por lo que la comparacion de recuentos de tokens no es en condiciones equivalentes.
- No se ha realizado evaluacion morfologica (raiz/sufijo) ni prueba de uso dentro del modelo.
- El tamano de vocabulario y la frecuencia minima no se reajustaron para estas reglas de division.
- Licencia no disponible: verificar antes de cualquier uso comercial.
- Solo cubre turco; no es adecuado como tokenizador general multilingue.
- Al ser una version inicial con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion externa.
- No existe token `<unk>`, lo que es correcto para BPE de nivel de byte, pero implica que cualquier integracion debe asumir cobertura total de bytes.

## Enlaces

- Hugging Face: https://huggingface.co/deniztnm/tr-bpe-v2-qwen-fineweb-300k-32k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3.5-0.8B
