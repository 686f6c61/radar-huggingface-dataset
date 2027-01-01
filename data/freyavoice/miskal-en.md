# freyavoice/miskal-en

## Resumen

miskal-en (también comercializado como Freya STT Nano) es un modelo de reconocimiento automático del habla (ASR) en inglés de tipo tiny, desarrollado por freyavoice. Con 22,0 millones de parámetros y un peso en disco de 5,9 MB (7,7 MB en la variante con modelo de lenguaje externo), el modelo está disenado para transcripción de voz en entornos con recursos muy limitados, como CPUs de escritorio, dispositivos embebidos o servicios de alto volumen.

Emplea una arquitectura de encoder con bucles (un bloque compartido aplicado 8 veces con un camino de retroalimentación CTC entre pasadas), pesos ternarios y de baja precisión codificados con entropía en un fichero `.fry`, y un decodificador RNN-T sin estado. La variante `miskal-en-lm` anade un modelo de lenguaje externo ternario de Transformer de 1,9 MB que reduce el WER medio de 11,34 % a 10,67 % sobre siete conjuntos de test abiertos.

El modelo se distribuye bajo licencia Apache 2.0 con un runtime propio en Rust (`lct`), cuya única dependencia en Python es NumPy. Es relevante ahora porque demuestra que un ASR con calidad competitiva en inglés cabe en menos de 10 MB de pesos y funciona a 40x tiempo real en un solo hilo de CPU de escritorio, lo que abre casos de uso en dispositivos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder con bucles (bloque compartido aplicado 8 veces, con retroalimentación CTC entre pasadas) + decodificador RNN-T sin estado |
| Parametros totales | 22,0 M (miskal-en); el modelo de lenguaje externo de miskal-en-lm anade 1,9 MB de pesos ternarios |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio por clip no especificada en la model card; los benchmarks se evaluan sobre clips de hasta 38 s) |
| Tipos de cuantizacion | Pesos ternarios y de baja precision codificados con entropia en el fichero `.fry`; kernel int8 y f32 en el motor Rust |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fry` (contenedor LCT3; la variante LM usa `.tlm`, contenedor TLM2); tokenizer SentencePiece `spm-en-1024-v1.model` (1024 piezas). Los pesos son byte a byte identicos al antiguo `miskal-en.lct2` de la v1 |

## Arquitectura y entrenamiento

El modelo combina un encoder recurrente con bucles, en el que una unica pila de bloques se aplica 8 veces con un camino de retroalimentacion CTC entre pasadas, y un decodificador RNN-T sin estado. La cuantizacion ternaria y de baja precision, junto con la codificacion por entropia de los parametros, permite comprimir el modelo a 5,9 MB en disco manteniendo 22,0 millones de parametros efectivos. La variante `miskal-en-lm` anade un modelo de lenguaje Transformer ternario de 1,9 MB que se usa como rescoring opcional durante la decodificacion.

La configuracion de decodificacion usada para los resultados publicados es: 8 bucles, haz RNN-T de 8 con fusion de prefijos (`sum`), sesgo de blank de −0,5, peso CTC de 0,5, tres desplazamientos de trama (0 / 27 / 53 ms) reescorados conjuntamente y normalizacion RMS de la entrada a −20 dB. Con `miskal-en-lm` se anade el modelo de lenguaje con peso 0,3 y una bonificacion de insercion de 1,0. La salida es en minusculas, con numeros escritos en palabras y sin puntuacion. No se detalla en la informacion disponible el numero de horas de audio, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en ingles, con transcripcion en minusculas, numeros en palabras y sin puntuacion.
- Decodificacion RNN-T con haz y rescoring opcional mediante modelo de lenguaje externo (`miskal-en-lm`).
- Funcionamiento en CPU sin GPU: el motor Rust `lct` ejecuta la inferencia con kernels int8 (y f32 para los tokens identicos al decodificador PyTorch).
- Ejecucion en Linux, macOS y Windows; la unica dependencia de Python es NumPy.
- No se menciona soporte de tool calling, agentes, vision, audio bidireccional, modo de razonamiento ni capacidades multilingues: el modelo solo soporta ingles.

## Casos de uso

- Transcripcion de reuniones y actas internas: con 22,0 M de parametros y un WER de 11,88 % en AMI, el modelo es adecuado para transcribir reuniones en lotes sobre CPU de servidor sin GPU dedicada, usando la variante con LM para reducir errores en dominios conversacionales.
- Subtitulado de bajo coste en herramientas de escritorio: las extensiones o utilidades locales en Linux, macOS y Windows pueden integrar `miskal` via PyPI (solo NumPy como dependencia) y transcribir clips de audio de hasta decenas de segundos con un pico de 34-37 MB de RAM.
- Procesamiento de llamadas en centros de contacto: con 5,18 % de WER en VoxPopuli y 5,80 % en SPGISpeech, el modelo sirve para transcribir audio telefonico y de locucion limpia en servicios de alto volumen, donde el coste por hora de CPU es el criterio dominante.
- Asistentes de voz embebidos y dispositivos IoT: el peso de 5,9 MB y el pico de 14-16 MB de RAM en clips de 5-10 s permiten desplegar transcripcion local en hardware con microcontrolador o SBC sin conexion a la nube.
- Preprocesado de datasets ASR en pipelines de investigacion: el runtime Rust y el decodificador PyTorch producen tokens identicos con los kernels f32, lo que permite generar transcripciones de referencia o etiquetado a gran escala con un coste computacional minimo.
- Busqueda y anotacion de archivos de audio en archivos digitales: el modelo puede indexar grabaciones historicas en ingles en busca de palabras clave, usando `miskal-en-lm` para mejorar la precision en audio ruidoso (URGENT-2024, 20,41 % de WER con LM).
- Prototipado de aplicaciones de voz sin infraestructura GPU: con 40x tiempo real en un solo hilo de CPU (63x en tres hilos) sobre clips de 38 s, los equipos de desarrollo pueden integrar ASR en un portatil sin provisionar aceleradores.

## Benchmarks y rendimiento

Los resultados publicados son de WER / CER (%) sobre siete conjuntos de test abiertos, con la configuracion de decodificacion descrita en la model card:

| Conjunto de test | miskal-en | miskal-en-lm |
|---|---|---|
| AMI | 11,88 / 7,00 | 11,48 / 6,90 |
| Earnings-22 | 14,26 / 7,05 | 12,59 / 6,55 |
| GigaSpeech | 11,24 / 5,95 | 10,72 / 5,80 |
| SPGISpeech | 5,80 / 2,94 | 5,30 / 2,76 |
| URGENT-2024 | 20,92 / 13,50 | 20,41 / 13,51 |
| Monsoon | 10,13 / 5,13 | 9,39 / 4,96 |
| VoxPopuli | 5,18 / 2,53 | 4,82 / 2,57 |
| **Media** | **11,34 / 6,30** | **10,67 / 6,15** |

El motor Rust con kernels int8 por defecto obtiene 4,79 / 2,57 en VoxPopuli con `miskal-en-lm`. La model card también menciona una comparacion grafica de WER frente a tamano del modelo (log escala) en la que aparecen asr4all, Moonshine y VoxNexus como builds int8 evaluados por los autores, pero no se publican en la informacion disponible cifras numericas para esos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB; el modelo esta disenado para ejecutarse en CPU. El pico de memoria residente en `lct transcribe` con kernels int8 y un hilo (x86 con AVX-512 VNNI) es de 14-16 MB para clips de 5 s, 15-18 MB para 10 s, 18-24 MB para 20 s y 21-34 MB para 38 s (miskal-en, greedy/decodificacion completa); con `miskal-en-lm`, 18-37 MB segun la duracion.
- GPU recomendadas: no aplica; no se documenta soporte GPU ni requisitos de VRAM. Cualquier CPU x86 con AVX-512 VNNI o ARM es suficiente para el motor Rust.
- Cabe en consumer GPU: no aplica; no requiere GPU.
- Opciones de despliegue: motor Rust `lct` (repositorio github.com/freyavoiceai/miskal), libreria Python `miskal` via PyPI (Linux, macOS y Windows; NumPy como unica dependencia) y decodificador PyTorch documentado para la variante `miskal-en-lm`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `miskal-en-lm` funciona a 40x tiempo real en un solo hilo de CPU de escritorio y 63x en tres hilos sobre clips de 38 s. No se publican cifras de latencia por segmento ni throughput para `miskal-en`.

## Comparativa con modelos similares

La model card incluye una comparacion grafica de WER medio frente al tamano del modelo en la que se muestran asr4all, Moonshine y VoxNexus (builds int8 evaluados por los autores) junto a otros modelos con puntuaciones y tamanos publicados. No obstante, en la informacion disponible no se detallan los resultados numericos individuales de cada modelo alternativo ni sus especificaciones completas (licencia, contexto, parametros), por lo que no se puede construir una tabla comparativa rigurosa con cifras verificadas.

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| miskal-en | 22,0 M | 5,9 MB | no disponible | Apache 2.0 | Hugging Face + PyPI (`miskal`) |
| miskal-en-lm | 22,0 M + LM de 1,9 MB | 7,7 MB | no disponible | Apache 2.0 | Hugging Face + PyPI (`miskal`) |
| asr4all | no disponible | build int8 presentado en la grafica | no disponible | no disponible | no disponible |
| Moonshine | no disponible | build int8 presentado en la grafica | no disponible | no disponible | no disponible |
| VoxNexus | no disponible | build int8 presentado en la grafica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni documentado para otros idiomas, y sus puntuaciones en conjuntos multilingues o no nativos (Monsoon, 20,92 % de WER en URGENT-2024) muestran el nivel de degradacion en audio ruidoso.
- La decodificacion por defecto produce salida en minusculas, con numeros escritos en palabras y sin puntuacion ni mayusculas; cualquier formato editorial debe anadirse en una etapa posterior.
- El modelo esta optimizado para clips de hasta decenas de segundos; no se documenta el comportamiento en audios largos ni la gestion de segmentacion, lo que puede afectar a transcripciones de reuniones o podcasts extensos.
- Riesgo de alucinacion en grabaciones estruendosas o con mucho ruido, especialmente en dominios poco representados; los resultados de URGENT-2024 (20,41 % de WER con LM) indican degradaciones notables en condiciones no limpias.
- La variante con modelo de lenguaje usa un proceso de decodificacion distinto (PyTorch para las puntuaciones publicadas) y el resultado del motor Rust int8 no coincide exactamente con el del decodificador PyTorch en todos los casos (4,79 frente a los valores de la tabla en VoxPopuli); conviene validar el modo de ejecucion elegido antes de fijar metricas de produccion.
- Los pesos `.fry` se cargan solo con el runtime `lct`; no hay versiones GGUF ni safetensors, de modo que la portabilidad depende del repositorio github.com/freyavoiceai/miskal y de sus kernels int8/f32.
- La licensia Apache 2.0 permite uso comercial sin restricciones adicionales, pero no se documentan los datos de entrenamiento ni posibles sesgos derivados de ellos, por lo que no puede auditarse la composicion del dataset a partir de la informacion proporcionada.
- Los codigos LCT3 y TLM2 son propietarios de freyavoice y pueden cambiar entre versiones; los pesos son identicos a los de `miskal-en.lct2` de la v1, pero las herramientas de terceros deben leer la version de la cabecera del fichero.

## Enlaces

- Hugging Face: https://huggingface.co/freyavoice/miskal-en
- Página del producto: https://www.freyavoice.ai/miskal
- Repositorio del motor Rust: https://github.com/freyavoiceai/miskal
- Paquete Python en PyPI: https://pypi.org/project/miskal/
- Pesos de la version anterior (v1): https://huggingface.co/freyavoice/miskal-en/resolve/v1/miskal-en.lct2
- Grafica WER vs tamano del modelo: https://huggingface.co/freyavoice/miskal-en/resolve/main/assets/wer-vs-size.png
