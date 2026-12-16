# epfl-xray-tape-ml-p2/xray-tape-denoising-models

## Resumen

Conjunto de pesos para la restauracion de audio leido de cinta magnetica mediante rayos X, desarrollado en el curso CS-433 Machine Learning (Project 2, ML for Science) de la EPFL en colaboracion con el Paul Scherrer Institute (PSI). El equipo lo forman Timael Andrie, Noa Floret y Paul Begel, con la supervision de Sebastian Gliga (PSI) y Alain Dufaux (EPFL).

El problema que resuelve es la degradacion inherente a la lectura no destructiva de cintas magneticas con un haz de rayos X: la senal capturada responde a `x' = h * x + n`, donde `x` es el sonido original, `h` es la respuesta del haz (un filtro paso bajo con unos -3 dB a 3,8 kHz) y `n` es ruido. La restauracion se plantea en dos etapas encadenadas: un denoiser basado en Mel-Band RoFormer (`ft1.pt`) que estima la senal filtrada `h * x`, seguido de un modelo de extension de ancho de banda basado en Apollo (`apollo_hx`) que reconstruye `x` a partir de `h * x`.

Es relevante porque demuestra que es posible recuperar audio inteligible y con calidad subjetiva razonable a partir de lecturas de rayos X de cintas magneticas, un caso de uso de preservacion patrimonial donde la reproduccion fisica de la cinta no es viable. El pipeline completo alcanza 7,07 dB de SI-SDR y 13,59 dB de distancia log-espectral sobre 500 clips de prueba simulados, frente a -8,1 dB y 40,6 dB de la entrada ruidosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: Mel-Band RoFormer (denoising) + Apollo (extension de ancho de banda) |
| Parametros totales | No disponible (pesos: `ft1.pt` 913 MB, `apollo_hx/best_model.pth` 67 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (audio); Mel-Band RoFormer se aplica en fragmentos de 8 s |
| Tipos de cuantizacion | No disponible (pesos en punto flotante `.pt` y `.pth`) |
| Idiomas soportados | No aplica (audio musical; sin datos de idioma) |
| Licencia | Multiple, sin licencia unica: ver `LICENSE.md`. `apollo_*` bajo CC BY-SA 4.0; `ft1.pt`/`ft2.pt` derivados de Mel-Band RoFormer de aufr33 (ver `LICENSE.md`); `a2sb_ft2/` solo investigacion no comercial |
| Formato de pesos | PyTorch (`.pt`, `.pth`, `.ckpt`) |

## Arquitectura y entrenamiento

La primera etapa es un Mel-Band RoFormer (`ft1.pt`), un transformer con atencion rotatoria adaptado a la separacion y restauracion de audio, fine-tuneado para predecir la senal filtrada `h * x` a partir de la lectura ruidosa `x'`. Se aplica sobre fragmentos de 8 s; con fragmentos de 4 s los bordes conservan algo de ruido. Existe una variante `ft2.pt` entrenada directamente con objetivo `x` en lugar de `h * x`, usada como comparacion en el informe.

La segunda etapa es Apollo (`apollo_hx`), un modelo de extension de ancho de banda fine-tuneado sobre pares `(h * x, x)` para reconstruir las frecuencias altas perdidas por el filtro del haz. El pipeline final es `ft1 -> apollo_hx`. Tambien se probaron variantes no retenidas: Apollo fine-tuneado sobre las salidas de `ft1` y `ft2` (`apollo_ft1/`, `apollo_ft2/`), checkpoints con ViSQOL en la funcion de perdida (`ft1_visqol.ckpt`, `ft2_visqol.ckpt`, `apollo_ft2_visqol/`) y A2SB fine-tuneado sobre `ft2` (`a2sb_ft2/`, dos mitades de difusion de 2,3 GB cada una).

El entrenamiento se hizo sobre lecturas simuladas de 23 472 clips de musica de 10 s (65 h) procedentes de MedleyDB, MUSDB18-HQ, MusicNet, RWC y un conjunto propio llamado UNAGI, generadas con el pipeline de emulacion del PSI. No se uso ninguna lectura real para las metricas, y los datos de entrenamiento no se distribuyen por restricciones de licencia y de divulgacion del pipeline de emulacion. No hay informacion sobre RLHF/DPO ni sobre tecnicas como decodificacion especulativa.

## Capacidades

- Denoising de audio: eliminacion de ruido en lecturas de cinta magnetica con rayos X, estimando la senal filtrada `h * x`.
- Extension de ancho de banda: reconstruccion de frecuencias altas perdidas por el filtro paso bajo del haz (corte aproximado a 3,8 kHz, -3 dB).
- Restauracion de audio extremo a extremo mediante el pipeline `ft1 -> apollo_hx`.
- Procesamiento de audio musical en fragmentos de 8 s.
- Salida de audio restaurado en formato WAV mediante el script `xdenoise.restore`.
- No dispone de tool calling, function calling, soporte de agentes, capacidades de vision, ni modo de razonamiento.
- No es un modelo de texto ni multilingue: no genera ni procesa lenguaje.

## Casos de uso

- Preservacion patrimonial de cintas magneticas: restaurar grabaciones historicas leidas con rayos X cuando la reproduccion fisica no es viable, usando el pipeline `ft1 -> apollo_hx` para obtener audio inteligible a partir de la lectura degradada.
- Digitalizacion de archivos musicales en riesgo: procesar lotes de lecturas de rayos X de cintas de musica (el modelo se entreno sobre MedleyDB, MUSDB18-HQ, MusicNet y RWC) para producir versiones escuchables sin tocar el soporte original.
- Investigacion en lectura no destructiva: servir como linea base reproducible para comparar nuevos pipelines de emulacion del PSI o nuevas tecnicas de denoising sobre el mismo tipo de degradacion `x' = h * x + n`.
- Evaluacion de tecnicas de restauracion: usar las variantes `ft1`, `ft2`, `apollo_ft1`, `apollo_ft2` y los checkpoints con ViSQOL para comparar objetivos de entrenamiento y funciones de perdida en un caso real de audio-to-audio.
- Prototipado de extension de ancho de banda: reutilizar `apollo_hx` (67 MB) como modulo ligero de reconstruccion de frecuencias altas en otros pipelines que partan de senales paso bajo.
- Docencia y proyectos academicos: el repositorio incluye `main.ipynb`, instrucciones de instalacion con `uv` y scripts de descarga con verificacion SHA-256, lo que facilita reproducir el flujo completo en un entorno de curso.

## Benchmarks y rendimiento

Resultados publicados por los autores sobre 500 clips de prueba simulados (metricas frente al clip limpio):

| Metrica | Entrada ruidosa | Pipeline `ft1 -> apollo_hx` |
|---|---|---|
| SI-SDR | -8,1 dB | 7,07 dB |
| Distancia log-espectral | 40,6 dB | 13,59 dB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos de denoising o extension de banda) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los pesos del pipeline final suman aproximadamente 980 MB (`ft1.pt` 913 MB + `apollo_hx` 67 MB), por lo que caben en GPU consumer de gama media-alta; el consumo real depende de la implementacion y del tamano de fragmento (8 s).
- GPU recomendadas: no especificadas por los autores. Por tamano de pesos, una RTX 4090 o una RTX 3090 deberian ser suficientes; no hay datos para A100/H100.
- Cabe en GPU consumer: si, segun el tamano de los pesos del pipeline final (menos de 1 GB en disco). Las variantes opcionales (`*_visqol.ckpt` de 2,7 GB, `a2sb_ft2/` de 2 x 2,3 GB) requieren mas memoria.
- Opciones de despliegue: scripts propios del repositorio (`python -m xdenoise.restore`), con PyTorch y torchaudio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xray-tape-denoising-models` (este) | Denoising + extension de banda para lecturas de rayos X | ~980 MB (pipeline final) | Fragmentos de 8 s | Multiple (ver `LICENSE.md`) | Hugging Face + GitHub |
| Mel-Band RoFormer (aufr33) | Separacion / restauracion de audio | 913 MB (`ft1.pt` derivado) | Fragmentos de audio | Ver `LICENSE.md` | Publico |
| Apollo (JusperLee) | Extension de ancho de banda | 67 MB (`apollo_*` derivado) | Fragmentos de audio | CC BY-SA 4.0 | Publico |
| A2SB (NVIDIA) | Restauracion de audio por difusion | 2 x 2,3 GB (`a2sb_ft2/` derivado) | Fragmentos de audio | Solo investigacion no comercial | Publico |

No se dispone de comparativas de rendimiento con otros modelos de restauracion de audio en la informacion proporcionada.

## Limitaciones y advertencias

- Los modelos se entrenaron exclusivamente con lecturas simuladas generadas por el pipeline de emulacion del PSI; no se uso ninguna lectura real para las metricas.
- Por encima de aproximadamente el doble de la frecuencia de corte, la senal ruidosa apenas contiene informacion del sonido: el modelo genera las frecuencias altas, no las recupera. El resultado puede sonar plausible sin ser fiel al original.
- Mel-Band RoFormer se aplica en fragmentos de 8 s; con fragmentos de 4 s los bordes conservan algo de ruido.
- No se ha probado con otras cintas, otros haces u otros tipos de audio distintos de la musica.
- Los datos de entrenamiento no se comparten por restricciones de licencia de las fuentes y de divulgacion del pipeline de emulacion.
- Licencia multiple: no hay una licencia unica. `apollo_*` es CC BY-SA 4.0; `ft1.pt` y `ft2.pt` derivan de Mel-Band RoFormer de aufr33 (ver `LICENSE.md`); `a2sb_ft2/` es solo para investigacion y evaluacion no comercial. Revisar `LICENSE.md` y `licenses/` antes de cualquier uso comercial.
- El codigo de los modelos (Mel-Band RoFormer y Apollo) no esta en el repositorio de pesos: los scripts lo descargan en commits fijados.
- Riesgo de alucinacion en el sentido de generar contenido de alta frecuencia no presente en la lectura original; no aplica el riesgo de alucinacion textual.
- No hay informacion sobre sesgos ni sobre comportamiento con audio fuera del dominio musical.

## Enlaces

- Hugging Face: https://huggingface.co/epfl-xray-tape-ml-p2/xray-tape-denoising-models
- Codigo, informe y ejemplos de escucha: https://github.com/noa-flo/xray-tape-denoising
- Mel-Band RoFormer (Wang et al., 2023): https://arxiv.org/abs/2310.01809
- Apollo (Li et al., ICASSP 2025): no disponible enlace en la informacion proporcionada
- A2SB (Kong et al., 2025): no disponible enlace en la informacion proporcionada
- Codigo de entrenamiento de ZFTurbo (Music-Source-Separation-Training): https://github.com/ZFTurbo/Music-Source-Separation-Training
