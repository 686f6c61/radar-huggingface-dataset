# Lucasgitguy-co/LvW-MusicTag

## Resumen

LvW-MusicTag es un modelo de clasificación de audio especializado en etiquetado musical, desarrollado por Lucasgitguy-co. Se trata de una CNN pequeña (2,26 M de parámetros, 9,25 MB en ONNX FP32) que, a partir de cuatro fragmentos de 10,24 segundos de un espectrograma logarítmico de frecuencia a 16 kHz, predice tempo (BPM), tonalidad (key), estado de ánimo y temática (mood/theme) y género. Está destilado a partir del modelo base laion/clap2-large-audioxl-s1B.

El modelo está diseñado para aplicaciones musicales que necesitan inferencia local: reproductores de terminal, catálogos de discos o editores de vídeo que requieren ajuste al beat. Su relevancia radica en su tamaño reducido (por debajo de 10 MB) y en la disponibilidad de múltiples formatos de despliegue (ONNX, OpenVINO, MLX, GGUF, safetensors y un binario para un port en Go), lo que permite ejecutarlo en navegador, en Apple Silicon o en dispositivos con recursos muy limitados.

El autor declara explícitamente que el modelo no superó su propia puerta de calidad en dos de las tres tareas evaluadas (key y mood), por lo que debe considerarse un modelo experimental con rendimiento desigual según la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) con ramas de salida para tempo, key, mood, genre y embedding |
| Parametros totales | 2,26 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: 4 fragmentos de 10,24 s de espectrograma a 16 kHz, tensor `spec` [n, 1, 160, 256]) |
| Tipos de cuantizacion | FP32, FP16, INT8 estatico (calibrado con fragmentos de entrenamiento) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (FP32, FP16, INT8), OpenVINO IR, MLX safetensors, GGUF (solo como contenedor de pesos), PyTorch safetensors, binario FP16 con batch norm plegado |

## Arquitectura y entrenamiento

LvW-MusicTag es una CNN que procesa cuatro fragmentos de 10,24 segundos de un espectrograma logarítmico de frecuencia a 16 kHz y promedia las salidas. Produce cinco cabeceras: `tempo` [n, 256] (rango de BPM de 30 a 285), `key` [n, 24], `mood` [n, 56], `genre` [n, 16] y `embedding` [n, 960]. El modelo está destilado del modelo base laion/clap2-large-audioxl-s1B, cuyos embeddings se emplearon como profesor para las etiquetas de mood.

El entrenamiento se realizó con 7.282 canciones de la Free Music Archive con licencia CC BY o CC0 (aproximadamente 499 horas), excluyendo pistas con licencias SA, ND o NC. El conjunto se dividió en 6.512 pistas de entrenamiento y 630 de validación. El entrenamiento se ejecutó en un M4 MacBook Air con 30.000 pasos, batch 64 y aproximadamente 1,5 horas en GPU, tras varias horas de cálculo de embeddings del profesor CLAP2. La versión 2 (22 de diciembre de 2026) solo modifica la rama de key: se reetiquetaron las canciones de entrenamiento promediando 16 fragmentos y cinco transposiciones, y se retuvo la mitad de mayor confianza; la rama de key se reentrenó durante 10.000 pasos (unos 6 minutos más el reetiquetado). Tempo, mood, genre y el embedding son idénticos bit a bit a la versión 1 en el archivo ONNX FP32.

## Capacidades

- Predicción de tempo (BPM) en el rango de 30 a 285 BPM, con salida de 256 clases y decodificación por argmax sobre la media de los cuatro fragmentos.
- Detección de tonalidad (key) con 24 clases de salida.
- Etiquetado de estado de ánimo y temática (mood/theme) con 56 etiquetas; las puntuaciones son z-scores frente a las canciones de entrenamiento (por encima de aproximadamente 1 indica una etiqueta clara).
- Clasificación de género con 16 clases.
- Generación de un embedding de 960 dimensiones por pista, útil para búsqueda por similitud o recuperación musical.
- Inferencia local en múltiples entornos: Python (onnxruntime), navegador (onnxruntime-web), Apple Silicon (MLX), OpenVINO y un port en Go.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de texto o visión.

## Casos de uso

- Reproductores de música locales: el modelo puede analizar una pista en unos 90 ms en Node (onnxruntime-web, 1 hilo) y mostrar BPM, tonalidad y etiquetas de mood en la interfaz sin depender de servicios en la nube, gracias a su tamaño de 9,25 MB.
- Edición de vídeo con ajuste al beat: la salida de tempo (256 clases entre 30 y 285 BPM) permite alinear cortes y transiciones al ritmo de la pista; la precisión declarada (Acc1 de 0,691 dentro del 4 %) es adecuada para un ajuste aproximado que el editor puede refinar manualmente.
- Catalogación y organización de bibliotecas musicales: las etiquetas de mood/theme y género permiten clasificar automáticamente colecciones grandes; el embedding de 960 dimensiones habilita búsqueda por similitud entre pistas.
- Aplicaciones web en el navegador: con onnxruntime-web y la verificación de hash SHA-256 incluida en el código de ejemplo, se puede analizar audio directamente en el cliente sin subir archivos a un servidor.
- Herramientas de DJ y mezcla armónica: la detección de tonalidad (MIREX de 0,686) sirve como primera aproximación para sugerir mezclas compatibles, aunque el autor advierte que no alcanza la puerta de 0,70 fijada.
- Ports a lenguajes de sistemas: el binario FP16 con batch norm plegado (`lvw-musictag.bin`) está pensado para un port en Go, lo que facilita integrar el etiquetado musical en herramientas de línea de comandos o servidores ligeros.
- Análisis de audio en Apple Silicon: la versión MLX permite ejecutar el modelo de forma nativa en Macs, aprovechando la GPU del chip M4 empleado en el entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Conjunto de datos | Metrica | Resultado | Puerta | Estado |
|---|---|---|---|---|---|
| Tempo | GiantSteps tempo v2 (664 pistas, test) | Acc1, dentro del 4 % | 0,691 | 0,463 (librosa `beat_track` 0,363 + 0,10) | superada |
| Key | GiantSteps key (604 pistas, test) | MIREX score | 0,686 | 0,70 | no superada |
| Mood and theme | MTG-Jamendo mood/theme split 0 (4.231 pistas, test) | Macro ROC-AUC sobre 56 etiquetas | 0,706 | 0,75 | no superada |
| Tamano del modelo | - | MB | 9,25 | 10 | superada |
| Una cancion de 3 minutos en navegador | - | ms | ~90 ms en Node (onnxruntime-web, 1 hilo); no medido en navegador | 1 s | no medido |

Datos adicionales aportados por el autor: el Acc2 de tempo (permitiendo errores de octava) es de 0,875 en la versión 2; con las anotaciones originales de la versión 1, el Acc1 es de 0,618 y el Acc2 de 0,810. En mood, las mejores etiquetas son heavy (0,91), children (0,88) y fun (0,87); holiday, movie y melodic quedan por debajo de 0,5. En el conjunto de desarrollo de key (GiantSteps MTG key, 1.159 pistas), la puntuación pasó de 0,620 a 0,656 con la versión 2, con un intervalo de confianza del 95 % para la mejora de +0,019 a +0,054.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 9,25 MB en ONNX FP32, por lo que cabe holgadamente en cualquier GPU consumer y en CPU; no se dispone de cifras específicas de VRAM.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en la GPU de un Apple M4 MacBook Air y la inferencia se ha probado en Node con onnxruntime-web (1 hilo).
- Cabe en GPU consumer: sí, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web (navegador), OpenVINO IR (con `INFERENCE_PRECISION_HINT=f32` en Apple Silicon, ya que el cálculo FP16 por defecto desborda y produce puntuaciones de mood incorrectas), MLX para Apple Silicon, GGUF como contenedor de pesos cargado con `mlx_musictag.load_gguf` (llama.cpp no tiene grafo para esta CNN), PyTorch (`model.py`) y un binario FP16 para el port en Go.
- Latencia y throughput estimados: aproximadamente 90 ms por canción de 3 minutos en Node con onnxruntime-web a 1 hilo (no medido en navegador); no hay más datos de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-MusicTag | 2,26 M | 4 fragmentos de 10,24 s (espectrograma 16 kHz) | Tempo Acc1 0,691; key MIREX 0,686; mood ROC-AUC 0,706 | apache-2.0 | Hugging Face, múltiples formatos |
| laion/clap2-large-audioxl-s1B (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| librosa `beat_track` (referencia del autor) | no aplica (algoritmo) | señal de audio | Tempo Acc1 0,363 | no disponible | librería Python |

No se dispone de datos comparativos de otros modelos de etiquetado musical en la información proporcionada.

## Limitaciones y advertencias

- El autor declara que el modelo no superó su puerta de calidad en key (0,686 frente a 0,70) ni en mood (0,706 frente a 0,75); debe tratarse como un modelo experimental con rendimiento desigual según la tarea.
- Los fallos provienen en gran medida de los profesores: el profesor de mood CLAP2-large obtuvo aproximadamente 0,75 en validación, por lo que el estudiante difícilmente puede superar ese techo con estos datos.
- En mood, las etiquetas holiday, movie y melodic obtienen puntuaciones por debajo de 0,5; las puntuaciones son z-scores y requieren interpretación relativa (por encima de ~1 indica etiqueta clara).
- El entrenamiento usó solo canciones de la Free Music Archive con licencia CC BY o CC0, lo que puede introducir sesgos hacia el estilo y la distribución de ese corpus.
- Los resultados de benchmarks son declarados por el autor y no están verificados.
- En OpenVINO sobre Apple Silicon es obligatorio compilar con `INFERENCE_PRECISION_HINT=f32`; el cálculo FP16 por defecto desborda y produce puntuaciones de mood incorrectas.
- El archivo GGUF es solo un contenedor de pesos: llama.cpp no tiene grafo para esta CNN y debe cargarse con `mlx_musictag.load_gguf`.
- La latencia en navegador no se ha medido (solo en Node).
- La licencia apache-2.0 permite uso comercial, pero el modelo base laion/clap2-large-audioxl-s1B tiene condiciones propias que deben revisarse.
- No se dispone de información sobre idiomas ni sobre sesgos específicos más allá de la composición del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-MusicTag
- Repositorio GitHub del proyecto: https://github.com/Gitguy268/lvw-musictag
- Modelo base: https://huggingface.co/laion/clap2-large-audioxl-s1B
