# mangoD123/naze-voice

## Resumen

naze-voice es un empaquetado optimizado para navegador del modelo de síntesis de voz Kokoro-82M, concretamente de la voz `af_heart`. Lo desarrolla el usuario mangoD123 a partir de la conversión ONNX con marcas de tiempo publicada por onnx-community, que a su vez deriva del modelo original de hexgrad. No se trata de un modelo nuevo: es un artefacto de distribución que reformatea los pesos para reducir la descarga inicial de 326 MB a unos 80 MB y reconstruirlos en el dispositivo.

El problema que aborda es el coste de transferencia en aplicaciones TTS que se ejecutan íntegramente en el cliente (WebGPU/ONNX Runtime Web). Cada peso se almacena con una precisión variable de 7 a 16 bits según la parte del modelo, se comprime con gzip y se fragmenta en trozos de 4 MB que el navegador descarga y reensambla en memoria antes de la inferencia. Según el autor, la diferencia de calidad respecto al original medida en 13 frases en navegador es de aproximadamente 1 dB de media.

La relevancia es acotada: es un recurso de despliegue para quien quiera servir Kokoro en web sin renunciar a la precisión completa en tiempo de ejecución. El modelo subyacente es un TTS ligero de 82 millones de parámetros, solo en inglés, con licencia Apache 2.0. El repositorio es de 0,1 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS neuronal; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | Empaquetado de precision mixta de 7 a 16 bits por peso, con compresion gzip; reconstruccion a precision completa ONNX (326 MB) en el dispositivo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Fragmentos binarios comprimidos con manifiesto `pack.json` (SHA-256 por pieza); modelo reconstruido en formato ONNX |
| Voz incluida | `af_heart` (unica voz empaquetada) |
| Tamano de descarga | Aproximadamente 80 MB en fragmentos de 4 MB |
| Tamano reconstruido | 326 MB (ONNX de precision completa) |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M, un sistema de texto a voz de 82 millones de parametros. La model card de naze-voice no describe la arquitectura interna de Kokoro ni los datos de entrenamiento originales; solo indica que el artefacto deriva de la conversion ONNX con marcas de tiempo de onnx-community, que a su vez procede de hexgrad/Kokoro-82M. No se ha realizado ningun reentrenamiento ni ajuste fino: el autor lo declara explicitamente.

La innovacion tecnica esta en el empaquetado, no en el modelo. Cada tensor se codifica con una precision variable entre 7 y 16 bits segun la sensibilidad de esa parte de la red, se comprime con gzip y se divide en piezas de 4 MB. El manifiesto `pack.json` describe cada pieza con su hash SHA-256 y el esquema de decodificacion de cada tramo: `r` para bytes en crudo, `h` para flotantes de 16 bits almacenados en dos flujos (bytes bajos y luego altos) y `q` para enteros con una escala por fila. El cliente descarga las piezas, verifica integridad y reconstruye el ONNX de precision completa antes de ejecutar la inferencia, de modo que el coste de red baja pero el de computo y memoria en el dispositivo no.

## Capacidades

- Sintesis de voz a partir de texto en ingles con la voz `af_heart`.
- Generacion de marcas de tiempo por token o fragmento, heredadas de la conversion ONNX timestamped de origen.
- Ejecucion en navegador mediante ONNX Runtime Web y WebGPU, sin backend remoto.
- Descarga progresiva por fragmentos de 4 MB con verificacion de integridad mediante SHA-256.
- Reconstruccion en el dispositivo a precision completa, sin perdida permanente de pesos.
- No soporta tool calling, razonamiento multi-paso, vision, audio de entrada ni generacion de texto: es exclusivamente un modelo TTS.
- No es multilingue: solo ingles.

## Casos de uso

- Lectura por voz de articulos en una web o PWA: el modelo se descarga en fragmentos de 4 MB a medida que el usuario lo necesita y sintetiza el texto en el cliente, sin enviar contenido a un servidor.
- Accesibilidad en navegador: conversion de texto a voz para lectores de pantalla o asistencia a personas con discapacidad visual, con la ventaja de que la inferencia ocurre en el dispositivo y no requiere infraestructura de servidor.
- Narracion en aplicaciones educativas offline-first: al reconstruirse el ONNX completo en memoria, la sintesis posterior no depende de la red una vez descargado el paquete.
- Subtitulado y sincronizacion: las marcas de tiempo del modelo de origen permiten alinear el audio generado con texto resaltado o con subtitulos en reproductores web.
- Prototipado de interfaces de voz: integracion rapida en demos de WebGPU sin montar un servicio TTS, util para validar experiencia de usuario antes de invertir en infraestructura.
- Generacion de audio bajo demanda en entornos con ancho de banda limitado: la reduccion de 326 MB a 80 MB hace viable la descarga inicial en conexiones moviles, siempre que el dispositivo tenga memoria suficiente para el modelo reconstruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad aportado por el autor es una diferencia media de aproximadamente 1 dB respecto al audio original, medida sobre 13 frases en navegador; no se especifica la metrica exacta ni el procedimiento de medida.

## Requisitos de hardware

- VRAM o memoria del dispositivo: el modelo reconstruido ocupa 326 MB en precision completa, por lo que se necesita al menos esa cantidad de memoria disponible en el navegador o en el dispositivo, mas el espacio de trabajo del runtime.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador; en servidor, el ONNX puede ejecutarse en CPU o en GPU compatibles con ONNX Runtime.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 82 millones de parametros; el cuello de botella es la memoria del navegador y el soporte WebGPU, no la VRAM.
- Opciones de despliegue: ONNX Runtime Web con WebGPU en navegador; el ONNX de origen puede servirse tambien con ONNX Runtime en servidor, y el modelo Kokoro base tiene conversiones a otros runtimes, aunque la model card solo documenta la ruta ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| naze-voice (este) | 82 M | Ingles | Fragmentos comprimidos + ONNX reconstruido | Apache 2.0 | Empaquetado para navegador de Kokoro-82M |
| hexgrad/Kokoro-82M | 82 M | Ingles | Pesos originales (PyTorch) | Apache 2.0 | Modelo TTS base |
| onnx-community/Kokoro-82M-v1.0-ONNX-timestamped | 82 M | Ingles | ONNX con marcas de tiempo | Apache 2.0 | Conversion ONNX del base |

Las tres entradas son el mismo modelo en distintos formatos; la comparativa relevante es de empaquetado y ruta de despliegue, no de calidad o capacidades. No se dispone de datos de benchmarks para comparar rendimiento entre ellas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Una unica voz (`af_heart`); no se pueden seleccionar otras voces sin cambiar de artefacto.
- La decodificacion a 7-16 bits introduce una diferencia medible respecto al original (aproximadamente 1 dB de media en la muestra del autor), que puede ser audible en algunos pasajes.
- El modelo reconstruido ocupa 326 MB en memoria del dispositivo; en navegadores moviles o equipos con poca RAM puede provocar fallos o recargas de pestana.
- Requiere soporte WebGPU para un rendimiento aceptable; la caida a CPU en el navegador puede degradar la latencia de forma significativa (no se aportan cifras).
- Riesgo de alucinacion acustica y errores de pronunciacion propios de un TTS: numeros, siglas y nombres propios pueden sintetizarse de forma incorrecta.
- El repositorio no registra descargas ni validacion de la comunidad; conviene verificar el SHA-256 de las piezas antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar la atribucion a hexgrad y onnx-community segun los terminos del modelo base.
- No hay garantia de mantenimiento: el artefacto se publico y actualizo en la misma fecha, sin historial posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangoD123/naze-voice
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Conversion ONNX con marcas de tiempo: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX-timestamped
