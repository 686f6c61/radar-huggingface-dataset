# arnabxd/rmvpe-onnx

## Resumen
RMVPE ONNX es una conversión a formato ONNX del modelo RMVPE (Robust Model for Vocal Pitch Estimation), originalmente publicado en el artículo "RMVPE: A Robust Model for Vocal Pitch Estimation in Polyphonic Music" y reutilizado por el proyecto RVC (Retrieval-based Voice Conversion WebUI). El modelo estima la altura (pitch) de una voz cantada directamente sobre la mezcla completa de una canción, sin necesidad de separar antes la pista vocal, lo que simplifica notablemente los pipelines de análisis musical y conversión de voz. Esta versión concreta, publicada por el usuario arnabxd, no reentrena los pesos: toma el fichero `rmvpe.pt` del proyecto RVC y lo cuantiza a int8 en un único fichero ONNX de unos 99 MB, dentro de un repositorio de 0.1 GB. La licencia es MIT y la entrada esperada es un espectrograma log-mel float32 de forma `[1, 128, T]`, con salida de saliencia de pitch `[1, T, 360]` sobre 360 bins de 20 cents por fotograma. Es relevante porque permite desplegar la estimación de pitch polifónico en entornos de inferencia ligeros (CPU, ONNX Runtime, Web) con una degradación mínima frente a los pesos float32 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMVPE (estimador de pitch vocal basado en red neuronal profunda); detalles internos de capas no disponibles |
| Parametros totales | no disponible (pesos originales `rmvpe.pt`; ONNX int8 de 99 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio por fotogramas; T debe ser múltiplo de 32) |
| Tipos de cuantizacion | int8 (ONNX); los pesos float32 originales existen en el proyecto RVC |
| Idiomas soportados | no disponible (el modelo opera sobre audio, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`rmvpe_int8.onnx`); original `rmvpe.pt` en PyTorch |

## Arquitectura y entrenamiento
RMVPE es un estimador de pitch vocal diseñado para música polifónica, según el artículo "RMVPE: A Robust Model for Vocal Pitch Estimation in Polyphonic Music" (repositorio Dream-High/RMVPE, licencia Apache-2.0). El modelo recibe un espectrograma log-mel de 128 bandas (audio mono a 16 kHz, FFT 1024, hop 160 = 10 ms, bandas de 30 a 8000 Hz) y produce, por fotograma, una distribución de saliencia sobre 360 bins de 20 cents. Los pesos utilizados en esta conversión son los de `rmvpe.pt` del proyecto RVC, sin reentrenamiento. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicaron técnicas de ajuste fino con retroalimentación humana.

La única modificación de esta publicación es la conversión a ONNX y la cuantización a int8 de los pesos, que reduce el tamaño a 99 MB. La model card reporta que, comparado con los pesos float32 originales sobre nueve canciones comerciales, el modelo int8 coincide en el semitono estimado entre el 99,3 % y el 99,8 % de los fotogramas con voz. El SHA-256 del fichero es `d28f980eb6bcf1a236e1b33c585bd5102c28f87a15461c336b740fa1ad3685bb`.

## Capacidades
- Estimación de pitch vocal sobre mezclas completas sin separación previa de voz.
- Salida de saliencia de pitch en 360 bins de 20 cents por fotograma, procesable como contorno de pitch.
- Detección de tramos sin voz mediante el umbral de saliencia máxima por fotograma (0,03 por defecto en RVC; 0,4 recomendado sobre mezclas completas para excluir instrumentos).
- Inferencia en formato ONNX, ejecutable con ONNX Runtime en CPU o GPU.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo de audio especializado.
- El cálculo del espectrograma log-mel no forma parte del modelo y debe replicarse como en el código de RVC.

## Casos de uso
- Transcripción a partitura y seguimiento de tono en herramientas de karaoke: el modelo produce el contorno de pitch por fotogramas de 10 ms directamente sobre la mezcla, lo que permite alinear la melodía vocal con letras y partituras sin un paso previo de separación de fuentes.
- Conversión de voz (voice conversion) y afinado automático: los proyectos tipo RVC necesitan el pitch de la voz fuente; este ONNX int8 sustituye al fichero PyTorch original con un impacto casi nulo en la precisión (99,3-99,8 % de coincidencia en semitono) y un artefacto de 99 MB más fácil de distribuir.
- Análisis musical automatizado en plataformas de streaming: el modelo permite extraer la melodía vocal en lote sobre catálogos completos, con umbrales de saliencia ajustables (0,4) para filtrar instrumentos en grabaciones polifónicas.
- Herramientas web o de escritorio sin GPU: al ser un ONNX int8 ejecutable con ONNX Runtime en CPU, se puede integrar en editores de audio o aplicaciones de navegador que no pueden cargar checkpoints de PyTorch de mayor tamaño.
- Investigación en MIR (Music Information Retrieval): la salida de saliencia de 360 bins por fotograma es directamente reutilizable para evaluar algoritmos de extracción de melodía y comparar frente a los pesos float32.
- Prototipado de sistemas de corrección vocal en producción: el formato ONNX facilita su empaquetado en contenedores y pipelines de inferencia con ONNX Runtime, con un footprint de 0,1 GB de repositorio.
- Seguimiento de afinación en tiempo real en aplicaciones de entrenamiento vocal: la ventana de 10 ms por fotograma y la cuantización int8 reducen los requisitos de cómputo en máquinas domésticas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es de audio y no de texto.

| Metrica | Valor |
|---|---|
| Coincidencia de semitono frente a float32 (9 canciones comerciales) | 99,3 % - 99,8 % de fotogramas con voz |
| Tamano del fichero ONNX int8 | 99 MB |
| Forma de entrada | `[1, 128, T]` float32 (T múltiplo de 32) |
| Forma de salida | `[1, T, 360]` float32 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 99 MB de pesos int8 y un grafo ONNX de pitch por fotogramas, el consumo de memoria es bajo y depende sobre todo de la longitud T de la secuencia de entrada.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT); no se especifica un modelo concreto en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer por el tamaño de pesos, aunque no hay cifras publicadas de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración en proyectos como RVC; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye comparativas con otros estimadores de pitch (por ejemplo, CREPE, pYIN o SWIPE) ni con los pesos float32 de RMVPE más allá del dato de coincidencia en semitono.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMVPE ONNX int8 (este) | no disponible (99 MB int8) | no aplica | 99,3-99,8 % coincidencia de semitono vs float32 (9 canciones) | MIT | Hugging Face `arnabxd/rmvpe-onnx` |
| RMVPE original (`rmvpe.pt`, RVC) | no disponible | no aplica | referencia float32 | MIT | Repositorio RVC |
| RMVPE (Dream-High) | no disponible | no aplica | no disponible | Apache-2.0 | GitHub Dream-High/RMVPE |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento; cualquier uso fuera de la estimación de pitch vocal no está contemplado.
- La cuantización int8 introduce una discrepancia del 0,2 % al 0,7 % de fotogramas con voz respecto a float32 en las nueve canciones evaluadas; no hay datos sobre otros repertorios ni sobre casos de voz hablada o instrumentos.
- El espectrograma log-mel no está incluido en el fichero ONNX: un error en la implementación (frecuencia de muestreo, FFT 1024, hop 160, 128 bandas de 30 a 8000 Hz, logaritmo de la magnitud) degrada directamente el resultado.
- El umbral de saliencia debe ajustarse al caso de uso: 0,03 (por defecto en RVC) asume voz aislada; 0,4 es la recomendación sobre mezclas completas para excluir instrumentos.
- Los pesos proceden de `rmvpe.pt` del proyecto RVC sin reentrenamiento; la precisión de detección de voz en contextos polifónicos no se ha medido de forma independiente en esta publicación.
- Repositorio recién creado (25 de diciembre de 2026), con 0 descargas y 0 likes: no hay validación comunitaria ni mantenimiento demostrado.
- No se especifican sesgos, idiomas ni restricciones geográficas; la licencia MIT permite uso comercial, pero la licencia Apache-2.0 del modelo original Dream-High/RMVPE conviene revisarla si se redistribuye.

## Enlaces
- Hugging Face: https://huggingface.co/arnabxd/rmvpe-onnx
- Repositorio RMVPE original: https://github.com/Dream-High/RMVPE
- Proyecto RVC (origen de `rmvpe.pt`): https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Artículo: "RMVPE: A Robust Model for Vocal Pitch Estimation in Polyphonic Music" (referencia citada en la model card; sin URL directa en la información disponible)
