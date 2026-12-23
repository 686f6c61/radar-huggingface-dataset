# MWirelabs/NE-SpeechLID-Whisper

## Resumen

NE-SpeechLID-Whisper es un modelo de identificación de idioma hablado (spoken language identification, LID) desarrollado por MWirelabs, obtenido mediante ajuste fino (finetune) del modelo base `openai/whisper-base` de OpenAI. Su propósito es clasificar fragmentos de audio según el idioma hablado, con un enfoque declarado en las etiquetas del repositorio hacia las lenguas del noreste de la India (northeast-india). El pipeline no está declarado en la información disponible, aunque las etiquetas y la tarea indican una clasificación de audio.

El modelo se distribuye en un repositorio de aproximadamente 0,1 GB (unos 100 MB), coherente con el tamaño de `whisper-base` (alrededor de 74 millones de parámetros en el codificador-decodificador original). La relevancia actual reside en la escasez de sistemas de LID específicos para lenguas minoritarias del noreste de la India, una región con alta diversidad lingüística y pocos recursos etiquetados. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

La información pública disponible es muy limitada: no se documentan idiomas concretos soportados, datos de entrenamiento, métricas de evaluación ni formato de pesos. Esta ficha refleja únicamente lo que consta en la información proporcionada y marca como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) como modelo base; ajuste fino para clasificación de idioma hablado |
| Parametros totales | No disponible (modelo base `openai/whisper-base`, del orden de 74 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper base: 30 s por segmento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (orientado, según etiquetas, a lenguas del noreste de la India) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un transformer encoder-decoder diseñado originalmente para reconocimiento automático del habla (ASR) y otras tareas de audio, entrenado por OpenAI sobre una gran cantidad de audio débilmente supervisado. Sobre esa base, MWirelabs ha realizado un ajuste fino para la tarea de identificación de idioma hablado, tal como indican las etiquetas `base_model:finetune:openai/whisper-base` y `spoken-language-identification`.

No se dispone de información sobre el número de tokens o horas de audio empleadas en el ajuste fino, la composición del dataset, el uso de técnicas de alineación o refuerzo (RLHF/DPO), ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Tampoco se documenta si la cabeza de clasificación sustituye al decodificador de Whisper o si se emplea el propio decodificador para predecir un identificador de idioma. Todo ello debe considerarse "no disponible".

## Capacidades

- Identificación de idioma hablado a partir de audio (spoken language identification), tarea principal declarada en las etiquetas del repositorio.
- Enfoque regional en lenguas del noreste de la India, según la etiqueta `northeast-india`.
- Al estar basado en Whisper, hereda potencialmente la capacidad de procesar audio de hasta 30 segundos por segmento, aunque no se documenta el uso concreto.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documenta capacidad multilingüe más allá de la orientación regional indicada.
- No se documentan capacidades de visión, audio generativo ni otras modalidades distintas de la clasificación de audio.

## Casos de uso

- Enrutamiento de llamadas en centros de atención al cliente: el modelo puede clasificar el idioma del audio entrante para dirigir la llamada al agente o al sistema ASR adecuado, siempre que el idioma esté dentro del conjunto de lenguas del noreste de la India para el que fue ajustado.
- Transcripción previa en pipelines de ASR multilingüe: usar el LID como primer paso para seleccionar el modelo de reconocimiento de habla correcto antes de transcribir, reduciendo errores de idioma en grabaciones mixtas.
- Indexación y archivado de grabaciones de campo: en proyectos lingüísticos o antropológicos con audio de varias lenguas minoritarias, el modelo permite etiquetar automáticamente el idioma de cada segmento para su catalogación.
- Moderación y análisis de contenido audiovisual: clasificar el idioma de clips subidos por usuarios para aplicar políticas de contenido o activar subtítulos en el idioma correcto.
- Investigación lingüística y sociolingüística: cuantificar la presencia relativa de distintas lenguas en corpus de audio recogidos en la región, como paso previo a estudios de vitalidad lingüística.
- Preprocesado en sistemas de traducción de voz: detectar el idioma de origen de un audio antes de aplicar un pipeline de traducción automática de voz a voz o de voz a texto.
- Filtrado de datasets de entrenamiento: separar automáticamente segmentos de audio por idioma para construir corpus de ASR o TTS específicos por lengua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y el modelo base `whisper-base` (del orden de 74 M de parámetros), la inferencia en precisión completa ocuparía aproximadamente 0,3-0,5 GB de VRAM, y menos aún en cuantización de 8 o 4 bits.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) sería suficiente; también cabría en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libres, aunque no se documenta oficialmente.
- Opciones de despliegue: no disponible. Al estar basado en Whisper, sería compatible en principio con librerías del ecosistema (transformers, whisper.cpp, faster-whisper), pero no se confirma en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NE-SpeechLID-Whisper (MWirelabs) | No disponible (base Whisper ~74 M) | No disponible (audio 30 s por segmento en Whisper base) | Identificación de idioma hablado, foco noreste de la India | CC-BY-4.0 | Gated en Hugging Face |
| openai/whisper-base | ~74 M | Audio 30 s por segmento | ASR multilingüe (no LID específico) | MIT (según el modelo original de OpenAI) | Público en Hugging Face |
| Modelos LID genéricos (por ejemplo, clasificadores basados en ECAPA-TDNN o wav2vec2) | Variable | No disponible | Identificación de idioma hablado general | Variable | Variable |

No se dispone de datos de rendimiento comparativo entre NE-SpeechLID-Whisper y alternativas, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Información muy escasa: no se documentan idiomas concretos, métricas, datos de entrenamiento ni formato de pesos, lo que dificulta evaluar su idoneidad en producción.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear pipelines automatizados.
- Sesgos conocidos: no disponibles. Al estar ajustado sobre un modelo base entrenado con datos mayoritariamente de lenguas de amplio uso, es probable que el rendimiento en lenguas minoritarias del noreste de la India sea desigual, aunque no se documenta.
- Riesgo de alucinación o clasificación errónea: no cuantificado; en tareas de LID, la confusión entre lenguas cercanas o con pocos datos es un riesgo habitual.
- Limitaciones de contexto o idioma: no se especifica la duración máxima de audio soportada ni el conjunto exacto de etiquetas de idioma.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero debe verificarse que el modelo base `openai/whisper-base` (licencia MIT) y los datos de ajuste no impongan restricciones adicionales.
- Caveat para producción: con 0 descargas y 0 likes en el momento de la consulta y sin benchmarks publicados, se recomienda validar el modelo con datos propios antes de integrarlo en sistemas reales.
- No se documenta si el modelo está pensado para audio de larga duración o solo para segmentos cortos.

## Enlaces

- Hugging Face: https://huggingface.co/MWirelabs/NE-SpeechLID-Whisper
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio de Whisper de OpenAI (referencia del modelo base): https://github.com/openai/whisper
