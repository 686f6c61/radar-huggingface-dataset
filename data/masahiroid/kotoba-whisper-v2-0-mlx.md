# masahiroid/kotoba-whisper-v2.0-mlx

## Resumen

kotoba-whisper-v2.0-mlx es una conversión no oficial al formato MLX de kotoba-whisper-v2.0, un modelo de reconocimiento automático del habla (ASR) especializado en japonés desarrollado por Kotoba Technologies sobre la arquitectura Whisper de OpenAI. La conversión la mantiene el usuario comunitario masahiroid y su objetivo es permitir la inferencia eficiente del modelo en equipos con Apple Silicon (serie M) mediante el framework MLX de Apple.

El modelo resuelve el problema de la transcripción de audio en japonés con mayor precisión que los Whisper genéricos, al haber sido ajustado específicamente sobre datos en ese idioma. Al estar convertido a MLX con precisión float16, se puede ejecutar localmente en un Mac sin necesidad de GPU dedicada, lo que facilita flujos de trabajo de transcripción offline y privada.

Es relevante ahora porque el ecosistema MLX está creciendo rápidamente como vía para ejecutar modelos de IA en hardware Apple, y esta conversión ofrece una alternativa ligera (repo de 1,5 GB) para tareas de subtitulado, actas de reuniones y transcripción de contenido en japonés. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | float16 (unica precision publicada en esta conversion) |
| Idiomas soportados | japones (principal), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (remapeo desde pesos en formato Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder entrenado para transcripcion y traduccion de voz, que procesa audio en ventanas de 30 segundos y genera texto de forma autorregresiva. Esta version concreta no introduce cambios arquitectonicos; es una conversion de pesos del modelo kotoba-tech/kotoba-whisper-v2.0 al formato MLX, realizada con el script de conversion del repositorio mlx-examples, con precision float16.

El modelo base fue desarrollado por Kotoba Technologies mediante ajuste fino de Whisper sobre datos en japonés, con el objetivo de mejorar la precision en ese idioma frente al modelo original. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion comunitaria no ha realizado entrenamiento adicional: solo remapea los pesos y los empaqueta para MLX.

## Capacidades

- Transcripcion de voz a texto (ASR) en japones, con soporte secundario de ingles.
- Generacion de transcripciones con marcas de tiempo a nivel de segmento (comportamiento estandar de Whisper via mlx-whisper).
- Procesamiento de audio en ventanas de 30 segundos, con concatenacion de segmentos para audios largos.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, function calling, agentes ni vision en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Subtitulado de video en japones: el modelo transcribe pistas de audio y devuelve segmentos con marcas de tiempo, utiles para generar ficheros de subtitulos en pipelines de postproduccion.
- Actas de reuniones: transcripcion de grabaciones de reuniones en japones ejecutada localmente en un Mac, lo que evita enviar audio confidencial a servicios externos.
- Transcripcion de podcasts y entrevistas: procesamiento por lotes de audios largos divididos en segmentos de 30 segundos, con salida de texto continuo.
- Herramientas de accesibilidad: generacion de transcripciones en tiempo casi real para contenido en japones destinado a personas con discapacidad auditiva.
- Investigacion en lingüistica computacional: obtencion de transcripciones de corpus orales en japones para analisis posterior, con la ventaja de ejecucion offline y reproducible.
- Prototipado rapido en Mac: desarrolladores que quieren integrar ASR japones en una aplicacion de escritorio sin configurar infraestructura GPU, usando mlx-whisper como dependencia unica.
- Traduccion asistida de audio japones: combinado con un modelo de traduccion, la transcripcion sirve como primer paso de un pipeline de subtitulado multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 1,5 GB en float16, por lo que se necesita aproximadamente esa cantidad de memoria unificada mas el overhead del runtime de MLX.
- GPU recomendadas: Apple Silicon de la serie M (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA ni AMD.
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; los modelos con mas memoria permiten procesar audios mas largos con mayor comodidad.
- Opciones de despliegue: mlx-whisper (libreria oficial para MLX); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kotoba-whisper-v2.0-mlx | no disponible | ventana de 30 s (Whisper) | ja, en | Apache 2.0 | Hugging Face, formato MLX |
| kotoba-tech/kotoba-whisper-v2.0 | no disponible | ventana de 30 s (Whisper) | ja, en | Apache 2.0 | Hugging Face, formato original |
| openai/whisper-large-v3 | 1.550 M | ventana de 30 s (Whisper) | multilingue (99 idiomas) | Apache 2.0 | Hugging Face, multiples formatos |
| openai/whisper-small | 244 M | ventana de 30 s (Whisper) | multilingue (99 idiomas) | Apache 2.0 | Hugging Face, multiples formatos |

La comparativa se limita a datos publicos de los modelos citados; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada para establecer diferencias de precision entre ellos.

## Limitaciones y advertencias

- Es una conversion no oficial: no cuenta con el respaldo de Kotoba Technologies ni de OpenAI, y su mantenimiento depende de un unico autor comunitario.
- Solo se ha publicado la precision float16; no hay variantes cuantizadas a 8 o 4 bits en este repositorio.
- El modelo esta especializado en japones; su rendimiento en otros idiomas, incluido el ingles, puede ser inferior al de Whisper multilingue.
- Como todo modelo ASR, puede producir errores de transcripcion en audio con ruido, acentos marcados, solapamiento de hablantes o terminologia especializada.
- Riesgo de alucinacion: Whisper puede generar texto no presente en el audio en segmentos silenciosos o de baja calidad, un comportamiento documentado en la familia Whisper.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de las dependencias (mlx-whisper, MLX).
- Requiere hardware Apple Silicon; no es desplegable en GPU NVIDIA ni en servidores x86 convencionales sin conversion adicional.
- No se documentan sesgos especificos en la informacion proporcionada, aunque los sesgos del corpus de entrenamiento del modelo base son heredados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/kotoba-whisper-v2.0-mlx
- Modelo base: https://huggingface.co/kotoba-tech/kotoba-whisper-v2.0
- Repositorio MLX: https://github.com/ml-explore/mlx
- mlx-whisper: https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Script de conversion: https://github.com/ml-explore/mlx-examples/blob/main/whisper/convert.py
- Herramienta de auditoria: https://github.com/masahiroid/model-audit-lite
