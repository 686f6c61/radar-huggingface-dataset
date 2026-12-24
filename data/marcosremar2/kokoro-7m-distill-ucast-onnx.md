# marcosremar2/kokoro-7m-distill-ucast-onnx

## Resumen

`marcosremar2/kokoro-7m-distill-ucast-onnx` es una variante derivada del modelo de síntesis de voz Kokoro 7M Distill, publicada por el usuario marcosremar2 en formato ONNX. No se trata de un entrenamiento nuevo, sino de una reorganización del grafo de `vlapky/Kokoro-7M-Distill-ONNX` (conversión de `oddadmix/Kokoro-7M-Distill`) en la que los pesos se separan en un fichero `.onnx.data` adicional. El objetivo es reducir la memoria privada del proceso en tiempo de inferencia mediante el mapeo en memoria de ONNX Runtime.

El modelo está pensado para texto a voz en inglés, con una huella de 7 millones de parámetros y licencia Apache 2.0. Su relevancia radica en la optimización de recursos: el autor reporta una reducción de 148 a 113 MB de memoria privada tras la síntesis en Linux con 2 hilos y ONNX Runtime 1.22, lo que lo hace interesante para despliegues en entornos con memoria restringida.

La ficha se elabora a partir de la información disponible en Hugging Face; el repositorio figura con 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0.0 GB, por lo que los artefactos concretos deben verificarse en el espacio del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (texto a voz) en formato ONNX; arquitectura interna no detallada en la model card |
| Parámetros totales | 7 M (según el nombre del modelo; no se detalla desglose en la model card) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No se especifican tipos concretos; el modelo base aparece etiquetado como `quantized` en Hugging Face |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data` en la carpeta `split/`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de Kokoro 7M Distill (número de capas, tipo de bloques, mecanismo de atención o vocoder). Lo que sí se documenta es el proceso de conversión y empaquetado: `oddadmix/Kokoro-7M-Distill` fue convertido a ONNX por `vlapky`, y marcosremar2 ha reempaquetado el grafo separando los pesos en un fichero `.onnx.data` mediante el script `scripts/split-weights.py` del repositorio `marcomar/ucast-engine`. La red y los pesos son los mismos que en el modelo base; solo cambia su ubicación en disco.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del corpus ni sobre técnicas de ajuste como RLHF o DPO. El único dato de ingeniería destacable es el beneficio de memoria: ONNX Runtime mapea el segundo fichero en memoria en lugar de copiarlo, lo que reduce la memoria privada del proceso de 148 a 113 MB tras la síntesis (medición realizada en Linux, 2 hilos, ONNX Runtime 1.22; no se ha medido en Windows, macOS ni dispositivos móviles).

## Capacidades

- Síntesis de voz a partir de texto en inglés (pipeline `text-to-speech`).
- Inferencia mediante ONNX Runtime con pesos mapeados en memoria.
- Conversión de la red a ONNX procedente del modelo base Kokoro 7M Distill.
- Voces y vocabulario definidos en las páginas de los modelos upstream (`oddadmix/Kokoro-7M-Distill` y `vlapky/Kokoro-7M-Distill-ONNX`).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni multimodalidad.

## Casos de uso

- Lectura de contenidos en memoria limitada: el modelo puede integrarse en aplicaciones que narrarán textos en inglés con un consumo de memoria privada reducido (113 MB medidos en Linux), adecuado para entornos con RAM ajustada.
- Generación de avisos por voz en servicios embebidos: al ser un modelo de 7 M de parámetros en ONNX, se puede desplegar en servidores pequeños o contenedores sin GPU dedicada, siempre que el rendimiento sea suficiente.
- Prototipos de accesibilidad: lectura en voz alta de interfaces o documentos en inglés dentro de aplicaciones de escritorio o web que integren ONNX Runtime.
- Síntesis de voz por lotes en pipelines de contenido: generación de audio para artículos o notas en inglés donde el coste de memoria importa más que la calidad de voz.
- Integración en aplicaciones de escritorio multiplataforma: la separación de pesos en `.onnx.data` simplifica el empaquetado de la aplicación (manteniendo ambos ficheros en la misma carpeta) y reduce el uso de memoria privada.
- Evaluación y benchmarking de variantes ONNX: útil para desarrolladores que comparen el consumo de memoria entre un único fichero `.onnx` y la versión con `.onnx.data`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es de memoria privada del proceso: 148 a 113 MB tras la síntesis en Linux con 2 hilos y ONNX Runtime 1.22.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con 7 M de parámetros y pesos en ONNX cuantizado, el modelo está en el rango de decenas de MB y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo no requiere GPU según la información disponible.
- GPU de consumo: previsiblemente cabe en cualquier GPU de consumo, aunque no hay datos oficiales de VRAM.
- Opciones de despliegue: ONNX Runtime (requisito principal); otros motores como vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles; las mediciones se limitan al consumo de memoria (2 hilos, Linux, ONNX Runtime 1.22).
- Nota de despliegue: `<nombre>.onnx` y `<nombre>.onnx.data` deben permanecer en la misma carpeta porque el primero referencia al segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `marcosremar2/kokoro-7m-distill-ucast-onnx` (esta ficha) | 7 M | No disponible | ONNX en dos ficheros (`.onnx` + `.onnx.data`) | Apache 2.0 | Hugging Face |
| `vlapky/Kokoro-7M-Distill-ONNX` | 7 M | No disponible | ONNX | Apache 2.0 (heredada del original) | Hugging Face |
| `oddadmix/Kokoro-7M-Distill` | 7 M | No disponible | No especificado | Apache 2.0 (heredada) | Hugging Face |

La diferencia entre esta variante y `vlapky/Kokoro-7M-Distill-ONNX` es exclusivamente el empaquetado de pesos: el modelo base guarda la red y sus pesos en un único fichero, mientras que esta versión los separa en dos para reducir la memoria privada del proceso en ONNX Runtime.

## Limitaciones y advertencias

- Solo soporta inglés; no hay indicios de capacidades multilingües.
- No se documentan sesgos, riesgos de alucinación ni calidad subjetiva de las voces generadas.
- Las mediciones de memoria solo se han realizado en Linux con 2 hilos y ONNX Runtime 1.22; no hay datos en Windows, macOS ni dispositivos móviles.
- El repositorio registra 0 descargas y 0 likes, y un tamaño de 0.0 GB en el momento de la consulta: conviene verificar que los archivos de pesos estén efectivamente presentes antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE-apache-2.0.txt` y `split-NOTICE.md` del repositorio para conocer atribuciones y cambios.
- La información de voces, vocabulario e instrucciones reside en las páginas de los modelos upstream, no en esta ficha.
- No hay benchmarks de calidad de síntesis publicados para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/marcosremar2/kokoro-7m-distill-ucast-onnx
- Modelo base ONNX: https://huggingface.co/vlapky/Kokoro-7M-Distill-ONNX
- Modelo original: https://huggingface.co/oddadmix/Kokoro-7M-Distill
- Repositorio con el script de separación de pesos: https://github.com/marcosremar/ucast-engine
- Licencia: Apache 2.0 (ver `LICENSE-apache-2.0.txt` y `split-NOTICE.md` en el repositorio del modelo)
