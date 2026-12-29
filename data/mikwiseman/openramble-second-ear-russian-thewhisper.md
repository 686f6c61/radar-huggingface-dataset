# mikwiseman/openramble-second-ear-russian-thewhisper

## Resumen

OpenRamble Second Ear Russian TheWhisper es una cuantización en formato GGUF del modelo TheWhisper large-v3-turbo de TheStage AI, derivado a su vez de Whisper large-v3-turbo de OpenAI. Lo publica el usuario mikwiseman como experimento para Ramble, una aplicación de dictado para Mac, con el objetivo de actuar como una "segunda escucha" que revisa una transcripción en ruso y corrige palabras de las que el modelo principal no está seguro. No se ha reentrenado ni ajustado el modelo: únicamente se ha convertido a GGUF y se han redondeado los pesos grandes a 8 bits con las herramientas de transcribe.cpp 0.6.0.

El modelo tiene 808.904.208 parámetros y ocupa aproximadamente 0,9 GB en el repositorio, en un único archivo `second-ear-ru-thewhisper-Q8_0.gguf` de 886.385.216 bytes. Está especializado en reconocimiento automático de voz en ruso y se distribuye bajo licencia CC BY 4.0, heredada del modelo original de TheStage AI, con la parte de Whisper bajo licencia MIT de OpenAI.

Su relevancia es limitada pero concreta: muestra cómo un modelo ASR de pesos abiertos puede empaquetarse en GGUF y ejecutarse localmente en Apple silicon con 16 GB de memoria, sin enviar audio a la nube, integrándose en una arquitectura de doble pasada de reconocimiento para mejorar la precisión de dictado en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (large-v3-turbo), cuantizado a 8 bits en GGUF |
| Parametros totales | 808.904.208 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el modelo procesa ventanas de audio de hasta 30 s |
| Tipos de cuantizacion | Q8_0 (redondeo a 8 bits de los pesos grandes); no se enumeran otras variantes |
| Idiomas soportados | Ruso (ru); el modelo original soporta más idiomas, según la model card |
| Licencia | CC BY 4.0 (TheStage AI); Whisper bajo MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | GGUF (archivo `second-ear-ru-thewhisper-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de TheWhisper large-v3-turbo, una variante de Whisper large-v3-turbo de OpenAI, con arquitectura Transformer encoder-decoder orientada a reconocimiento automático de voz. La model card indica que TheStage AI entrenó el modelo original con ventanas de 10, 15 y 20 segundos, además de la ventana estándar de 30 segundos, lo que permite procesar audio corto con menor tiempo de cómputo a cambio de una precisión ligeramente menor.

El proceso de adaptación realizado por el autor de esta ficha ha sido exclusivamente de conversión: se tomó la revisión `07a0332a5a26e84f7fad1adf6336f31dff21f9dd` del 1 de diciembre de 2026 (archivo `model.safetensors` con SHA-256 `e64bba564f1a50277c1731e5b7a4722a8fa6c1bde0c3da4759f642dec0533002`) y se convirtió a GGUF redondeando los pesos grandes a 8 bits mediante transcribe.cpp 0.6.0. No hubo entrenamiento adicional, ajuste fino ni aprendizaje de nuevas capacidades. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz en ruso (transcripción de audio a texto).
- Funcionamiento como segunda pasada de verificación: el modelo revisa la transcripción de otro modelo y corrige palabras en las que este no es seguro.
- Procesamiento de ventanas de audio de hasta 30 segundos, con ventanas más cortas de 10, 15 y 20 segundos disponibles en el modelo original de TheStage AI.
- Ejecución local en Apple silicon sin envío de audio a la nube.
- Compatibilidad con programas basados en transcribe.cpp 0.6.0.
- Integración en la aplicación Ramble para Mac como opción "Another model for Russian" y ajuste "More accurate Russian".
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio más allá de ASR, ni modo de pensamiento.

## Casos de uso

- Dictado local en macOS: integración en la aplicación Ramble para transcribir dictados en ruso en el propio Mac, sin que el audio salga del dispositivo, usando el modelo como segunda escucha que corrige palabras dudosas.
- Verificación de transcripciones en entornos con ruido: el modelo escribe lo que escucha y Ramble solo acepta una palabra cuando el modelo principal también la reconoce, lo que reduce errores en grabaciones con ruido de fondo.
- Procesamiento por lotes de audio corto en ruso: con ventanas de 10, 15 y 20 segundos del modelo base, puede transcribir clips breves en menos tiempo que con la ventana de 30 segundos, útil en pipelines de audio segmentado.
- Automatización de transcripción en equipos con Apple silicon: al necesitar solo 16 GB de memoria y un archivo GGUF de 0,9 GB, puede desplegarse en Macs de gama alta para tareas internas de transcripción sin infraestructura de GPU dedicada.
- Desarrollo de aplicaciones de escritura por voz: sirve como componente ASR empaquetado en GGUF para integrarlo en programas propios basados en transcribe.cpp 0.6.0.
- Evaluación de cuantización Q8_0 en modelos Whisper: puede usarse como referencia para medir la pérdida de precisión al convertir a GGUF pesos de un modelo ASR grande.
- Herramientas de accesibilidad para usuarios rusohablantes: transcripción local de notas de voz y entradas por dictado en aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: alrededor de 0,9 GB para el archivo Q8_0, más la memoria de trabajo del motor de inferencia; la aplicación Ramble indica un requisito de 16 GB de memoria en Apple silicon.
- GPU recomendadas: no se especifican GPU de NVIDIA u otras marcas; el caso de uso documentado es Apple silicon.
- ¿Cabe en GPU de consumo? No hay datos sobre GPU de consumo; sí está diseñado para ejecutarse en Macs con Apple silicon y 16 GB de memoria.
- Opciones de despliegue: motores basados en transcribe.cpp 0.6.0 y la aplicación Ramble para Mac. No se documentan vLLM, llama.cpp, Ollama ni TGI para este archivo.
- Latencia y throughput: no se proporcionan cifras concretas; la model card indica que las ventanas de 10, 15 y 20 segundos tardan entre un tercio y la mitad del tiempo que la ventana de 30 segundos, y que Ramble las usa solo cuando el Mac es demasiado lento para la ventana de 30 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenRamble Second Ear Russian TheWhisper (este modelo) | 808.904.208 | Ventanas de audio de hasta 30 s (ventanas de 10, 15 y 20 s en el modelo base) | Q8_0 GGUF de TheWhisper large-v3-turbo para ruso | CC BY 4.0 (Whisper MIT) | Hugging Face, archivo GGUF |
| TheWhisper large-v3-turbo (TheStage AI) | No disponible | Ventanas de 10, 15, 20 y 30 s | Modelo base en safetensors para ASR | No disponible en la información proporcionada | Hugging Face |
| Whisper large-v3-turbo (OpenAI) | No disponible | Ventana estándar de 30 s | Modelo ASR multilingüe original | MIT (según la model card) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card advierte de que el modelo transcribe a todo el mundo que oye y a veces palabras que nadie dijo, especialmente con ruido. Por eso Ramble solo acepta una palabra cuando su modelo principal también la reconoce.
- Ventana fija de 30 segundos: el modelo examina medio minuto de audio independientemente de la duración del clip, lo que penaliza la latencia en audios cortos.
- Alcance idiomático restringido en este uso: Ramble lo emplea solo para ruso, aunque el modelo original conoce más idiomas.
- Restricción de licencia: CC BY 4.0 exige atribución; Whisper es MIT. La model card aclara que el encabezado interno del archivo GGUF solo menciona Whisper y su licencia, pero que prevalece lo indicado en la página del modelo.
- Endoso: TheStage AI no respalda OpenRamble, según la model card.
- Requisitos de plataforma: el uso documentado requiere Apple silicon y 16 GB de memoria; no hay datos de despliegue en otras plataformas.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no se documentan pruebas de robustez ni de producción.
- Restricciones de licencia para uso comercial: no se indica ninguna prohibición expresa en la información disponible, pero CC BY 4.0 requiere atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikwiseman/openramble-second-ear-russian-thewhisper
- Modelo base (TheStage AI): https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Modelo original (OpenAI): https://huggingface.co/openai/whisper-large-v3-turbo
- Aplicación Ramble: https://ramble.is
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
