# loom-ai-org/qwen3-tts-tokenizer-12hz-loom

## Resumen

`qwen3-tts-tokenizer-12hz-loom` es la mitad de decodificacion del tokenizador de voz a 12,5 Hz que Qwen utiliza en su familia Qwen3-TTS. No es un modelo de lenguaje ni un generador de voz completo: recibe tramas de codigos discretos (16 codebooks por trama) y devuelve una forma de onda de audio a 24 kHz. El repositorio lo publica `loom-ai-org` como exportacion al formato GGUF propio de su runtime `loom.cpp`, partiendo de los pesos sin modificar de `Qwen/Qwen3-TTS-12Hz-0.6B-Base`.

El interes practico esta en que empaqueta un decodificador neuronal de audio en un unico fichero autodescriptivo que declara su propia geometria (numero de codebooks, tamano de codebook, frecuencia de trama y frecuencia de muestreo), de modo que un consumidor puede validar los codigos antes de sintetizar y detectar desajustes con el codificador o el modelo autorregresivo que los produce. Frente a codecs puramente convolucionales, este es el primer "leaf" de la familia que incorpora un transformer, con atencion sobre el eje de tramas.

El modelo tiene 114.029.706 parametros reales (unos 0,11 B, aunque el nombre del base aluda a 0,6B, que corresponde al modelo completo del que se extrae esta mitad), pesa 1,4 GB en el repositorio y se distribuye con licencia Apache 2.0. Su relevancia ahora es la de habilitar pipelines TTS reproducibles en C++/Python sin depender del stack original de Qwen, con decodificacion por trozos y streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de codec neuronal con transformer sobre el eje de tramas (mitad decode del tokenizador Qwen3-TTS a 12,5 Hz) |
| Parametros totales | 114.029.706 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como contexto de texto; ventana de decodificacion por trozos de 300 tramas (24 s) con 25 tramas de contexto izquierdo; techo de atencion de 4096 tramas |
| Tipos de cuantizacion | no disponible (el repositorio publica GGUF; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (es un codec, no lleva vocabulario ni idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen3-tts-tokenizer-12hz.gguf`), autodescriptivo con topologias de grafo, tokenizer y driver embebidos |

## Arquitectura y entrenamiento

La model card describe el componente como la mitad de decodificacion de un codec de voz a 12,5 Hz: entrada de codigos discretos en formato frame-major (todas las 16 entradas de codebook de la trama 0, luego la trama 1, etc.) y salida de forma de onda a 24 kHz. A diferencia de los codecs convolucionales del resto de la coleccion, este incluye un transformer que atiende sobre el eje de tramas, lo que impone un coste cuadratico en la longitud: con un techo de 4096 tramas se construiria una matriz de puntuaciones de 4096x4096 en cada una de las 8 capas.

Por esa razon el decodificador opera por trozos, replicando el comportamiento de la referencia de Qwen: `chunked_decode(chunk_size=300, left_context_size=25)`. Segun las mediciones del autor, una pasada de secuencia completa es bit-identica a la troceada hasta 299 tramas y diverge despues, con un RMS relativo del 1,1 % a 301 tramas y del 8,9 % a 700. No se documentan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; los pesos se exportan sin modificar desde el modelo base.

## Capacidades

- Sintesis de audio a partir de codigos discretos de codec: convierte tramas de 16 codebooks en una forma de onda de 24 kHz.
- Decodificacion por trozos con contexto izquierdo, equivalente a la referencia de Qwen para secuencias largas.
- Streaming: API `stream()` con `push()` por bloques de tramas y `finish()`, cuyas piezas concatenadas equivalen a una llamada `infer` sobre todas las tramas.
- Autodescripcion de geometria: expone `codec.n_codebooks`, `codec.codebook_size`, `codec.frame_rate` y `contract["sample_rate"]` como hiperparametros consultables.
- Validacion de entrada: acepta listas planas o por tramas y rechaza longitudes que no sean un numero entero de tramas en lugar de reinterpretarlas.
- No soporta tool calling, agentes, vision ni texto: es un codec, no un modelo de lenguaje.

## Casos de uso

- Pipeline TTS completo: emparejado con `qwen3-tts-12hz-0.6b-loom` como generador autorregresivo de codigos, este fichero cierra la cadena texto a voz; ambos declaran `codec.n_codebooks`, de modo que un par desajustado se detecta antes de producir audio con duracion incorrecta.
- Lectura de contenido largo: articulos o capitulos de audiolibro de varios minutos se decodifican en trozos de 300 tramas (24 s) con 25 de contexto, manteniendo continuidad entre segmentos.
- Voz en tiempo casi real: usando `stream()` con bloques de 4 tramas se puede emitir audio mientras llegan los codigos del modelo autorregresivo, adecuado para asistentes conversacionales.
- Integracion en aplicaciones nativas: al ser un GGUF con driver embebido y runtime `loom.cpp`, encaja en servicios C++ o Python sin el stack de Hugging Face Transformers.
- Recodificacion y reempaquetado de datasets de voz: decodificar codigos almacenados para verificar calidad o reconstruir el audio original en procesos de curacion de corpus.
- Pruebas de regresion de codecs: la equivalencia bit a bit hasta 299 tramas permite usarlo como referencia para validar implementaciones propias del decodificador.
- Generacion de audio sintetico para evaluacion de sistemas ASR: producir audio a partir de codigos controlados para medir robustez del reconocedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la comparacion interna entre decodificacion completa y troceada:

| Metrica | Valor |
|---|---|
| Equivalencia bit a bit (secuencia completa vs. troceada) | hasta 299 tramas |
| RMS relativo a 301 tramas | 1,1 % |
| RMS relativo a 700 tramas | 8,9 % |
| Tamano de trozo por defecto | 300 tramas (24 s) |
| Contexto izquierdo | 25 tramas |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,4 GB en disco; con 114 M de parametros, la inferencia en precision nativa cabe holgadamente en 2-3 GB de VRAM contando buffers de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; para despliegues de alta concurrencia, A100 o H100 aportan margen pero no son necesarias por tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas con 4 GB o mas, e incluso en CPU para uso no interactivo.
- Opciones de despliegue: runtime `loom.cpp` mediante el paquete `loom-py-rt` (PyPI, extra `[hub]`, version >= 1.0.0); el GGUF es autodescriptivo y no requiere ficheros auxiliares.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste crece de forma cuadratica con la longitud de la ventana de atencion, lo que justifica el troceado a 300 tramas.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia de trama | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| qwen3-tts-tokenizer-12hz-loom (este) | 114 M | 12,5 Hz | 24 kHz | Apache 2.0 | GGUF (loom.cpp) |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base (original) | 0,6 B (modelo completo) | 12,5 Hz | 24 kHz | Apache 2.0 | safetensors |
| qwen3-tts-12hz-0.6b-loom (talker emparejado) | no disponible | 12,5 Hz | codigos | Apache 2.0 | GGUF (loom.cpp) |

No se dispone de datos de benchmarks que permitan comparar calidad objetiva frente a otros codecs de la misma categoria; la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Solo incluye la mitad de decodificacion: no hay `encode` (audio a codigos), que es un contrato distinto y no forma parte de este fichero.
- Depende de un generador de codigos externo; por si solo no produce voz a partir de texto.
- La decodificacion completa de secuencias largas no coincide con la de referencia: divergencia del 1,1 % de RMS a 301 tramas y del 8,9 % a 700, por lo que hay que usar el troceado para reproducir el comportamiento esperado.
- La atencion sobre el eje de tramas limita la ventana practica; una llamada unica cerca del techo de 4096 tramas implica matrices de 4096x4096 por capa.
- Riesgo de audio incorrecto si se alimenta con un numero de codebooks distinto de 16 o en orden no frame-major; la validacion de geometria mitiga parte del problema, pero no todos los desajustes semanticos.
- No se documentan sesgos, cobertura de idiomas ni calidad subjetiva del audio resultante; al ser un codec no hay sesgos linguisticos propios, pero hereda las caracteristicas del corpus con el que se entreno el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del repositorio del que procede el modelo base y las condiciones de los datos de voz originales.
- El ecosistema `loom.cpp`/`loom-py-rt` es menos maduro que vLLM o llama.cpp; la compatibilidad con herramientas estandar de serving no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-ai-org/qwen3-tts-tokenizer-12hz-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Talker emparejado: https://huggingface.co/loom-ai-org/qwen3-tts-12hz-0.6b-loom
- Runtime loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- API Python loom-py: https://github.com/loom-ai-org/loom-py
