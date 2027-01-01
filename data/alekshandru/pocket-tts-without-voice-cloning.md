# alekshandru/pocket-tts-without-voice-cloning

## Resumen

Pocket TTS es un sistema de síntesis de voz (text-to-speech) ligero desarrollado por Kyutai, distribuido y versionado en Hugging Face por el usuario alekshandru bajo el identificador `alekshandru/pocket-tts-without-voice-cloning`. Con 100 millones de parámetros y un enfoque de despliegue en CPU, resuelve el problema de generar voz natural sin depender de GPU ni de API externas: basta una instalación por pip y una llamada a función.

El modelo está pensado para inferencia en tiempo real con streaming de audio y baja latencia (aproximadamente 200 ms hasta el primer fragmento de audio), y es capaz de procesar entradas de texto de longitud ilimitada. Soporta seis idiomas (inglés, francés, alemán, portugués, italiano y español) y se distribuye con licencia CC-BY-4.0, lo que lo hace relevante para aplicaciones de accesibilidad, asistentes locales y despliegue en navegador sin infraestructura de servidor dedicada.

La variante publicada por alekshandru corresponde a una versión sin clonación de voz, según indica el propio identificador del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 100M |
| Parametros activos | no disponible |
| Longitud de contexto | texto de entrada de longitud ilimitada (streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés, francés, alemán, portugués, italiano, español |
| Licencia | CC-BY-4.0 (con condiciones de acceso adicionales) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, mecanismo de atención o componentes del decoder acústico). La model card describe un modelo de 100M de parámetros orientado a ejecución en CPU con streaming de audio, capaz de operar con dos núcleos de CPU y de alcanzar aproximadamente 6x tiempo real en un MacBook Air M4. Se menciona el uso de PyTorch 2.5+ como dependencia y la librería `pocket-tts` como framework de carga.

El repositorio original incluye código de entrenamiento (publicado en agosto de 2026) en el directorio `training/` del proyecto GitHub, lo que permite reentrenar modelos propios. No se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Existe un informe técnico y un paper asociados (arXiv:2509.06926) que presumiblemente contienen estos detalles.

## Capacidades

- Síntesis de voz a partir de texto en seis idiomas (inglés, francés, alemán, portugués, italiano y español).
- Streaming de audio con baja latencia (aproximadamente 200 ms hasta el primer fragmento).
- Procesamiento de entradas de texto de longitud ilimitada.
- Ejecución en CPU sin necesidad de GPU ni de la versión CUDA de PyTorch.
- Interfaz de línea de comandos (CLI) con comandos `generate`, `export-voice` y `serve`.
- API de Python para integración en aplicaciones.
- Catálogo de voces preentrenadas con licencias individuales documentadas.
- Variantes de mayor calidad para idiomas no ingleses con 24 capas (por ejemplo, `italian_24l`), a costa de mayor coste computacional.
- Posibilidad de ejecución en el navegador (implementaciones client-side).
- En esta variante concreta, no se incluye clonación de voz, a diferencia del modelo original de Kyutai.

## Casos de uso

- Accesibilidad web: integración en aplicaciones para lectura de contenido en voz alta en español, francés o italiano sin depender de servicios en la nube, aprovechando que el modelo corre en CPU y puede desplegarse en el propio dispositivo del usuario.
- Asistentes de voz locales: generación de respuestas habladas en asistentes embebidos o de escritorio donde no hay GPU disponible, gracias a los aproximadamente 200 ms de latencia hasta el primer fragmento de audio.
- Sistemas de megafonía y avisos automatizados: producción de mensajes de audio para transporte público, aeropuertos o comercios, con procesamiento de textos largos de forma continua gracias al soporte de entradas ilimitadas.
- Audiolibros y contenido narrativo: conversión de documentos extensos a audio con las voces preentrenadas del catálogo, usando el modo de streaming para reproducir mientras se genera.
- Integración en pipelines de CI/CD para pruebas de voz: generación automática de clips de audio en tests de integración de aplicaciones de voz, sin necesidad de infraestructura GPU.
- Aplicaciones en navegador: demos interactivas y herramientas educativas que sintetizan voz en el cliente, reduciendo costes de servidor y mejorando la privacidad al no enviar texto a terceros.
- Generación de contenido multilingüe: producción de locuciones en seis idiomas con un único modelo, útil para internacionalización de productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento mencionados en la model card son operativos: aproximadamente 6x tiempo real en un MacBook Air M4 usando dos núcleos de CPU, y aproximadamente 200 ms hasta el primer fragmento de audio en streaming.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo CPU; el modelo está diseñado para ejecutarse sin GPU. No se dispone de estimaciones de VRAM para ejecución en GPU.
- GPU recomendadas: no disponible; el diseño está optimizado para CPU.
- Cabe en cualquier equipo consumer: el modelo requiere únicamente CPU (dos núcleos según la documentación) y PyTorch 2.5+ sin build CUDA.
- Opciones de despliegue: CLI (`pocket-tts generate`, `pocket-tts serve`), API de Python, ejecución en navegador mediante implementaciones client-side, e instalación vía `pip install pocket-tts` o `uvx`.
- Latencia y throughput: aproximadamente 200 ms hasta el primer chunk de audio y aproximadamente 6x tiempo real en MacBook Air M4.
- Tamaño del repositorio en Hugging Face: 17,9 GB (incluye varios pesos y voces).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS (esta variante) | 100M | CPU, streaming, sin clonación de voz | 6 | CC-BY-4.0 | Hugging Face, pip, navegador |
| Pocket TTS original (kyutai/pocket-tts) | 100M | CPU, streaming, con clonación de voz | 6 | CC-BY-4.0 | Hugging Face, GitHub |
| Otros modelos TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas concretas como XTTS, Bark, Piper o Coqui TTS.

## Limitaciones y advertencias

- Esta variante no incluye clonación de voz, a diferencia del modelo original de Kyutai; si se necesita clonación, debe acudirse al repositorio oficial.
- El acceso al modelo está sujeto a un formulario (extra_gated_fields) con declaración de uso previsto y aceptación de condiciones.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero la model card impone restricciones adicionales: prohibición de suplantación de voz sin consentimiento explícito, desinformación, llamadas fraudulentas, contenido difamatorio o invasivo de la privacidad.
- Riesgo de alucinación acústica y de artefactos de pronunciación en textos atípicos, nombres propios o idiomas no cubiertos.
- Los idiomas no ingleses tienen variantes de 24 capas de mayor calidad pero más lentas; la variante por defecto puede ofrecer menor calidad en esos idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación comunitaria en esta variante concreta.
- Los modelos de voz pueden generar contenido engañoso; es responsabilidad del integrador aplicar controles y divulgar que el audio es sintético.
- No se especifican datos sobre sesgos de género, acento o etnia en las voces del catálogo.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/alekshandru/pocket-tts-without-voice-cloning
- Hugging Face (modelo original de Kyutai): https://huggingface.co/kyutai/pocket-tts
- Repositorio GitHub: https://github.com/kyutai-labs/pocket-tts
- Demo oficial: https://kyutai.org/pocket-tts
- Informe técnico: https://kyutai.org/blog/2026-01-13-pocket-tts
- Paper: https://arxiv.org/abs/2509.06926
- Documentación: https://kyutai-labs.github.io/pocket-tts/
- Catálogo de voces y licencias: https://huggingface.co/kyutai/tts-voices
- Código de entrenamiento: https://github.com/kyutai-labs/pocket-tts/blob/main/training/README.md
