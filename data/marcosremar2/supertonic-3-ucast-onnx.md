# marcosremar2/supertonic-3-ucast-onnx

## Resumen
`marcosremar2/supertonic-3-ucast-onnx` es una derivacion no oficial de Supertonic 3, el sistema de sintesis de voz (TTS) de Supertone Inc., publicado por el usuario `marcosremar2` para su uso con el motor ucast-engine. No es un modelo nuevo: es una modificacion de artefactos del modelo original `Supertone/supertonic-3`, en la que el estimador vectorial (`vector_estimator.onnx`) ha sido cuantizado a pesos de 8 bits y las cuatro redes del sistema se han reorganizado en carpetas `split/` con pesos en archivos `.onnx.data` separados.

La relevancia es practica: segun la model card, la cuantizacion reduce el espacio en disco de la voz de 401 MB a 211 MB, aproximadamente la mitad de tiempo de ejecucion en CPU y una perdida pequena de naturalidad medida por puntuacion automatica (sin pruebas de escucha). Ademas, la particion de pesos permite que ONNX Runtime mapee en memoria el archivo `.onnx.data` en lugar de copiarlo, bajando la memoria privada del proceso de 619 MB a 105 MB en la variante original y de 417 MB a 148 MB en la int8 (medido en Linux, 2 hilos, ONNX Runtime 1.22).

El repositorio ocupa 0.5 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y se distribuye bajo la licencia BigScience Open RAIL-M (OpenRAIL-M). Es un artefacto de inferencia, no un modelo con parametros o contexto documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema TTS de cuatro redes ONNX: codificador de texto, predictor de duracion, estimador vectorial (con pesos int8) y vocoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (solo el estimador vectorial; el resto de redes en su precision original) |
| Idiomas soportados | no disponible |
| Licencia | BigScience Open RAIL-M (18 de agosto de 2022) |
| Formato de pesos | ONNX, con archivos de pesos externos `.onnx.data` en `split/` |

## Arquitectura y entrenamiento
El modelo base es Supertonic 3 de Supertone Inc., un sistema TTS que la model card descompone en cuatro redes: codificador de texto, predictor de duracion, estimador vectorial y vocoder. En esta derivacion solo se modifica `vector_estimator.onnx`, que se sustituye por una version con pesos de 8 bits obtenida con el script `quantize_estimator.py`; todos los demas archivos (codificador de texto, predictor de duracion, vocoder y voces) provienen sin cambios del repositorio original.

La segunda modificacion estructural es la particion de pesos: `supertonic-3/split/` contiene las cuatro redes originales y `supertonic-3-int8/split/` las mismas con el estimador int8, cada una acompanada de un archivo `.onnx.data` con sus pesos. Las redes y los pesos son identicos, solo cambia su ubicacion para que ONNX Runtime pueda mapearlos en memoria en vez de copiarlos. El script que genera esta particion es `scripts/split-weights.py` del repositorio https://github.com/marcosremar/ucast-engine. No se documentan datos de entrenamiento, numero de tokens ni proceso de ajuste, porque se trata de una cuantizacion posterior sobre pesos ya entrenados.

## Capacidades
- Sintesis de voz a partir de texto (pipeline `text-to-speech`), usando las redes de codificador de texto, predictor de duracion, estimador vectorial y vocoder del modelo original.
- Inferencia en CPU con ONNX Runtime; la model card reporta aproximadamente la mitad de tiempo de ejecucion frente a la variante original en procesador.
- Uso con menor huella de memoria privada gracias a los pesos externos `.onnx.data` mapeados en memoria.
- Empleo de las voces incluidas en el repositorio original (archivos de voces copiados sin cambios).
- Soporte de tool calling, agentes, razonamiento, codigo, matematicas, vision o audio: no disponible (es un modelo TTS).
- Capacidades multilingues: no disponible.

## Casos de uso
- Sintesis de voz integrada en aplicaciones de escritorio: el sistema completo ocupa 211 MB con el estimador int8 y reduce la memoria privada del proceso a 148 MB, lo que permite embarcar TTS en clientes ligeros sin GPU.
- Lectura de texto en sistemas de accesibilidad: la inferencia en CPU con ONNX Runtime y la mitad de tiempo de ejecucion en procesador lo hacen viable para narradores de pantalla sin aceleracion hardware.
- Generacion de avisos y locuciones en kioscos o terminales: el formato ONNX es portable entre sistemas y el mapeo de pesos reduce el pico de memoria, adecuado para dispositivos con RAM limitada.
- Preproduccion de audio en pipelines offline: permite sintetizar lotes de texto en servidores sin GPU usando ONNX Runtime con dos hilos, segun las mediciones de la model card en Linux.
- Prototipado de voces conversacionales con el motor ucast-engine: el repositorio esta pensado explicitamente para `ucast-engine`, que consume los archivos `split/` con sus `.onnx.data` apareados.
- Evaluacion comparativa de cuantizacion int8 en TTS: sirve como referencia para medir el compromiso entre tamano (401 MB a 211 MB), latencia en CPU y naturalidad, aunque la model card advierte que no se realizo prueba de escucha.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las mediciones de tamano y memoria citadas (voz de 401 MB a 211 MB; memoria privada de 619 a 105 MB en la variante original y de 417 a 148 MB en la int8, en Linux, 2 hilos, ONNX Runtime 1.22), junto con la afirmacion de aproximadamente la mitad de tiempo de ejecucion en procesador y una perdida pequena de naturalidad segun puntuacion automatica.

## Requisitos de hardware
- VRAM: no disponible; el sistema esta orientado a ejecucion en CPU mediante ONNX Runtime.
- GPU recomendadas: no disponible.
- GPU consumer: no disponible; la model card describe mediciones en procesador, no en GPU.
- Opciones de despliegue: ONNX Runtime (version 1.22 en las mediciones reportadas) con los archivos `split/` y sus `.onnx.data` en la misma carpeta. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican o no estan documentadas para este artefacto).
- Memoria privada del proceso: 105 MB (variante original `split/`) y 148 MB (variante int8 `split/`) tras la sintesis, medido en Linux con 2 hilos y ONNX Runtime 1.22; no medido en Windows, macOS ni telefonos.
- Latencia y throughput: aproximadamente la mitad de tiempo en procesador frente al modelo original; sin cifras absolutas disponibles.

## Comparativa con modelos similares

| Modelo | Tamano en disco de la voz | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|
| `marcosremar2/supertonic-3-ucast-onnx` (int8 + split) | 211 MB | int8 en el estimador vectorial | OpenRAIL-M | Hugging Face (0 descargas, 0 likes) |
| `Supertone/supertonic-3` (base) | 401 MB | original | OpenRAIL-M | Hugging Face (repositorio oficial de Supertone) |

No se dispone de datos de terceros comparables (misma tarea y formato ONNX) en la informacion proporcionada.

## Limitaciones y advertencias
- No son archivos oficiales de Supertone: los avisos y nombres de autor figuran en `split-NOTICE.md`, no en la documentacion del modelo original.
- Las restricciones por uso (parrafo 5 y Anexo A) de la licencia BigScience Open RAIL-M aplican a estos archivos y a cualquier derivado, y deben heredarse a quien los reciba.
- La cuantizacion int8 comporta una perdida pequena de naturalidad, medida solo con puntuacion automatica; no se realizo ninguna prueba de escucha.
- Las mediciones de memoria y velocidad provienen de un unico entorno (Linux, 2 hilos, ONNX Runtime 1.22) y no se han verificado en Windows, macOS ni dispositivos moviles.
- Es obligatorio mantener `<nombre>.onnx` y `<nombre>.onnx.data` en la misma carpeta; el primero referencia el segundo.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni requisitos de contexto; el artefacto no es un modelo de lenguaje generativo, sino un sistema TTS.
- Descargas y likes registrados en el momento de la consulta: 0 y 0, sin evidencia de uso en produccion por terceros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/marcosremar2/supertonic-3-ucast-onnx
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Version concreta del modelo base citada: https://huggingface.co/Supertone/supertonic-3/tree/3cadd1ee6394adea1bd021217a0e650ede09a323
- Repositorio del motor: https://github.com/marcosremar/ucast-engine
