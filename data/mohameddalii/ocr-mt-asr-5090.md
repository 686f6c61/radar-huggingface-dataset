# mohameddalii/ocr-mt-asr-5090

## Resumen

`mohameddalii/ocr-mt-asr-5090` no es un modelo con pesos propios, sino un kit de despliegue (scripts de servicio, motores y un gateway FastAPI con Swagger) que orquesta tres procesos vLLM colocados simultáneamente en una misma GPU RTX 5090 de 32 GB en precisión bf16 y sin cuantización. Los modelos subyacentes que vLLM descarga son tres repositorios oficiales: `Qwen/Qwen3-4B-Instruct-2507` (traducción automática, 2048 tokens de contexto, 8 secuencias paralelas), PaddleOCR-VL (OCR de página completa con recortes de layout, 8192 tokens, 8 secuencias) y Cohere Transcribe Arabic (reconocimiento de voz en árabe, 128 tokens de contexto, 128 secuencias).

El problema que resuelve es la operación conjunta de OCR, traducción y ASR en un único acelerador de consumo: reparte la memoria con fracciones de utilización de GPU (0,36 para MT, 0,38 para OCR y 0,16 para ASR, que suman 0,90) e impone un orden de arranque (MT, después OCR, después ASR) para evitar OOM. Sobre esos tres motores expone un contrato HTTP de backend con endpoints de ingesta de ficheros, traducción, OCR, transcripción, detección de idioma, reescritura de documentos manteniendo el layout y devolución de segmentos alineados.

Es relevante para desarrolladores que necesitan un pipeline multimodal de documentos y audio de bajo coste en una sola tarjeta (el autor documenta la puesta en marcha en una instancia Vast.ai con RTX 5090), ya que evita gestionar tres servicios de inferencia por separado y ofrece una interfaz uniforme con salida en Word, Excel y PowerPoint. El tamaño del repositorio es de 0,0 GB porque solo contiene scripts y motores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (kit de orquestación de tres procesos vLLM; los motores subyacentes son Qwen3-4B-Instruct-2507, PaddleOCR-VL y Cohere Transcribe Arabic) |
| Parámetros totales | No disponible (el kit no publica pesos; el modelo de MT referenciado es de 4B) |
| Parámetros activos | No disponible |
| Longitud de contexto | 2048 (Qwen3-MT), 8192 (PaddleOCR-VL), 128 (Cohere ASR) |
| Tipos de cuantización | bf16 sin cuantización (el autor desaconseja explícitamente cambiar a 4 bits) |
| Idiomas soportados | No disponible como listado; el ASR está orientado a árabe, el gateway maneja árabe (Noto Naskh + HarfBuzz) e inglés (`ar`/`en`), y la traducción usa códigos ISO 639-1 (`ar`, `en`, `fr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica al repositorio (scripts + motores); vLLM descarga los repositorios oficiales de los modelos |
| Pipeline declarado | translation |
| Librería | vllm |
| Puertos internos | 8091 (MT), 8092 (OCR), 8093 (ASR), 18000 (gateway) |
| Reparto de GPU | 0,36 (~11,4 GB) MT; 0,38 (~12,2 GB) OCR; 0,16 (~5,5 GB) ASR |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye pesos: es un kit operativo. Su arquitectura lógica son tres servidores vLLM independientes, cada uno con su propia fracción de memoria y su propia ventana de contexto, más un gateway FastAPI que normaliza las peticiones. El reparto de memoria está parametrizado por variables de entorno (`MT_GPU_UTIL`, `OCR_GPU_UTIL`, `ASR_GPU_UTIL`) con valores por defecto que suman 0,90, de modo que queda margen en la GPU de 32 GB para overhead de CUDA y caché de prefix. El orden de arranque es obligatorio: primero Qwen3-MT, luego PaddleOCR-VL y por último Cohere ASR.

A nivel de motores, el de traducción es `Qwen/Qwen3-4B-Instruct-2507` con cache de prefijo y alias (`Qwen3-4B` / `Qwen/Qwen3-4B`); el de OCR es PaddleOCR-VL, invocado con el prompt `OCR:` y trabajo sobre recortes de layout; el de ASR es Cohere Transcribe Arabic, expuesto en `/v1/audio/transcriptions`. El gateway añade lógica propia: troceado de textos largos para encajar en los 2048 tokens de Qwen, filtrado de CJK en OCR salvo que la página sea realmente china, conversión con ffmpeg a WAV de 16 kHz mono y fragmentación en bloques de 30 segundos para el ASR, además de exportación de documentos con reemplazo in situ del texto original por la traducción. No se documentan datos de entrenamiento, composición del dataset ni etapas de RLHF/DPO, al no tratarse de un modelo entrenado por el autor.

## Capacidades

- Traducción automática entre idiomas identificados con códigos ISO 639-1 (`ar`, `en`, `fr`) mediante Qwen3-4B-Instruct-2507, con troceado automático de textos largos.
- OCR de página completa con PaddleOCR-VL, con recortes de layout y filtrado de caracteres CJK cuando la página no es china.
- Reconocimiento de voz (ASR) orientado a árabe con Cohere Transcribe Arabic, con detección automática de silencio y eliminación del marcador de vacío.
- Detección de idioma de un fichero subido (`POST /detect`).
- Ingesta genérica de ficheros de cualquier tipo (`POST /ingest`), que devuelve texto, idioma, tipo y método empleado.
- Traducción de documentos conservando el layout original en Word (`.docx`), Excel (`.xlsx`) y PowerPoint (`.pptx`), escribiendo la traducción en las celdas y formas originales.
- Exportación de segmentos alineados (`POST /segments/file`): pares `{index, align, original, translated}` alineados por título, línea y frase, solo en JSON.
- Soporte de árabe con tipografía Noto Naskh y HarfBuzz para el renderizado correcto en documentos.
- Gateway con Swagger en `/docs`, servicios de salud (`/health`) y estado de los tres modelos (`/status`), además de un PDF con el contrato de backend.
- Transcripción de audio con conversión previa por ffmpeg (mp3, mp4, wav y otros formatos).

## Casos de uso

- Digitalización de facturas y albarranes: `POST /ingest` sobre un PDF extrae texto, idioma y tipo de fichero, y `/translate` o `/file2text` devuelven la versión en otro idioma; el OCR de PaddleOCR-VL con 8192 tokens de contexto permite procesar páginas densas en una sola pasada.
- Traducción de contratos y documentación corporativa manteniendo el formato: `/file2text` reemplaza el texto original por la traducción en Word o PowerPoint conservando tamaños de página, fondo y posiciones de los bloques, algo que un pipeline de traducción puramente textual no consigue.
- Localización de presentaciones y hojas de cálculo: Excel y PowerPoint permanecen como `.xlsx` y `.pptx` y la traducción se escribe en las celdas y formas originales, lo que permite entregar el fichero al equipo comercial sin reconstruirlo.
- Transcripción de llamadas o notas de voz en árabe: `/transcribe` convierte a WAV de 16 kHz mono, fragmenta en bloques de 30 s y saltea los tramos en silencio, con 128 secuencias paralelas para lotes grandes de audio.
- Sistemas de memoria de traducción y control de calidad: `/segments/file` devuelve pares original/traducción alineados por título, línea y frase en JSON, directamente utilizable para revisión lingüística o para alimentar una base terminológica.
- Enrutado de contenido multilingüe por idioma: `/detect` identifica el idioma antes de decidir el idioma destino o el modelo, evitando pasar por MT contenido que ya está en el idioma objetivo.
- Punto de entrada único para una aplicación web: el gateway incluye Swagger y un archivo PDF con el contrato de backend, de modo que el equipo frontend puede integrar `/ingest`, `/translate`, `/ocr` y `/transcribe` sin conocer los tres servicios vLLM subyacentes.
- Reparto de recursos en una sola tarjeta: permite levantar un servicio multiusuario de OCR + MT + ASR en una RTX 5090 de 32 GB con una ocupación de memoria controlada (0,90 de la GPU) y sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU objetivo: una única NVIDIA RTX 5090 de 32 GB, en bf16 y sin cuantización (el autor indica explícitamente que no se cambie a 4 bits).
- Reparto de memoria documentado: Qwen3-MT 0,36 (~11,4 GB), PaddleOCR-VL 0,38 (~12,2 GB), Cohere Transcribe Arabic 0,16 (~5,5 GB). La suma de 0,90 deja margen para el runtime de CUDA.
- No cabe en GPU de consumo con menos de 32 GB (p. ej. RTX 4090 de 24 GB) manteniendo los tres servicios simultáneos con este reparto; no se documentan configuraciones alternativas.
- Instalación en una caja Linux genérica: entorno virtual con `venv`, dependencias con `uv pip install -r requirements.txt`, y reinstalación de PyTorch desde el índice `cu128` en Blackwell si fallan los tensores CUDA. Se requieren además `librosa` y `soundfile` para el audio de Cohere.
- Despliegue en Vast.ai: la instancia necesita tres puertos normales libres (por defecto 10100, 10200 y 3000) más el puerto 8000 de la imagen para el gateway; el script `vast/install_vast.sh` copia los wrappers de supervisor, arranca los tres servicios en orden y crea un túnel Cloudflare (`*.trycloudflare.com`) delante del gateway.
- Opciones de despliegue: el kit usa vLLM como motor de inferencia para los tres modelos; el gateway es FastAPI. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los únicos parámetros de concurrencia publicados son 8 secuencias paralelas para MT y OCR, y 128 para el ASR.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a kits comparables de orquestación ni resultados de rendimiento frente a alternativas.

| Solución | Modelos | GPU | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `mohameddalii/ocr-mt-asr-5090` | Qwen3-4B-Instruct-2507 + PaddleOCR-VL + Cohere Transcribe Arabic | RTX 5090 (32 GB) | 2048 / 8192 / 128 | Apache-2.0 | Publicado |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: el despliegue depende de que vLLM descargue los repositorios oficiales de Qwen, PaddleOCR y Cohere, con la disponibilidad y condiciones que estos tengan.
- La suma de fracciones de GPU es un límite duro documentado: no se deben subir MT y OCR hasta superar aproximadamente 0,90 junto con ASR, y el orden de arranque (MT, OCR, ASR) es obligatorio para evitar OOM.
- El autor desaconseja el cambio a 4 bits; cualquier ajuste de cuantización queda fuera de lo probado.
- El ASR está orientado a árabe y el gateway manipula árabe e inglés de forma explícita (`ar`/`en`); la cobertura de otros idiomas no está documentada y la lista de idiomas aparece como no disponible.
- El OCR filtra caracteres CJK salvo que la página sea realmente china, lo que puede eliminar texto legítimo en documentos mixtos.
- El ASR fragmenta en bloques de 30 s y descarta tramos solo con silencio, con el riesgo de perder contenido en pausas largas o cortar palabras en las fronteras de bloque.
- `/segments/file` devuelve exclusivamente JSON, sin fichero ni enlace; la alineación es heurística por título, línea y frase y puede fallar en maquetaciones irregulares.
- La dependencia de `ffmpeg` para la conversión de audio y de `librosa`/`soundfile` debe resolverse en el entorno antes de usar el ASR.
- En Vast.ai la URL pública pasa por un túnel Cloudflare de inicio rápido generado dinámicamente; el certificado HTTPS del IP de Vast es autofirmado (`jupyter.vast.ai`) y el autor indica que no debe usarse desde el backend.
- No hay resultados de benchmarks ni estimaciones de latencia o throughput publicados, por lo que el rendimiento en producción no está validado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado es de 0,0 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mohameddalii/ocr-mt-asr-5090
- Modelo de traducción referenciado: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Índice de PyTorch con CUDA 12.8 (instrucción de instalación en la model card): https://download.pytorch.org/whl/cu128
- No se proporcionan enlaces a papers, blogs, repositorios ni demos adicionales en la información disponible.
