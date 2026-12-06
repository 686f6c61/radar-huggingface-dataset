# Blaite164/Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF es una conversión a formato GGUF (cuantización Q8_0) del checkpoint en ruso con control de acentuación `siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf`, que a su vez deriva del modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` de Alibaba Qwen. Se trata de un modelo de síntesis de voz (text-to-speech) de 1.700 millones de parámetros, especializado en ruso y con la particularidad de permitir control explícito del acento léxico mediante el acento agudo combinante Unicode (U+0301).

El modelo resuelve un problema específico del ruso: la posición del acento cambia el significado de palabras homógrafas (por ejemplo, `за́мок` "castillo" frente a `замо́к` "cerradura"), y los sistemas TTS convencionales suelen equivocarse. Al marcar la vocal tónica en el texto de entrada, el modelo pronuncia correctamente. Está pensado para su uso con `llama.cpp` mediante la herramienta `llama-tts`, junto con el proyector de audio (`mmproj`) oficial del modelo base.

La relevancia de esta ficha es acotada: es una conversión de formato de un fine-tune comunitario, con cero descargas y cero likes en el momento de la consulta, publicada en diciembre de 2026. No aporta pesos nuevos ni entrenamiento propio, sino un artefacto GGUF listo para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo de síntesis de voz basado en transformer, con proyector de audio mmproj) |
| Parametros totales | 1.7B (aprox. 1.700 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única publicada en este repositorio) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-Q8_0.gguf`, 1.847.874.496 bytes) |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint fusionado en ruso a GGUF Q8_0, realizada con el script oficial `convert_hf_to_gguf.py` (módulo `conversion/qwen3tts.py`) del repositorio `ggml-org/llama.cpp`. No se ha realizado entrenamiento adicional en esta conversión: los pesos provienen del fine-tune `siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf`, que a su vez parte de `Qwen/Qwen3-TTS-12Hz-1.7B-Base`. La nomenclatura "12Hz" hace referencia a la tasa de tokens de audio del modelo base de Qwen3-TTS.

La innovación funcional del checkpoint es el control de acentuación: el texto de entrada puede incluir el acento agudo combinante (U+0301) tras la vocal tónica para forzar la pronunciación correcta. La model card no detalla la composición del dataset de entrenamiento del fine-tune, el número de tokens utilizados ni si hubo etapas de RLHF o DPO. Tampoco se especifica la arquitectura interna exacta del codificador de texto ni del decodificador de audio más allá de su pertenencia a la familia Qwen3-TTS.

## Capacidades

- Síntesis de voz (text-to-speech) en ruso a partir de texto plano.
- Control explícito del acento léxico mediante el carácter U+0301 tras la vocal tónica.
- Clonación o condicionamiento de voz mediante un clip WAV de referencia (`--tts-speaker-file`).
- Salida de audio a archivo WAV (parámetro `-o` de `llama-tts`).
- Ejecución local mediante `llama.cpp` con el proyector de audio `mmproj` oficial del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente para ruso.

## Casos de uso

- Audiolibros y narración en ruso: el control de acento permite marcar manualmente las vocales tónicas en palabras ambiguas, evitando errores de pronunciación en pasajes literarios con homógrafas.
- Locución para aprendizaje de ruso: al forzar el acento correcto, el modelo sirve para generar material de escucha con pronunciación normativa, útil en cursos y aplicaciones de idiomas.
- Generación de avisos y anuncios para sistemas de megafonía: integrable en un pipeline local con `llama-tts` para producir WAV a partir de textos cortos con acentuación controlada.
- Doblaje y postproducción de bajo coste: la clonación de voz mediante WAV de referencia permite mantener una voz consistente en múltiples fragmentos de un mismo proyecto.
- Accesibilidad y lectura de pantalla en entornos sin conexión: al ejecutarse con `llama.cpp`, puede desplegarse en máquinas locales sin depender de servicios en la nube.
- Pruebas de pronunciación y validación lingüística: investigadores pueden comparar variantes acentuadas de una misma palabra generando pares de audio y verificando la realización fonética.
- Prototipado de asistentes de voz en ruso: como componente TTS dentro de una arquitectura mayor, siempre que el resto del sistema gestione el reconocimiento y el diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 1.847.874.496 bytes (aprox. 1,72 GiB); a ello hay que sumar el proyector de audio `mmproj` Q8_0 del modelo base y el búfer de contexto, por lo que se estima un consumo en torno a 2-3 GiB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con 4 GiB o más de VRAM debería ser suficiente, pero no se confirma.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del archivo; no se especifican modelos concretos.
- Opciones de despliegue: `llama.cpp` mediante la herramienta `llama-tts`, con el `mmproj` oficial `mmproj-Qwen3-TTS-12Hz-1.7B-Base-Q8_0.gguf` y un WAV de referencia de voz.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Blaite164/Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF | 1.7B | no disponible | ru | Apache 2.0 | GGUF Q8_0 | Conversión con control de acento |
| siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf | 1.7B | no disponible | ru | Apache 2.0 | safetensors (presumible) | Checkpoint original del fine-tune |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1.7B | no disponible | no disponible | Apache 2.0 | safetensors / GGUF oficial | Modelo base multilingüe de Qwen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ruso; no se garantiza un comportamiento correcto en otros idiomas.
- El control de acento depende de que el texto de entrada incluya correctamente el carácter U+0301; sin marcado, el modelo puede pronunciar mal homógrafas.
- Riesgo de alucinación acústica y de artefactos en la síntesis, habitual en modelos TTS; no se documenta su magnitud.
- Requiere emparejarse con el `mmproj` oficial del modelo base y un WAV de referencia; un emparejamiento incorrecto puede degradar la salida.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de validación.
- La model card no documenta sesgos, composición del dataset ni evaluaciones de calidad; no hay garantías de robustez en producción.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y del fine-tune deben verificarse de forma independiente.
- No se especifican la longitud de contexto ni los límites de longitud del texto de entrada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Blaite164/Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF
- Modelo base del fine-tune: https://huggingface.co/siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Proyector de audio oficial (mmproj Q8_0): https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF/blob/main/mmproj-Qwen3-TTS-12Hz-1.7B-Base-Q8_0.gguf
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
