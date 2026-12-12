# mlx-community/Irodori-TTS-v5-Small-MF-8bit

## Resumen

Irodori-TTS-v5-Small-MF-8bit es una conversión al formato MLX del modelo de síntesis de voz Aratako/Irodori-TTS-v5-Small-MF, publicada por la comunidad mlx-community. Se trata de un sistema text-to-speech (TTS) orientado al idioma japonés que emplea una arquitectura de clonación de voz por referencia: el usuario proporciona un audio de referencia (`ref_audio`) y el modelo genera habla con las características de esa voz a partir del texto de entrada. La conversión a MLX permite ejecutar la inferencia de forma nativa en hardware Apple Silicon (chips M-series), aprovechando la aceleración unificada de memoria y GPU de estos equipos.

El modelo cuenta con aproximadamente 1.194 millones de parámetros (1,19 mil millones) según los pesos en safetensors, y se distribuye cuantizado a 8 bits, lo que reduce el tamaño del repositorio a unos 2,0 GB. La librería de referencia es mlx-audio en su versión 0.6.5, que expone tanto una interfaz de línea de comandos como una API de Python para generar audio.

Es relevante para desarrolladores que necesitan integrar TTS en japonés en aplicaciones locales sobre macOS sin depender de servicios en la nube, aunque la información pública disponible sobre el modelo base (datos de entrenamiento, licencia, benchmarks) es muy limitada, lo que condiciona su evaluación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con clonación por audio de referencia; detalles no publicados) |
| Parametros totales | 1.194.246.705 (~1,19 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta versión); el modelo base puede ofrecer otras, no disponible |
| Idiomas soportados | japonés (según tags); lista completa no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx-audio 0.6.5 |
| Tamano del repositorio | 2,0 GB |
| Modelo base | Aratako/Irodori-TTS-v5-Small-MF |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo base Aratako/Irodori-TTS-v5-Small-MF en la documentación proporcionada. Por el patrón de uso (entrada de texto más un audio de referencia y salida de audio), se trata de un sistema TTS de clonación de voz zero-shot o few-shot, pero no se detallan el tipo de backbone (transformer, difusión, VITS, etc.), el codificador de voz ni el vocoder empleado.

Tampoco hay datos sobre el volumen de tokens o horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino preferencial. La única información técnica concreta es la conversión a MLX realizada con mlx-audio 0.6.5, que implica una cuantización a 8 bits de los pesos originales para su ejecución en Apple Silicon.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en japonés.
- Clonación de voz mediante audio de referencia (`ref_audio`), lo que permite imitar el timbre y estilo de una muestra proporcionada.
- Generación de audio por línea de comandos mediante `python -m mlx_audio.tts.generate`.
- Generación de audio por API de Python mediante `generate_audio(...)`.
- Ejecución local en hardware Apple Silicon gracias al backend MLX.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada distinto de la referencia ni modo de razonamiento.

## Casos de uso

- Doblaje y locución local en japonés: generar pistas de voz para vídeos o podcasts usando una muestra de referencia del locutor deseado, sin enviar datos a servicios externos.
- Prototipado de asistentes de voz en macOS: integrar la API de Python de mlx-audio en una aplicación de escritorio que sintetice respuestas en japonés en tiempo real.
- Accesibilidad: convertir texto en audio para lectores de pantalla o aplicaciones de apoyo a personas con discapacidad visual, aprovechando la ejecución local y la privacidad que ello implica.
- Generación de audiolibros o contenido educativo en japonés: clonar una voz consistente a partir de una referencia y sintetizar capítulos completos por lotes.
- Pruebas de UX de producto: crear maquetas de interfaces conversacionales con voz japonesa antes de contratar un servicio TTS en la nube.
- Investigación en TTS y clonación de voz: servir como base cuantizada y ligera para experimentos de evaluación o ajuste fino sobre Apple Silicon.
- Automatización de contenido multilingüe (con japonés como idioma de salida): generar variantes de audio para mercados japoneses dentro de pipelines de publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: al tratarse de un modelo de ~1,19 mil millones de parámetros en 8 bits, los pesos ocupan aproximadamente 1,2 GB; con overhead de runtime se recomienda reservar al menos 2-3 GB de memoria unificada.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPUs NVIDIA ni para CPU x86 convencional.
- Cabe en equipos consumer Apple: sí, en cualquier Mac con chip M-series y 8 GB o más de memoria unificada.
- Despliegue: exclusivamente mediante mlx-audio (CLI o Python). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo TTS y no un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones suficientes del modelo base para establecer una comparación rigurosa con alternativas de TTS japonés (por ejemplo, modelos de la familia Style-Bert-VITS2, Voicevox o sistemas TTS multilingües). Se indica "no disponible".

## Limitaciones y advertencias

- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; es un riesgo relevante para producción.
- La información sobre el modelo base (arquitectura, datos de entrenamiento, evaluación) es muy escasa, lo que dificulta validar su calidad y sesgos.
- El idioma principal documentado es el japonés; el rendimiento en otros idiomas no está verificado.
- Al ser un modelo de clonación de voz, existe riesgo de uso indebido (suplantación de identidad, deepfakes de audio); se recomienda aplicar controles de consentimiento y marcas de agua.
- Riesgo de artefactos o pronunciación incorrecta en textos con nombres propios, siglas o caracteres poco frecuentes, no cuantificado por falta de benchmarks.
- La cuantización a 8 bits puede degradar ligeramente la calidad del audio respecto al modelo original en punto flotante.
- Dependencia de hardware Apple Silicon: no es desplegable en infraestructura GPU estándar sin reconversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Irodori-TTS-v5-Small-MF-8bit
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
