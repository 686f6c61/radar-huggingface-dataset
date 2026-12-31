# hym-ai/ava-connery-piper-vits

## Resumen

`hym-ai/ava-connery-piper-vits` es un modelo de síntesis de voz (text-to-speech) en persa/farsi (código de idioma `fa`), publicado por el usuario `hym-ai` en Hugging Face y empaquetado para la librería Piper. Está construido sobre la arquitectura VITS y se distribuye en formato ONNX, lo que lo orienta a inferencia local y de baja latencia mediante el runtime de Piper, no a entrenamiento ni a ajuste fino.

El modelo resuelve la generación de audio hablado a partir de texto en farsi dentro del ecosistema Piper, una alternativa ligera y autoalojable frente a servicios TTS en la nube. Su relevancia es limitada pero concreta: cubre una combinación de idioma (persa) y runtime (Piper/ONNX) con pocas opciones publicadas, y permite integrar voces en farsi en aplicaciones sin depender de APIs externas.

El repositorio ocupa 7,3 GB, un tamaño desproporcionado para un modelo VITS típico, lo que sugiere la presencia de múltiples variantes, ficheros de entrenamiento o artefactos adicionales no detallados en la información disponible. El acceso está restringido (gated) y no se especifica licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech de extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se detallan variantes) |
| Idiomas soportados | persa/farsi (`fa`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (runtime Piper) |
| Libreria | piper |
| Tamano del repositorio | 7,3 GB |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional con normalizing flows y un decodificador neuronal de audio, con un discriminador adversarial en entrenamiento. En el ecosistema Piper, los modelos VITS se exportan a ONNX para ejecutarse con el motor de inferencia de Piper, que aporta fonemización propia por idioma. Para persa, Piper emplea un conjunto de fonemas específico del idioma.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de horas de audio, los hablantes utilizados, el proceso de alineamiento forzado ni si hubo ajuste posterior. Tampoco se documentan innovaciones técnicas adicionales más allá del propio empaquetado ONNX para Piper. El nombre del repositorio (`ava-connery-piper-vits`) sugiere una voz concreta denominada "ava" o "connery", pero no hay metadatos que confirmen la identidad de la voz ni el número de hablantes.

## Capacidades

- Síntesis de voz (text-to-speech) en persa/farsi a partir de texto.
- Generación de audio en formato compatible con el runtime Piper (salida WAV mediante la CLI o la API de Piper).
- Ejecución local y offline, sin dependencia de servicios en la nube.
- Inferencia en CPU con latencia baja gracias al formato ONNX y al tamaño reducido típico de los modelos VITS.
- No dispone de generación de texto, razonamiento, código ni matemáticas: es un modelo exclusivamente TTS.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- No hay soporte multilingüe: el único idioma declarado es `fa`.
- No se documentan modos especiales (clonación de voz, control de estilo, emoción, etc.).

## Casos de uso

- Lectura de contenido en farsi: integrar Piper con este modelo para convertir artículos, noticias o documentación en audio y publicarlos como pódcast o versión accesible. Es adecuado porque Piper está diseñado para síntesis por frases con baja latencia en CPU.
- Asistentes de voz autoalojados en persa: servir el modelo detrás de una API local (por ejemplo, un microservicio que invoque la CLI de Piper) para responder por voz en aplicaciones de escritorio o domótica sin enviar texto a terceros.
- Accesibilidad en aplicaciones web en farsi: generar audio bajo demanda para usuarios con discapacidad visual, ejecutando la inferencia en el servidor con ONNX Runtime y cacheando los WAV resultantes.
- Sistemas de megafonía y avisos automatizados: producir mensajes pregrabados dinámicamente (horarios, incidencias, avisos de transporte) en farsi, donde la latencia de Piper permite generar el audio en el momento.
- Learning y e-learning: narrar materiales didácticos en persa para cursos online, con la ventaja de que el modelo puede ejecutarse en la propia infraestructura del curso y no incurre en costes por carácter.
- Prototipado de interfaces conversacionales: usar el modelo como capa TTS en un pipeline de voz (ASR + LLM + TTS) para pruebas internas en persa antes de contratar una voz comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los modelos VITS en ONNX de Piper suelen ejecutarse en CPU; el repositorio de 7,3 GB no permite inferir el tamaño de un checkpoint individual.
- GPU recomendadas: no disponible. Piper está optimizado para CPU; no se documenta uso de GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el formato ONNX y la naturaleza de VITS, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: Piper (CLI y API Python), ONNX Runtime. No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama, que no aplican a modelos TTS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hym-ai/ava-connery-piper-vits | VITS | Persa (`fa`) | ONNX (Piper) | no disponible | Gated en Hugging Face |
| Modelos Piper oficiales (rhasspy/piper) | VITS | Múltiples, incluido persa si existe voz publicada | ONNX (Piper) | MIT (código); licencias variables por voz | Públicos |
| Coqui TTS (XTTS v2) | VITS/Transformer híbrido | Multilingüe (no persa confirmado) | PyTorch | Coqui Public Model License (no comercial) | Público |
| Modelos TTS comerciales en la nube (p. ej. Azure, Google) | no disponible | Persa soportado en algunos proveedores | API | Propietaria | Comercial |

La comparativa se limita a categorías conocidas del ecosistema TTS; no se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con este modelo concreto.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido. Es un bloqueo para producción hasta que el autor publique términos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que impide su descarga automatizada sin credenciales.
- Un solo idioma (`fa`): no admite texto en otros idiomas ni mezcla de idiomas sin degradación previsible.
- No hay información sobre la calidad de la voz, los hablantes de entrenamiento ni posibles sesgos (género, acento, registro).
- Riesgo de pronunciación incorrecta en nombres propios, siglas, números y palabras extranjeras, habitual en modelos TTS entrenados con corpus limitados.
- El tamaño del repositorio (7,3 GB) es anómalo para un VITS; conviene inspeccionar los ficheros antes de desplegar para identificar qué artefacto es realmente el modelo de inferencia.
- No se documentan requisitos de normalización de texto (números, puntuación, diacríticos persas) previos a la síntesis.
- Sin benchmarks publicados, no es posible evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/hym-ai/ava-connery-piper-vits
- Piper (runtime y modelos): https://github.com/rhasspy/piper
- Documentación de Piper: https://github.com/rhasspy/piper/blob/master/README.md
