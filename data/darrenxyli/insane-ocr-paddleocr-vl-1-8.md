# darrenxyli/insane-ocr-paddleocr-vl-1.8

## Resumen

Insane-OCR PaddleOCR-VL-1.8 es una distribucion precompilada de los pesos oficiales de PaddleOCR-VL-1.8 y PP-DocLayoutV4, empaquetados en formato `.pocr` para su uso con el motor de inferencia nativo insane-ocr (Zig + Metal). El autor de la conversion es darrenxyli; los pesos originales son de PaddlePaddle y estan publicados bajo licencia Apache-2.0. El objetivo es ejecutar el pipeline completo de parsing de documentos (deteccion de layout + reconocimiento VLM) en dispositivos Apple Silicon, incluidos iPhone e iPad, sin dependencias de Python ni de PyTorch en tiempo de ejecucion.

El modelo resuelve el problema del OCR de documentos complejos en el borde: en lugar de depender de servicios en la nube, ofrece un pipeline de dos etapas (PP-DocLayoutV4 para segmentar bloques y PaddleOCR-VL-1.8 para reconocer contenido) comprimido en un unico fichero autocontenido de entre 558 MB y 1,8 GB segun precision. La cuantizacion Affine Group-64 es compatible con Metal, Vulkan y CUDA, lo que abre la puerta a portar el mismo binario a otras plataformas.

La relevancia actual esta en la combinacion de tamano reducido, footprint de memoria bajo (378 MB pico en iPad Pro M1 con Q4) y velocidad de decodificacion superior a 147 tok/s en hardware movil. El repositorio ocupa 6,5 GB e incluye los bundles todo-en-uno y los ficheros por etapa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: PP-DocLayoutV4 (deteccion de layout, convolucional) + PaddleOCR-VL-1.8 (VLM transformer con ViT, proyector y LLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, Q8_G64, Q4_G64 (Affine Group-64); bundles mixtos Q8/Q4 |
| Idiomas soportados | no disponible (vocabulario de 103.424 tokens) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pocr` (mmap zero-copy, paginas alineadas a 16 KB), `.pocr_layout` y `.pocr_vl` para etapas sueltas |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas. La primera, PP-DocLayoutV4, es un modelo convolucional de deteccion de layout con 522 tensores, de los cuales 122 pares Conv+BN han sido plegados (folded) en la conversion para eliminar operaciones en inferencia. La segunda, PaddleOCR-VL-1.8, es un modelo vision-lenguaje que combina un ViT, un proyector y un LLM, con un tokenizador binario `PTOK` de 103.424 entradas embebido en el propio fichero. La referencia tecnica es el paper arXiv:2612.04209.

La conversion elimina pesos muertos, pliega BatchNorm en las convoluciones y aplica cuantizacion Affine Group-64 (grupos de 64 elementos) sobre los pesos del VLM. Los ficheros son autocontenidos: incluyen pesos, tokenizador y metadatos, y se cargan mediante `mmap` zero-copy con alineacion a paginas de 16 KB, lo que evita copias en memoria. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card de PaddlePaddle, no incluida en la informacion proporcionada.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre documentos completos, incluyendo texto impreso y estructurado.
- Deteccion y segmentacion de layout: identifica bloques (parrafos, tablas, figuras, titulos) antes del reconocimiento.
- Parsing de documentos de multiples bloques: el benchmark reportado procesa una pagina de 7 bloques de forma completa.
- Inferencia nativa en Apple Silicon (Metal) en iOS, iPadOS y macOS, sin Python ni PyTorch.
- Ejecucion en un unico fichero autocontenido con tokenizador embebido.
- Compatibilidad de cuantizacion con Metal, Vulkan y CUDA (portabilidad del formato, aunque el motor actual es Metal).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en iPhone e iPad: el bundle Q4 de 558 MB permite escanear y reconocer paginas completas en el dispositivo, con 378 MB de footprint pico, sin enviar imagenes a la nube.
- Procesamiento de facturas y formularios en macOS: el bundle mixed de 818 MB procesa una pagina completa en 2,88 s en un Mac M1 Pro, adecuado para lotes pequenos en escritorio.
- Extraccion de layout en pipelines de archivo: la etapa PP-DocLayoutV4 sola (65 MB) permite segmentar documentos antes de aplicar OCR especializado por bloque.
- Aplicaciones de accesibilidad: lectura en voz alta de documentos capturados con la camara en tiempo real, gracias a la decodificacion superior a 147 tok/s en iPad Pro M1.
- Digitalizacion de libros y articulos academicos: el pipeline de dos etapas separa figuras, tablas y texto, lo que facilita la reconstruccion de la estructura del documento.
- Verificacion de calidad en referencia: el bundle FP16 (1,8 GB) sirve como golden reference para validar conversiones cuantizadas, con paridad reportada de `proj cos = 0.9998` y 54/54 tokens exactos frente a PyTorch.
- Escaneo offline en entornos sin conectividad: al ser un binario autocontenido, funciona en dispositivos desconectados, util en campo o en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Configuracion | Dispositivo | Tiempo pagina completa (7 bloques) | Decodificacion | Footprint pico | Errores |
|---|---|---|---|---|---|
| Q4_G64 | iPad Pro M1 | 4,75 s | 147,2 tok/s | 378 MB | 0 |
| Mixto Q8/Q4 | Mac M1 Pro | 2,88 s | 224,4 tok/s | no disponible | no disponible |
| Mixto Q8/Q4 | iPad Pro M1 | 4,83 s | 145,2 tok/s | no disponible | 0 |
| FP16 | macOS 16 GB+ | no disponible | no disponible | no disponible | paridad `proj cos = 0.9998`, 54/54 tokens exactos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 378 MB pico en iPad Pro M1 con Q4; el bundle FP16 requiere macOS con 16 GB o mas segun la model card.
- Dispositivos recomendados: iPhone/iPad (iOS/iPadOS) y Macs de 8 GB para el bundle Q4; macOS Apple Silicon M1-M4 para el bundle mixto; macOS 16 GB+ para FP16.
- GPU compatibles: Apple Silicon (Metal) en la implementacion actual; el formato Affine Group-64 es compatible con Vulkan y CUDA segun el autor, pero el motor solo soporta Metal por ahora.
- Cabe en GPU de consumo: si, en Apple Silicon integrado; no se documenta soporte para RTX 4090, A100 ni H100 en el motor actual.
- Opciones de despliegue: motor nativo insane-ocr (Zig + Metal) y SDK del repositorio GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,88 s por pagina en Mac M1 Pro (224,4 tok/s) y 4,75 s en iPad Pro M1 (147,2 tok/s) con Q4.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| Insane-OCR PaddleOCR-VL-1.8 (esta ficha) | Pipeline OCR en dos etapas, cuantizado | 558 MB - 1,8 GB (bundles) | no disponible | Apache-2.0 | Apple Silicon (Metal) |
| PaddleOCR-VL-1.8 (original) | Pipeline OCR en dos etapas | no disponible | no disponible | Apache-2.0 | Multiplataforma (PaddlePaddle) |
| PP-DocLayoutV4 (original) | Deteccion de layout | 65 MB (convertido FP16) | no disponible | Apache-2.0 | Multiplataforma (PaddlePaddle) |

No se dispone de datos de benchmarks comparativos con alternativas como Tesseract, docTR o Donut en la informacion proporcionada. La comparativa se limita a los modelos base de los que deriva esta conversion.

## Limitaciones y advertencias

- Modelo derivado: no es un modelo entrenado desde cero, sino una conversion y cuantizacion de pesos oficiales de PaddlePaddle; cualquier sesgo o limitacion del original se hereda.
- Sin datos de benchmarks estandar: no hay resultados de MMLU, HumanEval ni similares, solo metricas de latencia y paridad del autor.
- Soporte de plataforma restringido: el motor actual solo funciona en Apple Silicon con Metal; el soporte Vulkan/CUDA es una intencion futura, no una capacidad verificada.
- Idiomas no documentados: la model card no especifica que lenguas cubre el OCR, aunque el tokenizador tiene 103.424 entradas.
- Riesgo de alucinacion: al ser un VLM, puede generar texto no presente en la imagen en bloques de baja calidad o ruido; no se documentan mitigaciones.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos originales de PaddlePaddle y del motor insane-ocr por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- El formato `.pocr` es propietario del motor insane-ocr; no es interoperable con otras herramientas de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/darrenxyli/insane-ocr-paddleocr-vl-1.8
- Repositorio del motor: https://github.com/insane-studio/insane-ocr
- Paper de referencia: https://arxiv.org/pdf/2612.04209
- Modelo base PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Modelo base PP-DocLayoutV4: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
