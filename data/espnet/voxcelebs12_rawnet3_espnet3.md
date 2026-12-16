# espnet/voxcelebs12_rawnet3_espnet3

## Resumen

El modelo `espnet/voxcelebs12_rawnet3_espnet3` es un sistema de verificacion de locutor (speaker verification) empaquetado para ESPnet3, generado a partir de la receta `egs3/voxceleb/esp2_spk`. Lo desarrolla la comunidad ESPnet (con el creador identificado como `popcornell`) y se distribuye como un bundle `model_pack` que se carga mediante `InferenceModel.from_packed()` para producir una puntuacion de similitud entre dos audios. No es un modelo generativo: su tarea es decidir si dos grabaciones pertenecen al mismo hablante.

Tecnicamente es una red neuronal convolucional de tipo RawNet3 con frontend sinc (256 filtros sinc, kernel 251, stride 16) y preenfasis de 0,97, seguida de un encoder RawNet3 con `model_scale=8`, `ndim=1024` y salida de 1536 dimensiones, pooling por atencion estadistica de canal (`chn_attn_stat`) y un proyector que reduce a un embedding de 192 dimensiones. El modelo completo tiene 28.532.866 parametros (114,13 MB en float32) y se entrena con perdida AAM-Softmax con top-k.

Es relevante porque reproduce, dentro del nuevo pipeline ESPnet3, los resultados de la receta clasica de ESPnet2 (`espnet/voxcelebs12_rawnet3`), obteniendo 0,755 % de EER en Vox1-O limpio con el protocolo indicado, frente al 0,750 % del modelo publicado equivalente bajo el mismo protocolo. Sirve como referencia reproducible para investigacion en biometria de voz y como base para sistemas de autenticacion por voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RawNet3 (CNN) con frontend sinc + pooling `chn_attn_stat` + proyector RawNet3 |
| Parametros totales | 28.532.866 (100 % entrenables, 0 no entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa segmentos de audio; `target_duration` de 3,0 s en preprocesado y 4 recortes de 8 s por enunciado en evaluacion) |
| Tipos de cuantizacion | no disponible (pesos en `torch.float32`, 100,1 % del dtype; `torch.int64` 0,0 %) |
| Idiomas soportados | no disponible (independiente del idioma; entrenado con VoxCeleb 1+2) |
| Licencia | no disponible |
| Formato de pesos | bundle `model_pack` de ESPnet3 (pesos PyTorch `.pth` empaquetados) |

Otros datos del bundle: 24.345 buffers (97,5 KB), 103 modulos (82 hojas), tamano del repositorio 0,1 GB.

## Arquitectura y entrenamiento

El sistema sigue la arquitectura RawNet3 de ESPnet-SPK. La entrada de audio pasa por un frontend `asteroid_frontend` que aplica filtros sinc (`sinc_filters=256`, `sinc_kernel_size=251`, `sinc_stride=16`, `preemph_coef=0.97`, `log_term=1e-6`), tras lo cual un encoder RawNet3 con `model_scale=8`, `ndim=1024` y `output_size=1536` extrae representaciones. El pooling `chn_attn_stat` agrega la informacion temporal y un proyector RawNet3 reduce la salida a un embedding de 192 dimensiones. La clasificacion durante el entrenamiento usa `aamsoftmax_sc_topk` con `margin=0.3`, `scale=30`, `K=3`, `mp=0.06` y `k_top=5` sobre 21.615 locutores (`spk_num=21615`).

El entrenamiento se realizo sobre VoxCeleb 1+2 dev con perturbacion de velocidad (factores 0,9 / 1,0 / 1,1), aumento con MUSAN (speech, noise, music) y RIR (`noise_apply_prob=0.5`, `rir_apply_prob=0.5`), durante 40 epocas en una sola GPU con batch global 512 y precision `bf16-mixed`. Optimizador Adam (`lr=0.001`, `weight_decay=5e-5`) con scheduler `CosineAnnealingWarmupRestarts` (`first_cycle_steps=72690`, `warmup_steps=1000`, `max_lr=0.001`, `min_lr=5e-6`, `gamma=0.75`). El muestreo usa `SpeakerBalancedBatchSampler`. No se menciona RLHF ni DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Verificacion de locutor: compara dos audios (`speech` y `speech2`) y devuelve una puntuacion de similitud coseno.
- Extraccion de embeddings de locutor de 192 dimensiones, aptos para comparacion por coseno sin normalizacion de puntuaciones.
- Reconocimiento de locutor cerrado durante el entrenamiento (clasificacion sobre 21.615 identidades de VoxCeleb 1+2).
- Robustez a ruido y reverberacion gracias al aumento con MUSAN y RIR durante el entrenamiento.
- Robustez a variaciones de velocidad del habla (0,9x a 1,1x) por perturbacion de velocidad en entrenamiento.
- Procesamiento de audio a 16 kHz con segmentos objetivo de 3,0 s en preprocesado.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues en el sentido de LLM: es un modelo discriminativo de audio.

## Casos de uso

- Autenticacion por voz en sistemas de acceso: el modelo compara un audio de enrolamiento con un audio de prueba y devuelve una puntuacion coseno; con un umbral calibrado sobre EER/minDCF se puede aceptar o rechazar al usuario.
- Verificacion de identidad en call centers: permite comprobar si el locutor de una llamada coincide con el cliente enrolado, usando segmentos de 3 s y varios recortes por enunciado para reducir la varianza de la puntuacion.
- Deteccion de fraude y suplantacion de identidad: al comparar la voz de una llamada con el perfil biometrico del titular, un EER de 0,755 % en Vox1-O ofrece una referencia de fiabilidad para decidir umbrales operativos.
- Diarizacion asistida: los embeddings de 192 dimensiones se pueden usar para agrupar segmentos de audio por locutor en grabaciones de reuniones, entrevistas o transcripciones.
- Investigacion en biometria de voz: sirve como linea base reproducible en ESPnet3 para comparar nuevas arquitecturas, funciones de perdida o estrategias de aumento de datos frente a un resultado conocido (0,755 % EER).
- Control de calidad de datasets de audio: permite detectar si dos grabaciones etiquetadas con el mismo locutor corresponden realmente a la misma persona, o si hay duplicados entre particiones de entrenamiento y test.
- Sistemas de kiosco o dispositivos con voz: con 28,5 M de parametros y 114 MB en float32, el modelo es lo bastante pequeno para ejecutarse en CPU o en GPU de consumo en tareas de verificacion puntual.

## Benchmarks y rendimiento

| Dataset | EER (%) | minDCF |
|---|---|---|
| vox1_o (Vox1-O limpio) | 0,755 | 0,06078 |

Protocolo indicado en la model card: pesos de la ultima epoca (`last.pth`, epoca 40), 4 recortes de 8 s equiespaciados por enunciado, puntuacion coseno y sin normalizacion de puntuaciones. Como referencia, la receta ESPnet2 `espnet/voxcelebs12_rawnet3` reporta 0,739 % EER y su modelo publicado obtiene 0,750 % EER bajo el mismo protocolo. No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos en float32 ocupan aproximadamente 114 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre, incluyendo GPUs integradas o de gama baja.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo desde una GTX 1060 o RTX 3060 en adelante es mas que suficiente; A100 o H100 no aportan ventaja practica para este tamano.
- Cabe en consumer GPU: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: el bundle se carga con `espnet3.publication.inference_model.InferenceModel.from_packed("model_pack")`; no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER Vox1-O | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/voxcelebs12_rawnet3_espnet3 (este) | 28,5 M | segmentos de audio, 16 kHz | 0,755 % (minDCF 0,06078) | no disponible | Hugging Face, bundle ESPnet3 |
| espnet/voxcelebs12_rawnet3 | no disponible | segmentos de audio | 0,739 % reportado / 0,750 % medido con el mismo protocolo | no disponible | Hugging Face, ESPnet2 |
| Otras alternativas (ECAPA-TDNN, WavLM-based, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos en la informacion disponible es frente a la receta ESPnet2 equivalente, que obtiene un EER ligeramente inferior (0,739 % reportado, 0,750 % medido). No se dispone de datos de otros sistemas de verificacion de locutor en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo discriminativo de audio, no un modelo de lenguaje: no genera texto ni responde instrucciones.
- El EER de 0,755 % corresponde a Vox1-O limpio; en condiciones reales de ruido, canal telefonico o reverberacion el rendimiento degradara respecto a ese dato.
- El protocolo de evaluacion usa 4 recortes de 8 s por enunciado y puntuacion coseno sin normalizacion; cambiar el numero de recortes, la duracion o aplicar normalizacion de puntuaciones altera los resultados.
- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial sin consultar el repositorio original.
- Los datos de entrenamiento (VoxCeleb 1+2) son mayoritariamente de habla en ingles con condiciones de grabacion de YouTube; el sesgo hacia ese dominio y hacia determinados acentos o generos puede afectar a la generalizacion.
- Riesgo de falsos positivos y falsos negativos en funcion del umbral elegido; el minDCF de 0,06078 indica que la calibracion del umbral es critica en produccion.
- El modelo se distribuye como bundle propietario de ESPnet3 (`model_pack`) y depende de la libreria `espnet3` para su carga; no se documentan formatos alternativos de exportacion.
- El repositorio tiene solo 46 descargas y 0 likes, y fue creado en 2026; se trata de un artefacto reciente con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/voxcelebs12_rawnet3_espnet3
- Receta ESPnet2 de referencia: https://huggingface.co/espnet/voxcelebs12_rawnet3
- Repositorio de origen del bundle: https://github.com/popcornell/espnet.git
- Cita ESPnet-SPK (Interspeech 2024): Jung, Jee-weon; Zhang, Wangyou; Shi, Jiatong; Aldeneh, Zakaria; Higuchi, Takuya; Theobald, Barry-John; Abdelaziz, Ahmed Hussen; Watanabe, Shinji. "ESPnet-SPK: full pipeline speaker embedding toolkit with reproducible recipes, self-supervised front-ends, and off-the-shelf models".
