# Luhveres/MossFormer2-SR-48K-mlx-fast

## Resumen

MossFormer2-SR-48K-mlx-fast es una conversión a float16 y una reimplementación en MLX del modelo de superresolución de voz MossFormer2_SR_48K de Alibaba (ClearerVoice-Studio), publicada por el usuario Luhveres. Su función es la extensión de ancho de banda: toma voz limitada en frecuencia (por ejemplo, audio telefónico o grabaciones de baja calidad) y reconstruye las frecuencias altas ausentes para entregar una salida a 48 kHz.

El interés de esta versión concreta no está en los pesos, sino en la implementación: reescribe la inferencia para Apple Silicon con kernels de Metal propios y una formulación en el dominio de la frecuencia de las convoluciones del generador. Según las mediciones del autor en un MacBook Air M4 de 16 GB, alcanza 6,3 veces tiempo real frente a 2,0 del código PyTorch original sobre MPS, con un pico de memoria de proceso de 3,3 GB.

El repositorio ocupa 0,2 GB e incluye los pesos en un único fichero safetensors, el script de inferencia y el de conversión desde los checkpoints originales. La licencia es Apache-2.0 y el modelo está pensado para voz limpia, no para audio ruidoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MossFormer2 para superresolucion de voz: generador convolucional con convoluciones dilatadas (kernels 3, 7 y 11) y red de mascaras con atencion; inferencia reescrita en MLX con FFT por bloques en Metal |
| Parametros totales | no disponible (el fichero de pesos en float16 ocupa 220 MB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; procesa segmentos de audio (16 segundos por defecto, con solapes de 2 segundos) de longitud arbitraria |
| Tipos de cuantizacion | float16 (generador en float16; red de mascaras almacenada en float16 y ejecutada en float32) |
| Idiomas soportados | no disponible (la model card menciona pruebas con podcasts en turco e ingles; no se declara una lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model_fp16.safetensors`), compatible con la libreria mlx |

| Parametro adicional | Valor |
|---|---|
| Frecuencia de salida | 48 kHz |
| Entrada | audio mono float32 a 48 kHz (array de NumPy o WAV) |
| Pipeline | audio-to-audio |
| Libreria | mlx |
| Tamano del repo | 0,2 GB |
| Modelo base | alibabasglab/MossFormer2_SR_48K |

## Arquitectura y entrenamiento

La arquitectura subyacente es MossFormer2, el modelo de procesamiento de voz de Alibaba publicado a traves de ClearerVoice-Studio. En esta tarea concreta actua como generador de extension de banda: un bloque de convoluciones dilatadas con kernels de 3, 7 y 11 seguido de una red de mascaras con atencion que guia la reconstruccion spectral. No se dispone de datos sobre la composicion del dataset de entrenamiento, el numero de tokens o muestras, ni sobre el uso de RLHF o DPO; esta informacion no figura en la documentacion disponible.

La contribucion tecnica de esta version es de inferencia, no de entrenamiento. Las convoluciones del generador se calculan en el dominio de la frecuencia mediante FFT por bloques en un kernel de Metal propio seguido de un producto matricial por lotes, lo que reduce el numero de operaciones respecto a la convolucion directa. Las convoluciones transpuestas se implementan como una capa lineal mas solapamiento y suma, y las convoluciones depthwise tienen su propio kernel Metal. El generador opera en float16, mientras que la red de mascaras, aunque se almacena en float16, se ejecuta en float32 porque su mecanismo de atencion desborda el rango de float16. En la conversion se elimina la normalizacion de pesos del modelo original.

## Capacidades

- Superresolucion de voz: reconstruccion de frecuencias altas ausentes y salida a 48 kHz desde audio de entrada a 48 kHz.
- Extension de ancho de banda para voz con banda limitada (telefonia, grabaciones de baja tasa, audio comprimido de forma agresiva).
- Procesado de audio de duracion arbitraria mediante segmentacion con solape (16 segundos con 2 segundos de solape en las pruebas reportadas).
- Inferencia acelerada en Apple Silicon mediante kernels Metal y calculo en el dominio de la frecuencia.
- Interfaz programatica minima: una clase `SuperResolution` que carga el safetensors y aplica el modelo a un array de NumPy.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni vision; el pipeline declarado es audio-to-audio.
- No se declara soporte multilingue explicito ni deteccion de idioma.

## Casos de uso

- Restauracion de archivos de telefonia: grabaciones de call centers o buzones de voz con banda limitada se pasan por el modelo para reconstruir las frecuencias altas antes de archivarlas o analizarlas, ya que el modelo esta disenado especificamente para extension de banda sobre voz.
- Mejora de podcasts y entrevistas antiguas: el autor reporta el procesado de un podcast de 27:43 en 5:54 (4,7 veces tiempo real de media), lo que muestra que el modelo es viable para piezas de casi media hora en un portatil.
- Preprocesado para reconocimiento de voz: la voz reconstruida a 48 kHz puede alimentar sistemas ASR entrenados con audio de banda ancha, siempre que se aplique primero una etapa de reduccion de ruido.
- Produccion audiovisual en local: editores que trabajan en Mac pueden aplicar la mejora en la propia maquina sin depender de servicios en la nube, con un pico de memoria de 3,3 GB.
- Prototipado e investigacion en Apple Silicon: el repositorio incluye el script de conversion y un unico fichero de inferencia, lo que facilita comparar variantes del modelo o integrarlo en experimentos de restauracion de audio.
- Integracion en pipelines de audio en Python: la API `SuperResolution("model_fp16.safetensors")` devuelve un array de NumPy, por lo que se puede encadenar con `soundfile` y `scipy` en scripts de procesado por lotes.
- Limpieza previa a transcripcion en entornos con hardware Apple: al requerir solo MLX, NumPy, SciPy y SoundFile, se puede desplegar en un flujo de trabajo local sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, PESQ, STOI, MMLU u otros) en la informacion disponible. Los unicos datos cuantitativos son de velocidad y memoria, medidos por el autor en un MacBook Air M4 de 16 GB con segmentos de 4 segundos, media de 5 ejecuciones tras un calentamiento y el mismo audio para las tres implementaciones:

| Implementacion | Velocidad | Memoria pico del proceso |
|---|---|---|
| Codigo PyTorch original sobre MPS | 2,0x tiempo real | 2,7 GB |
| Port MLX anterior en fp32 (starkdmi, a 1 de enero de 2027) | 1,9x | 3,9 GB |
| Este repositorio | 6,3x | 3,3 GB |

En una grabacion larga (podcast de 27:43), el procesado completo tardo 5:54, es decir, 4,7 veces tiempo real de media incluyendo los solapes de 2 segundos entre segmentos de 16 segundos. La velocidad comenzo en 5,5x y se estabilizo cerca de 4x al calentarse el MacBook Air sin ventilador; la memoria se mantuvo plana con un maximo de 3,4 GB. El autor indica que solo se ha probado en un M4 y que otros chips daran cifras distintas.

Respecto a la fidelidad frente al modelo original, la relacion senal-diferencia frente a la salida de PyTorch es de 52 a 65 dB en dos podcasts (turco e ingles). En una prueba de escucha comparativa realizada por una sola persona, ambas salidas no se pudieron distinguir.

## Requisitos de hardware

- VRAM o memoria unificada: el proceso completo alcanza un pico de 3,3 GB en segmentos cortos y 3,4 GB en grabaciones largas, segun las mediciones del autor en un MacBook Air M4 de 16 GB.
- GPU recomendadas: Apple Silicon con soporte de Metal y MLX (la unica plataforma validada es el chip M4); no se han publicado mediciones en otras GPUs.
- Compatibilidad con GPU de consumo: el modelo esta orientado a Apple Silicon y cabe holgadamente en un Mac con 16 GB de memoria unificada. No hay datos de ejecucion en RTX 4090, A100, H100 ni en GPUs NVIDIA, ya que la implementacion es especifica de MLX y Metal.
- Opciones de despliegue: MLX con el script incluido (`mossformer2_sr_mlx.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF en el repositorio.
- Latencia y throughput: 6,3 veces tiempo real en segmentos de 4 segundos y 4,7 veces tiempo real de media en un podcast de 27:43 en un MacBook Air M4; el rendimiento cae de 5,5x a cerca de 4x a medida que el equipo se calienta.
- Dependencias: `mlx`, `numpy`, `scipy` y `soundfile`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MossFormer2-SR-48K-mlx-fast (este) | no disponible (220 MB en fp16) | segmentos de 16 s con solape de 2 s; salida a 48 kHz | 6,3x tiempo real en M4; 52-65 dB de relacion senal-diferencia frente a PyTorch | Apache 2.0 | Hugging Face, libreria mlx |
| alibabasglab/MossFormer2_SR_48K (original) | no disponible | misma tarea | 2,0x tiempo real sobre MPS en M4, 2,7 GB de pico | no disponible en la informacion proporcionada | Hugging Face |
| starkdmi/MossFormer2_SR_48K_MLX (port fp32) | no disponible | misma tarea | 1,9x tiempo real, 3,9 GB de pico | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de otros modelos de superresolucion de voz comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado para voz limpia: la model card advierte de que hay que eliminar el ruido antes de aplicar el modelo, por ejemplo con MossFormer2_SE_48K. No es un denoiser.
- La entrada debe ser audio mono float32 a 48 kHz; no se documenta manejo de estereo ni de otras frecuencias de muestreo.
- Solo se ha probado en un chip M4; el rendimiento en otros chips Apple Silicon es desconocido, y la implementacion no es portable a GPUs NVIDIA o AMD sin reescribir los kernels.
- La aceleracion procede del codigo y no de los pesos: segun el autor, los pesos por si solos no seran mas rapidos en otra implementacion.
- Los pesos se convirtieron a float16 eliminando la normalizacion de pesos, y la red de mascaras se ejecuta en float32 por desbordamiento de la atencion en float16; no se documenta el impacto de estos cambios en la calidad mas alla de la relacion senal-diferencia citada.
- La validacion de calidad se limita a dos podcasts (turco e ingles) y a una prueba de escucha subjetiva de una sola persona; no hay evaluacion objetiva con metricas estandar como PESQ o STOI.
- No se declara una lista de idiomas soportados.
- Riesgo de artefactos y alucinacion espectral en audio muy degradado o con fuentes no vocales, dado que el modelo reconstruye contenido de alta frecuencia que no esta en la entrada.
- Licencia Apache 2.0, permisiva para uso comercial; el modelo y el entrenamiento originales son de Alibaba Group a traves de ClearerVoice-Studio.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y se publico el 1 de enero de 2027, por lo que no existe historial de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Luhveres/MossFormer2-SR-48K-mlx-fast
- Modelo base: https://huggingface.co/alibabasglab/MossFormer2_SR_48K
- Port MLX anterior: https://huggingface.co/starkdmi/MossFormer2_SR_48K_MLX
- ClearerVoice-Studio (codigo y entrenamiento): https://github.com/modelscope/ClearerVoice-Studio
- Sitio del autor: https://luhveres.com
