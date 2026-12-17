# mcnameface/ACE-Music-v1-Flash-hissyfilter

## Resumen

Hissyfilter es un post-filtro de audio de 237 000 parámetros desarrollado por el usuario mcnameface, diseñado específicamente para eliminar el siseo característico que introduce el decodificador de audio del modelo ACE-Music-V1-Flash. No es un modelo generativo de música, sino una red de corrección espectral que opera sobre la salida ya decodificada a 48 kHz, aplicando una ganancia compleja por celda en el dominio de la STFT (4096/480) sobre los canales mid y side.

El problema que resuelve es técnico y bien delimitado: el decodificador de ACE Music v1 Flash, por encima de aproximadamente 1 kHz, solo puede colocar fase en su rejilla de tramas de 25 Hz, lo que produce un artefacto audible de siseo crujiente en voces rasposas y colas de reverberación. Ningún latente evita ese error, por lo que el filtro actúa a posteriori sobre el audio generado o sobre audio no latente que haya pasado por el codificador.

Es relevante para desarrolladores que integren ACE-Music-V1-Flash en pipelines de generación musical, ya que ofrece una corrección ligera (0,9 MB de pesos en safetensors), ejecutable en CPU o GPU, con control de intensidad y procesamiento por bloques para archivos de cualquier duración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de post-filtrado espectral sobre STFT 4096/480 (mid/side), ganancia compleja por celda; detalles internos de capas no disponibles |
| Parametros totales | 237 000 (237k) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesamiento de audio por bloques; chunk_s configurable, 30 s por defecto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors de 0,9 MB, ejecución en float32 (CPU) o bfloat16 (CUDA) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | Código: Apache 2.0; pesos: ACE Music v1 Flash Community License (uso solo para investigación y aprendizaje) |
| Formato de pesos | safetensors (0,9 MB); también lee checkpoints de laboratorio .pt mediante tools/export_weights.py |

## Arquitectura y entrenamiento

Hissyfilter es una red de 237 000 parámetros que transforma el audio de entrada mediante una STFT con ventana de 4096 y salto de 480, separa mid y side y estima una ganancia compleja por celda tiempo-frecuencia. La corrección se aplica en forma polar (ganancia y fase escaladas), y la señal se reconstruye con iSTFT. El modelo carga pesos en safetensors y es compatible con la primera release (run pf4, con capas GroupNorm). El procesamiento es por bloques con solapamiento de 2 s y cross-fade entre bloques adyacentes, de modo que la memoria GPU depende de `chunk_s` y no de la duración del archivo.

El entrenamiento se realizó en dos etapas sobre una carpeta de archivos pareados (audio con siseo y audio de referencia), con un bucle de entrenamiento en `train.py` y funciones de pérdida en `hissyfilter/losses.py`. Los pesos publicados corresponden al run de laboratorio pf11e, paso 10 000 de 10 000. La receta completa, con mediciones del error del decodificador y detalles del entrenamiento, está en `RECIPE.md`. No se dispone de datos sobre número de horas de audio, composición del dataset ni uso de técnicas de alineamiento tipo RLHF.

## Capacidades

- Eliminación de siseo de alta frecuencia introducido por el decodificador de ACE Music v1 Flash (voces rasposas, colas de reverberación crujientes).
- Funciona tanto sobre canciones generadas como sobre audio no latente que haya pasado por el codificador.
- Control de intensidad mediante `--strength`: 0 (sin cambio), 0.5 (corrección a mitad, escalando ganancia y fase en forma polar), 1.0 (tal como se entrenó), 1.5 (más fuerte, extremo superior del rango previsto) y 2.0 o más (solo para sonidos robóticos persistentes; el canal side queda entre 3 y 9 dB demasiado alto respecto al mid a 2.0).
- Procesamiento de audio de cualquier duración mediante bloques con solapamiento de 2 s y cross-fade.
- Ejecución en CPU (float32) o GPU (bfloat16); la GPU es opcional.
- Interfaz de línea de comandos (`python -m hissyfilter in.wav out.wav --weights hissyfilter.safetensors`) y API Python (`hissyfilter.load(...)` y `net.apply(audio, strength, chunk_s)`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: es exclusivamente un filtro de audio.

## Casos de uso

- Limpieza de canciones generadas con ACE Music v1 Flash: aplicar el filtro a la salida de 48 kHz del decodificador antes de exportar el máster, eliminando el siseo en voces y reverberaciones sin alterar el balance estéreo (a strength 1.0 el nivel side-mid varía como máximo 0,3 dB por banda).
- Post-procesado en pipelines de producción musical: integrar `net.apply()` como etapa final tras la decodificación, con `chunk_s` ajustado al presupuesto de VRAM disponible (0,52 GiB con chunks de 3 s en una RTX 3090 en bfloat16).
- Procesado por lotes en CPU: al ser un modelo de 237k parámetros y 0,9 MB, puede ejecutarse en servidores sin GPU en float32 para limpiar catálogos completos de audio generado.
- Restauración de audio no latente pasado por el codificador: el filtro aprendió los errores del decodificador en su rejilla 4096/480, por lo que también corrige material que haya atravesado el encoder.
- Ajuste fino de la corrección en material problemático: usar strength 0.5 para una corrección parcial en mezclas donde el siseo no es dominante, o 1.5 para casos más agresivos manteniendo el balance estéreo dentro del rango previsto.
- Evaluación e investigación sobre artefactos de decodificadores de audio: el repositorio incluye `RECIPE.md` con mediciones del error de fase del decodificador y clips antes/después, útil como referencia para estudiar artefactos de decodificación latente.
- Integración en herramientas de edición de audio: la API Python acepta tensores float `[2, n]` a 48 kHz y devuelve el audio filtrado, lo que facilita su inclusión en DAWs o scripts de masterización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones cualitativas (clips antes y después en `samples/` y `examples/`) y datos de memoria VRAM por tamaño de chunk, pero no métricas objetivas como PESQ, SI-SDR o comparativas numéricas con otros filtros.

## Requisitos de hardware

- VRAM estimada para inferencia (medida en una RTX 3090 en bfloat16, memoria pico por encima del modelo cargado): 0,52 GiB con `--chunk 3` (mínimo), 0,84 GiB con `--chunk 5`, 1,65 GiB con `--chunk 10` y 4,86 GiB con `--chunk 30` (valor por defecto).
- La memoria depende del tamaño de bloque (`chunk_s`), no de la duración del archivo.
- GPU recomendadas: cualquier GPU CUDA con al menos ~1 GiB libre para chunks pequeños; una RTX 3090 es la referencia medida. No se han publicado datos para A100, H100 u otras.
- Cabe en GPU de consumo: sí, con chunks de 3 a 10 s el consumo es inferior a 2 GiB, por lo que funciona en GPUs de gama media y baja con CUDA.
- Ejecución en CPU: soportada en float32, sin GPU; no se han publicado cifras de latencia en CPU.
- Opciones de despliegue: script de línea de comandos (`python -m hissyfilter`) y API Python con PyTorch, numpy, soundfile y safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un filtro de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. Hissyfilter es un post-filtro específico para los artefactos del decodificador de ACE Music v1 Flash, no un modelo generativo de música ni un denoiser genérico, por lo que no hay alternativas directas documentadas en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hissyfilter (este modelo) | 237k | No aplica (chunks de audio) | Sin benchmarks publicados | Código Apache 2.0; pesos ACE Music v1 Flash Community (solo investigación) | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La entrada debe ser salida de decodificador a 48 kHz: el filtro aprendió los errores de este decodificador concreto en su rejilla 4096/480; sobre audio de otras fuentes o sample rates su comportamiento no está garantizado.
- Licencia de pesos restrictiva: la ACE Music v1 Flash Community License limita el uso a investigación y aprendizaje, lo que impide el uso comercial de los pesos y del audio de ejemplo sin autorización adicional. El código sí es Apache 2.0.
- A strength 2.0 o superior la corrección crece de forma no lineal y el canal side queda entre 3 y 9 dB demasiado alto respecto al mid; solo debe usarse para sonidos robóticos persistentes.
- A strength 1.5 se alcanza el extremo superior del rango previsto; por encima, el balance estéreo se degrada.
- No es un modelo generativo: no crea música ni corrige otros tipos de artefactos (clipping, distorsión armónica, problemas de mezcla).
- No se han publicado evaluaciones objetivas de calidad ni comparativas con otros filtros, por lo que la eficacia solo está respaldada por los clips de ejemplo del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que la información de despliegue es mínima; conviene verificar los archivos reales antes de integrarlo en producción.
- No hay información sobre sesgos, alucinación (no aplica a un filtro de audio) ni cobertura idiomática.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Licencia de pesos: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter/blob/main/LICENSE-ACE-Music-v1-Flash
- Receta de entrenamiento (RECIPE.md): https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter/blob/main/RECIPE.md
- Ejemplos de audio: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter/tree/main/examples
- Muestras de audio: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter/tree/main/samples
