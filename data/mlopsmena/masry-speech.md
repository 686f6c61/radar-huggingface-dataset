# MLOpsMENA/Masry-Speech

## Resumen

Masry-Speech es un modelo de síntesis de voz (text-to-speech) en árabe egipcio desarrollado por MLOpsMENA, construido como un adaptador LoRA sobre el modelo base openbmb/VoxCPM2. Su objetivo es resolver la falta de voces naturales y fieles al dialecto egipcio en los sistemas TTS disponibles, un dialecto con más de 100 millones de hablantes y con diferencias fonéticas y léxicas notables respecto al árabe estándar moderno (MSA). El modelo se distribuye con licencia Apache 2.0 y acceso restringido (gated) en Hugging Face.

El modelo está orientado a clonación de voz y a la generación de habla en árabe egipcio con soporte de code-switching árabe-inglés, un fenómeno muy habitual en el habla cotidiana de Egipto. Al ser un adaptador LoRA sobre VoxCPM2, hereda la arquitectura del modelo base y añade una especialización dialectal con un coste de almacenamiento reducido: el repositorio completo ocupa 0,2 GB. Su relevancia actual radica en que la mayoría de los modelos TTS multilingües cubren árabe estándar pero no dialectos regionales, y este adaptador cubre esa brecha con una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre openbmb/VoxCPM2 (modelo base de TTS) |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB; al ser LoRA, los pesos del adaptador son una fracción del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (dialecto egipcio) e inglés (code-switching ar-en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 0,2 GB; el adaptador LoRA se distribuye en el formato propio del ecosistema VoxCPM2) |

## Arquitectura y entrenamiento

Masry-Speech es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre openbmb/VoxCPM2, un modelo de síntesis de voz de la familia VoxCPM. Al tratarse de un adaptador, no define una arquitectura propia: hereda la del modelo base y añade matrices de bajo rango que especializan el modelo en el dialecto egipcio y en la clonación de voz. El repositorio ocupa 0,2 GB, lo que confirma que solo se distribuyen los pesos del adaptador y no una copia completa del modelo base.

No se dispone de información detallada sobre el conjunto de datos de entrenamiento (número de horas de audio, composición, hablantes, método de anotación) ni sobre si se aplicaron técnicas de alineación o refuerzo. Tampoco se documentan innovaciones técnicas específicas más allá del propio mecanismo LoRA y de las capacidades heredadas de VoxCPM2. Los tags del modelo indican soporte explícito de clonación de voz y de code-switching árabe-inglés.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe egipcio con pronunciación adaptada al dialecto.
- Clonación de voz a partir de muestras de referencia (voice cloning), según los tags del modelo.
- Code-switching árabe-inglés: el modelo puede generar habla que alterna entre árabe egipcio e inglés dentro de una misma emisión.
- Soporte de entrada en inglés además del árabe.
- Integración en pipelines de Hugging Face mediante el pipeline `text-to-speech`.
- Capacidades heredadas del modelo base VoxCPM2 (no detalladas en la información disponible).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento, ya que se trata de un modelo de generación de voz.

## Casos de uso

- Atención al cliente en Egipto: el modelo puede generar respuestas de voz naturales en dialecto egipcio para IVR y asistentes telefónicos, lo que mejora la comprensión y la confianza del usuario frente a voces en árabe estándar.
- Doblaje y localización de contenido: permite doblar vídeos, anuncios y material formativo al árabe egipcio manteniendo la voz original mediante clonación de voz.
- Audiolibros y contenido educativo: síntesis de narraciones en dialecto egipcio para materiales dirigidos a audiencias locales, con pronunciación adecuada de términos cotidianos.
- Asistentes de voz para aplicaciones móviles: integración en apps de banca, transporte o comercio electrónico para leer notificaciones y respuestas en el dialecto del usuario.
- Generación de voces para videojuegos y medios: creación de diálogos de personajes egipcios, incluyendo frases con code-switching árabe-inglés habitual en contextos urbanos.
- Accesibilidad y lectura de contenidos: conversión de texto a voz para personas con discapacidad visual en Egipto, con una voz más cercana al habla real que las voces MSA.
- Prototipado de productos de voz: al ser un adaptador LoRA ligero (0,2 GB), es adecuado para experimentación rápida y despliegue en entornos con recursos limitados, siempre que se disponga del modelo base VoxCPM2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un adaptador LoRA sobre VoxCPM2, el requisito real vendrá determinado por el modelo base, cuyo tamaño no se especifica en la información proporcionada; el adaptador en sí ocupa 0,2 GB.
- GPU recomendadas: no disponible. Dependerá del modelo base VoxCPM2.
- Compatibilidad con GPU de consumo: no disponible; debe evaluarse según el modelo base.
- Opciones de despliegue: pipeline `text-to-speech` de Hugging Face Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas principalmente a modelos de lenguaje, no a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se apoya en openbmb/VoxCPM2 como base, por lo que cualquier comparación de rendimiento debería hacerse contra ese modelo y contra otros sistemas TTS de árabe dialectal, para los que no hay datos disponibles en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masry-Speech | No disponible (LoRA sobre VoxCPM2, repo 0,2 GB) | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| openbmb/VoxCPM2 | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Otros TTS de árabe dialectal | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear pipelines automatizados.
- Dependencia del modelo base: requiere descargar y cargar openbmb/VoxCPM2 además del adaptador; el adaptador por sí solo no es funcional.
- Ámbito lingüístico limitado: está especializado en árabe egipcio e inglés; no se garantiza un rendimiento adecuado en otros dialectos árabes (golfo, levantino, magrebí) ni en árabe estándar formal.
- Clonación de voz: la capacidad de clonación implica riesgos de uso indebido (suplantación de identidad, deepfakes de audio); es responsabilidad del usuario cumplir la normativa aplicable y obtener consentimiento.
- Sesgos y calidad: no se documentan evaluaciones de sesgo, naturalidad (MOS) ni robustez frente a texto ruidoso o fuera de dominio.
- Riesgo de alucinación en TTS: no aplica en el sentido de generación de texto, pero sí existe riesgo de pronunciación incorrecta o de artefactos acústicos en palabras poco frecuentes o en code-switching complejo.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse que la licencia del modelo base VoxCPM2 sea compatible y que el uso de voces clonadas cuente con los permisos necesarios.
- Documentación escasa: no hay información sobre datos de entrenamiento, métricas ni limitaciones técnicas detalladas, lo que dificulta la evaluación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MLOpsMENA/Masry-Speech
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Perfil del autor: https://huggingface.co/MLOpsMENA
