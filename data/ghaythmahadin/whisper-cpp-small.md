# GhaythMahadin/whisper.cpp-small

## Resumen

Whisper Small (GGUF, `small.bin`) es una réplica del archivo `ggml-small.bin` del proyecto `ggerganov/whisper.cpp`, publicada por el usuario GhaythMahadin como copia de respaldo para un uso local concreto (el motor de «مرصد التحقق», un verificador en arabe). Se trata del clasico modelo de reconocimiento automatico del habla (ASR) Whisper de OpenAI en su variante "small", convertido al formato GGML propio de `whisper.cpp` para ejecucion eficiente en CPU y GPU de consumo.

El modelo resuelve la transcripcion de audio a texto y la traduccion de audio a ingles sobre multiples idiomas, con un tamano manejable (alrededor de 0,5 GB en disco) que permite desplegarlo en portatiles y equipos sin GPU dedicada. Su relevancia actual es practica: es una pieza fundamental del ecosistema Whisper offline, ampliamente integrada en herramientas como `whisper.cpp`, Ollama y servidores locales de transcripcion.

El repositorio no aporta documentacion tecnica adicional a la del proyecto upstream, no declara idiomas soportados de forma explicita en la metadata y registra 0 descargas y 0 likes en el momento de la consulta. Se recomienda entenderlo como un espejo del artefacto oficial, no como un modelo afinado con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 244 millones (aprox., variante small de Whisper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (contexto de entrada estandar de Whisper) |
| Tipos de cuantizacion | F16 GGML/GGUF (`ggml-small.bin`); otras conversiones disponibles en el repo upstream |
| Idiomas soportados | no disponibles en la metadata del repo (Whisper small upstream cubre ~99 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGML/GGUF (`ggml-small.bin`) |

## Arquitectura y entrenamiento

Arquitectura transformer encoder-decoder tipica de la familia Whisper, con un encoder que procesa la melodogia log-Mel en ventanas de 30 segundos y un decoder autoregresivo que emite tokens de texto. La variante "small" dispone de 12 capas en encoder y 12 en decoder, con dimension de modelo 768 y 12 cabezas de atencion, para un total de aproximadamente 244 millones de parametros.

Los datos de entrenamiento corresponden al pipeline original de Whisper (680.000 horas de audio etiquetado, mezcla de datos supervisados y pseudoetiquetados). En este repositorio concreto no se documenta ningun afinado adicional: la informacion proporcionada indica que es una copia del archivo oficial `ggml-small.bin` de `ggerganov/whisper.cpp`, con un SHA-256 verificable (`1be3a9b2063867b937e64e2ec7483364a79917e157fa98c5d94b5c1fffea987b`).

## Capacidades

- Transcripcion de audio a texto (ASR) en multiples idiomas.
- Traduccion de audio a texto en ingles.
- Deteccion automatica de idioma del audio de entrada.
- Procesamiento de audio en ventanas de 30 segundos con deslizamiento para audios largos.
- Segmentacion temporal del texto transcrito (timestamps por segmento).
- Ejecucion en CPU y GPU via `whisper.cpp` (backend GGML/GGUF).
- No dispone de tool calling, capacidades de agentes ni modo thinking.
- No soporta vision ni entrada de imagen.

## Casos de uso

- Transcripcion local de reuniones y entrevistas: ejecucion offline en portatil usando `whisper.cpp` con CPU o GPU integrada, sin enviar audio a servicios en la nube y con coste cero por minuto procesado.
- Subtitulado automatico de videos: generacion de ficheros SRT/VTT con marcas temporales para contenidos en castellano y otros idiomas, integrrable en pipelines de edicion.
- Asistentes de voz personales: reconocimiento de comandos de voz en aplicaciones de escritorio o domoticas que requieran baja latencia y privacidad.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo real de conversaciones o clases, desplegando el modelo en un servidor local con `whisper.cpp` server.
- Procesamiento de archivos historicos o confidenciales: audios medicos, legales o periodisticos que no pueden salir del entorno del cliente, donde el tamaño pequeño del modelo facilita el despliegue en infraestructura modesta.
- Integracion en aplicaciones moviles o embebidas: el tamano de ~0,5 GB y el formato GGML permiten su ejecucion en dispositivos con 2-4 GB de RAM.
- Traduccion aproximada de audio en otro idioma a ingles: util para resumen rapido de material audiovisual en idiomas minoritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 0,5-1 GB.
- Recomendado: cualquier CPU moderna con al menos 2 GB de RAM libre; GPU opcional (CUDA, Metal, Vulkan, OpenCL) mediante `whisper.cpp`.
- Compatible con GPU de consumo: RTX 3060, RTX 4090, Apple Silicon (M1/M2/M3), Raspberry Pi 4/5 con quantizacion adicional.
- Opciones de despliegue: `whisper.cpp` (CLI y servidor), `whisper.cpp` bindings Python, Ollama (con modelos Whisper disponibles), `whisper.cpp` server para API HTTP.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la plataforma (un small F16 en CPU moderna suele transcribir varias veces mas rapido que tiempo real, pero no hay dato oficial en el repo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Whisper Small (este repo) | 244 M | 30 s por ventana | MIT | GGML/GGUF | Espejo del archivo oficial `ggml-small.bin` |
| Whisper Base (`ggerganov/whisper.cpp`) | 74 M | 30 s por ventana | MIT | GGML/GGUF | Mas rapido, menor calidad |
| Whisper Medium (`ggerganov/whisper.cpp`) | 769 M | 30 s por ventana | MIT | GGML/GGUF | Mayor precision, ~1,5 GB en F16 |
| Faster-Whisper Small (`Systran/faster-whisper-small`) | 244 M | 30 s por ventana | MIT | CTranslate2 | Reimplementacion optimizada, velocidad superior en GPU |

## Limitaciones y advertencias

- El repositorio es una copia de respaldo sin documentacion tecnica propia; la metadata carece de idiomas soportados y pipeline.
- Sesgos conocidos: heredados de Whisper (peor rendimiento en idiomas de bajos recursos y en audio con ruido intenso).
- Riesgo de alucinacion en pasajes de silencio o musica, problema documentado en la familia Whisper.
- Ventana fija de 30 segundos por inferencia: audios largos requieren segmentacion previa y pueden perder contexto entre ventanas.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda usar el archivo oficial de `ggerganov/whisper.cpp` como fuente primaria para garantizar integridad.
- Solo esta disponible el formato GGML/GGUF en F16; no hay cuantizaciones Q4/Q5/Q8 en este repositorio concreto (aunque pueden obtenerse en el repo upstream).
- No se declaran evaluaciones de calidad en el repositorio; para produccion se recomienda replicar los benchmarks del proyecto Whisper original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GhaythMahadin/whisper.cpp-small
- Repositorio upstream de `whisper.cpp`: https://huggingface.co/ggerganov/whisper.cpp
- Proyecto `whisper.cpp` en GitHub: https://github.com/ggerganov/whisper.cpp
- Repositorio original de Whisper (OpenAI): https://github.com/openai/whisper
