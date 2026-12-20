# mmalicki/stabletoken-students

## Resumen

`mmalicki/stabletoken-students` es un repositorio de investigación publicado por el usuario mmalicki que contiene el código de entrenamiento y los checkpoints de destilación de cuatro estudiantes ("students") de frontend para el sistema de tokenización de audio StableToken de Tencent. El objetivo no es ofrecer un modelo generativo de voz, sino comparar de forma offline cómo cuatro representaciones acústicas distintas (bark, bark48, mel y fargan) afectan al rendimiento de un pequeño predictor de bits que imita la salida del tokenizador del profesor.

Cada estudiante recibe una secuencia de características acústicas a 100 Hz y predice 13 logits (uno por bit, sin votación) a 25 Hz, es decir, un logit con signo por bit. El modelo es deliberadamente diminuto (en torno a 1,9 millones de parámetros) y está pensado para ejecutarse en CPU, lo que permite iterar rápido en experimentos de destilación sin necesidad de cargar el profesor ni el decodificador de forma de onda.

Su relevancia es metodológica: sirve como banco de pruebas reproducible para estudiar qué frontend acústico conserva mejor la información necesaria para predecir los tokens discretos de StableToken, un paso previo habitual en pipelines de codecs neuronales de audio y modelos de voz. El repositorio ocupa 0,9 GB e incluye checkpoints baseline en `runs/` que se exportan a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con dos convoluciones stride-2 (kernel 5, 128 y 192 canales, activación GELU) seguidas de GRU bidireccional de 3 capas con 192 unidades por dirección y cabeza de 13 logits a 25 Hz |
| Parametros totales | Entre 1.917.389 (fargan) y 1.986.509 (mel) según el frontend; bark: 1.919.949; bark48: 1.935.309 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como ventana fija; el modelo requiere contexto futuro (GRU bidireccional) sobre secuencias de características a 100 Hz con objetivos a 25 Hz |
| Tipos de cuantizacion | No disponible; los checkpoints se publican en PyTorch (`best.pt`, `last.pt`) |
| Idiomas soportados | No disponible; el dataset de entrenamiento es LJSpeech 1.1 (inglés, hablante único) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`best.pt` y `last.pt`); el dataset de características se distribuye en Parquet FP16 |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal pequeña de tipo híbrido convolucional-recurrente. Dos convoluciones unidimensionales con stride 2 (kernel 5, 128 y 192 canales, activación GELU) reducen la secuencia de entrada, y su salida alimenta una GRU bidireccional de tres capas con 192 unidades por dirección. La cabeza final produce 13 logits a 25 Hz, uno por cada bit del token objetivo, con predicción independiente por bit y sin mecanismo de votación. El modelo necesita contexto futuro, algo que la GRU bidireccional proporciona de forma explícita. El padding se enmascara antes de ambas convoluciones, la recurrencia usa secuencias empaquetadas y las pérdidas excluyen los tokens de relleno. La normalización por canal se calcula solo en entrenamiento y se almacena en cada checkpoint.

El entrenamiento se realiza por destilación offline: no se necesita el profesor ni el decodificador de forma de onda durante el entrenamiento, ya que se usan características y objetivos precalculados del dataset `mmalicki/ljspeech-stabletoken-bark`. La configuración baseline es de 30 épocas por frontend, batch size 32, semilla 42, optimizador AdamW con learning rate 0,001 y tope de norma de gradiente 1. La pérdida por defecto es BCE media sobre los 13 bits (bit menos significativo primero). Existen dos opciones experimentales: `--soft 0.1`, que añade 0,1 veces el MSE frente a la media aritmética de las cinco proyecciones crudas del profesor, y `--commit 0.05`, que añade 0,05 veces el MSE entre `tanh(logits)` y los objetivos de bit duros con signo.

La variante nativa FARGAN utiliza las características de Xiph Opus `fargan_demo -features`: 18 BFCC más las características nativas de pitch y correlación cada 10 ms, con estimador de pitch de Opus incluido. El script de extracción reinicia el estado por fichero, remuestrea a 16 kHz, redondea a PCM16, rellena con ceros hasta 640 muestras por token y escribe Parquet FP16 local con 4T frames. El recuento de parámetros excluye la extracción de características.

## Capacidades

- Predicción de 13 logits con signo por token a 25 Hz a partir de características acústicas a 100 Hz, sin votación entre bits.
- Soporte de cuatro frontends acústicos: bark (24 canales), bark48 (48 canales), mel (128 canales) y fargan (20 canales, variante nativa con 18 BFCC más pitch y correlación).
- Entrenamiento de destilación offline sin profesor ni decodificador de forma de onda.
- Evaluación reproducible con métricas de exactitud de token (`token_acc`) y de bit (`bit_acc`), además de percentiles de margen absoluto mínimo de logit.
- Funciona en CPU (probado con PyTorch 2.8 en CPU) y usa CUDA automáticamente si está disponible.
- No es un modelo generativo de voz: no sintetiza audio, no hace tool calling, no soporta agentes ni razonamiento multi-paso, y no tiene capacidades multilingües declaradas.

## Casos de uso

- Comparación de frontends acústicos en investigación: el repositorio permite entrenar y evaluar los cuatro estudiantes con el mismo protocolo (30 épocas, batch 32, semilla 42) y comparar `token_acc` y `bit_acc` para decidir qué representación conserva mejor la información del tokenizador StableToken antes de integrarla en un pipeline mayor.
- Destilación offline de tokenizadores neuronales de audio: al no requerir el profesor ni el decodificador durante el entrenamiento, se puede reproducir la destilación en máquinas modestas a partir de características precalculadas en Parquet FP16.
- Validación rápida de integración en CI: el modo `compare.sh --epochs 1 --batch 4 --limit 8 --out quick` permite ejecutar una prueba de humo en pocos minutos sobre un subconjunto de 8 filas antes de lanzar entrenamientos completos.
- Estudio de robustez de márgenes de decisión: los percentiles de margen absoluto mínimo de logit por bit permiten analizar la proximidad a cambios de signo, como paso previo a experimentos de robustez frente a perturbaciones de audio.
- Reentrenamiento y reanudación de experimentos: `train.py --resume` permite reanudar un entrenamiento interrumpido hasta las 30 épocas manteniendo fuente de datos, batch, semilla y opciones de pérdida, útil para experimentos largos en clústeres con preempción.
- Reproducibilidad de resultados publicados: los checkpoints exportados registran la revisión del dataset (`5deadb57`) y la revisión de código (`7300ababe124174c316dd95ec740eb0f4d8b1332`), lo que permite reevaluar los resultados con `train.py --test` sobre el dataset fijado.
- Ablaciones de funciones de pérdida: las opciones `--soft` y `--commit` permiten estudiar el efecto de añadir términos de MSE frente a las proyecciones del profesor o frente a los objetivos duros con signo, usando directorios de salida separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio define métricas propias (`token_acc`, `bit_acc`, percentiles de margen de logit) que se registran en `metrics.jsonl` y `test.json` por checkpoint, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima. Con menos de 2 millones de parámetros por estudiante, los pesos en FP32 ocupan aproximadamente 8 MB por checkpoint (unos 2 MB en FP16), por lo que la inferencia cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; el autor indica que las pruebas se realizaron con PyTorch 2.8 en CPU. Cualquier GPU CUDA disponible acelera el entrenamiento, pero no hay modelos concretos recomendados en la documentación.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El despliegue previsto es la ejecución directa con PyTorch mediante `train.py` y `compare.sh`, cargando los checkpoints `best.pt` o `last.pt`.
- Latencia y throughput estimados: no disponibles. El cuello de botella en la práctica será la carga del dataset Parquet y la extracción de características (en la variante FARGAN, la compilación de `fargan_demo` de Xiph Opus), no la inferencia del modelo.
- Almacenamiento: el repositorio ocupa 0,9 GB, principalmente por los checkpoints publicados en `runs/`.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información recibida. Como referencia interna del propio repositorio, los cuatro estudiantes comparables entre sí son:

| Frontend | Canales a 100 Hz | Parámetros | Notas |
|---|---:|---:|---|
| bark | 24 | 1.919.949 | Baseline |
| bark48 | 48 | 1.935.309 | Baseline |
| mel | 128 | 1.986.509 | Baseline |
| fargan | 20 | 1.917.389 | Variante nativa con 18 BFCC más pitch y correlación; requiere `--data native` |

## Limitaciones y advertencias

- El experimento es de hablante único (LJSpeech 1.1, inglés); el propio autor advierte que no puede establecer generalización entre hablantes.
- No es un modelo de síntesis de voz ni un tokenizador completo: solo predice bits a partir de características ya extraídas; la extracción de características queda fuera del modelo (y del recuento de parámetros en la variante FARGAN).
- Los márgenes de logit por sí solos no miden robustez frente a perturbaciones de audio, según indica la documentación.
- La escala de logits puede variar entre ejecuciones, lo que dificulta comparar márgenes absolutos entre runs.
- Los coeficientes de las pérdidas opcionales `--soft` (0,1) y `--commit` (0,05) son experimentales y no están validados.
- La variante FARGAN no incluye proyecciones del profesor para `--soft` y exige `--data native`; además requiere compilar `fargan_demo` desde el repositorio de Xiph Opus en Linux con cadena de herramientas C, autoconf, automake, libtool y wget o curl.
- La licencia no está declarada en la información disponible, por lo que no se puede confirmar el uso comercial.
- El pipeline y los idiomas soportados no están declarados en los metadatos de Hugging Face.
- Los checkpoints son locales y se exportan durante el entrenamiento; usar un directorio de salida separado es necesario para evitar colisiones con los checkpoints descargados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mmalicki/stabletoken-students
- Checkpoints baseline: https://huggingface.co/mmalicki/stabletoken-students/tree/main/runs
- Dataset de características y objetivos: https://huggingface.co/datasets/mmalicki/ljspeech-stabletoken-bark
- Revisión fijada del dataset: https://huggingface.co/datasets/mmalicki/ljspeech-stabletoken-bark/tree/5deadb5758663bde26a69b17a9cad5944313db25
- Profesor Tencent StableToken: https://huggingface.co/tencent/StableToken
- Dataset LJSpeech 1.1: https://keithito.com/LJ-Speech-Dataset/
- Repositorio Xiph Opus (para `fargan_demo`): https://github.com/xiph/opus.git
