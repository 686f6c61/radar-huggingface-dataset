# cyfrit/notra-1

## Resumen

Notra 1 es un modelo de transcripción musical automática (AMT, *automatic music transcription*) multi-instrumento desarrollado por cyfrit. Convierte audio en representaciones simbólicas de las notas interpretadas: archivos MIDI, eventos MPE (*MIDI Polyphonic Expression*) y JSON estructurado. El modelo tiene 556 millones de parámetros (557.759.974 según los metadatos del Hub) y se distribuye en un único archivo `safetensors` en precisión `bfloat16` de aproximadamente 1,1 GB.

La relevancia de Notra 1 radica en que aborda una tarea especializada y difícil —la transcripción polifónica de varios instrumentos simultáneos— con un modelo de tamaño medio, lo que lo hace viable en hardware de consumo. El modelo acepta audio estéreo a 32 kHz con remuestreo automático y produce salidas separadas por pistas (`split_tracks=True`), lo que facilita su integración en flujos de producción musical.

La inferencia se realiza mediante una librería propia, `notra`, disponible como paquete de Python instalable desde GitHub, con interfaz de línea de comandos (`notra transcribe`) y API de Python (`NotraTranscriber`). El código de inferencia se publica bajo licencia MIT, mientras que los pesos están sujetos a la Notra Model Weights License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de transcripcion musical, libreria `notra`, PyTorch) |
| Parametros totales | 556M (557.759.974 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 32 kHz estereo, remuestreo automatico) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en BF16) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Notra Model Weights License v1.0 (pesos); MIT (codigo de inferencia) |
| Formato de pesos | safetensors (BF16, archivo unico, ~1,1 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la model card no especifica si se trata de un transformer, una red convolucional, un modelo hibrido o una combinacion con capas recurrentes. Tampoco se documentan el numero de tokens de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

Los datos tecnicos confirmados son: 556M de parametros, precision BF16 en `safetensors`, entrada de audio estereo a 32 kHz con remuestreo automatico, y una salida que puede exportarse en tres formatos (MIDI, MPE y JSON) con separacion de pistas por instrumento. La libreria de inferencia es PyTorch y se distribuye bajo licencia MIT.

## Capacidades

- Transcripcion automatica de musica multi-instrumento (MPE, *multi-pitch estimation*).
- Conversion de audio a MIDI, con exportacion en formato MIDI estandar.
- Generacion de eventos MPE (*MIDI Polyphonic Expression*), que captura informacion de expresividad por nota.
- Exportacion de resultados en JSON estructurado para postprocesado programatico.
- Separacion de pistas por instrumento (`split_tracks=True`).
- Entrada de audio estereo a 32 kHz con remuestreo automatico desde otras frecuencias de muestreo.
- Interfaz de linea de comandos (`notra transcribe`) y API de Python (`NotraTranscriber`, `export_result`).
- Seleccion automatica de dispositivo (`device="auto"`), lo que permite ejecucion en CPU o GPU sin configuracion manual.
- No se documentan capacidades de generacion de texto, vision, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripcion de grabaciones para produccion musical: a partir de una mezcla estéreo, el modelo genera un MIDI con pistas separadas por instrumento que puede importarse directamente en una DAW para editar, cuantizar o reorquestar.
- Creacion de partituras y tablaturas: la exportacion a MIDI permite alimentar herramientas de notacion (MuseScore, LilyPond) para obtener partituras editables de grabaciones existentes.
- Analisis musicologico y de repertorio: la salida JSON estructurada facilita el analisis programatico de alturas, duraciones y densidad polifónica en corpus de audio, útil en investigación sobre estilo o armonía.
- Captura de expresividad en instrumentos electronicos: la exportacion MPE conserva información de expresión por nota, relevante para controlar sintetizadores MPE o documentar interpretaciones con control continuo.
- Herramientas de práctica y educación musical: transcripción automática de grabaciones de referencia para generar ejercicios, comparar interpretaciones o producir acompañamientos MIDI.
- Integración en pipelines de procesado de audio: la CLI y la API de Python permiten encadenar la transcripción con etapas posteriores (separación de fuentes, análisis, conversión de formato) en flujos automatizados.
- Archivado y catalogación de material musical: convertir archivos de audio de un catálogo a representaciones simbólicas indexables y buscables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 556M de parámetros en BF16 (≈1,1 GB de pesos), la huella de memoria es moderada y previsiblemente inferior a 4 GB en la mayoría de configuraciones.
- GPU recomendadas: no se especifican en la documentación; por tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del modelo y la opción `device="auto"`; no se confirman modelos concretos.
- Opciones de despliegue: librería `notra` (PyTorch) con CLI y API de Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son motores orientados a modelos de lenguaje y no aplican a esta tarea).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia de categoría, existen otros sistemas de transcripción musical automática (por ejemplo, Basic Pitch de Spotify o MT3), pero no se han incluido sus especificaciones en esta ficha por no estar en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Notra 1 | 556M | no disponible (audio 32 kHz) | Notra Model Weights License v1.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La arquitectura y el proceso de entrenamiento no están documentados en la información disponible, lo que dificulta evaluar sesgos y robustez.
- Riesgo de alucinación en el sentido de notas espurias u omisiones en pasajes densos o con instrumentos poco representados en el entrenamiento; no hay datos publicados sobre tasas de error.
- No se especifican los idiomas ni la cobertura de géneros musicales; el rendimiento puede variar según el estilo y la instrumentación.
- La licencia de los pesos (Notra Model Weights License v1.0) es distinta de la del código (MIT); es necesario revisar `MODEL_LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- El modelo no es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- No se documentan requisitos mínimos de hardware ni latencias, por lo que el dimensionamiento en producción debe validarse empíricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario que respalde su madurez.

## Enlaces

- Hugging Face: https://huggingface.co/cyfrit/notra-1
- Repositorio de código y CLI: https://github.com/cyfrit/notra
- Licencia de pesos: https://huggingface.co/cyfrit/notra-1/blob/main/MODEL_LICENSE.md
