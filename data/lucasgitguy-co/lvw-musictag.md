# Lucasgitguy-co/LvW-MusicTag

## Resumen

LvW-MusicTag es un modelo de clasificación de audio de tipo CNN, desarrollado por el usuario de Hugging Face Lucasgitguy-co (repositorio de código en GitHub bajo Gitguy268), que analiza una canción y devuelve su tempo (BPM), tonalidad, etiquetas de estado de ánimo/tema y género musical. Con 2,26 millones de parámetros y un artefacto ONNX de 9,25 MB, está diseñado para ejecutarse localmente en aplicaciones de música: reproductores de terminal, catalogación de colecciones de discos o herramientas de edición de vídeo con ajuste de ritmo.

El modelo parte de `laion/clap2-large-audioxl-s1B` como profesor de destilación para las etiquetas de estado de ánimo y tema, y emplea profesores DSP para tempo y tonalidad, además de 12.000 clips sintéticos con clave y tempo exactos. Procesa cuatro recortes de 10,24 segundos de un espectrograma logarítmico de 16 kHz y promedia las predicciones. Es relevante por su enfoque de destilación hacia un modelo muy pequeño y desplegable en navegador, aunque el propio autor documenta que no superó su puerta de calidad en tonalidad y estado de ánimo.

La ficha se basa en la model card publicada; no se dispone de información adicional fuera de ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sobre espectrograma logarítmico de 16 kHz (entrada `spec` de forma [n, 1, 160, 256]) |
| Parametros totales | 2,26 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio); procesa 4 recortes de 10,24 s por canción |
| Tipos de cuantizacion | FP32, FP16, INT8 estático (calibrado con recortes de entrenamiento), OpenVINO IR con pesos FP16 comprimidos |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, OpenVINO IR, MLX safetensors, GGUF (solo como contenedor de pesos), PyTorch safetensors, binario FP16 con batch norm plegado |

## Arquitectura y entrenamiento

El modelo es una red convolucional pequeña (2,26 millones de parámetros) que toma cuatro recortes de 10,24 segundos de un espectrograma de frecuencia logarítmica a 16 kHz, extrae características y produce cinco salidas: `tempo` (256 clases, BPM de 30 a 285), `key` (24 clases), `mood` (56 etiquetas), `genre` (16 etiquetas) y un `embedding` de 960 dimensiones. Las predicciones de los cuatro recortes se promedian.

El entrenamiento se realizó con 7.282 canciones de Free Music Archive con licencia CC BY o CC0 (unas 499 horas), divididas por artista en 6.512 de entrenamiento y 630 de validación. Las etiquetas de tempo y tonalidad provienen de profesores DSP aplicados solo a canciones donde sus propias comprobaciones coinciden, más 12.000 clips sintéticos con clave y tempo exactos. Las etiquetas de estado de ánimo/tema se destilaron a partir de los embeddings de audio de CLAP2-large (Apache-2.0), usando una matriz fija de embeddings de texto de CLAP2 para las 56 etiquetas. El género proviene de las etiquetas de FMA (16 géneros principales). El entrenamiento se ejecutó en un MacBook Air M4 con 30.000 pasos, lote de 64, unas 1,5 horas en GPU tras varias horas de cálculo de embeddings del profesor CLAP2.

## Capacidades

- Predicción de tempo (BPM) en el rango de 30 a 285.
- Detección de tonalidad (24 clases).
- Clasificación de estado de ánimo y tema en 56 etiquetas (scores en z-score frente a las canciones de entrenamiento; por encima de ~1 indica etiqueta clara).
- Clasificación de género en 16 categorías.
- Generación de un embedding de audio de 960 dimensiones reutilizable para otras tareas.
- Inferencia local en Python (ONNX Runtime), navegador (onnxruntime-web), Apple silicon (MLX) y OpenVINO.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de audio, no de texto).

## Casos de uso

- Reproductor de música local: el modelo analiza cada canción al cargarla y muestra BPM, tonalidad y etiquetas de estado de ánimo en la interfaz, con inferencia de unos 90 ms por canción de 3 minutos en Node (onnxruntime-web, 1 hilo).
- Catalogación de colecciones de discos: etiquetado automático de género y estado de ánimo para organizar bibliotecas musicales, aprovechando las 56 etiquetas de estado de ánimo y las 16 de género.
- Ajuste de ritmo en edición de vídeo: el tempo predicho permite alinear cortes y transiciones con el pulso de la música; el autor lo menciona explícitamente como caso de uso ("beat snap").
- Aplicaciones web sin servidor: el modelo ONNX de 9,25 MB y la integración con onnxruntime-web permiten analizar audio directamente en el navegador, con verificación de hash SHA-256 del archivo de modelo.
- Preprocesado para sistemas de recomendación musical: el embedding de 960 dimensiones sirve como característica de audio para indexar o agrupar canciones por similitud.
- Herramientas de DJ asistido: la predicción de tonalidad puede orientar la mezcla armónica, aunque el propio autor advierte que la precisión es de aproximadamente el 65 % en música electrónica de baile y debe verificarse antes de confiar en ella.
- Clasificación de audio en dispositivos con recursos limitados: al ser un CNN de 2,26 millones de parámetros, puede desplegarse en móviles o equipos sin GPU mediante OpenVINO o ONNX INT8.

## Benchmarks y rendimiento

| Comprobación | Resultado | Puerta | Estado |
|---|---|---|---|
| Tempo, GiantSteps v2, Acc1 (dentro del 4 %) | 0,691 (n=664) | 0,463 (librosa `beat_track` 0,363 + 0,10) | superada |
| Tonalidad, GiantSteps key, puntuación MIREX | 0,651 (n=604) | 0,70 | no superada |
| Estado de ánimo/tema, MTG-Jamendo split-0 test, macro ROC-AUC sobre 56 etiquetas | 0,706 (n=4.231) | 0,75 | no superada |
| Tamaño del modelo | 9,25 MB | 10 MB | superada |
| Una canción de 3 minutos en navegador | unos 90 ms en Node (onnxruntime-web, 1 hilo); no medido en navegador | 1 s | no medido |

Datos adicionales: Tempo Acc2 (con errores de octava permitidos) es 0,875 en v2; con las anotaciones originales v1, Acc1 es 0,618 y Acc2 0,810. En las puntuaciones por etiqueta de estado de ánimo, las mejores son heavy (0,91), children (0,88) y fun (0,87); holiday, movie y melodic están por debajo de 0,5. El autor atribuye los fallos de tonalidad y estado de ánimo a los profesores: el profesor DSP de tonalidad obtuvo unos 0,57 en validación y el profesor CLAP2-large de estado de ánimo unos 0,75.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño (2,26 M de parámetros, 9,25 MB en FP32), el requisito es mínimo y cabe en cualquier dispositivo.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en un MacBook Air M4. La inferencia está pensada para CPU, navegador y Apple silicon (MLX).
- Cabe en GPU de consumo: sí, con margen amplio; el modelo es de 9,25 MB en FP32 y menor en FP16/INT8.
- Opciones de despliegue: ONNX Runtime (Python y onnxruntime-web 1.31.1 en navegador), OpenVINO IR, MLX en Apple silicon, y GGUF solo como contenedor de pesos (llama.cpp no tiene grafo para esta CNN; se carga con `mlx_musictag.load_gguf`).
- Latencia y throughput estimados: unos 90 ms por canción de 3 minutos en Node con onnxruntime-web y 1 hilo; no medido en navegador.
- Nota de despliegue: en Apple silicon, OpenVINO debe compilarse con `INFERENCE_PRECISION_HINT=f32`, porque la aritmética FP16 por defecto desborda y produce puntuaciones de estado de ánimo incorrectas.

## Comparativa con modelos similares

No se dispone de una comparativa con modelos similares en la información proporcionada. La model card solo menciona `librosa beat_track` como referencia de tempo (0,363 frente a 0,691 del modelo) y `laion/clap2-large-audioxl-s1B` como modelo base y profesor de destilación, pero no ofrece una comparativa de parámetros, contexto, rendimiento y licencia con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor declara que el modelo no superó su puerta de calidad: falla en tonalidad (0,651 frente a 0,70) y en estado de ánimo/tema (0,706 frente a 0,75).
- La tonalidad es correcta (ponderación MIREX) aproximadamente el 65 % de las veces en música electrónica de baile; debe comprobarse antes de usarla para mezcla de DJ.
- Las etiquetas de estado de ánimo son aproximadas; algunas están cerca del azar (holiday, movie, melodic por debajo de 0,5).
- El tempo es el punto fuerte, pero siguen produciéndose errores de mitad y doble tempo (Acc1 0,69 frente a Acc2 0,88).
- Los conjuntos de prueba son música electrónica de baile (GiantSteps) y canciones de Jamendo; otros géneros pueden obtener resultados distintos.
- El split de validación de MTG-Jamendo se usó para elegir los subtítulos por etiqueta, por lo que no es limpio para este modelo; no se usó audio ni etiquetas de MTG-Jamendo en el entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la asignación de etiquetas de estado de ánimo o tonalidad incorrectas.
- Licencia: código y pesos Apache-2.0. Las canciones de entrenamiento son CC BY o CC0 y sus artistas están acreditados en `CREDITS.csv`. MTG-Jamendo (CC BY-NC-SA 4.0, solo investigación) y GiantSteps se usaron solo para evaluación y elección de subtítulos y no se redistribuyen.
- En Apple silicon con OpenVINO, la configuración FP16 por defecto produce puntuaciones de estado de ánimo incorrectas; hay que forzar FP32.
- El GGUF no es ejecutable directamente en llama.cpp; solo sirve como contenedor de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-MusicTag
- Repositorio de código: https://github.com/Gitguy268/lvw-musictag
- Modelo base y profesor: https://huggingface.co/laion/clap2-large-audioxl-s1B
- FMA (dataset de entrenamiento): Defferrard, Benzi, Vandergheynst y Bresson, "FMA: A Dataset for Music Analysis", ISMIR 2017 (no se proporciona URL en la información disponible)
