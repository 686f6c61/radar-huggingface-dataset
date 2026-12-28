# Adribichu/Applio

## Resumen

Applio es una herramienta de conversión de voz (voice-to-voice) de código abierto, distribuida en el repositorio de Hugging Face `Adribichu/Applio` como espejo del proyecto Applio (IAHispano). Resuelve el problema de transformar una grabación de voz de entrada en la voz de un hablante objetivo manteniendo el contenido lingüístico y la prosodia, mediante modelos de conversión de voz basados en RVC (Retrieval-based Voice Conversion) y VITS.

El repositorio ocupa 128,4 GB e incluye pesos en formato ONNX, además de referencias a datos de entrenamiento del corpus público CSTR-Edinburgh/vctk y al modelo base `lj1995/VoiceConversionWebUI`. Está publicado bajo licencia MIT y su pipeline declarado es `audio-to-audio`. El repositorio no registra descargas ni valoraciones en el momento de la consulta.

Su relevancia actual radica en que ofrece un pipeline completo y accesible (interfaz Gradio, scripts de instalación para Windows, Linux y macOS, y notebooks de Google Colab) para entrenar y ejecutar modelos de conversión de voz de alta calidad sin depender de servicios propietarios, con la advertencia explícita de que el uso de voces de terceros exige consentimiento y cumplimiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC (Retrieval-based Voice Conversion) y VITS para conversión de voz; pesos en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible; el repositorio incluye una variante cuantizada del modelo base (`base_model:quantized:lj1995/VoiceConversionWebUI`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (con variante cuantizada del modelo base) |

## Arquitectura y entrenamiento

Applio emplea las arquitecturas RVC (Retrieval-based Voice Conversion) y VITS aplicadas a la tarea de conversión de voz a voz: se extraen representaciones del contenido lingüístico y de la prosodia del audio de entrada y se sintetizan con las características timbrales del hablante objetivo. Los pesos se distribuyen en formato ONNX, lo que permite inferencia portable en distintos backends de ejecución. El modelo base declarado es `lj1995/VoiceConversionWebUI`, con una variante cuantizada del mismo.

El autor indica que los modelos oficiales de Applio se han entrenado con conjuntos de datos de uso público como VCTK (CSTR-Edinburgh/vctk). La model card no proporciona detalles sobre el número de tokens o horas de audio, la composición completa del dataset, ni sobre procesos de ajuste como RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La herramienta incluye scripts de instalación, una interfaz Gradio y utilidades de monitorización con TensorBoard para el entrenamiento.

## Capacidades

- Conversión de voz a voz (audio-to-audio) manteniendo el contenido lingüístico del audio de entrada.
- Síntesis de voz con el timbre y las características del hablante objetivo.
- Entrenamiento y ajuste de modelos de conversión de voz propios con datos del usuario.
- Ejecución mediante interfaz web Gradio, scripts por sistema operativo y notebooks de Google Colab (con y sin interfaz).
- Soporte de plugins para ampliar funcionalidades.
- Inferencia con pesos en ONNX, con variante cuantizada del modelo base.
- No disponible: tool calling, function calling, razonamiento multi-paso, visión, audio de entrada como texto o capacidades multilingües declaradas explícitamente.

## Casos de uso

- Doblaje y localización de contenido audiovisual: el modelo permite sustituir la voz de un hablante por otra voz manteniendo el contenido, útil para doblaje de bajo presupuesto o prototipado de personajes.
- Creación de personajes para videojuegos y animación: entrenamiento de voces específicas con datasets propios y generación de líneas de diálogo consistentes con el personaje.
- Producción musical y covers vocales: transformación de pistas vocales grabadas por el usuario hacia el timbre de otro cantante o personaje, con fines creativos y sujeto a derechos.
- Privacidad de la voz en grabaciones: sustitución de la voz original por una voz sintética antes de publicar entrevistas, testimonios o material educativo.
- Investigación en conversión de voz: el repositorio ONNX y las referencias a VCTK permiten reproducir y evaluar modelos RVC/VITS en entornos académicos.
- Automatización de accesibilidad y audiolibros: generación de narraciones con una voz objetivo a partir de lecturas del propio usuario, con control de estilo y cadencia.
- Integración en pipelines de procesamiento de audio: uso de los pesos ONNX en servicios propios de conversión de voz dentro de flujos de producción de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo RVC/VITS concreto y de la longitud del audio; el repositorio ocupa 128,4 GB en disco).
- GPU recomendadas: no especificadas en la model card. El proyecto se distribuye con notebooks de Google Colab, lo que sugiere ejecución en GPU con CUDA; no se detallan modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; la disponibilidad de ejecución vía Colab y ONNX indica que puede ejecutarse en gamas medias, pero el autor no publica requisitos mínimos.
- Opciones de despliegue: interfaz Gradio local (scripts `run-applio` para Windows, Linux y macOS), notebooks de Google Colab con y sin interfaz, ejecución de inferencia con pesos ONNX y utilidades de TensorBoard para monitorización.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con modelos alternativos de conversión de voz; los datos de parámetros, contexto y rendimiento de Applio tampoco están detallados. Comparativa: no disponible.

## Limitaciones y advertencias

- El autor advierte de que el uso de Applio es responsabilidad exclusiva del usuario y debe respetar derechos de autor, propiedad intelectual y privacidad; el material procesado debe ser propio o contar con permiso explícito.
- Riesgo de uso indebido para suplantación de identidad o creación de contenido engañoso; el proyecto declara no respaldar actividades que perjudiquen a personas o entidades.
- La licencia MIT permite uso comercial, pero el autor solicita contactar con `support@applio.org` para garantizar un uso ético y recuerda que el audio generado debe cumplir la normativa de derechos aplicable.
- No se detallan sesgos conocidos, tasas de alucinación ni límites de idioma en la información disponible.
- El repositorio `Adribichu/Applio` tiene 0 descargas y 0 likes, lo que indica que es una réplica o distribución sin validación comunitaria; conviene contrastar con el repositorio oficial de IAHispano antes de usarlo en producción.
- El tamaño de 128,4 GB implica requisitos significativos de almacenamiento y ancho de banda, y la ausencia de benchmarks impide estimar la calidad objetiva de la conversión.
- La documentación no especifica requisitos mínimos de hardware, latencia ni throughput; es necesario validarlos en el entorno de destino antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Adribichu/Applio
- Sitio web: https://applio.org
- Documentación: https://docs.applio.org
- Playground: https://applio.org/playground
- Repositorio GitHub: https://github.com/IAHispano/Applio
- Plugins: https://github.com/IAHispano/Applio-Plugins
- Pesos compilados: https://huggingface.co/IAHispano/Applio/tree/main/Compiled
- Discord: https://discord.gg/urxFjYmYYh
- Google Colab (UI): https://colab.research.google.com/github/iahispano/applio/blob/master/assets/Applio.ipynb
- Google Colab (No UI): https://colab.research.google.com/github/iahispano/applio/blob/master/assets/Applio_NoUI.ipynb
- Modelo base: https://huggingface.co/lj1995/VoiceConversionWebUI
- Dataset VCTK: https://huggingface.co/datasets/CSTR-Edinburgh/vctk
- Donaciones: https://ko-fi.com/iahispano
