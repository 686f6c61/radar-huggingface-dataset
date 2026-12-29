# luokelabs/Qwen3-ASR-1.7B-8bit

## Resumen

`luokelabs/Qwen3-ASR-1.7B-8bit` es una conversion a formato MLX, cuantizada a 8 bits, del modelo de reconocimiento automatico del habla `Qwen/Qwen3-ASR-1.7B` de Qwen. El repositorio lo publica el usuario luokelabs y esta pensado para ejecucion local sobre Apple Silicon mediante la libreria `mlx-audio` (version 0.3.1 según la model card).

El modelo resuelve la tarea de speech-to-text (transcripcion de audio a texto) y su interes principal es que permite ejecutar un modelo ASR de 1.7B parametros en hardware de consumo Apple con pesos de 8 bits, sin depender de servicios en la nube. El repositorio ocupa 2.5 GB, lo que confirma que el formato de pesos es safetensors en MLX.

La informacion publicada es escasa: la model card remite a la ficha del modelo original para detalles de arquitectura y entrenamiento, y no incluye datos de benchmarks, idiomas soportados ni especificaciones de contexto. Esta ficha refleja unicamente lo disponible y marca como "no disponible" todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripcion de voz; detalles en la ficha de Qwen/Qwen3-ASR-1.7B) |
| Parametros totales | 1.7B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. Se trata de un modelo de la familia Qwen3-ASR orientado a reconocimiento automatico del habla, con 1.7B parametros según la denominacion del modelo base `Qwen/Qwen3-ASR-1.7B`. Los detalles de arquitectura, composicion del dataset de entrenamiento, numero de tokens y tecnicas de ajuste (RLHF, DPO u otras) deben consultarse en la ficha del modelo original de Qwen.

La unica innovacion documentada en este repositorio es la conversion a formato MLX con cuantizacion de 8 bits, realizada con `mlx-audio` 0.3.1. Esto permite la inferencia en chip Apple Silicon (GPU integrada de los Mac con Apple Silicon) mediante el framework MLX de Apple, reduciendo el peso en disco a 2.5 GB en el repositorio.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) y transcripcion de audio a texto.
- Generacion de transcripciones en formato de texto plano (`format="txt"` en la API de `mlx-audio`).
- Ejecucion on-device en Apple Silicon mediante el framework MLX.
- Interfaz de linea de comandos y API Python a traves de `mlx-audio`.
- Soporte de tool calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales (modo thinking, vision, audio de entrada distinto de ASR): no disponible.

## Casos de uso

- Transcripcion local de reuniones en un Mac: usar `mlx-audio` para procesar grabaciones de audio y generar transcripciones en texto sin enviar el audio a servicios externos, gracias a la ejecucion on-device con pesos de 8 bits.
- Generacion de subtitulos para contenido audiovisual: transcribir archivos de audio con el CLI (`python -m mlx_audio.stt.generate`) e integrar la salida en un pipeline de postproduccion.
- Dictado y notas de voz en aplicaciones de escritorio para macOS: integrar la API Python de `mlx-audio` en una app nativa para convertir notas de voz en texto, aprovechando que el modelo cabe en el repositorio de 2.5 GB y no requiere GPU dedicada.
- Prototipado rapido de funcionalidades ASR en investigacion: validar un pipeline de reconocimiento de voz antes de decidir si se despliega un modelo mayor, usando la variante cuantizada a 8 bits como punto de partida economico.
- Transcripcion de entrevistas y material de campo: procesar horas de audio en local para investigacion cualitativa, evitando problemas de confidencialidad al no salir los datos del equipo.
- Automatizacion de actas en entornos de desarrollo: ejecutar la transcripcion como paso de un script o tarea programada en un Mac para generar resumenes de las llamadas de equipo (el resumen posterior requeriria otro modelo textual).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 2.5 GB con pesos safetensors MLX en 8 bits; el tamaño de pesos exacto no se infiere por la advertencia del recuento de parametros.
- Orientado a Apple Silicon (MLX), por lo que la inferencia corresponde a los chips M1, M2, M3, M4 y variantes Pro/Max/Ultra con memoria unificada. No se indica soporte para GPU NVIDIA ni CUDA.
- No se dispone de datos de VRAM exacta ni de memoria unificada minima recomendada; por el tamano del repositorio, un equipo con 8 GB de memoria unificada deberia poder cargar los pesos, pero es una estimacion no confirmada.
- Opciones de despliegue: `mlx-audio` (CLI y Python). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| luokelabs/Qwen3-ASR-1.7B-8bit | 1.7B (según nombre, no verificado) | no disponible | Apache 2.0 | Hugging Face, via mlx-audio | Conversion MLX 8-bit del modelo ASR de Qwen |
| Qwen/Qwen3-ASR-1.7B | 1.7B (según nombre) | no disponible | Apache 2.0 | Hugging Face | Modelo base original; formato no MLX |
| Alternativas ASR de 1-2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar |

## Limitaciones y advertencias

- La model card no detalla idiomas soportados; no asumir cobertura multilingue ni castellano sin consultar la ficha del modelo base.
- No hay benchmarks publicados en la informacion disponible, por lo que no se puede afirmar el nivel de calidad de la transcripcion.
- Riesgo de alucinacion y errores en audio con ruido, acentos o vocabulario tecnico propios de modelos ASR: no cuantificado en la documentacion.
- Es una cuantizacion a 8 bits; previsiblemente hay una perdida de calidad respecto al modelo original, aunque no se documenta su magnitud.
- Compatibilidad restringida a MLX/Apple Silicon; no hay soporte documentado para CUDA ni para librerias de inferencia habituales en servidores Linux con GPU.
- No se especifican sesgos conocidos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversion conviene verificar tambien los terminos del modelo base.
- El recuento de parametros es el del nombre del modelo, no verificado; no inferir VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-8bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo de referencia en la model card: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-8bit
