# ichinaski/chordwave-models

## Resumen

ChordWave models es un repositorio de modelos ONNX empaquetados para su uso en el navegador, desarrollado por el usuario ichinaski como parte del proyecto ChordWave. Agrupa tres familias de modelos de analisis musical: separacion de fuentes (Demucs v4 en sus variantes `htdemucs` y `htdemucs_6s`), seguimiento de pulso o beat tracking (Beat This! en variantes `final0` y `small0`) y reconocimiento de acordes (BTC con vocabulario amplio).

El objetivo es ejecutar tareas de procesamiento de audio directamente en el cliente mediante `onnxruntime-web` y WebGPU, sin enviar audio a servidores. El repositorio incluye tanto los modelos exportados a ONNX como los checkpoints originales de PyTorch en la carpeta `source/`, junto con un `manifest.json` que documenta hashes, origen y licencia de cada fichero. El tamano total del repositorio es de 0,6 GB.

Es relevante para desarrolladores que quieran construir aplicaciones web de analisis musical (DAW ligeros, herramientas de practica, transcripcion de acordes) con inferencia local y sin dependencias de backend, aprovechando que todos los modelos son MIT y provienen de proyectos de investigacion reconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un unico modelo: Demucs v4 (htdemucs, htdemucs_6s) para separacion de fuentes; Beat This! (final0, small0) para beat tracking; BTC (vocabulario amplio) para reconocimiento de acordes |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (procesamiento de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (carpeta `onnx/`) y checkpoints PyTorch originales (carpeta `source/`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta y exporta a ONNX modelos de terceros. Demucs v4 (`htdemucs` y `htdemucs_6s`) es una red hibrida transformer-convolucional de Meta AI para separacion de fuentes musicales; `htdemucs_6s` amplia la separacion a seis stems. La exportacion a ONNX utiliza parches del proyecto StemSplit/demucs-onnx.

Beat This! (`final0` y `small0`) es un modelo de seguimiento de pulso de CP JKU Linz, y BTC (vocabulario amplio) es un modelo de reconocimiento de acordes de Jonggwon Park et al. (ISMIR 2019). No se proporcionan en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO, ya que son modelos de audio y el repositorio se limita a su distribucion.

La innovacion practica del repositorio es la exportacion a ONNX compatible con `onnxruntime-web` y WebGPU, lo que permite ejecutar los tres tipos de analisis en el navegador.

## Capacidades

- Separacion de fuentes musicales (stems) con Demucs v4: variante `htdemucs` (4 stems) y `htdemucs_6s` (6 stems).
- Seguimiento de pulso y tempo (beat tracking) con Beat This! en dos variantes de tamano (`final0` y `small0`).
- Reconocimiento de acordes con BTC y vocabulario amplio.
- Inferencia en navegador mediante `onnxruntime-web` con aceleracion WebGPU.
- Ejecucion local sin envio de audio a servidores.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision.

## Casos de uso

- Herramienta web de practica musical: separar una cancion en stems en el navegador para que el usuario practique sobre la pista de bajo o bateria, usando `htdemucs` con inferencia local via WebGPU.
- Deteccion de tempo y pulso para metronomos o juegos ritmicos: Beat This! (`small0` para menor coste, `final0` para mayor precision) permite sincronizar la interfaz al pulso de la cancion sin backend.
- Transcripcion de acordes para acompanamiento: BTC con vocabulario amplio genera la progresion de acordes de una grabacion para mostrar diagramas o sugerir acompanamiento en tiempo real.
- Analisis offline de bibliotecas musicales personales: al ejecutarse en el cliente, el usuario puede procesar su coleccion sin subir audio a terceros, relevante por privacidad.
- Prototipado rapido de pipelines de MIR (Music Information Retrieval): el repositorio incluye los checkpoints PyTorch en `source/`, lo que permite validar en Python y desplegar despues la version ONNX en web.
- Educacion y demos interactivas: separacion de stems y deteccion de acordes en una pagina web sin instalacion, util para ensenar conceptos de armonia o produccion musical.
- Integracion en DAWs ligeros basados en navegador: los modelos ONNX pueden cargarse desde `manifest.json` con verificacion de hash para garantizar integridad de los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,6 GB en total, por lo que cada modelo individual es sustancialmente menor, pero no se detalla el consumo por modelo.
- GPU recomendadas: no disponible. Al ejecutarse via WebGPU, depende del navegador y de la GPU del cliente.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; WebGPU esta disponible en navegadores modernos sobre GPUs integradas y dedicadas, pero no se documentan requisitos minimos.
- Opciones de despliegue: `onnxruntime-web` con WebGPU (objetivo principal); los checkpoints PyTorch en `source/` permiten despliegue en Python con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChordWave models (este repo) | Paquete ONNX de Demucs v4 + Beat This! + BTC | No disponible | No aplica | MIT | Hugging Face, 0,6 GB |
| Demucs v4 (facebookresearch/demucs) | Separacion de fuentes | No disponible en la informacion | No aplica | MIT | GitHub / PyTorch |
| Beat This! (CPJKU/beat_this) | Beat tracking | No disponible en la informacion | No aplica | MIT (segun el repo) | GitHub / PyTorch |
| BTC-ISMIR19 (jayg996) | Reconocimiento de acordes | No disponible en la informacion | No aplica | MIT (segun el repo) | GitHub / PyTorch |

La diferencia principal de ChordWave models frente a los proyectos originales es que ofrece los modelos ya exportados a ONNX para ejecucion en navegador con WebGPU, mientras que los originales se distribuyen como checkpoints PyTorch orientados a Python.

## Limitaciones y advertencias

- El repositorio agrupa modelos de terceros; la calidad y limitaciones de cada tarea dependen de Demucs, Beat This! y BTC, no de un entrenamiento propio.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Riesgo de errores en separacion de fuentes con mezclas muy densas o instrumentos poco representados en los datos de entrenamiento originales (caveat general de Demucs, no verificado en este repo).
- La inferencia en navegador via WebGPU depende del soporte del navegador y del hardware del cliente; no se garantiza funcionamiento en todos los dispositivos.
- No se especifican requisitos minimos de memoria ni latencias, lo que dificulta planificar el rendimiento en produccion.
- Licencia MIT en todos los modelos, con textos en `LICENSES/`; se recomienda revisar atribuciones de los proyectos originales antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/ichinaski/chordwave-models
- Proyecto ChordWave: https://github.com/ichinaski/chordwave
- Demucs (Meta AI): https://github.com/facebookresearch/demucs
- Beat This! (CP JKU Linz): https://github.com/CPJKU/beat_this
- BTC (Jonggwon Park et al.): https://github.com/jayg996/BTC-ISMIR19
- Exportacion ONNX de Demucs: https://github.com/StemSplit/demucs-onnx
