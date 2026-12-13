# mrfakename/overtone

## Resumen

Overtone es un modelo de extension de ancho de banda y restauracion de audio estereo que lleva senales comprimidas o limitadas en frecuencia (MP3, AAC, Ogg Vorbis, Opus, pistas con filtro paso bajo) a 48 kHz estereo. Lo desarrolla mrfakename (fakerybakery) y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje: es un modelo de audio-to-audio orientado a la restauracion musical y a la reconstruccion de contenido espectral perdido por la compresion con perdida.

Tecnicamente es un modelo generativo basado en flow matching que opera directamente en el dominio STFT complejo Mid/Side con compresion cubica (`|Z|^(1/3)`), usando una U-Net convolucional 2D con un cuello de botella Axial DiT. No emplea vocoder neuronal separado: la reconstruccion se hace en el propio espacio espectral y se invierte la STFT. Requiere solo 2 pasos de flow matching (Euler) para generar la salida a 48 kHz.

Se distribuye en dos checkpoints: `overtone-base` (30,8 M parametros, 61,6 MB en FP16) y `overtone-small` (18,7 M parametros, 37,4 MB en FP16), este ultimo con inferencia mas rapida. Es una release experimental: el autor advierte de que las salidas pueden contener artefactos audibles y anuncia una version mas entrenada posteriormente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net convolucional 2D con cuello de botella Axial DiT; flow matching en espacio STFT complejo Mid/Side |
| Parametros totales | 30,8 M (base) / 18,7 M (small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventana definida por la STFT, no por tokens de texto) |
| Tipos de cuantizacion | FP16 documentado; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de audio, independiente de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mas JSON de configuracion de arquitectura por checkpoint) |

## Arquitectura y entrenamiento

Overtone trabaja en el dominio de la transformada de Fourier de corto plazo (STFT) compleja, en representacion Mid/Side estereo, con una compresion cubica de la magnitud (`|Z|^(1/3)`) para estabilizar el rango dinamico. Sobre ese espacio opera una U-Net convolucional 2D cuyo cuello de botella es un Axial DiT (Diffusion Transformer con atencion axial). El modelo `base` emplea un cuello de botella Axial DiT de doble escala (bandas 0–9 kHz y 9–24 kHz) con conexion residual con compuertas (gated residual); el modelo `small` usa un cuello de botella Axial DiT uniforme de 32 bandas, lo que reduce coste y acelera la inferencia. No hay vocoder neuronal: la salida se obtiene invirtiendo la STFT reconstruida.

El metodo generativo es flow matching, con solo 2 pasos de Euler por defecto, lo que da una latencia muy baja. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF/DPO (no aplicables en este dominio). La informacion disponible no especifica el volumen ni la procedencia de los datos de entrenamiento. El autor califica la release como experimental y anuncia una version mas entrenada.

## Capacidades

- Extension de ancho de banda: reconstruye contenido espectral hasta 24 kHz (salida a 48 kHz) a partir de entradas limitadas en banda.
- Restauracion de audio comprimido: corrige artefactos de MP3, AAC, Ogg Vorbis y Opus de baja tasa de bits.
- Procesamiento estereo: opera sobre canales Mid/Side, preservando la imagen estereo.
- Generacion en 2 pasos de flow matching, sin vocoder neuronal separado.
- Procesamiento por lotes de ficheros mediante CLI (`overtone input.mp3 output.flac`) y API Python (`Overtone.from_pretrained`).
- Soporte FP16 (flag `--fp16`) y ejecucion en MPS (Apple Silicon) ademas de GPU.
- Dos variantes con distinto compromiso velocidad/calidad (`base` y `small`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada en sentido generativo de voz: es exclusivamente audio-to-audio de restauracion.

## Casos de uso

- Restauracion de archivos musicales comprimidos: convertir MP3 de 32 kbps y 22 kHz a FLAC a 48 kHz estereo, recuperando agudos y reduciendo artefactos de compresion, como muestran los ejemplos de la model card (Daft Punk, Radiohead, Fleetwood Mac).
- Remasterizacion de archivos historicos o de baja calidad: procesar grabaciones con filtro paso bajo aplicado para devolverles contenido en la banda alta.
- Preprocesado en pipelines de produccion musical: normalizar la tasa de muestreo y el ancho de banda de material de archivo antes de mezcla o masterizacion.
- Restauracion de audio para video y podcast: mejorar pistas de audio comprimidas antes de su publicacion o reedicion.
- Archivado y preservacion digital: elevar la calidad de ficheros comprimidos en bibliotecas de audio manteniendo el original intacto.
- Procesamiento por lotes en servidores: usar la variante `small` (mayor velocidad) para restaurar grandes volumenes de ficheros con coste reducido, o `base` cuando prime la calidad.
- Integracion en herramientas de escritorio o apps de musica: la API Python y el CLI permiten incorporar la restauracion como paso previo a la reproduccion o exportacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de velocidad de inferencia en MPS FP16:

| Checkpoint | Parametros | Tamano FP16 | Pasos por defecto | Velocidad MPS FP16 |
|---|---:|---:|---:|---:|
| overtone-base | 30,8 M | 61,6 MB | 2 | ~1,4x tiempo real |
| overtone-small | 18,7 M | 37,4 MB | 2 | ~4,2x tiempo real |

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; los pesos en FP16 ocupan 61,6 MB (base) y 37,4 MB (small), por lo que el modelo cabe holgadamente en cualquier GPU consumer actual.
- GPU recomendadas: cualquier GPU con soporte FP16 (RTX 20xx en adelante, A100, H100); tambien funciona en Apple Silicon via MPS.
- Cabe en GPU consumer: si, sin problema, incluidas GPUs de gama baja y portatiles.
- Opciones de despliegue: CLI oficial (`overtone`), API Python (`Overtone.from_pretrained`), y el paquete instalable desde GitHub (`pip install git+https://github.com/fakerybakery/overtone.git`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: en MPS FP16, ~1,4x tiempo real (base) y ~4,2x tiempo real (small) con 2 pasos. No se aportan cifras para GPU CUDA.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de extension de ancho de banda o restauracion de audio (por ejemplo, vocoders neuronales o modelos de restauracion espectral), ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Release experimental: el autor advierte explicitamente de que las salidas pueden contener artefactos audibles; no se recomienda como solucion definitiva en produccion critica sin validacion.
- Riesgo de artefactos y de invencion espectral: al ser un modelo generativo, puede reconstruir contenido que no estaba en la senal original, alterando el timbre o anadiendo detalles no presentes.
- Sin datos publicados de evaluacion objetiva (MOS, PESQ, etc.) en la informacion disponible, lo que dificulta cuantificar la mejora real.
- No es un modelo de lenguaje ni de voz: no genera texto, no hace tool calling ni razonamiento; usarlo fuera del ambito audio-to-audio no tiene sentido.
- Idiomas y contexto de texto: no aplica; el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones exactas del repositorio y de las dependencias del paquete de inferencia.
- El repo es muy reciente (creado en diciembre de 2026) y con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion por la comunidad practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/overtone
- Codigo de inferencia (GitHub): https://github.com/fakerybakery/overtone
- Demo Space: https://huggingface.co/spaces/mrfakename/overtone-demo
