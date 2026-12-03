# enrey/Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF es una cuantizacion en formato GGUF del checkpoint fusionado RU-Stress-CF publicado por el usuario siriusfreak, a su vez derivado del modelo base Qwen3-TTS-12Hz-1.7B-Base del equipo Qwen. El modelo resultante es un sistema de sintesis de voz (text-to-speech) especializado en ruso, con un ajuste fino orientado a la correcta colocacion del acento lexico en palabras rusas, un problema clasico en TTS para este idioma debido a la ausencia de marcas de estres en la ortografia estandar. El autor de esta conversion es el usuario enrey.

La relevancia de esta publicacion es practica: permite ejecutar un modelo TTS de 1,73 mil millones de parametros en hardware modesto mediante llama.cpp, sin necesidad de GPU de datacenter. La cuantizacion Q4_K_M reduce el peso del componente talker a aproximadamente 1,04 GB, mientras que el proyector de audio se mantiene en Q8_0 tomado del modelo base original. El modelo esta pensado para inferencia con la herramienta `llama-tts` y requiere un WAV de referencia para el hablante, lo que lo situa en la categoria de TTS zero-shot con clonacion de voz por referencia.

El modelo conserva la licencia Apache 2.0 del linaje Qwen3-TTS, lo que facilita su integracion en productos comerciales, aunque el autor remite a las notas de licencia y datos del checkpoint upstream para los creditos de entrenamiento y advierte sobre el origen de parte de los textos de entrenamiento. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo TTS con componente talker y proyector de audio), cuantizado para llama.cpp |
| Parametros totales | 1.733.157.888 (1,73 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (talker) y Q8_0 (proyector de audio mmproj) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo Q4_K_M de 1.035.965.344 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-TTS en su variante de 12 Hz y 1,7 B de parametros, que combina un componente generativo de tipo talker con un proyector de audio que transforma las representaciones internas en tokens acusticos. La conversion realizada por enrey parte del checkpoint fusionado de siriusfreak, lo convierte a BF16 GGUF y cuantiza el talker a Q4_K_M usando llama.cpp build b11120, manteniendo el proyector de audio en Q8_0 procedente del modelo base Qwen3-TTS-12Hz-1.7B-Base.

El ajuste fino RU-Stress-CF esta orientado especificamente al estres lexico del ruso: el modelo acepta marcas de acento (U+0301) tras la vocal tonica para forzar la pronunciacion correcta. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO en el checkpoint upstream. El autor remite a las notas de licencia y datos del repositorio de siriusfreak para los creditos de entrenamiento.

## Capacidades

- Sintesis de voz (text-to-speech) en ruso a partir de texto plano.
- Control explicito del acento lexico mediante la insercion del caracter U+0301 tras la vocal tonica.
- Clonacion de voz zero-shot mediante un archivo WAV de referencia del hablante (`--tts-speaker-file`).
- Generacion de audio a 12 Hz de frecuencia de tokens acusticos, segun la denominacion del modelo base.
- Inferencia local mediante llama.cpp a traves de la herramienta `llama-tts`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje general).
- Capacidades multilingues: limitadas al ruso.
- Capacidades especiales: marcado de estres lexico, unica funcion diferencial frente al modelo base.

## Casos de uso

- Audiolibros y narracion en ruso: el modelo permite generar locuciones con acento lexico correcto insertando marcas U+0301 en palabras ambiguas, lo que reduce errores de pronunciacion tipicos en homografos como "замо́к" frente a "за́мок".
- Asistentes de voz para aplicaciones en ruso: integracion en pipelines de sintesis para respuestas habladas, ejecutable en CPU o GPU consumer gracias al tamano reducido del GGUF Q4_K_M.
- Accesibilidad para hablantes de ruso: conversion de texto a voz en lectores de pantalla y herramientas de asistencia, con la ventaja de un modelo local sin dependencia de servicios en la nube.
- Prototipado de productos de voz: el formato GGUF y la compatibilidad con llama.cpp permiten iterar rapidamente en entornos de desarrollo sin infraestructura GPU dedicada.
- Clonacion de voz para contenido personalizado: uso del WAV de referencia para generar locuciones con una voz concreta en aplicaciones de formacion, doblaje o marketing.
- Investigacion en TTS para ruso: banco de pruebas para estudiar el efecto del marcado de estres en la calidad de sintesis y comparar con el modelo base sin ajuste.
- Generacion de material educativo de idiomas: produccion de ejemplos de pronunciacion con acentuacion explicita para estudiantes de ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,04 GB, por lo que la inferencia cabe holgadamente en GPUs con 4 GB o mas de VRAM, sumando el proyector de audio Q8_0.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien es viable en CPU gracias a llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp mediante la herramienta `llama-tts`, con el proyector mmproj-Qwen3-TTS-12Hz-1.7B-Base-Q8_0.gguf y un WAV de referencia. No se documentan otras opciones como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF (este) | 1,73 B | no disponible | ru | Apache 2.0 | GGUF Q4_K_M | Ajuste de estres lexico, clonacion por referencia |
| Qwen3-TTS-12Hz-1.7B-Base | 1,73 B | no disponible | multilingue (segun modelo base) | Apache 2.0 | safetensors | Modelo base sin ajuste de estres en ruso |
| siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf | 1,73 B | no disponible | ru | Apache 2.0 | safetensors | Checkpoint fusionado original, sin cuantizar |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en ruso; no debe esperarse calidad en otros idiomas.
- Requiere insertar manualmente las marcas de estres (U+0301) para aprovechar su funcion diferencial; sin ellas el comportamiento puede degradarse respecto al modelo base.
- Necesita un WAV de referencia del hablante para la clonacion de voz, lo que anade un paso de preparacion y puede condicionar la calidad del resultado.
- Riesgo de alucinacion acustica y artefactos de pronunciacion, especialmente en palabras no vistas durante el ajuste fino.
- La cuantizacion Q4_K_M puede introducir perdida de calidad respecto al checkpoint original en safetensors; no se han publicado evaluaciones comparativas.
- El autor advierte sobre el origen de parte de los textos de entrenamiento del checkpoint upstream y remite a sus notas de licencia y datos; conviene revisarlas antes de un uso comercial.
- No se documentan sesgos especificos, pero al ser un modelo de voz puede reproducir sesgos de los datos de entrenamiento en cuanto a genero, edad o procedencia de los hablantes de referencia.
- La licencia Apache 2.0 del linaje Qwen3-TTS permite uso comercial, pero la cadena de derivaciones (siriusfreak, enrey) debe verificarse en cada repositorio.
- No se dispone de informacion sobre latencia, throughput ni limites de longitud de texto de entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/enrey/Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF
- Modelo base (checkpoint fusionado): https://huggingface.co/siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf
- Notas de licencia y datos del upstream: https://huggingface.co/siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf#license-and-data
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Proyector de audio Q8_0: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF/blob/ca27d74bc954b73dadab5b71ca265d87fc861a7c/mmproj-Qwen3-TTS-12Hz-1.7B-Base-Q8_0.gguf
- Release de llama.cpp b11120: https://github.com/ggml-org/llama.cpp/releases/tag/b11120
