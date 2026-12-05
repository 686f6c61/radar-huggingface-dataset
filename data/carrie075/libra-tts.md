# Carrie075/Libra-TTS

## Resumen

Libra TTS es un modelo de sintesis de voz (text-to-speech) multilingue desarrollado por Carrie075 (autor tambien identificado como Ekam en la model card y el repositorio de GitHub). El modelo resuelve el problema de generar voz natural a partir de texto en 16 idiomas con solo 307 millones de parametros, lo que lo situa en la categoria de modelos TTS ligeros capaces de ejecutarse en hardware de consumo. Es un destilado del modelo Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, del que hereda la arquitectura pero con una reduccion de tamano de aproximadamente 5,5 veces.

La relevancia actual del modelo radica en su combinacion de bajo coste computacional, amplia cobertura idiomatica (incluye arabe, hindi, punyabi, bengali, urdu e indonesio, seis idiomas mas que su modelo base) y velocidad de inferencia superior al tiempo real en multiples plataformas: Apple Silicon mediante MLX, GPUs NVIDIA mediante PyTorch con CUDA graphs y CPU mediante ONNX Runtime. Segun la model card, alcanza un 1,64% de WER en ingles, el mas bajo entre los modelos abiertos que compara.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y esta disponible en formatos safetensors, MLX y ONNX. Su ventana de contexto no aplica en el sentido tradicional de los modelos de lenguaje, ya que se trata de un modelo de sintesis de voz que procesa texto de entrada y genera audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-TTS (text-to-speech); detalles de arquitectura interna no disponibles en la informacion proporcionada |
| Parametros totales | 307.149.568 (aproximadamente 0,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors, MLX y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Ingles, chino, japones, coreano, aleman, frances, espanol, italiano, portugues, ruso, arabe, hindi, punyabi, bengali, urdu, indonesio (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, MLX, ONNX |
| Tamano del repositorio | 2,7 GB |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice |
| Voces disponibles | 8 voces (Nina, Bob, Sofia, Aliya, Maya, Sam, Jon, Omar) |
| Estilos de habla | 12 estilos (de calido a susurrante) |
| Libreria principal | MLX (Apple Silicon), con soporte PyTorch/CUDA y ONNX Runtime |

## Arquitectura y entrenamiento

Libra TTS es un modelo de sintesis de voz derivado por destilacion de Qwen3-TTS-12Hz-1.7B-CustomVoice, un modelo de 1.900 millones de parametros segun la model card. La arquitectura interna concreta (tipo de decoder, mecanismo de atencion, representacion acustica) no se detalla en la informacion proporcionada; la model card solo indica que el modelo base emplea una representacion a 12 Hz. El modelo resultante conserva la funcionalidad de sintesis multilingue pero con 307 millones de parametros, lo que supone una reduccion de aproximadamente el 84% respecto al modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que el modelo es un destilado del Qwen3-TTS de 1,7B, lo que implica un proceso de destilacion de conocimiento, pero no se detallan los hiperparametros ni el procedimiento exacto. Entre las innovaciones tecnicas destacables, la model card menciona la capacidad de leer texto sin preprocesamiento (numeros, fechas, horas y divisas se interpretan directamente), 12 estilos de habla y la optimizacion para inferencia en tiempo real mediante CUDA graphs en PyTorch y compilacion de capas en Linux.

## Capacidades

- Sintesis de voz multilingue en 16 idiomas: ingles, chino, japones, coreano, aleman, frances, espanol, italiano, portugues, ruso, arabe, hindi, punyabi, bengali, urdu e indonesio.
- Ocho voces predefinidas con nombres propios (Nina, Bob, Sofia, Aliya, Maya, Sam, Jon, Omar) que pueden combinarse con distintos idiomas.
- Doce estilos de habla, desde un tono calido hasta susurrante, con control de velocidad (mas lento o mas rapido).
- Lectura de texto crudo sin preprocesamiento: interpreta correctamente numeros, fechas, horas y simbolos de divisas.
- Generacion de audio mas rapida que el tiempo real: 7,7x en MacBook Pro y 8,7x en RTX 3090 para una frase; 44x y 72x respectivamente para texto largo.
- Ejecucion multiplataforma: Apple Silicon (MLX), GPUs NVIDIA en Windows y Linux (PyTorch con CUDA graphs) y cualquier CPU (ONNX Runtime).
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso, ya que no es un modelo de lenguaje general.
- No se mencionan capacidades de vision, audio de entrada ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Audiolibros y narracion automatizada: el modelo puede leer textos largos a 44x el tiempo real en un MacBook Pro y 72x en una RTX 3090, lo que permite convertir libros completos en audio en minutos. Los 12 estilos de habla permiten variar el tono segun el genero narrativo.
- Asistentes de voz para atencion al cliente: con 16 idiomas y 8 voces, se puede desplegar un sistema de respuesta vocal automatizada que atienda a usuarios en espanol, ingles, arabe o hindi desde una sola instancia en CPU mediante ONNX Runtime, sin necesidad de GPUs dedicadas.
- Accesibilidad para personas con discapacidad visual: la lectura de texto crudo (numeros, fechas, divisas) sin preprocesamiento simplifica la integracion en lectores de pantalla y aplicaciones de accesibilidad, ya que no requiere un modulo adicional de normalizacion de texto.
- Generacion de contenido para video y podcasts: la velocidad de inferencia (8,7x en RTX 3090 para una frase) y las 8 voces permiten generar locuciones para multiples personajes o idiomas en un pipeline de produccion sin cuello de botella.
- Localizacion de productos multimedia: un mismo contenido puede doblarse a los 16 idiomas soportados manteniendo coherencia de voz y estilo, lo que reduce costes frente a la contratacion de actores de doblaje para cada idioma.
- Sistemas de navegacion y anuncios publicos: la capacidad de leer horas, fechas y divisas de forma nativa y la ejecucion en CPU (2,4x tiempo real con ONNX) permiten desplegar el modelo en dispositivos embebidos o servidores sin GPU para anuncios de transporte, aeropuertos o comercios.
- Prototipado rapido en aplicaciones moviles o de escritorio: la disponibilidad en MLX para Apple Silicon y ONNX para CPU facilita la integracion en aplicaciones nativas de macOS, Windows y Linux sin depender de servicios en la nube.

## Benchmarks y rendimiento

La model card proporciona datos de tasa de error de palabra (WER) comparando con modelos abiertos. No se detallan los conjuntos de evaluacion empleados ni la metodologia exacta.

| Modelo | Parametros | WER ingles | WER medio (10 idiomas) |
|---|---|---|---|
| Libra TTS | 0,3B | 1,64% | 1,77% |
| Qwen3-TTS | 1,7B | 2,74% | 2,75% |
| Qwen3-TTS | 0,6B | 3,21% | 2,62% |
| Modelo base de destilacion (1,9B) | 1,9B | No disponible | 1,91% |
| Magpie-357M | 0,357B | Superior a 1,64% (no se especifica) | No disponible |
| Kokoro-82M | 0,082B | Superior a 1,64% (no se especifica) | No disponible |

Datos de velocidad de inferencia segun la model card:

| Plataforma | Frase individual | Texto largo |
|---|---|---|
| MacBook Pro (MLX) | 7,7x tiempo real | 44x tiempo real |
| RTX 3090 (PyTorch + CUDA graphs) | 8,7x tiempo real | 72x tiempo real |
| CPU (ONNX Runtime) | 2,4x tiempo real | No disponible |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la informacion disponible, ya que no son aplicables a un modelo de sintesis de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica en la model card. Con 307 millones de parametros en precision FP16, el modelo ocupa aproximadamente 614 MB en memoria, mas el overhead de activaciones y buffers de audio. En la practica, deberia caber en GPUs con 2 GB o mas de VRAM.
- GPU recomendadas: NVIDIA GeForce RTX 20-series o superior (la model card indica soporte para RTX 20-series o mas reciente). Se menciona explicitamente la RTX 3090 con 8,7x tiempo real para una frase y 72x para texto largo. No se mencionan A100 ni H100, aunque deberian ser compatibles al ser GPUs CUDA.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna con soporte CUDA (RTX 20-series en adelante). Tambien funciona en Apple Silicon mediante MLX y en CPU mediante ONNX Runtime.
- Opciones de despliegue: MLX (Apple Silicon), PyTorch con CUDA graphs (NVIDIA en Windows y Linux), ONNX Runtime (CPU en cualquier plataforma). La model card no menciona vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no a TTS.
- Latencia y throughput: 7,7x tiempo real en MacBook Pro (MLX) y 8,7x en RTX 3090 para una frase; 44x y 72x respectivamente para texto largo; 2,4x en CPU con ONNX. En Linux, la compilacion de capas al cargar (unos segundos, con cache) mejora el rendimiento aproximadamente un 15% para una frase individual.
- Requisitos de software: Python 3.10 o superior. En Windows es necesario instalar PyTorch con soporte CUDA explicitamente (el `pip install torch` por defecto no incluye CUDA).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER ingles | WER medio (10 idiomas) | Licencia | Formatos |
|---|---|---|---|---|---|---|
| Libra TTS | 0,3B | 16 | 1,64% | 1,77% | Apache 2.0 | Safetensors, MLX, ONNX |
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7B | 10 | 2,74% | 2,75% | No disponible en la informacion | No disponible |
| Qwen3-TTS (0,6B) | 0,6B | 10 | 3,21% | 2,62% | No disponible en la informacion | No disponible |
| Magpie-357M | 0,357B | No disponible | Superior a 1,64% | No disponible | No disponible | No disponible |
| Kokoro-82M | 0,082B | No disponible | Superior a 1,64% | No disponible | No disponible | No disponible |

Libra TTS supera en WER a los modelos Qwen3-TTS de 1,7B y 0,6B en sus diez idiomas comunes, con un sexto y un tercio de sus parametros respectivamente, y se situa por debajo del modelo de 1,9B del que fue destilado (1,91% de WER medio). Ademas, amplia la cobertura a 16 idiomas frente a los 10 de Qwen3-TTS. Los datos de Magpie-357M y Kokoro-82M solo se indican como superiores en WER al 1,64% de Libra TTS en ingles, sin cifras concretas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo. Al ser un destilado de Qwen3-TTS, podria heredar sesgos acusticos o de pronunciacion del modelo original, pero no se detallan.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto falso, pero si en posibles errores de pronunciacion, entonacion inadecuada o interpretacion incorrecta de texto ambiguo (por ejemplo, siglas o palabras homografas) que no se mencionan en la documentacion.
- Limitaciones de contexto: no se especifica la longitud maxima de texto de entrada. La model card menciona procesamiento de texto largo (44x-72x tiempo real) pero no indica un limite explicito de caracteres o tokens.
- Limitaciones de idioma: aunque soporta 16 idiomas, no se detalla la calidad relativa por idioma. Los benchmarks de WER se centran en ingles y en los diez idiomas de Qwen3-TTS; no hay datos de rendimiento para arabe, hindi, punyabi, bengali, urdu o indonesio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion sin restricciones adicionales, siempre que se conserve el aviso de licencia. No se mencionan restricciones adicionales.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica que es un lanzamiento muy reciente (creado el 5 de diciembre de 2026) sin validacion comunitaria extensa. Se recomienda evaluar la calidad de sintesis en los idiomas objetivo antes de desplegarlo en produccion.
- En Windows es imprescindible instalar PyTorch con CUDA de forma explicita; el comando estandar de pip no incluye soporte GPU, lo que puede provocar un rendimiento muy inferior al esperado si no se sigue el procedimiento indicado.
- La model card no detalla el proceso de destilacion, los datos de entrenamiento ni las tecnicas de alineacion, lo que limita la reproducibilidad y la evaluacion independiente del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carrie075/Libra-TTS
- Repositorio GitHub: https://github.com/ekambrar100/Libra-TTS
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/Ekam/Libra-TTS
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Muestras de audio: disponibles en la seccion Samples de la model card (https://huggingface.co/Ekam/Libra-TTS/resolve/main/samples/)
