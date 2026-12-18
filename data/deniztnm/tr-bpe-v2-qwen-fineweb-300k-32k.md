# deniztnm/tr-bpe-v2-qwen-fineweb-300k-32k

## Resumen

`tr-bpe-v2-qwen-fineweb-300k-32k` es un tokenizador BPE byte-level para turco desarrollado por el usuario deniztnm, publicado en Hugging Face. No es un modelo de lenguaje: es un artefacto de tokenizacion disenado para ser anadido al vocabulario de `Qwen/Qwen3.5-0.8B`, de modo que el modelo base pueda procesar texto turco con mayor eficiencia sin perder compatibilidad con su pre-tokenizador original.

El tokenizador se entrena sobre 300.000 documentos del split turco de FineWeb-2 sin limpieza previa, con un vocabulario de 32.768 tokens y una frecuencia minima de 9. Su regla de division sigue de cerca la de Qwen3.5, con dos ajustes orientados al turco: los sufijos con apostrofo (`'da`, `'de`, `'dan`) se mantienen como una sola pieza y las marcas combinantes (`\p{M}`) permanecen dentro de la palabra. El resultado es que el 99,94 % de sus tokens pasan el pre-tokenizador de Qwen como una unidad, lo que facilita la extension del vocabulario del modelo base.

La relevancia practica es doble: por un lado, reduce el coste de tokenizacion del turco frente al tokenizador multilingue de Qwen3.5-0.8B (1,578 tokens por palabra frente a 2,26); por otro, demuestra una metodologia reproducible para adaptar el vocabulario de un modelo abierto a un idioma concreto sin romper su pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE byte-level (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Tokenizer de Hugging Face (`tokenizer.json`, `tokenizer_config.json`; no se detalla en la informacion disponible) |

Parametros adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 32.768 |
| `min_frequency` | 9 |
| Tokens especiales | `<\|endoftext\|>` (id 0), `<\|pad\|>` (id 1) |
| Token `<unk>` | No existe (BPE byte-level cubre todos los bytes) |
| Prefijo de espacio | No |
| Pipeline | NFC → split por regex → ByteLevel → BPE (`ignore_merges=False`) |
| Dataset de entrenamiento | FineWeb-2 Turkish, 300.000 documentos, sin limpieza |
| Conjunto de evaluacion | 1.000 documentos del split de test de FineWeb-2, sin solapamiento |

## Arquitectura y entrenamiento

El artefacto es un tokenizador BPE byte-level, no una red neuronal. El pipeline de entrenamiento aplica normalizacion Unicode NFC, seguida de una division por expresion regular, una capa ByteLevel y finalmente BPE con `ignore_merges=False`. Al ser byte-level, no necesita token `<unk>` ni prefijo de espacio, ya que cualquier secuencia de bytes es representable.

La expresion regular de division es una adaptacion de la de Qwen3.5 con tres cambios documentados por el autor: (1) las contracciones inglesas (`'s`, `'t`, `'re`, `'ve`, `'m`, `'ll`, `'d`) solo se separan cuando no las sigue una letra, de forma que sufijos turcos como `'da`, `'de` o `'dan` quedan en una sola pieza; (2) las marcas combinantes (`\p{M}`) se mantienen dentro de la palabra; (3) los digitos se separan uno a uno, igual que en Qwen3.5. El autor senala que una version de prueba con reglas propias (numeros agrupados de tres en tres desde la derecha) producia un 2,6 % menos de tokens, pero Qwen dividia el 1,23 % de sus tokens, por lo que se descarto en favor de la compatibilidad.

El entrenamiento uso 300.000 documentos de FineWeb-2 Turkish sin limpieza. El autor documenta que pasar de 5.000 a 300.000 documentos solo redujo el total de tokens en un 2,1 % (de 734.351 a 718.683), lo que sugiere que el vocabulario de 32k esta cerca de saturarse y que las mejoras adicionales requeririan vocabularios de 64k o 128k.

## Capacidades

- Tokenizacion de texto turco con BPE byte-level, sin perdida de informacion (1000/1000 documentos reconstruidos sin perdida en el conjunto de evaluacion).
- Compatibilidad con el pre-tokenizador de Qwen3.5: el 99,94 % de los tokens generados se mantienen como una sola pieza bajo la regex de Qwen.
- Manejo correcto de sufijos turcos con apostrofo: el 91 % de los sufijos con `’` se emiten como un unico token (frente al 0 % de la version v1 y el 19 % de magibu-3.5 y Qwen3.5-0.8B).
- Separacion de digitos uno a uno, coherente con Qwen3.5.
- Conservacion de marcas combinantes dentro de la palabra.
- No es un modelo generativo: no tiene capacidades de razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Extension del vocabulario de Qwen3.5-0.8B para turco: el tokenizador esta disenado explicitamente para anadir sus tokens al vocabulario de Qwen3.5-0.8B. Al pasar el 99,94 % de sus tokens por la regex de Qwen como una unidad, la fusion de vocabularios es directa y no requiere reescribir el pre-tokenizador del modelo base.
- Reduccion de coste de inferencia en turco: con 1,578 tokens por palabra frente a 2,26 de Qwen3.5-0.8B, el uso de este tokenizador reduce el numero de tokens procesados por el modelo, lo que se traduce en menor latencia y menor consumo de contexto en tareas turcas.
- Preprocesamiento de corpus turcos para entrenamiento: util para tokenizar grandes volumenes de texto turco (web, noticias, foros) de forma consistente con el pipeline de Qwen, evitando discrepancias entre el tokenizador de entrenamiento y el de inferencia.
- Evaluacion comparativa de tokenizadores: el conjunto de evaluacion de 1.000 documentos de FineWeb-2 permite reproducir la comparativa frente a v1, magibu-3.5 y Qwen3.5-0.8B con las mismas metricas (tokens por palabra, bytes por token, tokens por numero, documentos sin perdida).
- Analisis morfologico del turco: aunque el autor indica que aun no ha realizado una evaluacion de morfologia (raiz/sufijo), el tratamiento de sufijos con apostrofo y marcas combinantes lo hace adecuado como base para experimentos con `turkish-nlp-suite/turkish-morph-analysis`.
- Investigacion sobre adaptacion de vocabularios: sirve como referencia metodologica para adaptar el tokenizador de un modelo abierto a un idioma concreto manteniendo compatibilidad con el pre-tokenizador original.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 1.000 documentos del split de test de FineWeb-2 Turkish, contando palabras con `\w+`:

| Metrica | Este tokenizador | v1 (mismos datos) | magibu-3.5 | Qwen3.5-0.8B |
|---|---|---|---|---|
| Tamano de vocabulario | 32.768 | 32.122 | 131.072 | 248.077 |
| Tokens totales | 718.683 | 721.313 | 786.876 | 1.029.231 |
| Tokens por palabra | 1,578 | 1,584 | 1,728 | 2,26 |
| Bytes por token | 5,23 | 5,21 | 4,78 | 3,65 |
| Sufijo `’` como un token | 91 % | 0 % | 19 % | 19 % |
| Tokens por numero | 2,97 | 2,21 | 2,97 | 2,97 |
| Tokens conservados enteros por la regex de Qwen3.5 | 99,94 % | 98,87 % | 99,89 % | 99,99 % |
| Documentos sin perdida | 1000/1000 | 1000/1000 | 1000/1000 | 1000/1000 |

Notas del autor sobre los resultados: la diferencia en numero de tokens frente a v1 es pequena (0,36 %), pero la mejora esta en la correccion (v1 nunca mantiene un sufijo con `’` como un token y la regex de Qwen divide el 1,13 % de sus tokens). La compatibilidad con Qwen tiene un coste: una version con reglas propias producia un 2,6 % menos de tokens, pero Qwen dividia el 1,23 % de sus tokens. El autor advierte que el conjunto de evaluacion proviene de la misma fuente que el entrenamiento (texto web turco) y que Qwen3.5 y magibu-3.5 son tokenizadores multilingues, por lo que la comparativa no es en condiciones de igualdad.

## Requisitos de hardware

- No aplica VRAM: es un tokenizador, no un modelo neuronal. El consumo de memoria es despreciable (unos pocos MB para el vocabulario de 32.768 tokens).
- No requiere GPU: la tokenizacion se ejecuta en CPU con la libreria `tokenizers` o `transformers`.
- No hay modelos de GPU recomendados ni opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un BPE byte-level con regex, el rendimiento dependera del volumen de texto y del backend de tokenizacion empleado.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Tokens por palabra (eval turco) | Compatibilidad con regex de Qwen3.5 | Licencia |
|---|---|---|---|---|---|
| tr-bpe-v2-qwen-fineweb-300k-32k | 32.768 | Turco | 1,578 | 99,94 % | no disponible |
| v1 (mismos datos) | 32.122 | Turco | 1,584 | 98,87 % | no disponible |
| magibu-3.5 | 131.072 | Multilingue | 1,728 | 99,89 % | no disponible |
| Qwen3.5-0.8B (tokenizador) | 248.077 | Multilingue | 2,26 | 99,99 % | no disponible |

El tokenizador de este repositorio obtiene el menor numero de tokens por palabra de los cuatro comparados sobre el conjunto de evaluacion turco, aunque con un vocabulario mucho menor que magibu-3.5 y Qwen3.5-0.8B. La comparativa no es en condiciones de igualdad, segun el propio autor, porque los otros dos son multilingues y el conjunto de evaluacion es texto web turco, la misma fuente que el entrenamiento.

## Limitaciones y advertencias

- El conjunto de evaluacion procede de la misma fuente que los datos de entrenamiento (texto web turco de FineWeb-2), por lo que las metricas pueden estar sesgadas al dominio.
- La comparativa frente a Qwen3.5 y magibu-3.5 no es en condiciones de igualdad: ambos son tokenizadores multilingues y este es especifico de turco.
- No se ha realizado evaluacion de morfologia (raiz/sufijo) ni prueba de uso dentro del modelo; el autor lo indica explicitamente como trabajo pendiente.
- El tamano de vocabulario y `min_frequency` no se re-buscaron para estas reglas de division.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial.
- Al estar disenado para anadirse a Qwen3.5-0.8B, su uso fuera de ese contexto (por ejemplo, con otros modelos base) no esta validado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 7 de diciembre de 2026; no hay evidencia de uso en produccion.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/deniztnm/tr-bpe-v2-qwen-fineweb-300k-32k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Modelo base de referencia para la compatibilidad: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Herramienta de evaluacion morfologica mencionada por el autor: https://github.com/turkish-nlp-suite/turkish-morph-analysis
