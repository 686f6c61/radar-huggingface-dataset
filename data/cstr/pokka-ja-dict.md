# cstr/pokka-ja-dict

## Resumen

`cstr/pokka-ja-dict` es un diccionario compilado de Open JTalk / MeCab empaquetado en formato GGUF por el usuario cstr. No es un modelo neuronal de generación de texto, sino un artefacto de datos (107,5 millones de parámetros registrados por los metadatos del Hub, 0,1 GB de repositorio) que contiene, byte a byte, el diccionario que distribuye `pyopenjtalk-plus` 0.4.1.post11, basado en NAIST-JDIC.

Su función es complementaria: el backend Pokka TTS de CrispASR (modelos `cstr/pokka-mini-GGUF` y `cstr/pokka-GGUF`) lo necesita únicamente para entrada en japonés, ya que su port en C++ de pyopenjtalk-plus reproduce las lecturas y acentos de tono del motor original. Sin este diccionario, la síntesis de voz en japonés no puede generar la lectura fonética y el pitch accent que espera el modelo TTS.

Es relevante para desarrolladores que despliegan TTS japonés en local con CrispASR: el CLI lo descarga automáticamente bajo petición (`--auto-download` o confirmación interactiva), lo extrae una sola vez en un directorio contiguo y verifica el sha256 de cada fichero almacenado en los metadatos GGUF y fijado en `tools/make_pokka_ja_dict.py`. La licencia es BSD de 3 cláusulas, con componentes NAIST-JDIC (BSD modificada), pyopenjtalk-plus (MIT) y Open JTalk (BSD modificada).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: diccionario compilado Open JTalk / MeCab (artefacto de datos, no red neuronal) |
| Parámetros totales | 107.531.176 (según metadatos del Hub) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No aplica (el diccionario se almacena sin cuantizar; los modelos TTS asociados usan Q8_0 y F16) |
| Idiomas soportados | Japonés (ja) |
| Licencia | BSD-3-Clause (componentes: NAIST-JDIC BSD modificada, pyopenjtalk-plus MIT, Open JTalk BSD modificada) |
| Formato de pesos | GGUF (`pokka-ja-dict.gguf`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura neuronal. El fichero GGUF encapsula el diccionario compilado de Open JTalk / MeCab que incluye `pyopenjtalk-plus` 0.4.1.post11 en su ruta `pyopenjtalk/dictionary`, derivado de NAIST-JDIC. Los metadatos GGUF almacenan el sha256 de cada fichero del diccionario para permitir la verificación íntegra tras la extracción.

La innovación práctica está en el empaquetado y la verificación: en lugar de depender de una instalación completa de pyopenjtalk-plus en Python, CrispASR extrae el diccionario una sola vez junto al fichero GGUF y comprueba los hashes. El port en C++ de pyopenjtalk-plus en CrispASR reproduce exactamente las lecturas y acentos de tono del motor upstream Pokka. Como validación, los token ids coinciden con la ruta del motor upstream en 5145 frases japonesas, y en pruebas de Kaggle sobre CPU con `whisper-large-v3-turbo` (idioma forzado) se obtuvo una tasa de error de caracteres de 0,000 en las 60 muestras evaluadas (Pokka Mini y Pokka 421M, dos frases por cinco semillas, en CrispASR Q8_0 / F16 y en el motor upstream).

## Capacidades

- Proporciona lectura fonética y pitch accent en japonés para los modelos TTS Pokka (`cstr/pokka-mini-GGUF` y `cstr/pokka-GGUF`) dentro de CrispASR.
- Extracción automática y verificación de integridad mediante sha256 por fichero.
- Descarga bajo demanda desde el CLI de CrispASR (`--auto-download`) o configuración manual mediante la variable de entorno `CRISPASR_POKKA_JA_DICT`.
- No realiza generación de texto, razonamiento, código, visión, tool calling ni funciones de agente: es exclusivamente un recurso de datos para TTS.
- Sin capacidades multilingües: solo japonés (ja).

## Casos de uso

- Síntesis de voz en japonés en local con CrispASR: el backend `pokka-tts` usa este diccionario para convertir texto japonés en lecturas y acentos antes de la síntesis; por ejemplo, `crispasr --backend pokka-tts -m auto -l ja --auto-download --tts "今日はいい天気ですね。" --tts-output ja.wav`.
- Reproducción fiel del motor upstream: equipos que necesitan que el TTS en japonés coincida con la salida de pyopenjtalk-plus upstream pueden usar este diccionario, ya que los token ids coinciden en 5145 frases de validación.
- Despliegue aislado sin Python: al estar en un único GGUF extraíble, permite ejecutar TTS japonés en entornos C++ sin instalar pyopenjtalk-plus ni MeCab.
- Pipelines de audio reproducibles: los hashes sha256 almacenados en metadatos y fijados en `tools/make_pokka_ja_dict.py` permiten verificar la integridad del diccionario en CI o en despliegues reproducibles.
- Generación de datasets de voz sintética en japonés: sirve como componente de lectura para producir audio de entrenamiento o evaluación con consistencia fonética.
- Verificación de calidad de TTS: el diccionario permite evaluar modelos Pokka contra la referencia upstream con métricas como la tasa de error de caracteres sobre transcripción ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo en la información disponible. La model card incluye una validación funcional: tasa de error de caracteres de 0,000 en 60 muestras (Pokka Mini y Pokka de 421M, dos frases × cinco semillas, CrispASR Q8_0 / F16 y motor upstream) y coincidencia de token ids con el motor upstream en 5145 frases japonesas.

## Requisitos de hardware

- No requiere GPU: es un diccionario de datos de 0,1 GB; la validación publicada se ejecutó en CPU de Kaggle.
- Espacio en disco: 0,1 GB para el repositorio; tras la extracción se crea un directorio adicional junto al fichero GGUF (tamaño exacto no disponible).
- VRAM: 0 GB para el propio diccionario; la VRAM depende del modelo TTS Pokka asociado (Mini o 421M), cuyo requisito no está detallado en la información disponible.
- GPU recomendadas: no aplica al diccionario; para los modelos TTS asociados no se indican GPUs concretas.
- Despliegue: CLI de CrispASR con backend `pokka-tts`; integración mediante la variable de entorno `CRISPASR_POKKA_JA_DICT` o colocación junto al modelo. No hay soporte declarado de vLLM, llama.cpp u Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; la extracción se realiza una única vez en el primer uso.

## Comparativa con modelos similares

| Recurso | Tipo | Tamaño | Idioma | Licencia | Uso |
|---|---|---|---|---|---|
| `cstr/pokka-ja-dict` | Diccionario Open JTalk / MeCab en GGUF | 0,1 GB (107.531.176 parámetros en metadatos) | Japonés | BSD-3-Clause | Backend Pokka TTS de CrispASR |
| `pyopenjtalk-plus` 0.4.1.post11 | Paquete Python con diccionario NAIST-JDIC | No disponible | Japonés | MIT (diccionario NAIST-JDIC BSD modificada) | Referencia upstream del diccionario |
| Open JTalk | Motor TTS basado en HTS | No disponible | Japonés | BSD modificada | TTS completo en japonés |

No se dispone de otros diccionarios GGUF equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo contiene datos léxicos y fonéticos para japonés.
- Uso restringido a japonés (ja); no cubre otros idiomas.
- Depende del ecosistema CrispASR y del formato esperado por su port en C++ de pyopenjtalk-plus; fuera de ese contexto requiere extracción manual y gestión de rutas.
- Riesgo de alucinación no aplica, pero sí de desajuste de versión: la model card fija la correspondencia con pyopenjtalk-plus 0.4.1.post11 y NAIST-JDIC; cambiar de versión puede alterar lecturas o acentos.
- Licencias combinadas: BSD-3-Clause para el empaquetado, BSD modificada para NAIST-JDIC y Open JTalk, y MIT para pyopenjtalk-plus; conviene revisar los ficheros `COPYING-NAIST-JDIC`, `COPYING-Open-JTalk` y `LICENSE-pyopenjtalk-plus.md` antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria externa.
- El tamaño de 107.531.176 parámetros es un dato de metadatos del Hub aplicado a un artefacto de datos; no debe interpretarse como un modelo con esa capacidad de cómputo.
- No se indican requisitos de VRAM ni latencias para los modelos TTS Pokka que consumen este diccionario.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/pokka-ja-dict
- CrispASR: https://github.com/CrispStrobe/CrispASR
- pyopenjtalk-plus: https://github.com/tsukumijima/pyopenjtalk-plus
- Modelos TTS asociados: `cstr/pokka-mini-GGUF` y `cstr/pokka-GGUF` (referenciados en la model card; sin URL directa en la información disponible)
