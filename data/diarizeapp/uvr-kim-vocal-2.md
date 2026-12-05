# diarizeapp/uvr-kim-vocal-2

## Resumen

UVR Kim Vocal 2 es un modelo de separacion de fuentes de audio especializado en la extraccion de voces y la mejora del habla, empaquetado en formato ONNX y mantenido por el ecosistema diarizeapp (repositorio de Benjamin Zysberg). No es un modelo de lenguaje: es una red de separacion de fuentes basada en la arquitectura MDX-Net, la misma familia que emplea la herramienta Ultimate Vocal Remover (UVR), y su funcion es aislar la pista vocal del acompanamiento instrumental en una mezcla musical. El repositorio actua como espejo canonico para evitar dependencias rotas (errores 404) en pipelines de diarizacion y separacion.

El artefacto publicado es un unico fichero ONNX monolitico en precision FP16 de 31,9 MiB, lo que lo hace extremadamente ligero y apto para inferencia en CPU, GPU y aceleradores DirectML. El repositorio completo ocupa 0,1 GB y declara licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribucion mas alla de las habituales de dicha licencia.

Su relevancia actual radica en la portabilidad: al distribuirse como ONNX con soporte para CUDA, TensorRT, DirectML y CPU SIMD (x86_64 y ARM NEON), puede integrarse en aplicaciones de escritorio, moviles y servidores sin depender de frameworks de deep learning pesados. La model card documenta una politica de auto-seleccion de artefactos cuantizados segun el hardware, aunque en la informacion disponible solo se expone el artefacto FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MDX-Net (red de separacion de fuentes de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | FP16 (unico artefacto publicado); la politica del autor menciona FP8 E4M3FN, INT8 QDQ, INT4 W4A16 y variantes QNN W4A16/W8A16 como objetivos de auto-seleccion |
| Idiomas soportados | no disponible (el modelo opera sobre senal de audio, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero `Kim_Vocal_2.fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia MDX-Net, una arquitectura de separacion de fuentes de audio basada en redes convolucionales que operan sobre espectrogramas. MDX-Net procesa la mezcla en el dominio tiempo-frecuencia y estima mascaras o componentes para aislar la fuente vocal del resto de instrumentos. El repositorio no documenta el numero de parametros, el volumen de datos de entrenamiento ni la composicion del dataset; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado y despliegue: el modelo se distribuye como ONNX monolitico en FP16 con un manifiesto de cuantizacion (`quant_manifest.json`, esquema v1) que permite enrutamiento automatico segun el hardware. La model card reporta una similitud coseno de 0,999928 frente a los pesos FP32 originales y una relacion senal-ruido (SNR) de 37,70 dB para el artefacto FP16, lo que indica una degradacion practicamente nula respecto a la version sin cuantizar. Los pesos FP32 heredados han sido eliminados del repositorio.

## Capacidades

- Separacion de voces: aisla la pista vocal de una mezcla musical completa.
- Mejora del habla: reduce el acompanamiento instrumental y el ruido musical en grabaciones.
- Extraccion de voz para diarizacion: prepara audio limpio antes de tareas de identificacion de hablantes.
- Inferencia en multiples backends: CUDA, TensorRT, DirectML y CPU SIMD (x86_64 y ARM NEON).
- Ejecucion en NPU: soporte documentado para Qualcomm Hexagon HTP NPU mediante binarios EPContext precompilados (W4A16/W8A16).
- Procesamiento por lotes: al ser un modelo ONNX ligero, admite batching en pipelines de audio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de audio.

## Casos de uso

- Separacion de voces en produccion musical: el modelo permite generar versiones instrumentales (karaoke) y pistas a capela a partir de una mezcla, con un artefacto de 31,9 MiB que puede ejecutarse en tiempo real en CPU.
- Preprocesado para diarizacion de hablantes: en un pipeline de diarizacion, aislar la voz antes de la deteccion de turnos mejora la precision cuando el audio contiene musica de fondo, algo habitual en podcasts, programas de television y reuniones grabadas.
- Limpieza de audio para transcripcion automatica: eliminar la musica de fondo antes de alimentar un sistema ASR reduce errores de reconocimiento en entrevistas, documentales y contenido de redes sociales.
- Edicion de audio en aplicaciones de escritorio: al distribuirse como ONNX con soporte DirectML y CPU, puede integrarse en aplicaciones nativas de Windows o macOS sin dependencias de CUDA.
- Procesamiento en moviles y dispositivos ARM: el soporte ARM NEON y los binarios QNN para Hexagon HTP permiten ejecutar la separacion en dispositivos Snapdragon sin conexion a la nube.
- Restauracion de archivos de audio historicos: separar la voz del acompanamiento en grabaciones antiguas facilita tareas de remasterizacion y archivo.
- Generacion de datasets de voz: extraer voces limpias de material audiovisual para construir corpus de entrenamiento de modelos de sintesis de voz o reconocimiento del habla.

## Benchmarks y rendimiento

La model card solo reporta metricas de fidelidad de cuantizacion, no benchmarks de calidad de separacion (SDR, SIR, SAR) frente a otros modelos:

| Metrica | Valor |
|---|---|
| Similitud coseno vs FP32 | 0,999928 |
| SNR (dB) | 37,70 |
| Tamano del artefacto FP16 | 31,9 MiB |
| SM minimo (CUDA) | 7,5 |

No se han publicado resultados de benchmarks de separacion de fuentes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el artefacto FP16; el modelo completo pesa 31,9 MiB, por lo que el consumo de memoria es minimo.
- GPU recomendadas: cualquier GPU NVIDIA con SM >= 7,5 (Turing en adelante) para CUDA/TensorRT; GPUs AMD e Intel via DirectML.
- Consumer GPU: cabe holgadamente en cualquier GPU de consumo, incluidas GTX 16xx, RTX 20xx/30xx/40xx y equivalentes AMD.
- CPU: ejecutable en x86_64 y ARM NEON como fallback universal.
- NPU: Qualcomm Hexagon HTP soportada mediante binarios EPContext precompilados; la model card indica que en Hexagon DSP se ejecuta via DirectML, CUDA o CPU.
- Despliegue: ONNX Runtime (CUDA EP, TensorRT EP, DirectML EP, CPU EP), integrable en UVR y en pipelines propios basados en ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| UVR Kim Vocal 2 (este) | MDX-Net | ONNX FP16 | 31,9 MiB | Apache 2.0 | Espejo canonico mantenido por diarizeapp, con manifiesto de cuantizacion |
| UVR MDX-Net (modelos originales) | MDX-Net | PyTorch/ONNX | variable | segun modelo | Familia de referencia en Ultimate Vocal Remover |
| Demucs (Meta) | Hibrida (waveform + espectrograma) | PyTorch | cientos de MB | MIT | Separacion de 4 stems, mas pesado, requiere GPU para tiempo real |
| Spleeter (Deezer) | U-Net sobre espectrogramas | TensorFlow | decenas de MB | MIT | Separacion 2/4/5 stems, menos preciso que MDX-Net en voces |

La comparativa con Demucs y Spleeter se basa en conocimiento general de la familia de modelos; la informacion proporcionada no incluye datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Calidad de separacion dependiente del genero musical y de la mezcla; no se han publicado metricas SDR/SIR en la informacion disponible.
- El unico artefacto publicado es FP16; las variantes FP8, INT8 e INT4 mencionadas en la politica de auto-seleccion no aparecen como ficheros en la informacion disponible.
- El soporte en Hexagon HTP NPU requiere binarios EPContext precompilados que no se detallan en el repositorio.
- Riesgo de artefactos audibles en pasajes con voces superpuestas o instrumentos con rango frecuencial proximo a la voz.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con las obligaciones habituales de la licencia (incluir aviso de copyright y licencia).
- El repositorio tiene 497 descargas y 0 likes, lo que sugiere una adopcion limitada; conviene validar la calidad en el caso de uso concreto antes de produccion.
- No hay informacion sobre sesgos, ya que el modelo no procesa texto ni datos personales directamente, pero el audio de entrada puede contener voces identificables y estar sujeto a normativa de proteccion de datos.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/uvr-kim-vocal-2
- Repositorio del mantenedor (diarizeapp): https://github.com/benzy/diarize
- Ultimate Vocal Remover (herramienta que emplea esta familia de modelos): https://github.com/Anjok07/ultimatevocalremovergui
- ONNX Runtime: https://onnxruntime.ai/
