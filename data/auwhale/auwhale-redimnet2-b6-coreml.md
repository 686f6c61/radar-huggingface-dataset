# AuWhale/auwhale-redimnet2-b6-coreml

## Resumen

AuWhale/auwhale-redimnet2-b6-coreml es una conversión a Core ML del modelo ReDimNet2-B6, desarrollado originalmente por IDRnD, orientada a la extracción de embeddings de locutor de 192 dimensiones normalizados en L2. El modelo se distribuye empaquetado como un `.mlmodelc` compilado para ejecutarse en el Apple Neural Engine (ANE) de los chips Apple Silicon, y su propósito es habilitar verificación de locutor y comparación local de huellas de voz (voiceprints) dentro de la aplicación AuWhale en macOS.

No se trata de un modelo generativo ni de un LLM: es un extractor de características acústicas especializado en reconocimiento de hablante. Su relevancia radica en que permite ejecutar tareas de speaker verification de forma totalmente local en hardware Apple, sin depender de servicios en la nube, lo que resulta útil para aplicaciones de privacidad y procesamiento en el dispositivo.

La información publicada es muy escasa: el repositorio tiene 0 GB, no hay descargas ni likes, y la model card se limita a describir los ficheros incluidos y la atribución al modelo original. No se detallan parámetros, contexto, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2-B6 (red neuronal para embeddings de locutor), convertida a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (formato compilado Core ML para ANE) |
| Idiomas soportados | no disponible (independiente del idioma, opera sobre audio) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlmodelc` compilado dentro de `redimnet2_b6.zip` |

## Arquitectura y entrenamiento

La arquitectura de partida es ReDimNet2-B6, un modelo de la familia ReDimNet orientado a la extracción de embeddings de locutor. La conversión publicada transforma el modelo original a formato Core ML compilado (`.mlmodelc`) para su ejecución en el Apple Neural Engine. No se proporcionan en la información disponible detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o horas de audio, ni si se emplearon técnicas de entrenamiento específicas como funciones de pérdida contrastivas, aumento de datos o fine-tuning.

La única innovación documentada es la propia conversión a Core ML con soporte para ANE, junto con la mención de "cross-chunk speaker stitching", es decir, la capacidad de empalmar embeddings de fragmentos de audio consecutivos para mantener la coherencia de identidad de locutor a lo largo de una señal segmentada. No se detalla el mecanismo técnico de este stitching.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones normalizados en L2.
- Verificación de locutor (speaker verification): comparación de embeddings para determinar si dos fragmentos de audio pertenecen al mismo hablante.
- Empalme de locutor entre fragmentos (cross-chunk speaker stitching) para audio segmentado.
- Comparación local de huellas de voz (voiceprint matching) en macOS.
- Ejecución en el Apple Neural Engine de chips Apple Silicon.
- Procesamiento en el dispositivo, sin necesidad de conexión a servicios externos.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües de texto.

## Casos de uso

- Verificación de identidad por voz en aplicaciones de escritorio macOS: el modelo genera embeddings de 192 dimensiones que pueden compararse mediante similitud coseno para autenticar a un usuario localmente, sin enviar audio a la nube.
- Diarización de reuniones en local: al empalmar embeddings entre fragmentos (cross-chunk stitching), permite agrupar segmentos de audio por hablante en grabaciones largas procesadas por trozos.
- Indexación de archivos de audio por locutor: extraer voiceprints de una biblioteca de grabaciones y agruparlas por persona para búsqueda y organización.
- Asistentes de voz con identificación de usuario: integrar el modelo en un pipeline de reconocimiento de habla para asociar cada intervención a un perfil concreto antes de aplicar comandos personalizados.
- Control de acceso a contenido sensible: usar la coincidencia de voiceprint como factor adicional de autenticación en aplicaciones de notas de voz o mensajería.
- Transcripción con etiquetas de hablante: combinar el extractor con un motor ASR para producir transcripciones anotadas por interlocutor en entornos de privacidad estricta.
- Investigación en biometría de voz: servir como extractor de características ligero y reproducible sobre hardware Apple para experimentos de verificación de locutor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución prevista en el Apple Neural Engine, por lo que requiere un chip Apple Silicon (series M1, M2, M3, M4 o posteriores) con macOS compatible con Core ML.
- No se especifica VRAM ni memoria unificada necesaria; al ser un modelo compacto de embeddings de audio, se espera que quepa holgadamente en la memoria unificada de cualquier Mac con Apple Silicon, pero el dato exacto no está disponible.
- No aplica a GPU NVIDIA ni a despliegues con vLLM, TGI, llama.cpp u Ollama, ya que el formato es Core ML y la tarea es extracción de embeddings de audio.
- El despliegue se realiza mediante Core ML en aplicaciones macOS; no se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Tarea | Dimension de embedding | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuWhale/auwhale-redimnet2-b6-coreml | Speaker embeddings | 192 | Core ML (`.mlmodelc`) | Apache 2.0 | Hugging Face |
| IDRnD ReDimNet2-B6 (original) | Speaker embeddings | no disponible en la informacion | no disponible | no disponible en la informacion | Repositorio del autor original |
| Otros extractores de locutor (p. ej. ECAPA-TDNN, WavLM-based) | Speaker embeddings | 192-512 tipicamente | PyTorch / ONNX | variable | Hugging Face / repositorios academicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Información muy limitada: no se publican parámetros, datos de entrenamiento ni métricas de evaluación, lo que dificulta validar su calidad frente al modelo original.
- Al ser una conversión, puede presentar diferencias numéricas respecto a ReDimNet2-B6 original debidas a la compilación para ANE.
- Dependencia exclusiva de hardware Apple Silicon y Core ML; no es portable a otros entornos sin reconversión.
- No se documentan sesgos conocidos, pero los sistemas de verificación de locutor pueden verse afectados por acento, ruido, canal y calidad de micrófono.
- Riesgo de falsos positivos y falsos negativos en la comparación de voiceprints; no debe usarse como único factor de autenticación en entornos de alta seguridad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo original de IDRnD, no incluida en esta información.
- El repositorio está vacío (0 GB) y sin descargas, por lo que la integridad y disponibilidad de los ficheros no están verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AuWhale/auwhale-redimnet2-b6-coreml
- Modelo original: IDRnD ReDimNet2-B6 (referenciado en la model card; no se proporciona URL directa en la información disponible)
