# hide77777/StemStudio

## Resumen

StemStudio es un repositorio de modelos de separación de fuentes de audio (audio source separation) en formato ONNX, publicado por el usuario hide77777 como parte del proyecto StemStudio. No es un modelo entrenado desde cero por el autor, sino una colección de checkpoints preentrenados por terceros (Viperx, becruily, jarredou, ZFTurbo y Meta Research) que han sido convertidos de PyTorch a ONNX para facilitar su despliegue en aplicaciones de inferencia.

El repositorio agrupa modelos basados en dos arquitecturas principales: BS-RoFormer (variantes para separación de voz, guitarra, 6 stems y 4 stems sobre MUSDB18HQ) y Demucs v4 (htdemucs_ft_bass y htdemucs_6s). Su relevancia radica en que ofrece una vía lista para producción en formato ONNX, lo que permite ejecutar separación de stems en entornos sin PyTorch y con soporte amplio de runtimes (ONNX Runtime, DirectML, CoreML, etc.).

El tamaño del repositorio es de 2,6 GB, la licencia es MIT y no se proporcionan datos sobre parámetros, contexto ni idiomas, ya que no es un modelo de lenguaje sino un conjunto de modelos de procesamiento de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer y Demucs v4 (htdemucs) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se detallan precisiones) |
| Idiomas soportados | no disponible (procesamiento de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX |

Modelos incluidos en el repositorio:

| Archivo | Tarea | Autor original |
|---|---|---|
| bs_roformer_vocal_1297.onnx | Separación de voz | Viperx |
| mel_roformer_guitar.onnx | Separación de guitarra | becruily |
| bs_roformer_sw_6s.onnx | Separación en 6 stems | jarredou |
| bs_roformer_4s_musdb.onnx | Separación en 4 stems (MUSDB18HQ) | basado en BS-RoFormer |
| htdemucs_ft_bass.onnx | Separación de bajo | Meta Research (Demucs v4) |
| htdemucs_6s.onnx | Separación en 6 stems | Meta Research (Demucs v4) |

## Arquitectura y entrenamiento

Los modelos BS-RoFormer emplean una arquitectura transformer con atención rotatoria (rotary position embeddings) aplicada al dominio tiempo-frecuencia, originalmente diseñada para separación musical de alta calidad. Las variantes incluidas cubren separación de voz (vocal), guitarra, 6 stems y 4 stems sobre el dataset MUSDB18HQ. Los modelos Demucs v4 (htdemucs) son redes híbridas transformer-convolucionales que operan sobre la forma de onda y el espectrograma; las variantes incluidas son htdemucs_ft_bass (fine-tuned para bajo) y htdemucs_6s (6 stems).

No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento, ni si hubo etapas de RLHF o DPO, ya que estos modelos no son de lenguaje. La conversión a ONNX se realizó con la herramienta ZFTurbo/Music-Source-Separation-Training, y todos los créditos de entrenamiento y pesos pertenecen a sus autores originales (Viperx, becruily, jarredou, ZFTurbo y Meta Research).

## Capacidades

- Separación de fuentes de audio en stems: voz, guitarra, bajo, batería y otros, según el modelo seleccionado.
- Separación en 4 stems (MUSDB18HQ) mediante bs_roformer_4s_musdb.onnx.
- Separación en 6 stems mediante bs_roformer_sw_6s.onnx y htdemucs_6s.onnx.
- Separación especializada de voz (bs_roformer_vocal_1297.onnx) y de guitarra (mel_roformer_guitar.onnx).
- Separación especializada de bajo (htdemucs_ft_bass.onnx).
- Ejecución mediante ONNX Runtime en múltiples plataformas (CPU, GPU, DirectML, CoreML, etc.).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Producción musical y remezclas: separar una mezcla en stems (voz, batería, bajo, guitarra, etc.) para editar o remezclar cada pista por separado. Los modelos BS-RoFormer ofrecen alta calidad en separación de voz y guitarra.
- Karaoke y eliminación de voz: usar bs_roformer_vocal_1297.onnx para aislar la voz y generar pistas instrumentales.
- Aprendizaje y transcripción: aislar bajo o guitarra para facilitar la transcripción de partituras o el análisis armónico.
- Restauración y limpieza de audio: separar fuentes para eliminar ruido o aislar instrumentos en grabaciones antiguas.
- Aplicaciones móviles y de escritorio: al estar en ONNX, los modelos pueden integrarse en apps con ONNX Runtime sin dependencia de PyTorch, reduciendo el tamaño del despliegue.
- Procesamiento por lotes en servidores: ejecutar separación de stems en pipelines de audio con ONNX Runtime y aceleración por GPU.
- Investigación en MIR (Music Information Retrieval): usar los stems separados como entrada para tareas de análisis musical, detección de acordes o beat tracking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo concreto y de la precisión ONNX utilizada. El repositorio completo ocupa 2,6 GB, por lo que cada modelo individual es sustancialmente menor.
- GPU recomendadas: no disponible. Al ser modelos ONNX, pueden ejecutarse en GPU con ONNX Runtime (CUDA, DirectML, CoreML) o en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, pero no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integración en aplicaciones de escritorio o móviles mediante ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| StemStudio (este repo) | BS-RoFormer + Demucs v4 | Separación de stems (voz, guitarra, bajo, 4/6 stems) | MIT | ONNX | Hugging Face |
| Demucs v4 (Meta Research) | Híbrido transformer-convolucional | Separación de stems | MIT | PyTorch | GitHub / PyTorch Hub |
| BS-RoFormer (ZFTurbo) | Transformer con atención rotatoria | Separación de stems | MIT | PyTorch | GitHub |
| Spleeter (Deezer) | U-Net | Separación de stems (2/4/5) | MIT | TensorFlow | GitHub |

La ventaja de StemStudio frente a las alternativas es el formato ONNX, que facilita el despliegue sin PyTorch o TensorFlow. Las alternativas originales ofrecen los mismos pesos en PyTorch o TensorFlow y pueden tener mejor soporte de entrenamiento o fine-tuning.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento ni generación.
- No se dispone de información sobre sesgos, calidad por género musical ni rendimiento en condiciones de audio reales.
- Riesgo de artefactos en la separación: como cualquier modelo de source separation, puede introducir artefactos o bleeding entre stems, especialmente en mezclas complejas.
- Restricciones de licencia: la licencia del repositorio es MIT, pero los pesos originales pertenecen a sus autores (Viperx, becruily, jarredou, ZFTurbo, Meta Research); conviene verificar las licencias de cada modelo original antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se especifican precisiones (fp32, fp16, int8) de los archivos ONNX, lo que puede afectar al rendimiento y a la calidad.
- La fecha de creación (2026-12-15) es posterior a la fecha actual en algunos contextos; verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/hide77777/StemStudio
- Repositorio StemStudio: https://github.com/hide77777/StemStudio
- Herramienta de conversión: https://github.com/ZFTurbo/Music-Source-Separation-Training
