# gguf-org/cantonese-tinyasr-gguf

## Resumen

`gguf-org/cantonese-tinyasr-gguf` es una cuantización en formato GGUF del modelo de reconocimiento automático del habla `TelegramMessenger/TinyASR`, publicada por `gguf-org` y orientada a transcripción de audio en cantonés. El modelo cuenta con aproximadamente 72,8 millones de parámetros y un tamaño de repositorio de 0,6 GB, lo que lo sitúa en la categoría de ASR ligero apto para ejecución local y despliegue en dispositivos con recursos limitados.

La ficha del modelo documenta un flujo de uso mediante línea de comandos (`ggk`) para transcripción de ficheros de audio y un modo servidor para generación de subtítulos en directo, lo que indica que el objetivo práctico es la integración en aplicaciones de captioning en tiempo real. La relevancia actual reside en la combinación de un modelo de tamaño reducido con un formato GGUF y kernels propios del ecosistema `gguf-org`, que facilitan la inferencia sin depender de GPUs de gran capacidad.

No obstante, la información pública disponible es escasa: no se detallan la arquitectura interna, la composición del dataset de entrenamiento, los idiomas oficialmente soportados ni resultados de benchmarks, por lo que varias especificaciones se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `TelegramMessenger/TinyASR`; orientado a reconocimiento automático del habla) |
| Parametros totales | 72.831.585 (~72,8 M) |
| Parametros activos | No es MoE / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se referencia el fichero `cantonese-tinyasr-f8_e4m3.gguf`, lo que sugiere al menos un formato de punto flotante de 8 bits FP8 E4M3; no se listan otras variantes) |
| Idiomas soportados | Cantonés (según el nombre del repositorio); lista oficial de idiomas no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión a GGUF del modelo base `TelegramMessenger/TinyASR`, del que no se proporciona información detallada sobre arquitectura interna, número de capas, dimensiones de atención ni mecanismo de codificación del audio. Por el nombre del modelo base y la tarea inferida (reconocimiento automático del habla), se trata de un modelo ASR compacto de unos 72,8 millones de parámetros.

No se documentan el volumen de tokens o de horas de audio utilizadas en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se indica si el modelo incorpora decodificación especulativa, atención lineal u otras optimizaciones. La única innovación técnica explícitamente mencionada en la ficha es el uso del motor `gu`/`gk` («pig engine - the new gguf compute kernels») para la ejecución de los kernels de cómputo GGUF.

## Capacidades

- Reconocimiento automático del habla (ASR) en cantonés, según el nombre del repositorio.
- Transcripción de ficheros de audio a texto mediante línea de comandos.
- Modo servidor para generación de subtítulos en directo (`--serve --port`).
- Integración con una interfaz web de subtítulos (`caption.gguf.org`).
- Ejecución mediante kernels propios de GGUF (`gk`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento explícito.
- No se detallan capacidades multilingües más allá del cantonés.

## Casos de uso

- **Subtitulado en directo de vídeos o streaming en cantonés**: el modelo puede lanzarse en modo servidor (`ggk -m cantonese-tinyasr-f8_e4m3.gguf --serve --port 8888`) y conectarse a la interfaz `caption.gguf.org` para generar subtítulos en tiempo real, aprovechando su tamaño reducido para mantener latencia baja en hardware modesto.
- **Transcripción por lotes de archivos de audio**: mediante el comando `ggk -m cantonese-tinyasr-f8_e4m3.gguf --audio input.mp3 -o out.txt` se pueden procesar grabaciones de forma local, lo que resulta adecuado para archivado de reuniones o entrevistas en cantonés sin enviar datos a servicios en la nube.
- **Procesamiento en el borde (edge) o en dispositivos sin GPU dedicada**: con ~72,8 M de parámetros y un repositorio de 0,6 GB, el modelo puede ejecutarse en equipos de consumo o en servidores pequeños, útil para aplicaciones de dictado o transcripción en entornos con privacidad estricta.
- **Accesibilidad para contenido audiovisual en cantonés**: integración en reproductores o plataformas que necesiten generar pistas de subtítulos automáticas para vídeos en esta lengua, reduciendo la dependencia de APIs externas.
- **Pipelines de análisis de llamadas o atención al cliente**: transcripción local de conversaciones telefónicas o de voz en cantonés para su posterior indexación o análisis, con la ventaja de que los datos no salen del entorno controlado.
- **Prototipado e investigación en ASR de bajo coste**: el formato GGUF y los kernels `gk` permiten experimentar con cuantización FP8 E4M3 y medir el impacto en precisión y rendimiento en un modelo ASR pequeño, como banco de pruebas para técnicas de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. Con ~72,8 M de parámetros y un fichero de pesos en FP8 E4M3, la huella de pesos sería del orden de decenas de megabytes, por lo que el modelo debería caber holgadamente en GPUs de consumo; sin embargo, no se proporcionan cifras oficiales.
- **GPU recomendadas**: no disponible. Por tamaño, sería ejecutable en GPUs de gama media y baja, pero la ficha no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- **¿Cabe en consumer GPU?**: previsiblemente sí, dado el tamaño reducido, aunque no se documenta confirmación oficial.
- **Opciones de despliegue**: ejecución mediante `ggk` (kernels GGUF de `gguf-org`) en modo CLI y en modo servidor HTTP con `--serve --port`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (no se detallan alternativas ASR en cantonés ni sus métricas). Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- **Licencia GPL-3.0**: es una licencia copyleft fuerte; el uso comercial es posible, pero implica obligaciones de distribución del código fuente derivado, lo que debe evaluarse antes de integrarlo en productos propietarios.
- **Idioma limitado**: el repositorio indica cantonés, pero no se ofrece la lista oficial de idiomas soportados ni métricas por idioma.
- **Riesgo de alucinación en ASR**: no se documentan tasas de error (WER/CER) ni comportamiento ante audio ruidoso, acentos o habla superpuesta.
- **Información técnica incompleta**: no se detallan arquitectura, datos de entrenamiento, contexto ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- **Dependencia del ecosistema `gk`**: el flujo de uso documentado depende de los kernels `gk` de `gguf-org`, lo que puede limitar la portabilidad a otros runners GGUF.
- **Modelo base de terceros**: la licencia y condiciones del modelo base `TelegramMessenger/TinyASR` deben verificarse por separado, ya que la ficha solo refleja la licencia GPL-3.0 de la conversión.
- **Sesgos**: no se documentan sesgos conocidos.

## Enlaces

- [Hugging Face: gguf-org/cantonese-tinyasr-gguf](https://huggingface.co/gguf-org/cantonese-tinyasr-gguf)
- [Modelo base: TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- [Pig engine - gguf compute kernels (gk)](https://github.com/gguf-io/gk)
- [Frontend de subtítulos: caption.gguf.org](https://caption.gguf.org)
- [Repositorio gguf-desktop (imagen de referencia)](https://raw.githubusercontent.com/gguf-org/gguf-desktop/master/mask.jpg)
