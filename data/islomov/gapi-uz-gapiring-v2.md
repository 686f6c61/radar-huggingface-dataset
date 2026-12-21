# islomov/gapi-uz-gapiring-v2

## Resumen

Gapiring v2 es un sistema de síntesis de voz (text-to-speech) para uzbeko desarrollado por el usuario islomov, construido sobre el modelo base `kyutai/pocket-tts` de Kyutai. Se distribuye en dos tamanos: Gapiring Edge v2 (110M parametros, 117 MB) pensado para CPU y navegador web sin GPU ni servidor, y Gapiring Large v2 (336M parametros) orientado a servidor o escritorio. El modelo genera audio a 24 kHz mono en streaming y soporta dos voces (`f1` femenina y `m1` masculina).

La relevancia de esta version radica en sus capacidades de control expresivo: permite seleccionar un rol (`narrator`, `operator`, `assistant`, `assistant_formal`, `emotional`), un modo de habla (`manner`), un ritmo (`pace="slow"` o `pace="fast"`) y un interruptor de vacilaciones (`hesitant=True`) que reproduce las pausas del habla natural. Ademas, lee palabras en ingles, marcas y siglas incrustadas en texto uzbeko tal como se escriben, sin diccionario externo.

El proyecto incluye librerias oficiales para Python (`pip install gapiring`), JavaScript (navegador y Node via WebAssembly), Android (Maven) e iOS (Swift package), lo que facilita el despliegue en entornos de produccion y dispositivos moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de kyutai/pocket-tts) |
| Parametros totales | 110M (Edge) / 336M (Large) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (soporta textos de cualquier longitud) |
| Tipos de cuantizacion | ONNX, `_int8` (sufijo de bundle) |
| Idiomas soportados | uzbeko (`uz`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible; el modelo deriva de `kyutai/pocket-tts` y se distribuye en formato ONNX para inferencia sin PyTorch. El repositorio incluye un runtime propio (`runtime/pocket_onnx.py`) que requiere `numpy`, `onnxruntime`, `tokenizers` y `soundfile`.

El sistema incorpora un normalizador de texto que convierte numeros, fechas y cantidades monetarias a su forma hablada, y lee palabras en ingles, marcas y abreviaturas tal como estan escritas. No se han publicado detalles sobre el conjunto de datos de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz en uzbeko con dos voces: `f1` (femenina) y `m1` (masculina).
- Control de rol: `narrator`, `operator`, `assistant`, `assistant_formal` y `emotional`.
- Control de modo de habla (`manner`) por nombre, con modos como `warm`, `calm`, `book`, `article`, `news`, `tale` y `serious`.
- Generacion en streaming: devuelve fragmentos de audio float32 a 24 kHz mono conforme se generan.
- Narrador con cuatro generos: `book`, `article`, `news` y `tale`, apto para textos de cualquier longitud.
- Lectura de palabras en ingles, marcas y siglas dentro de texto uzbeko segun su grafia ordinaria.
- Control de ritmo mediante `pace="slow"` o `pace="fast"`.
- Interruptor de vacilaciones (`hesitant=True`) para reproducir pausas del habla espontanea.
- Modo emocional y sonidos incrustados en el texto (heredados de v1).
- Normalizacion automatica de numeros, fechas y dinero.
- Compatibilidad hacia atras con el codigo de v1 sin errores.

## Casos de uso

- Asistentes de voz en atencion al cliente: el modelo puede generar respuestas habladas en uzbeko con rol `assistant` y modo `warm`, integrado en un pipeline de reconocimiento de voz para conversaciones multi-turno.
- Lectura de articulos y noticias en aplicaciones moviles: con rol `narrator` y modo `news` o `article`, el modelo lee textos de cualquier longitud en Android o iOS sin conexion de red.
- Audiolibros y narracion de capitulos: el modo `book` con voz `m1` o `f1` permite convertir capitulos completos en audio en streaming.
- Operadores telefonicos virtuales: el rol `operator` con modo `calm` y `pace="slow"` es adecuado para menus de atencion telefonica automatizada.
- Accesibilidad web: la version Edge (110M, 117 MB) puede ejecutarse enteramente en el navegador mediante WebAssembly, ofreciendo lectura de contenido en voz alta sin servidor.
- Sistemas embebidos y dispositivos sin GPU: la variante Edge corre en CPU convencional, y existe una variante Nano (31 MB, una voz) en repositorio separado para placas de un solo ordenador.
- Integracion en aplicaciones Android e iOS: las librerias incluyen el modelo en el paquete (aproximadamente 100 MB en Android, 150 MB en iOS), funcionando sin red desde Android 7.0 e iOS 15.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para Edge, que funciona en CPU; Large (336M) puede ejecutarse en CPU o GPU, aunque no se especifican requisitos de VRAM.
- GPU recomendadas: no disponible; el modelo esta disenado para inferencia en CPU con ONNX Runtime.
- Cabe en GPU de consumo: si, aunque no se detallan modelos concretos; el diseno prioriza CPU.
- Opciones de despliegue: ONNX Runtime (Python), WebAssembly (navegador y Node), Android (Maven), iOS (Swift package) y el runtime incluido `runtime/pocket_onnx.py`.
- Latencia y throughput: no disponibles; Edge es descrito como mas rapido que Large, y ambos soportan streaming de audio a 24 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gapiring v2 Edge | 110M | uzbeko | ONNX | CC-BY-4.0 | Hugging Face, pip, npm, Android, iOS |
| Gapiring v2 Large | 336M | uzbeko | ONNX | CC-BY-4.0 | Hugging Face, pip, npm, Android, iOS |
| Gapiring Nano v1 | no disponible (31 MB) | uzbeko | no disponible | no disponible | Hugging Face (repositorio separado) |
| Gapiring v1 | no disponible | uzbeko | no disponible | no disponible | Hugging Face (`islomov/gapi-uz-gapiring-v1`) |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta uzbeko; no se declaran otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento objetivo frente a otros sistemas TTS no esta cuantificado.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero exige citar al autor y mantener el aviso de licencia.
- Al derivar de `kyutai/pocket-tts`, las limitaciones del modelo base (sesgos, calidad en dominios no cubiertos) no se detallan en la informacion disponible.
- El modelo esta orientado a sintesis de voz; no realiza otras tareas (traduccion, reconocimiento, etc.).
- En produccion conviene validar la pronunciacion de nombres propios y terminos tecnicos, ya que la lectura de palabras en ingles se hace por grafia y no por diccionario.
- La version Edge sacrifica calidad frente a Large; para narracion de larga duracion se recomienda Large.
- Los datos de latencia y throughput no estan publicados, por lo que deben medirse en el entorno de despliegue concreto.

## Enlaces

- Hugging Face: https://huggingface.co/islomov/gapi-uz-gapiring-v2
- Demo Space (Edge en navegador): `islomov/gapi-uz-gapiring-v2`
- Repositorio v1: https://huggingface.co/islomov/gapi-uz-gapiring-v1
- Repositorio Nano: https://huggingface.co/islomov/gapi-uz-gapiring-nano-v1
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Paquete iOS (Swift): https://github.com/Islomov49/gapiring-ios
- Maven Android: https://huggingface.co/islomov/gapi-uz-gapiring-v2/resolve/main/android/maven
