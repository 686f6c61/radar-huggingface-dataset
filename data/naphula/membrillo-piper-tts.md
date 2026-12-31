# Naphula/Membrillo-Piper-TTS

## Resumen

Membrillo-Piper-TTS es un modelo de síntesis de voz (text-to-speech) publicado por el usuario Naphula en Hugging Face, empaquetado en formato ONNX y compatible con la librería Piper. La arquitectura subyacente es VITS, un modelo generativo de extremo a extremo que combina un codificador de texto, un prior variacional y un decodificador de audio para producir voz a partir de texto en inglés. El nombre y las etiquetas ("grim fandango", "membrillo") sugieren que la voz está clonada o entrenada a partir de un personaje del videojuego Grim Fandango, probablemente Manny Calavera o algún doble relacionado con la broma recurrente del membrillo.

El modelo está pensado para inferencia local ligera mediante Piper, el motor de TTS de Rhasspy que ejecuta modelos ONNX en CPU con latencia baja y sin necesidad de GPU. El repositorio ocupa aproximadamente 0,1 GB, lo que encaja con el tamaño típico de un checkpoint VITS cuantizado para Piper (decenas de millones de parámetros). No hay información pública sobre el dataset de entrenamiento, la licencia ni métricas de calidad.

Su relevancia es acotada: se trata de un modelo comunitario de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a experimentación con voces personalizadas y no a producción. Aun así, ilustra el flujo habitual de conversión de un modelo VITS a Piper ONNX para TTS en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech de extremo a extremo, variacional) |
| Parametros totales | no disponible (repo de 0,1 GB en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si cuantizado a int8) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX (compatible con Piper) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de síntesis de voz de extremo a extremo que integra un codificador de texto, un prior variacional condicionado por el texto, un decodificador de audio basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. En el ecosistema Piper, los checkpoints VITS se exportan a ONNX para ejecutarse con ONNX Runtime, lo que permite inferencia en CPU con latencia de decenas de milisegundos por frase.

No se dispone de información sobre el dataset de entrenamiento, el número de horas de audio, la composición de los datos ni si hubo ajuste fino sobre un checkpoint base de VITS o sobre una voz Piper existente. Tampoco se documenta el proceso de exportación a ONNX ni la configuración de fonemización. Las etiquetas "grim fandango" y "membrillo" apuntan a una voz derivada de un personaje del videojuego, pero no hay confirmación técnica en la model card.

## Capacidades

- Síntesis de voz en inglés a partir de texto (text-to-speech).
- Compatible con el motor Piper y con ONNX Runtime para inferencia en CPU.
- Voz única (single-speaker), orientada a una personalidad concreta ("Membrillo").
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- No tiene modo de pensamiento ni capacidades de visión o audio de entrada.
- No es multilingüe: solo inglés.

## Casos de uso

- Doblaje amateur de proyectos personales: el modelo puede generar líneas de diálogo en inglés con la voz clonada para vídeos, mods o fan projects, ejecutándose en local con Piper sin GPU.
- Prototipado de asistentes de voz en local: integrado en Rhasspy o en un pipeline de Home Assistant para respuestas habladas en inglés con latencia baja en CPU.
- Generación de audiolibros o narraciones de nicho: útil para contenido en inglés donde se quiera una voz característica, aunque la calidad no está verificada.
- Pruebas de conversión de modelos VITS a Piper: sirve como ejemplo reproducible del flujo de exportación a ONNX para quienes entrenan sus propias voces.
- Accesibilidad y lectura de texto en aplicaciones de escritorio: puede incrustarse en herramientas que lean notificaciones o mensajes en inglés mediante ONNX Runtime.
- Investigación sobre clonación de voz y derechos de imagen sonora: caso de estudio sobre voces derivadas de personajes con copyright, relevante para discutir implicaciones legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay métricas de MOS (Mean Opinion Score), inteligibilidad, latencia ni comparativas con otras voces Piper en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna x86 o ARM.
- Cabe en cualquier equipo consumer, incluidos Raspberry Pi y mini-PCs, dado el tamaño de 0,1 GB del repositorio.
- Opciones de despliegue: Piper (CLI y librería), ONNX Runtime, integraciones con Rhasspy y Home Assistant.
- Latencia y throughput estimados: no disponibles; en Piper los modelos VITS suelen sintetizar frases cortas en decenas de milisegundos en CPU, pero no hay datos publicados para esta voz concreta.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Membrillo-Piper-TTS | VITS | Ingles | no disponible | ONNX | Hugging Face (0 descargas) |
| Piper voces oficiales (en_US-amy, en_US-lessac, etc.) | VITS | Ingles | MIT (segun repositorio Piper) | ONNX | Hugging Face, rhasspy/piper |
| Coqui TTS (XTTS v2) | VITS/transformer híbrido | Multilingüe | Coqui Public Model License | PyTorch | GitHub, Hugging Face |
| Kokoro TTS | StyleTTS2 + ISTFTNet | Ingles y otros | Apache 2.0 | ONNX/PyTorch | Hugging Face |

La comparativa es aproximada: no hay datos de calidad para Membrillo-Piper-TTS, y las licencias de las alternativas deben verificarse en sus repositorios oficiales.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Voz derivada de un personaje de videojuego ("Grim Fandango"): posible conflicto de derechos de imagen sonora y de propiedad intelectual; riesgo legal en uso público o comercial.
- Solo inglés; no hay soporte multilingüe.
- Sin métricas de calidad publicadas: riesgo de artefactos, prosodia pobre o pronunciación incorrecta no evaluada.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de mantenimiento.
- Modelo de nicho con documentación mínima: la model card no describe el dataset, el proceso de entrenamiento ni la configuración de Piper.
- No apto para producción sin evaluación previa de inteligibilidad y latencia en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Naphula/Membrillo-Piper-TTS
- Repositorio Piper (motor compatible): https://github.com/rhasspy/piper
- Documentación de Piper: https://rhasspy.github.io/piper-samples/
- Imagen de muestra del modelo: https://cdn-uploads.huggingface.co/production/uploads/68e840caa318194c44ec2a04/w7vKRU4nq8XIfvE6KTVVj.png
