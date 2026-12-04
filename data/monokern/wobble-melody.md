# monokern/wobble-melody

## Resumen

Wobble Melody es un paquete de modelos de transcripcion musical publicado por el desarrollador monokern en Hugging Face, pensado para integrarse en la aplicacion Wobble (explorador de samples para macOS 14 o superior). No se trata de un modelo de lenguaje, sino de una conversion a Core ML del modelo Basic Pitch de Spotify AB, especializado en transcripcion de audio a MIDI de forma polifonica e independiente del instrumento. El paquete permite convertir un loop melodico, una linea de bajo o una voz en notas MIDI directamente en el Mac, sin depender de servicios en la nube.

El modelo subyacente es Basic Pitch, presentado por Bittner et al. en el articulo "A Lightweight Instrument-Agnostic Model for Polyphonic Note Transcription and Multipitch Estimation" (ICASSP 2022). Se distribuye como `melody.mlpackage`, una conversion sin cambios del `nmp.mlpackage` original de Basic Pitch, con un tamano de solo 124 KB. La licencia es Apache 2.0, con atribucion a Spotify AB.

Es relevante por su enfoque: un modelo extremadamente ligero (cierto orden de magnitud por debajo de los modelos de audio generativos) que resuelve una tarea concreta de analisis musical (deteccion de notas y onsets) con latencia baja y ejecucion local en hardware Apple. Su publicacion en Hugging Face facilita su reutilizacion fuera de la app Wobble, aunque el repositorio esta pensado como un pack de dependencia para esa aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de transcripcion de audio a MIDI (Basic Pitch, Spotify); pesos convertidos a Core ML (`melody.mlpackage`) |
| Parametros totales | no disponible (el pack ocupa 124 KB; el modelo original Basic Pitch es de orden de decenas de miles de parametros, cifra no confirmada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 43 844 muestras a 22 050 Hz (aprox. 1,99 s) con salto de 36 164 muestras |
| Tipos de cuantizacion | no disponible; el pack se distribuye como modelo Core ML ya convertido |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache 2.0 (© 2022 Spotify AB) |
| Formato de pesos | Core ML (`.mlpackage`); no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento

Basic Pitch es una red neuronal ligera e independiente del instrumento que realiza transcripcion polifonica de notas y estimacion de multipitch. La conversion a Core ML expone tres salidas: `Identity_1` (notas, forma [1, 172, 88]), `Identity_2` (onsets, forma [1, 172, 88]) e `Identity` (contornos de pitch, forma [1, 172, 264]). La entrada es `input_2` con forma [1, 43844, 1], es decir, audio mono a 22 050 Hz.

El preprocesado documentado en la model card es el siguiente: audio mono a 22 050 Hz, 3840 ceros de relleno al inicio, ventanas de 43 844 muestras con paso de 36 164 muestras (la ultima ventana se rellena con ceros), y recorte de 15 frames en ambos extremos de cada ventana antes de unir los resultados y ajustar a la duracion del sonido. La decodificacion de notas sigue las funciones `output_to_notes_polyphonic` y `get_pitch_bends` de Basic Pitch, con umbrales de onset 0,5 y frame 0,3. El codigo de referencia es `convert/common.py` `run()`.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el modelo original se entreno para transcripcion instrumental agnostica, pero los detalles concretos no figuran en el repositorio.

## Capacidades

- Transcripcion de audio a MIDI polifonica: convierte loops melodicos, lineas de bajo y voces en notas MIDI.
- Deteccion de notas y onsets con estimacion de pitch (contornos) por frame.
- Independencia de instrumento: el modelo original esta disenado para funcionar con timbres variados.
- Ejecucion local en macOS 14 o superior mediante Core ML, sin necesidad de conexion a red.
- Integracion como pack de la app Wobble: se descarga al usar por primera vez la funcion MELODY o desde ajustes.
- Funcionamiento autonomo de la app sin el pack (la aplicacion opera aunque no se descargue).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modo thinking; su alcance es exclusivamente la transcripcion musical.

## Casos de uso

- Extraccion de MIDI en produccion musical: un productor carga un loop melódico o una linea de bajo y obtiene las notas MIDI para editarlas en su DAW, aprovechando la transcripcion polifonica y la estimacion de pitch del modelo.
- Conversion de voces a MIDI para armonizacion: el modelo detecta las notas cantadas y permite generar armonias o reemplazar la voz por un instrumento virtual.
- Sample browsing inteligente en Wobble: la app usa el pack para etiquetar y buscar samples por contenido melodico (notas y onsets) en lugar de solo por metadatos.
- Analisis musical en local con privacidad: al ejecutarse en Core ML sobre el Mac, el audio no sale del dispositivo, adecuado para material no publicado o bajo derechos.
- Herramientas de aprendizaje musical: transcripcion de fragmentos para visualizar las notas en un piano roll y estudiar intervalos o lineas melodicas.
- Prototipado rapido en macOS: desarrolladores que quieran integrar transcripcion audio-MIDI en una app Swift pueden reutilizar el `.mlpackage` y el pipeline documentado (ventanas de 43 844 muestras, recorte de 15 frames) sin reentrenar.
- Preprocesado para pipelines de musica generativa: obtener notas MIDI a partir de audio para alimentar modelos generativos de simbolos musicales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en Core ML sobre CPU, GPU o Neural Engine del Mac. El pack ocupa 124 KB, por lo que el consumo de memoria es minimo.
- GPU recomendadas: no aplica; esta pensado para hardware Apple (macOS 14 o superior) con aceleracion Core ML. No se documenta soporte para CUDA.
- Cabe en cualquier Mac compatible con macOS 14; no requiere GPU dedicada.
- Opciones de despliegue: Core ML en macOS (via `melody.mlpackage`); la model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. El procesado es por ventanas de aproximadamente 1,99 s con salto de aproximadamente 1,64 s, lo que sugiere un procesamiento en streaming por bloques, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wobble Melody (Basic Pitch, Core ML) | Transcripcion audio-MIDI | no disponible (pack de 124 KB) | Ventana de 43 844 muestras a 22 050 Hz | Apache 2.0 | Hugging Face (pack para Wobble) |
| Basic Pitch original (Spotify) | Transcripcion audio-MIDI | no disponible en la informacion | no disponible | Apache 2.0 (segun el pack) | Proyecto de Spotify; no se detalla en la informacion |
| Otros transcriptores audio-MIDI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito especifico: no es un modelo de lenguaje ni un modelo generativo; no admite prompts de texto ni razonamiento.
- Dependencia de plataforma: la conversion es Core ML y esta pensada para macOS 14 o superior; no se documenta su uso en Linux o Windows.
- Preprocesado rigido: requiere audio mono a 22 050 Hz, relleno inicial de 3840 ceros y ventanas de 43 844 muestras con paso de 36 164; desviarse de este pipeline puede degradar los resultados.
- Umbrales fijos de decodificacion (onset 0,5 y frame 0,3): pueden no ser optimos para todos los materiales; no se documenta su ajuste.
- Riesgo de errores en material polifonico denso, percusion o timbres atipicos: no se publican tasas de error ni evaluaciones en la informacion disponible.
- Sin datos sobre sesgos: no se documentan sesgos de genero, instrumento o genero musical.
- Licencia Apache 2.0 permite uso comercial con atribucion a Spotify AB; debe conservarse el aviso de licencia y creditos incluidos en el pack.
- El repositorio no incluye la app Wobble; es solo un pack de dependencia y la aplicacion funciona sin el.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/monokern/wobble-melody
- Articulo de referencia: Bittner et al., "A Lightweight Instrument-Agnostic Model for Polyphonic Note Transcription and Multipitch Estimation", ICASSP 2022 (referenciado en la model card; no se proporciona URL directa en la informacion disponible).
- Proyecto Basic Pitch de Spotify: no se proporciona URL en la informacion disponible.
