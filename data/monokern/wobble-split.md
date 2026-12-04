# monokern/wobble-split

## Resumen

Wobble Split es un paquete de modelos Core ML que implementa SCNet-Large para separación de fuentes musicales en macOS 14 o superior. Lo publica el desarrollador monokern como componente opcional de Wobble, un navegador de samples para Mac: la aplicación lo descarga la primera vez que se usa la función Split y el resto del programa funciona sin él. El modelo descompone un loop musical en cuatro pistas (batería, bajo, otros y voz) ejecutando toda la inferencia en local sobre el Mac del usuario, sin enviar audio a ningún servidor.

El interés técnico no está en un modelo nuevo, sino en una conversión cuidadosa de SCNet-Large (Tong et al., ICASSP 2024) a Core ML con un front-end STFT reproducible en numpy. El paquete documenta con precisión el pipeline completo: normalización, segmentación en tramos de 11 s con 50 % de solapamiento, STFT rectangular de n_fft 4096 y hop 1024, y reconstrucción por overlap-add con ventana triangular. Esa especificidad lo hace útil como referencia para quien quiera portar separadores de fuentes a Apple Silicon.

El modelo pesa 80 MB en el pack `split-large` y el repositorio completo ocupa 0,1 GB. La salida coincide con el modelo PyTorch original a 61 dB SDR, lo que el autor describe como diferencia inaudible. No hay datos publicados sobre parámetros totales, longitud de contexto (no aplica a este tipo de modelo) ni benchmarks estándar de MMLU o HumanEval, que tampoco tienen sentido aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCNet-Large (Sparse Compression Network) convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa segmentos de 11 s (485100 muestras a 44,1 kHz) |
| Tipos de cuantizacion | no disponible; pesos float32 en la entrada y salida del grafo |
| Idiomas soportados | no aplica (audio musical, no texto) |
| Licencia | MIT (pesos y codigo SCNet); datos de entrenamiento MUSDB18-HQ con sus propios terminos |
| Formato de pesos | `.mlpackage` (Core ML), dentro de un pack con `manifest.json`, `NOTICE` y `LICENSE-scnet` |
| Entrada | `spec` [1, 4, 2049, 476]: L.re, L.im, R.re, R.im (float32) |
| Salida | `stems` [1, 16, 2049, 476]: 4 fuentes x 2 canales x 2 componentes (re/im) |
| Fuentes separadas | drums, bass, other, vocals |
| Frecuencia de muestreo | 44,1 kHz estéreo |
| Unidades de computo | `cpuAndGPU` (el compilador del Neural Engine se bloquea con este modelo) |
| Tamano del pack | 80 MB (`split-large`); repo completo 0,1 GB |

## Arquitectura y entrenamiento

SCNet (Sparse Compression Network for Music Source Separation) es una red de separación de fuentes presentada en ICASSP 2024 por Weinan Tong y colaboradores. La arquitectura comprime la representación espectral mediante capas dispersas y la expande de nuevo para estimar las máscaras de cada fuente; el paquete usa la variante Large. El modelo opera sobre espectrogramas STFT de dos canales y devuelve, para cada una de las cuatro fuentes, las componentes real e imaginaria por canal, que el front-end invierte a forma de onda.

El entrenamiento se realizó sobre MUSDB18-HQ, un corpus de referencia para separación musical con licencia de investigación y educación. No se detalla en la información disponible el número de tokens ni el esquema de aumento de datos; tampoco se menciona RLHF ni DPO, algo esperable en un modelo de audio y no de lenguaje. La innovación relevante de este paquete es la conversión: el autor reproduce en `convert/frontend.py` el pipeline exacto en numpy (STFT rectangular sin ventana, n_fft 4096, hop 1024, padding reflect de 2048, escalado por 1/√4096) y documenta el bucle de separación completo en `convert/common.py`, de modo que el resultado es verificable y reproducible fuera de la app.

## Capacidades

- Separación de fuentes musicales en cuatro pistas: batería, bajo, otros y voz.
- Procesamiento de audio estéreo a 44,1 kHz con normalización global por media y desviación típica de la mezcla mono.
- Segmentación automática en tramos de 11 s con 50 % de solapamiento y reensamblado por cross-fade con ventana triangular.
- Inferencia local en el dispositivo mediante Core ML, sin conexión a red.
- Ejecución en CPU y GPU de Apple Silicon; el Neural Engine no es compatible (el compilador se bloquea).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio, no de lenguaje.
- No incluye modo thinking, visión ni audio de entrada en sentido conversacional.

## Casos de uso

- Remezcla y edición de loops en un DAW: el modelo separa un sample en cuatro pistas para sustituir la batería o silenciar la voz manteniendo el resto intacto; encaja porque trabaja a 44,1 kHz estéreo, la frecuencia estándar de producción musical.
- Navegación de samples en Wobble: al pulsar Split, la app descarga el pack y muestra las pistas por separado para audicionar cada componente; es el caso de uso para el que se publicó el paquete.
- Creación de instrumentales para karaoke o práctica: extraer la pista de voz y conservar drums, bass y other permite generar versiones sin voz de forma local, sin subir material con derechos a servicios externos.
- Estudio de producción y análisis musical: aislar el bajo o la batería de una mezcla de referencia facilita transcribir patrones y analizar arreglos; el SDR de 14,6 dB en bajo es el más alto del conjunto, lo que lo hace adecuado para este fin.
- Prototipado de herramientas de audio en macOS: el front-end en numpy y el grafo Core ML documentado sirven como base para integrar separación de fuentes en otras apps Swift o Python sin reentrenar nada.
- Docencia e investigación en procesamiento de señal: el pipeline STFT explícito (sin ventana, hop 1024, padding reflect) es un ejemplo reproducible para enseñar separación espectral y reconstrucción por overlap-add.
- Preprocesado de datasets musicales: separar stems de forma masiva en un Mac para construir corpus de entrenamiento o evaluación con licencia compatible, dado que el modelo es MIT.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SDR frente al modelo PyTorch original | 61 dB (sin diferencia audible) |
| SDR medio en batería (10 kits jazzy) | 7,9 dB |
| SDR medio en bajo (10 kits jazzy) | 14,6 dB |
| SDR medio en otros (10 kits jazzy) | 10,3 dB |
| SDR medio en voz | no disponible |
| Tiempo por segmento de 11 s en Apple Silicon | ~1150 ms |
| Tiempo para un loop de 25 s | ~6 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni tendrían sentido para un modelo de separación de fuentes. Las cifras de SDR proceden de la evaluación del autor sobre kits de construcción reconstruidos a partir de sus partes, no de MUSDB18-HQ test.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en memoria unificada de Apple Silicon. El pack ocupa 80 MB y el grafo procesa tensores de 1 x 4 x 2049 x 476 en entrada y 1 x 16 x 2049 x 476 en salida.
- GPU recomendadas: cualquier Mac con Apple Silicon (M1 o posterior) bajo macOS 14 o superior. El Neural Engine no es compatible; se usa CPU + GPU.
- Cabe en GPUs de consumo: sí, en el sentido de que no requiere GPU dedicada; está pensado para hardware Apple integrado.
- Opciones de despliegue: Core ML (`cpuAndGPU`), integración en apps macOS mediante el paquete `.mlpackage`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~1150 ms por segmento de 11 s y ~6 s para un loop de 25 s en un Mac Apple Silicon; el procesamiento es secuencial por segmentos con 50 % de solapamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Fuentes | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wobble Split (SCNet-Large Core ML) | Separación musical, Core ML | 4 (drums, bass, other, vocals) | MIT | Pack para macOS 14+ |
| SCNet original (PyTorch) | Separación musical, PyTorch | 4 | MIT | GitHub starrytong/SCNet |
| Demucs (Meta) | Separación musical, PyTorch | 4 (v4: drums, bass, other, vocals) | MIT | Repo público, amplia adopción |
| Spleeter (Deezer) | Separación musical, TensorFlow | 2, 4 o 5 según modelo | MIT | Repo público |

La comparación con Demucs y Spleeter es cualitativa: la información disponible no incluye sus cifras de SDR en el mismo conjunto de evaluación, por lo que no se ofrece una tabla de rendimiento cruzada. La diferencia principal de Wobble Split es el formato Core ML y la ejecución local en macOS, frente a implementaciones PyTorch o TensorFlow pensadas para GPU dedicada o servidor.

## Limitaciones y advertencias

- Modelo específico de audio: no genera texto, no razona, no soporta tool calling ni agentes; cualquier evaluación con benchmarks de lenguaje es inaplicable.
- Dependencia de plataforma: requiere macOS 14 o superior y Apple Silicon; el Neural Engine no es compatible y el compilador se bloquea con este grafo.
- Sin cifras de SDR para la pista de voz en la información disponible; el rendimiento en voces puede diferir del de los instrumentos.
- La evaluación se hizo sobre 10 kits jazzy reconstruidos por el autor, un conjunto pequeño y sesgado hacia un género concreto; el rendimiento en otros estilos (electrónica, orquestal, rap) no está documentado.
- Posibles artefactos en los bordes de segmento por el cross-fade triangular y el padding con ceros de los últimos tramos.
- Licencia MIT para pesos y código, pero los datos de entrenamiento (MUSDB18-HQ) tienen términos propios de investigación y educación; conviene revisarlos antes de un uso comercial del modelo derivado.
- El pack se descarga bajo demanda y no se modifica tras la publicación; una nueva build recibe una versión distinta, lo que exige gestionar versiones en producción.
- No hay garantía de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no publica hoja de ruta.

## Enlaces

- Hugging Face: https://huggingface.co/monokern/wobble-split
- Repositorio SCNet (PyTorch): https://github.com/starrytong/SCNet
- Paper SCNet, ICASSP 2024: Tong et al., "SCNet: Sparse Compression Network for Music Source Separation"
- MUSDB18-HQ (datos de entrenamiento): no disponible en la información proporcionada
- Wobble (app de origen): no disponible en la información proporcionada
