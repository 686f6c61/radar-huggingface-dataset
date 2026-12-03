# GhaythMahadin/Nuqta-Arabic-OCR-0.8B-GGUF

## Resumen

Nuqta-Arabic-OCR-0.8B-GGUF es la distribucion en formato GGUF del modelo Nuqta-Arabic-OCR-0.8B, un modelo multimodal de reconocimiento optico de caracteres (OCR) especializado en texto arabe impreso, incluidos los signos diacriticos (tashkeel). Lo publica GhaythMahadin como build cuantizada del modelo base de SalahALHaismawi, orientada a ejecucion local con llama.cpp en moviles, portatiles y equipos de escritorio, sin conexion a internet.

El modelo resuelve un problema concreto: leer paginas arabes impresas de forma fiable en hardware modesto. Con 809 millones de parametros, transcribe texto copiando solo los diacriticos visibles en la imagen y casi nunca los anade, algo poco habitual en modelos OCR genericos. Gracias a la cuantizacion Q4_K_M, el conjunto de pesos ocupa unos 560 MB y el modelo completo funciona en aproximadamente 1,6 GB de RAM, lo que lo hace viable en Android, iOS, Mac, Windows y Linux sobre CPU o GPU.

Es relevante porque combina tres cosas dificiles de encontrar juntas: OCR arabe con preservacion de tashkeel, un tamano que cabe en dispositivos de consumo y una licencia Apache 2.0 que permite uso comercial. La arquitectura sigue el esquema multimodal de Qwen3.5 con codificador visual separado (mmproj), y el contexto de trabajo recomendado es de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), esquema Qwen3.5 con codificador visual mtmd |
| Parametros totales | 809.551.168 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (recomendado; el valor por defecto reserva unos 5,5 GB de RAM) |
| Tipos de cuantizacion | Q4_K_M (560 MB), Q8_0 (873 MB); codificador visual mmproj en f16 (205 MB) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado en f16 |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo image-text-to-text que sigue el esquema de Qwen3.5 con soporte mtmd (multimodal) en llama.cpp. La parte de vision se distribuye como un archivo independiente (mmproj en f16, 205 MB) que siempre debe acompanar al modelo principal. El modelo base fue entrenado con un tamano de entrada recomendado de aproximadamente 2,4 megapixeles para paginas completas; el autor indica que entrenar a ese tamano es critico para la precision, ya que imagenes de pagina mas pequenas degradan la lectura de forma notable.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona evaluacion sobre KITAB-Bench (conjuntos Hindawi, PATS-OCR, SynthesizeAR, Adab) y Misraj-DocOCR, lo que sugiere entrenamiento y evaluacion orientados a documentos arabes impresos, lineas de texto y poesia. La build GGUF incorpora los ajustes de lectura de Nuqta directamente en los metadatos: decodificacion greedy (temperatura 0, sin penalizacion de repeticion), thinking desactivado en la plantilla de chat y un tamano minimo de imagen de aproximadamente 1 megapixel para ampliar paginas pequenas antes de leerlas.

## Capacidades

- Transcripcion OCR de texto arabe impreso, incluyendo paginas de libros completas.
- Preservacion de tashkeel: copia solo los diacriticos visibles en la imagen y casi nunca los anade.
- Modo sin diacriticos: transcribe el texto eliminando todo el tashkeel.
- Conversion a Markdown: encabezados, parrafos, listas y tablas en orden de lectura.
- Procesamiento de recortes de lineas de texto y de palabras sueltas (incluida poesia).
- Ejecucion totalmente offline en Android, iOS, Mac, Windows y Linux, sobre CPU o GPU.
- Integracion con llama.cpp mediante `llama-mtmd-cli` y `llama-server` (API compatible con OpenAI).
- Compatibilidad con aplicaciones de chat basadas en llama.cpp (PocketPal, LM Studio, Jan, Ollama) que lean los metadatos del modelo.
- Soporte de razonamiento desactivable: el modelo puede emitir un bloque think vacio al inicio que conviene descartar.

## Casos de uso

- Digitalizacion de libros arabes con tashkeel: el modelo transcribe paginas completas a 2,4 MP preservando los diacriticos impresos, lo que resulta adecuado para corpus linguisticos y ediciones criticas donde la vocalizacion es informacion relevante.
- OCR en movil sin conexion: con Q4_K_M (560 MB) y unos 1,6 GB de RAM totales, se puede integrar en apps Android e iOS que lean documentos en campo, sin enviar imagenes a servidores externos y con los primeros resultados en unos 2 segundos.
- Conversion de documentos escaneados a Markdown: el prompt de Markdown permite extraer encabezados, listas y tablas en orden de lectura, util para pipelines de ingesta documental en sistemas de gestion del conocimiento.
- Procesamiento por lotes en servidor local: `llama-server` expone una API compatible con OpenAI que acepta una imagen y un prompt por peticion, lo que permite montar un servicio OCR interno sin dependencias en la nube.
- Extraccion de lineas y recortes para anotacion: el modelo lee lineas impresas con un CER de 0,014 en PATS-OCR (Q4_K_M), adecuado para tareas de preanotacion en proyectos de etiquetado de corpus arabes.
- Lectura de poesia y fragmentos breves: aunque el CER sube en recortes de palabras de poesia (0,291 en Adab con Q4_K_M), el modelo sigue siendo util para transcripcion asistida con revision humana en publicaciones literarias.
- Digitalizacion en portatiles de bajos recursos: con Q8_0 (873 MB) y decodificacion greedy, un portatil sin GPU dedicada procesa una pagina completa de 1,2 MP en unos 21 segundos, lo que hace viable la conversion de archivos pequenos en oficinas sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados de la model card: tasa de error de caracteres (CER, menor es mejor) con decodificacion greedy y normalizacion KITAB-Bench, sobre las primeras 40 imagenes de cada conjunto, comparando el modelo bf16 (vLLM) con la cuantizacion Q4_K_M (llama.cpp, CPU).

| Conjunto KITAB-Bench | bf16 | Q4_K_M GGUF |
|---|---|---|
| Hindawi (paginas de libro con tashkeel, tamano recomendado) | 0,031 | 0,028 |
| PATS-OCR (lineas impresas) | 0,009 | 0,014 |
| SynthesizeAR (lineas sinteticas) | 0,041 | 0,038 |
| Adab (recortes de palabras de poesia) | 0,275 | 0,291 |

En los benchmarks completos, segun la model card principal, el modelo de 0,8B obtiene KITAB-Bench CER 0,117 y Misraj-DocOCR MARS 77,1. El autor senala que las diferencias entre bf16 y Q4_K_M estan dentro del ruido entre paginas.

Rendimiento medido en la model card: portatil con CPU de 8 hilos y sin GPU, Q4_K_M, una pagina completa de libro.

| Tamano de pagina | Codificacion de imagen | Total |
|---|---|---|
| 2,4 MP | 18 s | 39 s |
| 1,2 MP | 6 s | 21 s |

Una linea de texto tarda unos 2 segundos. Una CPU de movil es mas lenta; una GPU de movil (Metal en iPhone, Vulkan u OpenCL en Android) suele ser bastante mas rapida, sobre todo en la codificacion de imagen.

## Requisitos de hardware

- VRAM/RAM estimada: unos 1,6 GB en total con contexto de 8192 y Q4_K_M; el valor de contexto por defecto reserva aproximadamente 5,5 GB, por lo que hay que fijar `-c 8192`.
- Pesos: Q4_K_M 560 MB (recomendado para moviles), Q8_0 873 MB (portatiles y escritorio, mas cercano al original) y mmproj f16 205 MB (siempre necesario junto al modelo).
- GPU recomendadas: no se especifican modelos concretos; el modelo funciona en CPU y en GPU mediante los backends de llama.cpp. En movil, Metal (iPhone) y Vulkan/OpenCL (Android) aceleran especialmente la codificacion de imagen.
- Cabe en GPU de consumo: si, cualquier GPU consumer con al menos 2 GB de memoria libre puede ejecutarlo; el cuello de botella es mas la codificacion de imagen que el tamano de los pesos.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server` con API compatible con OpenAI), aplicaciones de chat basadas en llama.cpp (PocketPal, LM Studio, Jan, Ollama) y las apps Android/iOS del repositorio nuqta-ocr.
- Latencia y throughput: 39 s por pagina completa a 2,4 MP y 21 s a 1,2 MP en CPU de portatil de 8 hilos; unos 2 s por linea de texto; primeros resultados en movil en unos 2 s con el modelo de 0,8B. Probado con el commit `5aeac37` de llama.cpp (octubre de 2026).
- Ajustes criticos: temperatura 0, Top-K 1, penalizaciones desactivadas, contexto 8192, maximo de tokens nuevos 4096, sin prompt de sistema, thinking desactivado y `--image-max-tokens 4096` para que llama.cpp no reduzca la pagina.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La siguiente tabla recoge solo los datos disponibles del modelo base frente a su build GGUF.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nuqta-Arabic-OCR-0.8B (bf16) | 0,8B | 8192 | safetensors (vLLM) | Apache 2.0 | Hugging Face |
| Nuqta-Arabic-OCR-0.8B-GGUF (Q4_K_M) | 0,8B | 8192 | GGUF (llama.cpp) | Apache 2.0 | Hugging Face |
| Nuqta-Arabic-OCR-0.8B-GGUF (Q8_0) | 0,8B | 8192 | GGUF (llama.cpp) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Tablas: el modelo de 0,8B puede reordenar o perder columnas al convertir tablas, por lo que la salida Markdown de tablas requiere revision.
- Precision variable segun el tipo de contenido: el CER sube de forma notable en recortes de palabras de poesia (0,291 en Adab con Q4_K_M) frente a lineas impresas (0,014 en PATS-OCR).
- Dependencia del tamano de entrada: usar imagenes de pagina por debajo de 2,4 MP degrada la lectura; en una pagina de libro de 612x792 el autor observo pasar de muchas palabras erroneas a una lectura casi perfecta al ampliar. En moviles lentos, 1,2 MP es un compromiso con mas errores.
- Contexto limitado: 8192 tokens es suficiente para una pagina completa, pero no para documentos de varias paginas en una sola peticion.
- Idioma unico: solo soporta arabe; no esta entrenado para otros idiomas.
- Bloque think vacio: el modelo puede empezar su respuesta con un bloque think vacio que hay que descartar.
- Dependencia de version de llama.cpp: requiere una build reciente con soporte multimodal mtmd (arquitectura Qwen3.5); versiones antiguas no cargaran los archivos correctamente.
- Ajustes de aplicaciones de chat: algunas apps sobrescriben los metadatos con sus propios valores por defecto; si la salida es incorrecta, hay que fijar manualmente temperatura 0, Top-K 1, contexto 8192 y thinking desactivado.
- Sin datos publicados sobre sesgos: la model card no documenta sesgos conocidos ni tasas de alucinacion en texto libre; el riesgo principal es la insercion de texto no presente en la imagen, mitigado por la decodificacion greedy y la instruccion de copiar solo lo visible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar los terminos del modelo base y de los datos de entrenamiento originales.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/GhaythMahadin/Nuqta-Arabic-OCR-0.8B-GGUF
- Modelo base: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Web y guias: https://salahalhaismawi.github.io/nuqta-ocr/
- Guia para ejecutar OCR arabe offline: https://salahalhaismawi.github.io/nuqta-ocr/guides/run-arabic-ocr-offline/
- Repositorio nuqta-ocr (incluye apps Android e iOS): https://github.com/SalahAlHaismawi/nuqta-ocr
- Apps: https://github.com/SalahAlHaismawi/nuqta-ocr/tree/main/apps
- llama.cpp: https://github.com/ggml-org/llama.cpp
