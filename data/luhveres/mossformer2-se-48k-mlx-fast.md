# Luhveres/MossFormer2-SE-48K-mlx-fast

## Resumen

MossFormer2-SE-48K-mlx-fast es una conversión cuantizada a float16 del modelo de mejora de voz (eliminación de ruido) alibabasglab/MossFormer2_SE_48K, acompañada de una implementación de inferencia reescrita específicamente para MLX, el framework de Apple para ejecutar modelos en silicio de Apple. El modelo original procede de Alibaba Group (proyecto ClearerVoice-Studio) y opera a 48 kHz sobre audio-to-audio, tomando una señal de voz ruidosa y devolviendo una versión limpia.

El problema que resuelve es la supresión de ruido en audio de voz con calidad de 48 kHz, ejecutable localmente en portátiles con chips M-series de Apple sin dependencias de PyTorch ni torchaudio en tiempo de ejecución. La relevancia ahora es el rendimiento: según la model card, en un MacBook Air M4 con 16 GB procesa clips de 30 s a 44 veces tiempo real con 0,7 GB de pico de memoria, frente a 9x y 1,2 GB del código PyTorch original sobre MPS.

El repositorio pesa 0,1 GB e incluye los pesos en safetensors float16 (111 MB), un único fichero Python de inferencia y un script de conversión. No se dispone de datos sobre arquitectura interna, número de parámetros ni longitud de contexto, ya que son modelos de audio-to-audio y no modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de mejora de voz MossFormer2 (detalles internos no disponibles); inferencia reescrita en MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventanas de 4 s procesadas cada 3 s (solapamiento de 1 s) |
| Tipos de cuantizacion | float16 (pesos almacenados); cómputo de red en float32 |
| Idiomas soportados | no disponibles (procesamiento de señal de voz, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model_fp16.safetensors, 111 MB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna de MossFormer2 ni sobre el entrenamiento del modelo base: la model card solo indica que el modelo y su entrenamiento son obra de Alibaba Group dentro del proyecto ClearerVoice-Studio. La conversión de Luhveres mantiene las ventanas del código original (4 s con salto de 3 s) y, según la model card, la distancia entre la salida de esta versión y la de PyTorch con el mismo dither es de 67 a 83 dB; con dither propio (con semilla, por lo que la salida es determinista) la diferencia es de 31 a 66 dB, comparable a la variación entre dos ejecuciones del original (34 a 60 dB).

Las innovaciones técnicas de esta conversión son de ingeniería de inferencia: las características (log-mel de Kaldi con primera y segunda diferencia), la red, la STFT, la máscara y el overlap-add se ejecutan en un único grafo compilado en GPU, sin retorno a CPU entre pasos, con solapamiento de la siguiente ventana mientras se lee la anterior; las convoluciones depthwise usan un kernel Metal propio. Los pesos se almacenan en float16 pero la red corre en float32 porque la atención desborda float16. El modelo original añade dither aleatorio a sus características, por lo que dos ejecuciones sobre el mismo fichero ya difieren.

## Capacidades

- Mejora de voz y supresión de ruido sobre audio mono a 48 kHz mediante pipeline audio-to-audio.
- Procesamiento de audio de cualquier duración: la herramienta de línea de comandos lee y escribe desde disco de forma continua, de modo que la memoria no crece con la longitud del audio.
- Salida determinista con dither sembrado (la misma entrada produce siempre la misma salida).
- Extracción de características integrada: log-mel de Kaldi con primera y segunda diferencia, STFT, cálculo de máscara y overlap-add en el mismo grafo compilado.
- Sin dependencias de torch ni torchaudio en tiempo de ejecución; solo MLX, NumPy y soundfile.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni multilingüismo conversacional: es un modelo de señal de audio.

## Casos de uso

- Limpieza de grabaciones de podcast: procesar episodios largos en local en un Mac con Apple Silicon; la model card reporta 34x tiempo real sobre un podcast de 27:43 leyendo y escribiendo desde disco con 0,7 GB de pico, sin que la memoria crezca con la duración.
- Preparación de audio para transcripción automática: eliminar ruido de fondo antes de pasar el audio por un ASR para reducir errores de reconocimiento en entornos ruidosos.
- Producción de vídeo y doblaje: limpiar pistas de voz grabadas en localizaciones no tratadas acústicamente antes de la mezcla final, manteniendo la tasa de 48 kHz sin remuestreo.
- Reuniones y llamadas grabadas: mejorar audio de reuniones o entrevistas capturado con micrófonos de portátil antes de archivarlo o publicarlo.
- Flujos de trabajo en macOS sin GPU NVIDIA: equipos de desarrollo con MacBook Air o MacBook Pro pueden ejecutar mejora de voz local sin depender de servicios en la nube, con 44x tiempo real en clips de 30 s sobre M4.
- Integración en pipelines batch de Python: la clase SpeechEnhancement acepta arrays NumPy float32 mono a 48 kHz de cualquier longitud, lo que permite incrustarla en scripts de procesado por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni métricas de calidad tipo PESQ/STOI). La model card incluye únicamente medidas de velocidad en un MacBook Air M4 con 16 GB, con el modelo cargado y caliente:

| Implementacion | Clip 30 s | Podcast 10 min | Podcast 27:43 |
|---|---|---|---|
| PyTorch original sobre MPS | 9x tiempo real, 1,2 GB | no disponible | 8,7x, 3,3 GB |
| Port MLX previo en fp32 (starkdmi) | 25x, 0,8 GB | 26x, 1,9 GB | no disponible |
| Este repositorio | 44x, 0,7 GB | 43x, 1,0 GB | 34x, 0,7 GB (disco a disco) |

La memoria indicada es el pico de todo el proceso. La model card advierte de que el MacBook Air no tiene ventilador, por lo que las ejecuciones largas son más lentas que las cortas, y que solo se ha probado en un M4.

## Requisitos de hardware

- Destinado a silicio de Apple (MLX); no se documenta soporte para GPU NVIDIA ni CPU de otros fabricantes.
- Memoria pico reportada: 0,7 GB en clips de 30 s, 1,0 GB en un podcast de 10 min y 0,7 GB en un podcast de 27:43 en streaming disco a disco.
- Probado únicamente en MacBook Air M4 con 16 GB; no hay datos publicados sobre otros chips M-series.
- Opciones de despliegue: librería mlx con Python (pip install mlx numpy soundfile), una herramienta de línea de comandos y una clase Python SpeechEnhancement; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 44x tiempo real en clips de 30 s, 43x en 10 min y 34x en 27:43 (M4, modelo caliente); el throughput cae en ejecuciones largas por la ausencia de ventilador.

## Comparativa con modelos similares

| Modelo | Formato / runtime | Velocidad (30 s, M4) | Memoria pico | Licencia |
|---|---|---|---|---|
| MossFormer2-SE-48K-mlx-fast (este) | MLX float16, safetensors | 44x tiempo real | 0,7 GB | Apache-2.0 |
| starkdmi/MossFormer2_SE_48K_MLX (port MLX fp32) | MLX float32 | 25x tiempo real | 0,8 GB | no disponible |
| alibabasglab/MossFormer2_SE_48K (original) | PyTorch sobre MPS | 9x tiempo real | 1,2 GB | no disponible (el proyecto ClearerVoice-Studio figura como origen) |

Comparación basada en los datos de la model card de este repositorio; no se dispone de otros modelos comparables ni de resultados de calidad (PESQ, STOI) de ninguno de ellos.

## Limitaciones y advertencias

- Solo se ha probado en un M4; el rendimiento en otros chips de Apple Silicon es desconocido.
- En equipos sin ventilador, como el MacBook Air, las ejecuciones largas sufren throttling y son más lentas que las cortas.
- Los pesos están en float16 pero la red corre en float32 porque la atención desborda float16; no se propone una ruta en fp16 puro.
- Requiere entrada mono a 48 kHz; no se documenta manejo de audio estéreo ni de otras tasas de muestreo.
- El original introduce dither aleatorio; esta versión usa dither sembrado y determinista, con diferencias de 31 a 66 dB respecto a PyTorch (aunque dos ejecuciones del original difieren entre 34 y 60 dB).
- No hay datos de calidad subjetiva u objetiva de la supresión de ruido sobre datasets estándar.
- Licencia Apache-2.0, que permite uso comercial, siempre que se respeten las obligaciones de atribución; los créditos corresponden a Alibaba Group (ClearerVoice-Studio) como autores del modelo y entrenamiento.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: modelo no validado por la comunidad.
- Riesgo de artefactos propios de modelos de mejora de voz en señales muy degradadas; no se documenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Luhveres/MossFormer2-SE-48K-mlx-fast
- Modelo base: https://huggingface.co/alibabasglab/MossFormer2_SE_48K
- Port MLX previo de starkdmi: https://huggingface.co/starkdmi/MossFormer2_SE_48K_MLX
- Proyecto ClearerVoice-Studio (Alibaba Group): https://github.com/modelscope/ClearerVoice-Studio
- Sitio del autor: https://luhveres.com
