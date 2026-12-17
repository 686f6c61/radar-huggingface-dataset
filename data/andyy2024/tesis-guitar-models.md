# andyy2024/tesis-guitar-models

## Resumen

`andyy2024/tesis-guitar-models` es un repositorio de pesos asociado a un trabajo de fin de grado titulado *Modelado de las interacciones acústicas en la guitarra mediante aprendizaje profundo*. No contiene un unico modelo, sino un conjunto de 25 redes de control DDSP (experimentos E2-E6), 15 refinadores neuronales derivados de BigVGAN-v2 a 44 kHz (experimento E7), denoisers mel de la ruta B y embeddings KAD precalculados. El objetivo es la sintesis de guitarra polifonica a partir de MIDI por cuerda, incorporando explicitamente interacciones acusticas como el cuerpo de la guitarra, el acoplamiento simpatico entre cuerdas, la inarmonicidad, el transitorio de pulsacion y la supervision de pastilla/captacion hexafonica.

El repositorio ocupa 17,9 GB y esta pensado como material reproducible de una tesis: el codigo asociado vive en `andyy2024-tesis/tesis-guitar` (licencia MIT) y un script (`work/fetch_assets.py`) descarga y coloca los ficheros en las rutas que esperan los experimentos. Todos los modelos se entrenaron sobre el split de entrenamiento de GuitarSet. La licencia de los pesos propios es CC BY 4.0, mientras que el checkpoint de terceros incluido (PANNs) conserva su licencia original MIT.

Es relevante ahora porque documenta de forma abierta una comparativa controlada frente al baseline DDSP-guitar y frente a refinadores BigVGAN-v2, con checkpoints seleccionados por validacion (KAD y FAD) y metricas reproducibles mediante embeddings cacheados. No es un modelo de lenguaje: no tiene contexto textual, idiomas ni capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDSP (redes de control) + refinadores neuronales BigVGAN-v2 (generador 44 kHz, 128 bandas, upsampling 512x) + denoisers mel (difusion superficial / flow-matching bridge) |
| Parametros totales | no disponible (no se indica el recuento por checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (dominio de audio; no aplica idioma) |
| Licencia | CC BY 4.0 para los pesos propios; el checkpoint PANNs incluido mantiene su licencia MIT original |
| Formato de pesos | PyTorch Lightning `.ckpt` (DDSP, con `state_dict` y `hyper_parameters`, sin estado de optimizador) y `.pt` (refinadores y denoisers); `mel_stats.npz`, `MANIFEST.sha256`, `args.json`, `hist.json` |

## Arquitectura y entrenamiento

El sistema combina un sintetizador DDSP de guitarra guiado por MIDI por cuerda con interacciones acusticas explicitas (cuerpo, acoplamiento simpatico, inarmonicidad, transitorio de pulsacion, supervision de pastilla/hex) y lo compara contra el baseline DDSP-guitar. Sobre la salida DDSP se aplican refinadores neuronales afinados desde BigVGAN-v2 (`nvidia/bigvgan_v2_44khz_128band_512x`, codigo en el commit `7d2b4545`), con varias rutas: mel (`e7a`), difusion (`e7b`), fuente (`e7c`), residual (`e7r`), residual-mel (`e7rm`) y una variante entrenada sobre la salida del baseline (`e7_base`). Los denoisers mel de la ruta B emplean difusion superficial o flow-matching bridge y se usan junto con `refiner/e7_1_copy`.

Todos los modelos se entrenaron sobre el split de entrenamiento de GuitarSet v1.1. Los checkpoints de DDSP corresponden al mejor checkpoint de validacion (experimentos E2-E6), y los refinadores al checkpoint seleccionado por KAD de validacion (mas el seleccionado por FAD en `e7a_ours` y `e7c_ours`). Los nombres de ejecucion cubren comparativa principal (`e2_*`, dos semillas), ablaciones (`e3_*`), entrenamiento adversarial (`e4*`), perdida en baja frecuencia (`e5*`), modelos temporales con atencion y LSTM causal (`e6*`) y refinadores (`e7*`). No se documenta el numero de tokens ni el volumen total de datos de entrenamiento mas alla de la referencia a GuitarSet.

## Capacidades

- Sintesis de audio de guitarra polifonica a partir de MIDI por cuerda mediante DDSP.
- Modelado explicito de interacciones acusticas: cuerpo, acoplamiento simpatico, inarmonicidad, transitorio de pulsacion y captacion de pastilla/hex.
- Refinamiento neuronal de la salida DDSP a 44 kHz con generadores BigVGAN-v2 afinados.
- Ruta de denoising mel mediante difusion superficial o flow-matching bridge.
- Evaluacion con embeddings KAD (Wavegram-LogMel CNN14 de PANNs y CLAP-music de LAION) y metricas KAD/FAD.
- Modelos temporales con atencion y LSTM causal (experimentos `e6*`) para capturar dependencias temporales.
- Entrenamiento adversarial (experimentos `e4*`) y perdida en baja frecuencia (`e5*`).
- No soporta generacion de texto, tool calling, agentes, razonamiento ni capacidades multilingues.

## Casos de uso

- Investigacion en sintesis de guitarra: usar los checkpoints `e2_*` para reproducir la comparativa principal frente al baseline DDSP-guitar con dos semillas y validar el efecto de las interacciones acusticas explicitas.
- Ablaciones controladas: emplear los checkpoints `e3_*` para aislar el impacto de cada interaccion acustica (cuerpo, acoplamiento simpatico, inarmonicidad, transitorio) en las metricas KAD/FAD.
- Refinamiento de audio DDSP: aplicar los generadores `e7a_*` (ruta mel) o `e7c_*` (ruta fuente) sobre la salida del sintetizador DDSP para mejorar la fidelidad percibida a 44 kHz.
- Denoising generativo: usar los denoisers `e7b_*` con `refiner/e7_1_copy` para post-procesar renders DDSP mediante difusion superficial o flow-matching bridge.
- Evaluacion reproducible sin re-renderizar: cargar los embeddings cacheados en `kad_emb/` (Wavegram-LogMel CNN14 y CLAP-music) para recalcular las tablas KAD sobre test y validacion.
- Modelado temporal de performances: emplear los modelos `e6*` (atencion y LSTM causal) para estudiar dependencias temporales en la sintesis de guitarra polifonica.
- Reproduccion de tesis: ejecutar `uv run python work/fetch_assets.py` en el repositorio `andyy2024-tesis/tesis-guitar` para descargar los pesos a las rutas esperadas y regenerar datasets, renders y ejemplos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas KAD (con embeddings Wavegram-LogMel CNN14 de PANNs y CLAP-music) y FAD, y checkpoints seleccionados por validacion KAD/FAD, pero no incluye valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 17,9 GB, pero no se desglosa el tamano por checkpoint ni la memoria necesaria en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican). El flujo previsto es PyTorch Lightning para los `.ckpt` y PyTorch para los `.pt`, con el codigo del repositorio `andyy2024-tesis/tesis-guitar`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `andyy2024/tesis-guitar-models` | DDSP + refinadores BigVGAN-v2 | no disponible | no aplica | KAD/FAD sin valores publicados en la informacion | CC BY 4.0 (pesos propios); PANNs MIT | Hugging Face, repo de 17,9 GB |
| `erl-j/ddsp-guitar-unified` | DDSP-guitar baseline | no disponible | no aplica | baseline de comparacion en la tesis | no disponible en la informacion | Hugging Face (referenciado) |
| `nvidia/bigvgan_v2_44khz_128band_512x` | Vocoder neuronal BigVGAN-v2 | no disponible | no aplica | punto de partida de los refinadores | MIT | Hugging Face (referenciado) |

## Limitaciones y advertencias

- Es un repositorio de pesos de tesis, no un modelo listo para produccion: requiere el codigo del repositorio `andyy2024-tesis/tesis-guitar` y rutas de ficheros concretas.
- Dominio muy restringido: sintesis de guitarra a partir de MIDI por cuerda entrenada solo con GuitarSet; no generaliza a otros instrumentos ni a otras tareas.
- No es un modelo de lenguaje: no tiene contexto textual, idiomas, tool calling ni capacidades de agentes.
- No se publican recuentos de parametros, requisitos de VRAM ni latencias en la informacion disponible.
- Los pesos propios son CC BY 4.0 (permiten uso comercial con atribucion), pero el checkpoint PANNs incluido conserva su licencia MIT original y debe respetarse por separado.
- El repositorio incluye un espejo del checkpoint PANNs porque el registro original en Zenodo no era accesible desde la red del autor; conviene verificar la integridad con `MANIFEST.sha256`.
- No se incluyen GuitarSet v1.1, el checkpoint DDSP-guitar, el punto de partida BigVGAN-v2 ni los datasets y renders preparados: deben obtenerse o regenerarse por separado.
- Los resultados de benchmarks (KAD/FAD) no aparecen con valores numericos en la informacion proporcionada, por lo que no es posible evaluar el rendimiento cuantitativo sin ejecutar el codigo.

## Enlaces

- Hugging Face: https://huggingface.co/andyy2024/tesis-guitar-models
- Codigo del proyecto: https://github.com/andyy2024-tesis/tesis-guitar
- GuitarSet v1.1 (Zenodo record 3371780): https://zenodo.org/record/3371780
- DDSP-guitar baseline: https://huggingface.co/erl-j/ddsp-guitar-unified
- BigVGAN-v2: https://huggingface.co/nvidia/bigvgan_v2_44khz_128band_512x
- Codigo BigVGAN: https://github.com/NVIDIA/BigVGAN (commit `7d2b4545`)
- LAION-CLAP music: https://huggingface.co/lukewys/laion_clap
