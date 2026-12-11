# Kokumum/live-jam-mrt3-windows

## Resumen

Live Jam (live-jam-mrt3-windows) es una distribucion no oficial para Windows del modelo musical Magenta RealTime 3 de Google. El autor, Kokumum, empaqueta los pesos originales de `google/magenta-realtime-3` junto con una aplicacion de escritorio en Python/Tk, una instalacion de Ubuntu 24.04 para WSL2 y un servidor de inferencia basado en JAX con librerias CUDA de NVIDIA. El objetivo es ejecutar en PC con GPU NVIDIA lo que Google publico originalmente solo para Mac con Apple Silicon (M2 Max, M3 Pro o superior).

El modelo resuelve un problema de acompanamiento musical en tiempo real: el usuario canta o toca un instrumento por el microfono y la red genera audio de acompanamiento (bajo, bateria o teclados) en un estilo seleccionado, con una latencia lo bastante baja como para sonar sincronizado. Todo el procesamiento ocurre en local, sin conexion a internet.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un fine-tune, sino de una build de portabilidad. La model card no aporta especificaciones de arquitectura, numero de parametros ni contexto; el repositorio ocupa 8,6 GB (12 GB descomprimido) y los pesos se reconvirtieron de float32 a bfloat16 para que la inferencia quepa en GPUs de consumo. La unica modificacion tecnica declarada es esa conversion de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/magenta-realtime-3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (conversion desde float32 declarada por el autor); no se documentan otras |
| Idiomas soportados | ru (etiqueta de idioma del repo); la tarea es audio-a-audio, no texto |
| Licencia | mixta (mixed): pesos del modelo CC BY 4.0, codigo magenta-realtime Apache 2.0, Ubuntu, Python, JAX y CUDA con sus licencias respectivas; ver LICENSE.md |
| Formato de pesos | no disponible de forma explicita; empaquetado en `data/livejam-mrt3.tar` dentro del ZIP de 8,6 GB |
| Modelo base | google/magenta-realtime-3 (relacion: quantized) |
| Pipeline | audio-to-audio |
| Libreria | magenta-realtime |
| Tamano del repo | 8,6 GB (12 GB descomprimido) |
| Plataforma | Windows 11 o Windows 10 2004+, WSL2, GPU NVIDIA >= 12 GB VRAM |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base (tipo de red, capas, atencion, mecanismo de generacion de audio). Se sabe que Magenta RealTime 3 es un modelo de audio-a-audio para acompanamiento en directo desarrollado por Google, y que su distribucion oficial esta limitada a Mac con Apple Silicon. Cualquier detalle sobre datos de entrenamiento, numero de tokens o audio, composicion del dataset o tecnicas de alineacion (RLHF, DPO) no esta disponible en la informacion proporcionada.

La unica intervencion tecnica documentada por el autor de esta build es la conversion de pesos de float32 a bfloat16, con el fin de reducir el coste computacional y cumplir los requisitos de latencia en GPUs de consumo. El resto del stack es infraestructura: WSL2 con Ubuntu 24.04, JAX con librerias CUDA y un servidor que ejecuta el modelo en la GPU. El autor indica que en una RTX 4060 Ti de 16 GB la inferencia mantiene un margen de aproximadamente el 12 %; en GPUs mas debiles pueden producirse cortes en el audio.

## Capacidades

- Generacion de audio de acompanamiento en tiempo real a partir de entrada de microfono (audio-to-audio).
- Instrumentos de acompanamiento seleccionables: bajo, bateria y teclados.
- Seleccion de estilo musical por parte del usuario.
- Entrada vocal o instrumental; el modelo detecta la tonalidad a partir de acordes.
- Entrada y salida de audio en directo con inicio suave desde la primera nota.
- Deteccion de silencio: tras 4 segundos sin entrada, el acompanamiento se detiene y espera.
- Grabacion automatica de las sesiones en la carpeta `живые_записи`.
- Ejecucion completamente local, sin conexion a internet.
- No se documentan capacidades de texto, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Practica musical en solitario: el usuario toca la guitarra o el teclado y la build genera bajo, bateria o teclados sincronizados, lo que permite ensayar con una seccion ritmica virtual sin depender de otros musicos ni de servicios en la nube.
- Composicion y prototipado de ideas: grabar una progresion de acordes con el microfono y dejar que el modelo proponga acompanamientos en distintos estilos para evaluar arreglos antes de producirlos en un DAW.
- Docencia de armonia y ritmo: en un aula con un PC y GPU NVIDIA, el alumnado canta o toca y observa como el modelo reacciona a los acordes, lo que sirve para trabajar tonalidad y estructura en tiempo real.
- Streaming y demos en directo: al ejecutarse en local y sin red, la latencia es estable y no depende de la conexion, lo que resulta adecuado para sesiones retransmitidas en las que se quiere un acompanamiento generado en vivo.
- Investigacion en generacion musical interactiva: el paquete incluye el codigo magenta-realtime y el servidor JAX, de modo que un investigador puede inspeccionar y modificar el pipeline de inferencia sin partir del entorno oficial de Mac.
- Evaluacion de modelos de audio en hardware de consumo: permite medir el comportamiento de Magenta RealTime 3 en GPUs como la RTX 4060 Ti y comparar latencias y calidad frente a la ejecucion en Apple Silicon.
- Uso educativo en entornos Windows: al automatizar la instalacion de WSL2 y las dependencias, reduce la barrera de entrada para usuarios sin experiencia en Linux.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una referencia operativa: en una RTX 4060 Ti de 16 GB la inferencia mantiene un margen de aproximadamente el 12 %, y en GPUs con menos de 12 GB de VRAM pueden aparecer cortes en el audio.

## Requisitos de hardware

- VRAM: minimo 12 GB de VRAM en GPU NVIDIA; probado con exito en RTX 4060 Ti de 16 GB con un margen de aproximadamente el 12 %.
- GPU recomendadas: RTX 4060 Ti 16 GB (verificada). No se documentan pruebas en A100, H100, RTX 4090 ni otras GPU; no disponible.
- GPU de consumo: si, cabe en GPUs NVIDIA de consumo con al menos 12 GB de VRAM; por debajo de ese umbral el autor advierte de posibles cortes en el audio.
- Sistema operativo: Windows 11 o Windows 10 version 2004 o posterior, con WSL2 habilitado.
- Almacenamiento: alrededor de 35 GB durante la instalacion (ZIP de 8,6 GB, carpeta descomprimida de 12 GB e instalacion de 13 GB); el ZIP puede borrarse despues.
- Software: WSL2 con Ubuntu 24.04, JAX con librerias CUDA, Python 3.10 para la interfaz Tk, driver NVIDIA actualizado.
- Despliegue: la build incluye su propio servidor de inferencia sobre JAX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de texto y no aplican a esta tarea).
- Latencia y throughput: no se publican cifras concretas; el autor afirma que la inferencia llega a tiempo en la RTX 4060 Ti 16 GB y que el modelo tarda aproximadamente un minuto en cargarse.
- Perifericos: microfono y auriculares; sin auriculares el modelo capta su propia salida y se realimenta.

## Comparativa con modelos similares

| Modelo | Plataforma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Live Jam (esta build) | Windows + WSL2 + GPU NVIDIA | no disponible | no disponible | mixta (pesos CC BY 4.0) | Hugging Face, ZIP de 8,6 GB |
| google/magenta-realtime-3 (oficial) | Mac con Apple Silicon (M2 Max, M3 Pro o superior) | no disponible | no disponible | CC BY 4.0 | Hugging Face y app oficial de Google |
| Otras alternativas de acompanamiento en tiempo real | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es entre esta build y la distribucion oficial de Google: misma red y mismos pesos, con la diferencia de plataforma (Windows/WSL2 frente a macOS/Apple Silicon) y de precision (bfloat16 frente a float32). No se dispone de informacion sobre otros modelos comparables de audio-a-audio para acompanamiento en directo.

## Limitaciones y advertencias

- Build no oficial: no esta afiliada ni respaldada por Google; el mantenimiento depende de un unico autor.
- Solo Windows con GPU NVIDIA de al menos 12 GB de VRAM; no hay soporte para AMD, Intel ni Mac en esta build.
- La deteccion de tonalidad es imperfecta con voz sola sin acordes; el autor recomienda usarla con guitarra o teclado para obtener mejores resultados.
- Requiere auriculares: sin ellos el modelo se realimenta con su propia salida.
- Posibles cortes de audio en GPUs con menos de 12 GB de VRAM.
- La instalacion inicial tarda entre 5 y 15 minutos y consume alrededor de 35 GB de disco durante el proceso.
- Licencia mixta: los pesos son CC BY 4.0 (requiere atribucion a Google), el codigo es Apache 2.0 y las dependencias (Ubuntu, Python, JAX, CUDA) tienen sus propias condiciones; es necesario revisar LICENSE.md antes de un uso comercial o de redistribucion.
- La model card no documenta sesgos, tasas de alucinacion ni limites de contexto; al ser un modelo de audio, el riesgo principal es la generacion de acompanamientos fuera de tonalidad o desincronizados, no la alucinacion textual.
- No se publican cifras de latencia, throughput ni evaluaciones de calidad musical; el rendimiento descrito es cualitativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kokumum/live-jam-mrt3-windows
- Descarga directa del ZIP: https://huggingface.co/Kokumum/live-jam-mrt3-windows/resolve/main/live-jam-mrt3-windows.zip?download=true
- Modelo base en Hugging Face: https://huggingface.co/google/magenta-realtime-3
- Anuncio de Google sobre Magenta RealTime 3: https://magenta.withgoogle.com/magenta-realtime-3
- Aplicacion oficial para Mac: https://magenta.withgoogle.com/mrt3
- Codigo magenta-realtime: https://github.com/magenta/magenta-realtime
- JAX: https://github.com/jax-ml/jax
- Documentacion de WSL: https://learn.microsoft.com/ru-ru/windows/wsl/
- Python: https://www.python.org/
- Claude Code: https://claude.com/product/claude-code
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
