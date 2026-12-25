# mickael-palma/mila-helpers

## Resumen

Mila helpers es un repositorio de Hugging Face que agrupa programas auxiliares precompilados y modelos convertidos a Core ML para Mila, una aplicación de partituras y análisis musical para macOS. El objetivo es que la sección Settings → Helpers de la aplicación pueda instalarlos sin requerir Xcode, Swift ni Python, de modo que los asistentes se ejecutan únicamente sobre Core ML y Accelerate en Apple Silicon con macOS 15 o posterior.

El repositorio no contiene un único modelo, sino una colección de redes de transcripción, separación de fuentes y reconocimiento de audio musical: transcripción de piano (Transkun 2.0), detección de pulso (Beat This), transcripción de banda (dettato), transcripción de guitarra (CNN-MTL), letras cantadas (w2v-bert 2.0 music lyrics CTC), separación de stems (HTDemucs, HTDemucs_ft-bass), separación más allá de cuatro stems (DeFormer-S/M) y reconocimiento de voz (Qwen3-ASR 1.7B en MLX 8 bits). El repositorio ocupa 6,3 GB y se publica bajo una licencia mixta: cada componente conserva la licencia de su autor original.

La relevancia actual radica en su enfoque de distribución: Mila descarga los archivos en una revisión fijada del repositorio y verifica cada uno contra el SHA-256 de `manifest.json`, cuya propia huella lleva la aplicación. Para los pesos cuya licencia no permite redistribución se publican plantillas vacías que el asistente rellena en el Mac del usuario descargando el checkpoint original de su fuente fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea de redes: Transformer (HTDemucs, DeFormer, w2v-bert), CNN-MTL, semi-CRF (Transkun), CTC y modelos ASR; conversión a Core ML (MIL builder) y MLX |
| Parametros totales | No disponible de forma agregada; por componente: Qwen3-ASR 1.7B (1,7 mil millones), w2v-bert 2.0 music lyrics (tamaño no especificado), resto sin datos |
| Parametros activos | No disponible (no se indica que ningún componente sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit MLX (Qwen3-ASR 1.7B); half precision en DeFormer (salvo las normas); resto sin datos |
| Idiomas soportados | No disponibles (el reconocimiento de voz y de letras es multilingüe por naturaleza del modelo base, pero no se detalla) |
| Licencia | Mixta: código de Mila propietario (uso libre con Mila); componentes MIT, Apache-2.0 y CC-BY-NC 4.0 (DeFormer, solo no comercial); BS-RoFormer-SW sin licencia declarada |
| Formato de pesos | Core ML, safetensors, MLX 8-bit y plantillas sin pesos con recetas de mapeo de tensores |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: convierte y empaqueta redes publicadas por terceros. Las conversiones a Core ML se generan con el constructor MIL de coremltools desde los pesos publicados, sin alterar sus valores; DeFormer se convierte con su propio `convert.py` y se redondea a precisión media salvo en las normas. En DeFormer la red se divide en `Encoder`, `DeMix`, `Decode` y un `Readout-<stem>` por stem, con atención procesada en bloques de 16 filas, y la STFT queda fuera del modelo Core ML (la realiza `mila-stems` o `deformer-s/separate.py`).

Los modelos incluidos proceden de trabajos como Transkun 2.0 (transcripción de piano basada en semi-CRF a nivel de evento, NeurIPS 2021), Beat This (detección de pulso), dettato (transcripción de banda), Guitar-Transcription CNN-MTL (transcripción de guitarra por cuerda), w2v-bert 2.0 music lyrics CTC (letras cantadas), Hybrid Transformer Demucs (separación de fuentes) y DeFormer (separación latente más allá de cuatro stems). No se detallan en la información disponible los volúmenes de datos de entrenamiento, la composición de los datasets ni si hubo RLHF o DPO.

## Capacidades

- Separación de stems de audio musical mediante `mila-stems` (HTDemucs, HTDemucs_ft-bass y, vía plantillas, BS-RoFormer-SW y sus expertos).
- Transcripción de piano con Transkun 2.0, incluyendo ventanas de análisis y bandas mel leídas desde safetensors.
- Detección de pulso con Beat This `final0`.
- Transcripción de banda (dettato y dettato-drums).
- Transcripción de guitarra por cuerda con CNN-MTL (fold 2), a partir de espectros CQT armónicos y Mel.
- Reconocimiento de letras cantadas con w2v-bert 2.0 music lyrics CTC.
- Reconocimiento de voz con Qwen3-ASR 1.7B en MLX 8 bits para leer las palabras de una canción cuando no se aportan letras (en fase de prueba, aún no usado por ningún asistente).
- Separación de un instrumento perdido por los seis stems (piano eléctrico o sintetizador, piano acústico, cuerdas, vientos y metales) con DeFormer-S ("Accurate") y DeFormer-M ("Finest") para la función *Repair a Passage*.
- Ejecución íntegra en Apple Silicon sobre Core ML y Accelerate, sin dependencias de Python, Swift ni Xcode en tiempo de ejecución.

## Casos de uso

- Separación de stems en una aplicación de escritorio macOS: `mila-stems` divide una mezcla en componentes (batería, bajo, voz, etc.) para que el usuario pueda practicar o analizar cada pista por separado, aprovechando que la inferencia corre en Core ML sobre Apple Silicon sin instalar un entorno Python.
- Transcripción de piano a partitura: Transkun 2.0 convierte una grabación de piano en eventos de nota con tiempos, adecuado para generar partituras editables en Mila a partir de interpretaciones reales.
- Análisis rítmico y de pulso: Beat This detecta el tempo y los tiempos fuertes de una canción, útil para alinear la partitura con la grabación y para funciones de seguimiento de metrónomo.
- Transcripción de banda y de guitarra: dettato y CNN-MTL extraen las notas de bajo, batería y cada cuerda de la guitarra, permitiendo reconstruir arreglos o generar tablaturas.
- Reconocimiento de letras cantadas: w2v-bert 2.0 music lyrics CTC transcribe la letra de una canción cuando el usuario no la aporta, y Qwen3-ASR 1.7B sirve como alternativa en pruebas (en doce canciones, la canción se localizó por sus palabras en 10 de 12 casos, con el 71 % de las palabras a menos de 0,15 s de su nota y 49 minutos de música procesados en 5 minutos).
- Reparación de pasajes: DeFormer-S y DeFormer-M recuperan un instrumento ausente de los seis stems (por ejemplo, un piano acústico o cuerdas) y lo devuelven como pista independiente; en un M1, una ventana de 4 s cada 3 s tarda entre 30 y 50 s con S y entre 100 y 190 s con M, con un pico de 11,5 GB de memoria para S.
- Distribución verificable de modelos en una app: el patrón de `manifest.json` con SHA-256 por archivo y plantillas sin pesos permite integrar modelos de terceros con licencias restrictivas sin redistribuirlos, descargándolos del origen del autor en el Mac del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento aportados por la model card son:

| Componente | Metrica | Valor |
|---|---|---|
| DeFormer-S (Core ML) | Concordancia con el driver Python en `keys` | 58,9 dB |
| DeFormer-M (Core ML) | Concordancia con el driver Python en `keys` | 62,2 dB |
| DeFormer-S en M1 | Tiempo por ventana de 4 s (cada 3 s) | 30-50 s |
| DeFormer-M en M1 | Tiempo por ventana de 4 s (cada 3 s) | 100-190 s |
| DeFormer-S en M1 | Pico de memoria | 11,5 GB |
| Qwen3-ASR 1.7B (MLX 8 bits) | Localización de canción por palabras | 10/12 |
| Qwen3-ASR 1.7B (MLX 8 bits) | Palabras a menos de 0,15 s de su nota | 71 % |
| Qwen3-ASR 1.7B (MLX 8 bits) | Throughput | 49 min de música en 5 min |

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon con macOS 15 o posterior; los asistentes se ejecutan sobre Core ML y Accelerate.
- VRAM/memoria: DeFormer-S alcanzó un pico de 11,5 GB de memoria en un M1; el resto de componentes no tienen cifras publicadas.
- GPU recomendadas: no se especifican modelos concretos; el requisito es un SoC Apple Silicon (M1 en adelante según los datos de DeFormer).
- No está pensado para GPUs NVIDIA ni para ejecución en CUDA; no cabe en GPU consumer de otro fabricante por diseño.
- Despliegue: los binarios `bin/mila-*` se instalan desde Settings → Helpers de Mila; las plantillas se completan con `mila-stems --prepare` y `mila-voice --prepare`; Qwen3-ASR se distribuye en formato MLX 8 bits.
- Latencia y throughput: DeFormer-S 30-50 s y DeFormer-M 100-190 s por ventana de 4 s en M1; Qwen3-ASR procesa 49 min de música en 5 min. Resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mila helpers (este repo) | Colección; Qwen3-ASR 1.7B y otros sin datos | No disponible | Datos parciales (ver sección de benchmarks) | Mixta (MIT, Apache-2.0, CC-BY-NC 4.0, propietaria) | Hugging Face, 981 descargas |
| `facebook/DeFormer` v1.0.0 | No disponible en la información | No disponible | No disponible | CC-BY-NC 4.0 (no comercial) | GitHub y checkpoint original |
| `iky1e/demucs-mlx` (HTDemucs) | No disponible en la información | No disponible | No disponible | MIT | Hugging Face |
| `mlx-community/Qwen3-ASR-1.7B-8bit` | 1,7 mil millones | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia mixta: el código de Mila (`bin/mila-*`) es propietario, © mickael-palma, todos los derechos reservados, y solo es libre de usar con Mila; los componentes de terceros mantienen su licencia original.
- DeFormer-S, DeFormer-M, DeFormer-paper y DeFormer-paper-adv son CC-BY-NC 4.0: uso no comercial únicamente.
- BS-RoFormer-SW y sus tres expertos no declaran licencia en la información disponible; por eso solo se publican plantillas sin pesos.
- Los modelos con plantilla requieren conexión a la fuente original del autor en el Mac del usuario para completarse; no funcionan sin ese paso de preparación.
- Qwen3-ASR 1.7B está en fase de prueba: no lo usa ningún asistente todavía y no figura en `manifest.json`.
- Restricción de plataforma: solo Apple Silicon con macOS 15 o posterior; no hay soporte para Windows, Linux ni GPUs NVIDIA.
- DeFormer-M es notablemente lento en M1 (100-190 s por ventana de 4 s) y DeFormer-S requiere hasta 11,5 GB de memoria.
- No se han publicado datos de sesgos, riesgo de alucinación ni evaluaciones multilingües detalladas en la información disponible.
- Las conversiones a Core ML de DeFormer no se compararon con los modelos PyTorch originales; la concordancia indicada es frente al driver Python de las mismas redes convertidas.

## Enlaces

- Hugging Face: https://huggingface.co/mickael-palma/mila-helpers
- Licencia y manifiesto: https://huggingface.co/mickael-palma/mila-helpers/blob/main/README.md
- Transkun: https://github.com/Yujia-Yan/Transkun
- Guitar-Transcription: https://github.com/ErenReyhanlioglu/Guitar-Transcription
- Hybrid Transformer Demucs: https://github.com/facebookresearch/demucs
- DeFormer: https://github.com/facebookresearch/DeFormer
- Beat This (origen): `safe-models/beat-this-final0`
- dettato (origen): `kobimusic/dettato`, `kobimusic/dettato-drums`
- Guitar-Transcription CNN-MTL (origen): `MehmetErenn0/guitar-transcription-cnn-mtl`
- w2v-bert music lyrics (origen): `mrfakename/w2v-bert-2.0-music-lyrics-ctc`
- Qwen3-ASR 1.7B (origen): `Qwen/Qwen3-ASR-1.7B`, `mlx-community/Qwen3-ASR-1.7B-8bit`
- DeFormer (origen): `facebook/DeFormer` v1.0.0
- BS-RoFormer-SW (origen): `lumabeat/bs-roformer-sw`
