# mrfakename/overtone

## Resumen

Overtone es un modelo de extension de banda y restauracion de audio estereo que convierte material comprimido o limitado en frecuencia (MP3, AAC, Ogg Vorbis, Opus o pistas con filtro paso bajo) en audio estereo a 48 kHz. Lo desarrolla mrfakename (fakerybakery) y se distribuye con licencia Apache 2.0 en Hugging Face.

A diferencia de los pipelines clasicos de superresolucion de audio que trabajan en el dominio de la forma de onda o dependen de un vocoder neuronal separado, Overtone opera directamente en el espacio STFT complejo Mid/Side con compresion cubica (`|Z|^(1/3)`), usando un U-Net convolucional 2D con cuello de botella Axial DiT y un esquema de flow matching. Genera la salida en solo 2 pasos de Euler.

Es relevante por su eficiencia: el checkpoint base tiene 30,8 M de parametros (61,6 MB en FP16) y el small 18,7 M (37,4 MB), lo que permite restauracion a mas velocidad que tiempo real incluso en Apple Silicon con MPS. La release es experimental y el propio autor advierte de artefactos audibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre STFT complejo Mid/Side; U-Net convolucional 2D con cuello de botella Axial DiT |
| Parametros totales | 30,8 M (base); 18,7 M (small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio-to-audio, no de texto) |
| Tipos de cuantizacion | FP16 (safetensors); no se documentan otras |
| Idiomas soportados | no disponible (procesa audio, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`overtone-base.safetensors`, `overtone-small.safetensors`) mas JSON de configuracion por checkpoint |

## Arquitectura y entrenamiento

Overtone modela la transformacion de audio degradado a 48 kHz mediante flow matching en el dominio espectral. La representacion de entrada y salida es el STFT complejo en canales Mid/Side, con compresion cubica de magnitud (`|Z|^(1/3)`) para estabilizar la dinamica. La red es un U-Net convolucional 2D con un cuello de botella Axial DiT que atiende de forma axial sobre las dimensiones tiempo y frecuencia. No hay vocoder neuronal independiente: la reconstruccion se hace por inversa de STFT tras la integracion de los pasos de flow matching (2 pasos de Euler por defecto).

El checkpoint base usa un cuello de botella Axial DiT de doble escala (0-9 kHz y 9-24 kHz) con residual con puerta (gated residual); el small usa un cuello de botella Uniform 32-band Axial DiT para inferencia mas rapida. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, que no aplican en un modelo de audio. El autor indica que el entrenamiento fue esponsorizado por Hugging Face y que la release es experimental, con una version mas entrenada prevista.

## Capacidades

- Extension de banda de audio estereo a 48 kHz desde entradas comprimidas (MP3, AAC, Ogg Vorbis, Opus) o con filtro paso bajo.
- Restauracion de codec: recuperacion de contenido de alta frecuencia perdido por compresion.
- Procesamiento directo en espectrograma complejo Mid/Side, sin vocoder separado.
- Inferencia en 2 pasos de flow matching (Euler), con control del numero de pasos via API.
- Dos variantes de modelo: `base` (mayor fidelidad) y `small` (mayor velocidad).
- Soporte CLI (`overtone input.mp3 output.flac --fp16`) y API Python (`Overtone.from_pretrained(...).enhance_file(...)`).
- Ejecucion en CPU, GPU y Apple Silicon con MPS en FP16.
- No es un modelo de texto: no soporta generacion de lenguaje, codigo, tool calling ni agentes.

## Casos de uso

- Restauracion de archivos musicales de baja calidad: convertir MP3 de 32 kbps y 22 kHz a FLAC a 48 kHz para archivo o reproduccion en equipos de alta fidelidad; el modelo reconstruye la banda 9-24 kHz que el codec elimino.
- Reacondicionamiento de catalogos historicos: procesar en lote grabaciones digitalizadas con filtro paso bajo o codificadas con bitrates bajos para su publicacion en plataformas de streaming.
- Mejora de audio en produccion de video: elevar pistas de audio de archivo o de fuentes web a 48 kHz estereo antes de mezclarlas en proyectos de edicion.
- Preprocesado para modelos de musica o separacion de fuentes: servir como etapa previa que devuelve audio estereo de banda completa a pipelines que esperan 48 kHz.
- Prototipado en local sin GPU dedicada: con 37,4 MB (small) en FP16 y ~4,2x tiempo real en MPS, se puede integrar en herramientas de escritorio en Mac.
- Evaluacion de codecs y pipelines: comparar audio original frente a restaurado para estudiar artefactos de codec y comportamiento de la extension de banda.
- Recuperacion de grabaciones de radio o podcasts con audio limitado en frecuencia antes de transcripcion o montaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (por ejemplo PESQ, ViSQOL, MUSHRA o FAD) en la informacion disponible. Los unicos datos de rendimiento publicados son las velocidades de inferencia en Apple Silicon con MPS en FP16:

| Checkpoint | Parametros | Tamano FP16 | Pasos por defecto | Velocidad MPS FP16 |
|---|---:|---:|---:|---:|
| `overtone-base.safetensors` | 30,8 M | 61,6 MB | 2 | ~1,4x tiempo real |
| `overtone-small.safetensors` | 18,7 M | 37,4 MB | 2 | ~4,2x tiempo real |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de pesos, el base en FP16 ocupa 61,6 MB y el small 37,4 MB, por lo que la huella de memoria es minima y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de PyTorch en FP16 (RTX serie 20/30/40, A100, H100); tambien funciona en CPU. El autor reporta ~1,4x tiempo real (base) y ~4,2x tiempo real (small) en Apple Silicon con MPS FP16.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; los pesos son de decenas de MB.
- Opciones de despliegue: paquete `overtone` instalable desde GitHub (`pip install git+https://github.com/fakerybakery/overtone.git`), CLI `overtone` y API Python `Overtone.from_pretrained(...)`; tambien existe un Space de demostracion en Hugging Face. No se documenta integracion con vLLM, llama.cpp, Ollama o TGI (son herramientas de texto, no aplicables a este modelo).
- Latencia y throughput: inferencia en 2 pasos de Euler; ~1,4x tiempo real (base) y ~4,2x tiempo real (small) en MPS FP16. No hay datos de latencia en GPU CUDA ni CPU.

## Comparativa con modelos similares

No se proporcionan en la informacion disponible datos de modelos comparables de extension de banda (por ejemplo AudioSR, AERO o apollo) para establecer una comparativa con cifras verificables. Los unicos datos objetivos disponibles de Overtone son sus dos checkpoints:

| Modelo | Parametros | Salida | Pasos | Velocidad MPS FP16 | Licencia |
|---|---:|---|---:|---:|---|
| Overtone base | 30,8 M | 48 kHz estereo | 2 | ~1,4x RT | Apache 2.0 |
| Overtone small | 18,7 M | 48 kHz estereo | 2 | ~4,2x RT | Apache 2.0 |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Release experimental: el autor advierte explicitamente de que las salidas pueden contener artefactos audibles; se espera una version mas entrenada.
- Alucinacion espectral: al reconstruir altas frecuencias, el modelo puede generar contenido no presente en la senal original; no es una recuperacion fisicamente exacta, sino una estimacion generativa.
- Ambito limitado: disenado para audio estereo musical; no se documenta comportamiento en voz aislada, mono, entornos ruidosos o frecuencias de muestreo distintas a las de entrenamiento.
- No es un modelo de texto: no tiene capacidades linguisticas, de codigo ni de agentes; las filas de contexto e idiomas no aplican.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan clausulas adicionales ni condiciones de atribucion en la model card.
- Sin benchmarks publicados: no hay metricas objetivas de calidad (PESQ/ViSQOL/MUSHRA) para validar la calidad de restauracion en produccion; se recomienda evaluacion propia.
- Dependencia de codigo externo: la inferencia requiere el repositorio de GitHub `fakerybakery/overtone`; los checkpoints por si solos no son autosuficientes sin la implementacion.
- Uso de FP16: la CLI y la API sugieren `--fp16`/`fp16=True`; no se documenta el comportamiento en FP32 ni posibles diferencias de calidad.

## Enlaces

- [Hugging Face: mrfakename/overtone](https://huggingface.co/mrfakename/overtone)
- [Demo Space](https://huggingface.co/spaces/mrfakename/overtone-demo)
- [Repositorio GitHub con codigo de inferencia](https://github.com/fakerybakery/overtone)
- [Muestras de audio (ejemplos de entrada y restaurado)](https://huggingface.co/mrfakename/overtone/tree/main/samples)
