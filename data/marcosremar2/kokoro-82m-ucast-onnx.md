# marcosremar2/kokoro-82m-ucast-onnx

## Resumen

Kokoro 82M v1.0 UCAST ONNX es una conversión derivada del modelo de síntesis de voz (text-to-speech) Kokoro 82M v1.0 original de hexgrad, pasada primero a ONNX por la comunidad de onnx-community y reorganizada por el autor marcosremar2 para separar los pesos del grafo en un segundo fichero. El modelo resuelve la generación de audio hablado en inglés a partir de texto, con una arquitectura de 82 millones de parámetros pensada para inferencia ligera y despliegue en CPU oGPU de consumo.

La aportación específica de esta variante no es un nuevo entrenamiento, sino un cambio de empaquetado: el fichero `.onnx` contiene la topología de la red y un fichero `.onnx.data` adyacente contiene los pesos. Según el autor, ONNX Runtime mapea el segundo fichero en memoria en lugar de copiarlo, lo que reduce la memoria privada del proceso de 915 MB a 582 MB tras la síntesis (medido en Linux, 2 hilos, ONNX Runtime 1.22). Es relevante para desarrolladores que despliegan TTS en entornos con memoria limitada.

El idioma soportado declarado es únicamente inglés, la licencia es Apache 2.0 y el tamaño del repositorio es de 0,3 GB. El modelo tiene 0 descargas y 0 likes en el momento de la consulta y se publicó el 24 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (TTS) convertida a ONNX; arquitectura interna no detallada en la información disponible |
| Parámetros totales | 82 M (según el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en detalle; el modelo base aparece etiquetado como `quantized` en los tags de Hugging Face |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos separados en `.onnx.data` (carpeta `split/`) |
| Librería | ONNX (`library_name: onnx`) |
| Tarea (pipeline) | `text-to-speech` |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | `onnx-community/Kokoro-82M-v1.0-ONNX` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (número de capas, tipo de atención, vocoder o representación acústica empleada). Lo que sí se detalla es el proceso de conversión: `hexgrad/Kokoro-82M` fue convertido a ONNX por onnx-community y, posteriormente, marcosremar2 reorganizó ese ONNX para separar topología y pesos en dos ficheros dentro de `kokoro-82m/split/`. El script que realiza la separación es `scripts/split-weights.py` del repositorio https://github.com/marcosremar/ucast-engine.

No hay datos sobre volumen de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas de entrenamiento. La única métrica técnica publicada es el impacto en memoria del cambio de empaquetado: 915 MB a 582 MB de memoria privada tras la síntesis, medido en Linux con 2 hilos y ONNX Runtime 1.22, sin medición en Windows, macOS ni dispositivos móviles. Los voces, vocabulario e instrucciones de uso se remiten a las páginas del modelo base.

## Capacidades

- Síntesis de voz a partir de texto en inglés (pipeline `text-to-speech`).
- Inferencia mediante ONNX Runtime, con mapeo en memoria del fichero de pesos `.onnx.data`.
- Reducción de memoria privada del proceso respecto al ONNX equivalente de un solo fichero.
- Voces: el modelo delega en las voces del modelo base `hexgrad/Kokoro-82M` (no se listan voces concretas en la información disponible).
- Soporte de tool calling, agentes, razonamiento, visión, audio de entrada, matemáticas o código: no disponible / no aplica a un modelo TTS.

## Casos de uso

- Lectura de artículos y documentos en voz alta: el modelo convierte texto en inglés a audio sintetizado; su tamaño de 82 M permite ejecutarlo en portátiles sin GPU dedicada.
- Integración en aplicaciones de escritorio con memoria acotada: el empaquetado en dos ficheros reduce la memoria privada del proceso a 582 MB tras la síntesis, lo que encaja en entornos con presupuesto de RAM ajustado.
- Generación de audiolibros o boletines en inglés: ejecutable por lotes mediante ONNX Runtime, con el coste de un modelo de 82 M por frase.
- Asistentes de voz locales y sin conexión: al no depender de una API remota, se puede embarcar en dispositivos con CPU.
- Servicios de accesibilidad (lectura de notificaciones o correos): la inferencia ligera permite tiempos de respuesta bajos en CPU de dos hilos.
- Pruebas y prototipado de pipelines TTS: como variante de `onnx-community/Kokoro-82M-v1.0-ONNX`, sirve para comparar el consumo de memoria de ambos empaquetados antes de decidir el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento presente es el consumo de memoria privada tras la síntesis: 915 MB en el empaquetado de un solo fichero frente a 582 MB en este empaquetado dividido (Linux, 2 hilos, ONNX Runtime 1.22). No se han publicado medidas de latencia, throughput ni calidad de audio (MOS o similar).

## Requisitos de hardware

- VRAM: no disponible. El modelo está orientado a inferencia ONNX, que puede ejecutarse en CPU.
- Memoria del proceso: 582 MB de memoria privada tras la síntesis con el empaquetado `split/` (Linux, 2 hilos, ONNX Runtime 1.22); 915 MB con el empaquetado de un solo fichero.
- GPU recomendadas: no disponible. No se especifican requisitos ni aceleradores.
- GPU de consumo: no disponible; no se documenta compatibilidad con tarjetas concretas (RTX, A100, H100 u otras).
- Opciones de despliegue: ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput: no disponibles.
- Nota de uso: mantener `<nombre>.onnx` y `<nombre>.onnx.data` en la misma carpeta, ya que el primero referencia al segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Memoria del proceso | Idioma | Licencia |
|---|---|---|---|---|---|
| `marcosremar2/kokoro-82m-ucast-onnx` | 82 M | ONNX dividido (`.onnx` + `.onnx.data`) | 582 MB tras la síntesis | Inglés | Apache 2.0 |
| `onnx-community/Kokoro-82M-v1.0-ONNX` | 82 M | ONNX | 915 MB tras la síntesis | Inglés | Apache 2.0 (según el original) |
| `hexgrad/Kokoro-82M` | 82 M | Pesos originales (formato no detallado) | No disponible | Inglés | Apache 2.0 |

Los tres comparten red y parámetros; la diferencia entre los dos primeros es únicamente el empaquetado de los pesos y el consumo de memoria asociado. Otros modelos comparables de TTS de tamaño similar: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; no se declara soporte de castellano ni de otros idiomas.
- No es un modelo de generación de texto: no admite razonamiento, código, tool calling ni agentes.
- Memoria: la mejora de 582 MB solo se ha medido en Linux con 2 hilos y ONNX Runtime 1.22; no hay datos en Windows, macOS ni móviles.
- Variables: cualquier despliegue debe conservar juntos `<nombre>.onnx` y `<nombre>.onnx.data`; si se separan, la carga falla.
- Licencia: Apache 2.0, permisiva para uso comercial, con obligaciones de atribución; los autores, licencias y cambios se documentan en `split-NOTICE.md` y `LICENSE-apache-2.0.txt` dentro del repositorio.
- Popularidad: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria observable.
- Calidad del audio, sesgos vocales y riesgo de artefactos: no hay información publicada en la model card proporcionada.
- Cuantización: los tags indican que el modelo base está cuantizado, pero no se detalla el esquema (int8, fp16, etc.), lo que impide evaluar el impacto en la calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marcosremar2/kokoro-82m-ucast-onnx
- Modelo base en ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio del motor y script de separación de pesos: https://github.com/marcosremar/ucast-engine
