# feregrino/mozhi-tts-v1

## Resumen

Mozhi-TTS v1 es un modelo de síntesis de voz (text-to-speech) para malayalam, exportado a ONNX en precisión fp16. El modelo original lo desarrolla Nuhman PK y esta ficha corresponde a un espejo publicado por el usuario feregrino con el único fin de servir como copia de respaldo para la aplicación "Malayalam", una herramienta gratuita de aprendizaje de lectura. El espejo no modifica los pesos: reproduce el commit `af7d40e` del repositorio original.

El artefacto ocupa aproximadamente 0,2 GB e incluye un grafo ONNX (`onnx/model_fp16.onnx`, 163.609.567 bytes) y un fichero `voices.bin` de 41.984 bytes con los vectores de estilo de voz tomados de la demo web del proyecto original. Por tanto, no es un modelo de pesos en safetensors ni un transformer de lenguaje, sino un generador de audio que consume texto en malayalam y produce habla.

Su relevancia es acotada pero clara: cubre un idioma de bajos recursos (malayalam, código `ml`) con un formato de despliegue compacto y ejecutable en CPU mediante ONNX Runtime, y garantiza la continuidad del servicio si el repositorio original deja de estar disponible. La licencia CC BY-SA 4.0 impone obligaciones de atribución y de compartir-igual que conviene evaluar antes de integrarlo en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX; no se documenta la arquitectura interna en la model card) |
| Parametros totales | no disponible (el fichero `onnx/model_fp16.onnx` pesa 163.609.567 bytes, aproximadamente 163 MB) |
| Parametros activos | no aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (exportación ONNX en media precisión); otras cuantizaciones no disponibles |
| Idiomas soportados | malayalam (`ml`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`onnx/model_fp16.onnx`) más vectores de estilo de voz en `voices.bin` |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-to-speech |
| Inferencia gestionada | no (la model card indica `inference: false`) |
| Mirror de | nuhmanpk/mozhi-tts-v1, commit `af7d40e467ef1fd1109d46b3b5c0380a87ef7eee` |

## Arquitectura y entrenamiento

La model card del espejo no describe la arquitectura interna, el número de parámetros ni el procedimiento de entrenamiento del modelo original. Lo único verificable en esta información es que se trata de una exportación a ONNX en precisión fp16 (163.609.567 bytes) y que el paquete se acompaña de `voices.bin` (41.984 bytes), que contiene vectores de estilo de voz procedentes de la demo web de Mozhi-TTS. Ese fichero de estilos sugiere un diseño condicionado por un vector de hablante o estilo, aunque la model card no lo confirma explícitamente.

No hay datos sobre volumen de tokens o horas de audio de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o mecanismos de atención concretos. Tampoco se documenta el vocabulario ni el conversor texto-fonema empleado para el malayalam. Todo ello debe consultarse en el repositorio original de Nuhman PK.

## Capacidades

- Síntesis de voz en malayalam a partir de texto de entrada (pipeline `text-to-speech`).
- Control de estilo o hablante mediante vectores incluidos en `voices.bin`, según la referencia de la model card a "voice style vectors".
- Ejecución local mediante ONNX Runtime, sin necesidad de GPU.
- Uso como respaldo de descarga para la aplicación "Malayalam" de aprendizaje de lectura.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta soporte multilingüe adicional: el único idioma declarado es `ml`.
- No se documentan capacidades de visión, audio de entrada ni reconocimiento de voz.

## Casos de uso

- Aprendizaje de lectura en malayalam: la aplicación "Malayalam" de feregrino puede leer en voz alta el texto que el usuario está aprendiendo a descifrar, usando el modelo como fuente de pronunciación natural en local.
- Aplicaciones educativas offline en dispositivos modestos: al ser un ONNX fp16 de ~163 MB, puede empaquetarse en apps de escritorio o móviles y ejecutarse sin conexión con ONNX Runtime.
- Lectura de textos largos para usuarios con discapacidad visual: conversión de documentos en malayalam a audio en un entorno controlado, con el modelo ejecutándose en el propio dispositivo.
- Generación de audiolibros y material didáctico: producción por lotes de narraciones en malayalam para escuelas o proyectos culturales, eligiendo distintos estilos de voz desde `voices.bin`.
- Accesibilidad en interfaces y avisos: locuciones locales para notificaciones, menús o alertas en aplicaciones dirigidas a hablantes de malayalam.
- Señalización y megafonía en espacios públicos: generación de anuncios pregrabados en malayalam antes de su reproducción en estaciones, comercios o transporte.
- Fallback de disponibilidad en producción: si el repo original de Mozhi-TTS desaparece o cambia de licencia, este espejo permite mantener el servicio con los mismos pesos verificados por SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas MOS, WER, RTF ni comparativas con otros sistemas TTS en malayalam. La única verificación objetiva disponible es la de integridad: `onnx/model_fp16.onnx` con SHA-256 `65688fbd6597d693f3d390244792949e8eebea1323d929539be1bd460881e6ad` y `voices.bin` con SHA-256 `a2d951fed415077a934acbe1b2c222730ff46363539eeff2fa07860de81917f0`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con un grafo ONNX fp16 de ~163 MB, el peso de los parámetros ronda los 160 MB, y el consumo total habrá que medirlo en ejecución (buffers de activación y caché de audio).
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML) debería ser suficiente dado el tamaño del grafo.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier tarjeta con al menos ~1 GB de VRAM libre, aunque no hay datos publicados que lo confirmen.
- CPU: es el escenario más razonable para este artefacto, con ONNX Runtime en CPU y fp16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JavaScript/Web, Android, iOS); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un export ONNX de TTS.
- Latencia y throughput: no disponibles. No se publica RTF ni factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mozhi-TTS v1 (espejo `feregrino/mozhi-tts-v1`) | no disponible (~163 MB en fp16) | malayalam (`ml`) | ONNX fp16 + `voices.bin` | CC BY-SA 4.0 | Hugging Face, 0 descargas, 0 likes |
| Mozhi-TTS v1 (original `nuhmanpk/mozhi-tts-v1`) | no disponible | malayalam | original; incluye demo web | según repositorio original | Hugging Face + Space `nuhmanpk/mozhi-tts-web` |
| Otros TTS en malayalam | no disponible | malayalam | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de parámetros de alternativas para realizar una comparativa cuantitativa fiable. La diferencia principal entre el espejo y el original es exclusivamente de mantenimiento y procedencia: el espejo reproduce sin cambios un commit concreto y no añade documentación, ejemplos ni actualizaciones.

## Limitaciones y advertencias

- El modelo solo cubre malayalam (`ml`); no hay soporte multilingüe declarado.
- No es un modelo de propósito general: no genera texto, código ni razonamiento, únicamente audio a partir de texto.
- La model card no documenta sesgos, calidad de voz, cobertura de caracteres, manejo de números, abreviaturas ni puntuación en malayalam.
- Riesgo de alucinación aplicado a TTS: no hay datos sobre pronunciación incorrecta, omisión de texto o artefactos de audio; conviene auditar muestras antes de usarlo en producción.
- Licencia CC BY-SA 4.0: exige atribución, indicar cambios y compartir-igual; las obras derivadas (incluido el audio generado en según qué interpretaciones) pueden quedar sujetas a la misma licencia. Es imprescindible revisar `LICENSE` y `NOTICE` antes de un uso comercial.
- Todos los créditos son del autor original, Nuhman PK; el espejo no ofrece soporte ni mantenimiento.
- El audio es sintético y debe presentarse como tal, según indica explícitamente la model card.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- `inference: false` en la model card: la inferencia gestionada de Hugging Face no está habilitada para este repositorio.
- La fecha de creación y actualización del repo es 2026-12-31, el mismo día; no ha habido iteraciones posteriores documentadas.

## Enlaces

- Repositorio del espejo: https://huggingface.co/feregrino/mozhi-tts-v1
- Repositorio original: https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Commit original replicado: https://huggingface.co/nuhmanpk/mozhi-tts-v1/tree/af7d40e467ef1fd1109d46b3b5c0380a87ef7eee
- Demo web original: https://huggingface.co/spaces/nuhmanpk/mozhi-tts-web
- Aplicación "Malayalam": https://malayalam.feregri.no
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Perfil del autor del espejo: https://huggingface.co/feregrino
- Perfil del autor original: https://huggingface.co/nuhmanpk
