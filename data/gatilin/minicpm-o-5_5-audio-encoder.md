# gatilin/minicpm-o-5_5-audio-encoder

## Resumen

`gatilin/minicpm-o-5_5-audio-encoder` es un componente extraido del modelo multimodal MiniCPM-o 5.5 desarrollado por OpenBMB, publicado de forma no oficial bajo el paraguas "VisionScope". No es un modelo completo, sino el submodulo de audio: el encoder de audio basado en un Whisper modificado y la capa de proyeccion que traduce sus representaciones al espacio de 2.048 canales del modelo principal.

El componente contiene 313.511.936 parametros (371 tensores en BF16, 627 MB en Safetensors) y procesa caracteristicas log-mel de Whisper de 80 bins con secuencias de entre 9 y 3.000 frames, lo que a 16 kHz mono cubre desde fragmentos muy cortos hasta aproximadamente 187 segundos de audio. La extraccion esta pensada para investigadores que quieran inspeccionar, evaluar o reutilizar la rama de audio de MiniCPM-o 5.5 de forma aislada, sin cargar el backbone de lenguaje ni el resto del modelo.

Es relevante porque OpenAI y la comunidad han llevado la componente de audio de los modelos omni a piezas autonomamente reutilizables, y porque este repositorio documenta exhaustivamente la procedencia: prefijos de origen (`apm.`, `audio_projection_layer.`), hashes SHA-256, inventario de tensores y rangos HTTP. La licencia es Apache 2.0, lo que permite uso comercial y modificacion con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio tipo Whisper modificado (24 capas) + convoluciones + embeddings posicionales + normalizacion final + proyeccion de dos capas a 2.048 canales; pooling de media sin parametros con kernel y stride 5 |
| Parametros totales | 313.511.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada: 80 bins log-mel, entre 9 y 3.000 frames; salida sin padding: floor(ceil(T/2)/5) tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles (el encoder de audio de Whisper es multilingue en origen, pero el repo no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (371 tensores BF16, 627.063.344 bytes) |
| Entrada | Caracteristicas log-mel de 80 bins [B, 80, T] o waveform float32 1D de 16 kHz mono via `model.from_waveform(samples)` |
| Chunking | `chunk_frames=50` fija un chunk de un segundo tras la convolucion para mascaramiento por bloques |
| Hash de pesos | SHA-256 `415127c7fc4f41a566d61fe4e71f394a136e3cfd5f7da90c7cf7b05c0193a4ba` |

## Arquitectura y entrenamiento

El componente reproduce la rama de audio de MiniCPM-o 5.5: las 24 capas del encoder Whisper modificado, las dos convoluciones iniciales, los embeddings posicionales, la normalizacion final y dos capas lineales de proyeccion que llevan la salida a 2.048 canales, la dimension que espera el backbone del modelo principal. A continuacion aplica un *average pool* sin parametros con kernel y stride 5 sobre la rejilla posterior a la convolucion, de modo que la longitud de salida sin padding es `floor(ceil(T/2)/5)`.

No hay informacion sobre los datos de entrenamiento, el numero de tokens de audio procesados, la composicion del dataset ni si hubo etapas de ajuste fino con RLHF o DPO a nivel de este componente. La model card indica explicitamente que no se incluyen tensores del backbone de lenguaje y que la extraccion solo reconstruye cabeceras y offsets de Safetensors: los shards completos del modelo original no se descargaron ni se rehashearon. El codigo adjunto adapta la implementacion de `modeling_minicpmo.py` de OpenBMB a una carga independiente con `strict=True` en el state dict, FP32 por defecto en CPU.

## Capacidades

- Extraccion de representaciones de audio: convierte log-mel de 80 bins en secuencias de embeddings de 2.048 dimensiones.
- Acepta audio bruto de 16 kHz mono mediante `model.from_waveform(samples)` con un array NumPy float32 1D.
- Mascaramiento por bloques con `chunk_frames=50` para segmentar en chunks de un segundo sobre la rejilla post-convolucion.
- Inferencia offline determinista: el wrapper no mantiene sesion de streaming.
- Validacion incluida con cuatro grabaciones de digitos hablados del Free Spoken Digit Dataset y una prueba de mascara con perturbacion futura alejada del limite de convolucion.
- No incluye generacion de texto, razonamiento, tool calling, agentes ni capacidades de vision: esos residen en el resto del modelo MiniCPM-o 5.5, que no esta en este repositorio.

## Casos de uso

- Analisis de la rama de audio de MiniCPM-o en investigacion: cargar el componente aislado con `load_model()` y estudiar la representacion de 2.048 canales que llega al backbone, sin necesidad de descargar el modelo completo.
- Reproduccion de la extraccion y verificacion de integridad: usar los archivos `manifest.json`, `ranges.json`, `tensors.json` y `extraction.json` para auditar que los 371 tensores y los 313,5 millones de parametros coinciden con el checkpoint upstream fijado en el commit `b2edea78`.
- Preprocesado de audio para pipelines propios: emplear el encoder como extractor de caracteristicas congelado sobre clips de hasta 3.000 frames (unos 187 segundos a 16 kHz) y conectar su salida de 2.048 canales a otro cabezal.
- Segmentacion en chunks con `chunk_frames=50`: procesar grabaciones largas en bloques de un segundo y comparar el efecto del mascaramiento de bloques sobre la representacion, algo util para disenos de atencion con ventana.
- Evaluacion de robustez con el Free Spoken Digit Dataset: los tests incluidos permiten comprobar que alteraciones futuras no contaminan la salida, lo que sirve como test de regresion en integraciones.
- Docencia y prototipado de encoders de audio: al estar en safetensors y cargarse en FP32 en CPU, permite demostrar el flujo log-mel -> convoluciones -> transformer -> pooling -> proyeccion con un coste de memoria manejable (0,6 GB de repo).
- Integracion en un fork propio de MiniCPM-o: reutilizar el modulo con los prefijos `apm.` y `audio_projection_layer.` para sustituir o analizar la rama de audio en un despliegue controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con FP32: el wrapper usa por defecto FP32 y CPU; con 313,5 millones de parametros y pesos BF16 de 627 MB, la huella en memoria ronda 1,25 GB en FP32.
- Cabe sin problema en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM puede alojar el componente cargado en BF16 o FP32, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Para el modelo completo MiniCPM-o 5.5 los requisitos son distintos y no estan cubiertos por este repositorio.
- Opciones de despliegue: carga directa con `load_model()` tras instalar la version fijada de Transformers que indica `requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este componente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/minicpm-o-5_5-audio-encoder | 313.511.936 | 9-3.000 frames log-mel (80 bins) | Apache 2.0 | HF, extraccion no oficial |
| openbmb/MiniCPM-o-5_5 (modelo completo) | no disponible | no disponible | no disponible | HF, modelo base oficial |
| Whisper large-v3 (solo encoder) | no disponible en la informacion | 30 s por ventana en la version estandar | no disponible en la informacion | HF / repos oficiales |

No se dispone de datos comparativos adicionales en la informacion proporcionada; la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Es un componente aislado: no genera texto ni respuestas; su salida son embeddings de 2.048 canales que requieren un backbone compatible para tener sentido funcional.
- Extraccion no oficial: el repositorio es obra de un tercero (gatilin, "VisionScope") a partir del checkpoint de OpenBMB; aunque se documentan hashes y rangos, los shards completos no se rehashearon.
- Solo inferencia offline: el wrapper no mantiene estado de streaming, por lo que no sirve para transcripcion continua sin rediseno.
- Entrada fija: requiere log-mel de 80 bins de Whisper o waveforms de 16 kHz mono; no hay soporte para otras frecuencias de muestreo en la documentacion.
- Rango acotado a 9-3.000 frames y longitud de salida `floor(ceil(T/2)/5)`; los audios fuera de ese rango o de distinta longitud por lote no estan documentados.
- No se declaran idiomas soportados ni sesgos conocidos; la herencia multilingue del encoder Whisper es una suposicion y no esta verificada en el repositorio.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al encoder original de MiniCPM-o 5.5.
- Licencia Apache 2.0 del componente con copyright 2026 The OpenBMB Team: exige atribucion y preservacion del aviso de licencia en redistribuciones.
- Repositorio recien creado (30 de diciembre de 2026) sin descargas ni likes: no hay validacion externa ni comunidad que haya probado su integracion en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatilin/minicpm-o-5_5-audio-encoder
- Checkpoint upstream (commit fijado): https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/b2edea784972888c43d42ce5c76d97ea5814d4b9
- Implementacion fuente de OpenBMB: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/b2edea784972888c43d42ce5c76d97ea5814d4b9/modeling_minicpmo.py
- Archivos de trazabilidad en el repo: `extraction.json`, `tensors.json`, `ranges.json`, `manifest.json`, `validation.json`, `input_test.json`, `requirements.txt`, `LICENSE`
