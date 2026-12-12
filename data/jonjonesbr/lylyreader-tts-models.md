# JonJonesBR/lylyreader-tts-models

## Resumen

`JonJonesBR/lylyreader-tts-models` es un repositorio contenedor de modelos de síntesis de voz (TTS) neuronales para inferencia local, publicado por el desarrollador JonJonesBR como infraestructura de la aplicación Android LylyReader (lector de audiolibros). No es un modelo entrenado por el autor: es un punto de distribución que aloja, empaqueta y versiona modelos de terceros (Kokoro, MMS-TTS de Meta y Supertonic de Supertone) para evitar depender de repositorios externos que puedan desaparecer o cambiar.

El bundle activo es Kokoro-82M en formato sherpa-onnx FP32, con 53 voces (incluidas tres en portugués de Brasil: `pf_dora`, `pm_alex` y `pm_santa`), lexicones para inglés y chino, y datos completos de espeak-ng. El repositorio incluye además una conversión VITS de `facebook/mms-tts-por` y espejos byte a byte de los modelos Supertonic v1, v2 y v3.

La relevancia es acotada y de nicho: sirve como referencia práctica de empaquetado de TTS para Android con verificación sha256, y documenta un hallazgo útil sobre cuantización (el bundle INT8 de Kokoro produce un artefacto audible de sibilancia en torno a 9,6 kHz que el FP32 no presenta). El dato de 50.539.363 parámetros en safetensors no corresponde a un único modelo del repo, sino al agregado de los artefactos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (StyleTTS2 + ISTFTNet, decoder basado en CNN); VITS para MMS-TTS portugués; Supertonic (arquitectura no detallada en la model card) |
| Parametros totales | 50.539.363 en safetensors (agregado del repo); Kokoro-82M: ~82 M; MMS-TTS portugués: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | FP32 (bundle activo) e INT8 (bundle de respaldo, con artefacto de sibilancia) |
| Idiomas soportados | Kokoro multi-idioma: inglés, chino y portugués de Brasil (53 voces); MMS-TTS: portugués; Supertonic: no disponible |
| Licencia | Kokoro: Apache-2.0; MMS-TTS portugués: CC-BY-NC 4.0 (no comercial); Supertonic: BigScience Open RAIL-M; licencia del repo contenedor: no disponible |
| Formato de pesos | ONNX (sherpa-onnx), empaquetado en ZIP con sidecar sha256; safetensors en el repo; GGUF como tag |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios. El componente principal es Kokoro-82M, un modelo TTS de ~82 millones de parámetros con arquitectura derivada de StyleTTS2 e ISTFTNet, exportado a ONNX mediante sherpa-onnx v1.0. El bundle incluye `model.onnx` (~310 MB en FP32), un fichero `voices.bin` con 53 voces identificadas por sid, lexicones de tokens para inglés y chino, y el conjunto completo de datos de espeak-ng para fonemización. La distribución se hace bajo demanda: la app descarga el ZIP, valida el sha256 del sidecar y extrae en `filesDir/kokoro/`.

El segundo componente es una conversión al formato sherpa de `facebook/mms-tts-por`, un modelo VITS de Meta AI para portugués de Brasil. Los directorios Supertonic v1, v2 y v3 son copias sin modificar de los modelos oficiales de Supertone, con sus ficheros `LICENSE` y `README` originales conservados. No se documentan volúmenes de datos de entrenamiento, composición del dataset ni procesos de RLHF o DPO, ya que el autor no entrena ninguno de estos modelos.

## Capacidades

- Síntesis de voz (text-to-speech) neuronal con inferencia completamente local en dispositivo Android.
- Multilingüe en el bundle Kokoro: inglés, chino y portugués de Brasil, con 53 voces predefinidas.
- Tres voces específicas en portugués de Brasil: `pf_dora` (femenina), `pm_alex` y `pm_santa` (masculinas), con sids 42, 43 y 44.
- Fonemización mediante espeak-ng con lexicones dedicados para inglés y chino.
- Conversión de texto a audio para lectura de audiolibros, con soporte de voz VITS en portugués vía MMS-TTS.
- Verificación de integridad de los artefactos mediante sha256 antes de la extracción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de audiolibros en Android: la app LylyReader descarga el bundle Kokoro FP32, valida el sha256 y sintetiza capítulos completos en local, sin enviar texto a servidores externos.
- Síntesis de voz offline en portugués de Brasil: las voces `pf_dora`, `pm_alex` y `pm_santa` permiten narrar contenido en pt-BR sin conexión, adecuado para aplicaciones de accesibilidad o lectura en movilidad.
- Integración de TTS en aplicaciones Android mediante sherpa-onnx: el formato ONNX con lexicones y espeak-ng incluidos simplifica el despliegue en dispositivos con recursos limitados.
- Evaluación de cuantización en TTS: el repositorio documenta la comparación FP32 frente a INT8 y el artefacto de sibilancia a ~9,6 kHz, útil como referencia para quien planifique reducir el tamaño del modelo.
- Archivado y espejo de dependencias: equipos que necesiten reproducibilidad pueden usar los espejos de Supertonic y MMS-TTS para evitar que la desaparición de un repositorio upstream rompa sus builds.
- Prototipado de asistentes de lectura multilingüe: combinando Kokoro (inglés, chino, pt-BR) con MMS-TTS portugués se cubren varios idiomas en una sola app sin servicios en la nube.
- Sustitución de modelo por el usuario (BYOM, Parte B futura): la infraestructura de paquetes permite que el usuario importe su propio modelo sin que el autor tenga que alojarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma directa; la inferencia está pensada para CPU en Android. El `model.onnx` FP32 de Kokoro ocupa ~310 MB en disco y requiere un espacio similar en memoria al cargarse.
- GPU recomendadas: no disponibles; el caso de uso objetivo es CPU móvil mediante sherpa-onnx. En escritorio puede ejecutarse en CPU sin requisitos especiales.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos ~1 GB de memoria libre podría alojar el modelo ONNX, aunque no es el escenario documentado.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime; el tag GGUF sugiere compatibilidad potencial con llama.cpp, pero no se documenta su uso para estos modelos.
- Latencia y throughput: no disponibles. No se publican métricas de tiempo real ni de factor de tiempo real (RTF) en la model card.
- Almacenamiento: repositorio de 2,5 GB; el bundle Kokoro FP32 es el artefacto de mayor peso.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M (bundle de este repo) | ~82 M | en, zh, pt-BR (53 voces) | Apache-2.0 | ONNX (sherpa-onnx) | Incluido en el repo |
| MMS-TTS portugués (Meta AI) | no disponible | pt-BR | CC-BY-NC 4.0 | VITS convertido a sherpa | Incluido en el repo |
| Supertonic v1/v2/v3 (Supertone) | no disponible | no disponible | BigScience Open RAIL-M | no disponible | Espejo en el repo |
| Piper TTS | no disponible | múltiples | MIT (según proyecto) | ONNX | Distribución independiente |

No se dispone de datos de benchmarks que permitan comparar calidad o latencia entre estas alternativas.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por el autor; es un contenedor de artefactos de terceros. La calidad depende enteramente de los modelos upstream.
- Licencias heterogéneas y potencialmente incompatibles con uso comercial: MMS-TTS portugués es CC-BY-NC 4.0 (prohíbe uso comercial) y Supertonic usa Open RAIL-M con restricciones de uso. Solo Kokoro es Apache-2.0.
- La licencia del repositorio contenedor no está declarada, lo que genera ambigüedad sobre la redistribución del conjunto.
- El bundle INT8 de Kokoro presenta un artefacto audible de sibilancia/chiado agudo (~9,6 kHz más ruido de cuantización); no debe usarse si la calidad de audio es prioritaria.
- Sin datos de benchmarks, latencia ni throughput: no es posible evaluar el rendimiento en producción a partir de la información publicada.
- Idiomas limitados en el bundle activo: inglés, chino y portugués de Brasil; no hay soporte documentado de castellano.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de errores de pronunciación y fonemización en palabras fuera del lexicón o en nombres propios.
- Sesgos de voz: las 53 voces de Kokoro tienen características demográficas y acentuales fijas que pueden no representar adecuadamente a todos los hablantes.
- Dependencia de espeak-ng para fonemización, lo que añade tamaño al paquete y puede introducir diferencias de pronunciación entre plataformas.
- Repositorio con muy baja tracción (24 descargas, 1 like) y mantenido por un único desarrollador; riesgo de abandono o de cambios sin aviso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JonJonesBR/lylyreader-tts-models
- Repositorio de la app Android (referenciado en la model card): `JonJonesBR/LylyReader-Android`
- Kokoro-82M original: no disponible en la información proporcionada
- sherpa-onnx (k2-fsa): no disponible en la información proporcionada (release `tts-models` citado en la model card)
- MMS-TTS portugués (Meta AI): https://huggingface.co/facebook/mms-tts-por
- Supertonic (Supertone): https://huggingface.co/Supertone/supertonic
- Supertonic 2: https://huggingface.co/Supertone/supertonic-2
- Supertonic 3: https://huggingface.co/Supertone/supertonic-3
