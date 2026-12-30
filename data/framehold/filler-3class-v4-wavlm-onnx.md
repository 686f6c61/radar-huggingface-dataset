# FrameHold/filler-3class-v4-wavlm-onnx

## Resumen

FrameHold/filler-3class-v4-wavlm-onnx es un detector de muletillas del ingles a nivel de trama: clasifica cada 20 ms de audio como `none`, `uh` o `um`. Lo desarrolla el usuario FrameHold y deriva de microsoft/wavlm-base-plus. No necesita modelo ASR, transcripcion ni GPU: procesa audio de 16 kHz mono con onnxruntime en CPU a unas 22-28 veces tiempo real.

El modelo resuelve la deteccion automatica de disfluencias en ingles para postproduccion de audio y video (marcado de lineas de tiempo para DaVinci Resolve, Audacity o Reaper), analisis linguistico y limpieza de grabaciones. Su relevancia es practica: sustituye el backbone DistilHuBERT de la version 3 (48 MB) por WavLM-Base+ y sube el recall en AMI close-mic de 78.6 % a 88.7 % (F1 de 0.861 a 0.916), manteniendo una precision de 0.952 y 0.22 falsos positivos por minuto.

Se distribuye como ONNX autocontenido de 192 MB en FP16 (382.8 MB en FP32), con contrato `audio` -> `probs` compatible con la version anterior y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional WavLM-Base+ con cabeza de clasificacion por trama (3 clases) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana bidireccional; el autor recomienda procesar en fragmentos solapados de 20 s descartando 0.5 s en los bordes |
| Tipos de cuantizacion | FP16 (192.0 MB) y FP32 (382.8 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`filler_3class_v4_wavlm_fp16.onnx`, `filler_3class_v4_wavlm_fp32.onnx`) + `config.json` |

Contrato del modelo:

| | Nombre | Forma | Tipo | Notas |
|---|---|---|---|---|
| Entrada | `audio` | `(1, samples)` | float32 | PCM mono 16 kHz en [-1.0, 1.0], longitud dinamica |
| Salida | `probs` | `(1, frames, 3)` | float32 | Softmax `[none, uh, um]`, 20 ms / 320 muestras por trama |

## Arquitectura y entrenamiento

El modelo parte de microsoft/wavlm-base-plus, un transformer bidireccional para representaciones de voz, y le anade una cabeza de clasificacion por trama que produce probabilidades softmax sobre tres clases (`none`, `uh`, `um`) cada 20 ms. La entrada pasa por una CNN de 7 capas que elimina una trama de borde (10 s -> 499 tramas). No es causal.

El entrenamiento y la evaluacion usan fronteras de anotacion obtenidas por alineamiento forzado, no etiquetas de trama marcadas a mano. Los conjuntos de datos citados son `edinburghcstr/ami`, `amaai-lab/DisfluencySpeech` y `openslr/librispeech_asr`. La model card no detalla numero de tokens, composicion exacta del dataset ni si hubo RLHF/DPO. Incluye un softmax calibrado integrado en el ONNX FP16: la diferencia maxima frente a FP32 es de 0.00077 (PyTorch frente a ONNX FP32: 0.000001).

## Capacidades

- Clasificacion de audio por trama en tres clases: `none`, `uh`, `um`, a 20 ms de resolucion.
- Deteccion de muletillas en ingles mediante un decodificador de eventos que agrupa tramas consecutivas (parametros `threshold`, `min_frames`, `merge_gap`).
- Inferencia en CPU con onnxruntime, sin ASR, transcripcion ni GPU.
- Contrato ONNX exacto compatible con la version 3 (`audio` -> `probs`), lo que permite sustitucion directa.
- Exportacion de marcadores temporales a DaVinci Resolve (`.edl`), Audacity (`.txt`) y Reaper (`.csv`) a traves de la herramienta `uhmark`.
- Ejecucion 100 % en cliente mediante WASM en la aplicacion web `uhmark`; ejecucion offline en local con `uvx`.
- No soporta tool calling, function calling, agentes, vision ni audio generativo.
- Solo detecta `uh` y `um`; no detecta "like", "you know", "so", repeticiones, tartamudeos ni "er"/"hmm".

## Casos de uso

- Postproduccion de video y podcast: detectar `uh`/`um` con marcas temporales en `.edl`, `.txt` o `.csv` y acelerar el corte o silenciado manual en DaVinci Resolve, Audacity o Reaper. La precision de 0.952 y 0.22 falsos positivos por minuto reducen el retrabajo.
- Limpieza masiva de grabaciones: procesar 10 minutos de audio en 35-40 segundos en CPU, lo que permite lotes largos sin alquilar GPU.
- Analisis linguistico y de disfluencias: obtener eventos por palabra con inicio, fin, duracion y probabilidad pico para estudios de fluidez verbal o entrenamiento de oratoria.
- Edicion asistida en el navegador: la version WASM de `uhmark` permite al editor subir un archivo y ver las marcas sin instalar nada ni enviar audio a servidores.
- Integracion en pipelines de transcripcion: enriquecer transcripciones con marcas de disfluencia usando las marcas temporales del modelo, sin depender de ASR para localizar las muletillas.
- Control de calidad de grabaciones de estudio: el preset "Strict" (threshold 0.40) sirve para senalar candidatos a regrabacion con pocos falsos positivos; el preset "High recall" (0.30) para revision completa en postproduccion.
- Herramientas de accesibilidad auditiva: generar transcripciones limpias eliminando muletillas o resaltando su frecuencia como indicador de claridad del discurso.

## Benchmarks y rendimiento

| Metrica | V3 (DistilHuBERT, 48 MB) | V4 (WavLM-Base+, 192 MB FP16) |
|---|---|---|
| Recall en AMI close-mic (held-out) | 78.6 % | 87.8-88.7 % |
| F1 en AMI close-mic (held-out) | 0.861 | 0.914-0.916 |
| Precision en AMI close-mic | no disponible en la model card | 0.952 |
| Falsas alarmas en audio limpio | no disponible en la model card | 0.22 FP/min |
| F1 en micro de sala (far-field) | 0.710 | 0.803 (+9.3 F1) |
| Velocidad en CPU | ~50-60x tiempo real | ~22-28x tiempo real |

Otros datos de la model card: sobre silencio digital puro la probabilidad maxima de muletilla (`P(uh) + P(um)`) es 0.0027; la diferencia maxima FP16 frente a FP32 es 0.00077. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de ASR, ya que el modelo no es generativo.

## Requisitos de hardware

- Inferencia en CPU con onnxruntime; el autor indica que no requiere GPU.
- Velocidad: unas 22-28 veces tiempo real con el modelo FP16 y 21-31 veces con el FP32; 10 minutos de audio en 35-40 segundos.
- Tamanio del modelo: 192.0 MB (FP16) o 382.8 MB (FP32), con consumo de RAM adicional por el buffer de audio y las activaciones.
- GPU recomendadas: no disponible; el modelo esta disenado para CPU. Nvidia A100, H100 o RTX 4090 no son necesarias.
- Opciones de despliegue: onnxruntime (`CPUExecutionProvider`), integracion en la herramienta `uhmark`, y la aplicacion web WASM en Hugging Face Spaces.
- Recomendacion del autor para requisitos minimos: usar `FrameHold/filler-3class-v3-onnx` (48 MB FP16 / 96 MB FP32, ~50-60x tiempo real) si se necesita streaming de microfono en directo o descarga minima en navegador.

## Comparativa con modelos similares

| Modelo | Backbone | Tamano | Recall AMI close-mic | F1 close-mic | F1 far-field | Velocidad CPU | Licencia |
|---|---|---|---|---|---|---|---|
| FrameHold/filler-3class-v4-wavlm-onnx | WavLM-Base+ | 192 MB FP16 / 382.8 MB FP32 | 87.8-88.7 % | 0.914-0.916 | 0.803 | ~22-28x RT | Apache 2.0 |
| FrameHold/filler-3class-v3-onnx | DistilHuBERT | 48 MB FP16 / 96 MB FP32 | 78.6 % | 0.861 | 0.710 | ~50-60x RT | no disponible en la informacion proporcionada |
| Alternativas de deteccion de disfluencias (p. ej. detectores basados en ASR) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance restringido: solo ingles y solo `uh` y `um`. No detecta "like", "you know", "so", repeticiones, tartamudeos ni "er"/"hmm".
- El modelo no es causal (transformer bidireccional); para archivos largos hay que trocear en ventanas solapadas de 20 s y descartar 0.5 s en los bordes, como hace `uhmark`. No es adecuado para streaming sin esa gestion.
- Las fronteras de entrenamiento y evaluacion provienen de alineamiento forzado, no de etiquetas de trama marcadas a mano; esto introduce sesgo en los limites de los eventos.
- Riesgo de falsas alarmas en habla con ruido o acentos no representados en AMI, DisfluencySpeech y LibriSpeech; la model card solo reporta 0.22 FP/min en audio limpio.
- Diferencia de calidad entre micro cercano (F1 0.916) y micro de sala (F1 0.803); en entornos reverberantes la fiabilidad baja.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y avisos; los datasets de entrenamiento tienen sus propias condiciones que deben revisarse.
- El decodificador tiene tres presets con umbrales (0.35, 0.30, 0.40) y parametros `min_frames=4` y `merge_gap=3`; cambiarlos altera precision y recall, por lo que conviene fijarlos en produccion.
- Es un detector de patron binario, no un modelo generativo: no produce transcripciones ni contexto semantico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrameHold/filler-3class-v4-wavlm-onnx
- Version anterior V3: https://huggingface.co/FrameHold/filler-3class-v3-onnx
- Aplicacion web (WASM, cliente): https://huggingface.co/spaces/FrameHold/uhmark
- Repositorio de la herramienta `uhmark`: https://huggingface.co/spaces/FrameHold/uhmark
- Modelo base: https://huggingface.co/microsoft/wavlm-base-plus
- Dataset AMI: `edinburghcstr/ami`
- Dataset DisfluencySpeech: `amaai-lab/DisfluencySpeech`
- Dataset LibriSpeech ASR: `openslr/librispeech_asr`
