# iapp/OpenThai2.2-OCR-Markdown-20261127

## Resumen

OpenThai2.2-OCR-Markdown-20261127 es un modelo de vision-lenguaje especializado en conversion de documentos a Markdown, desarrollado por iApp Technology (anteriormente OpenThaiGPT) dentro de la familia OpenThai, lanzado junto con AIEAT. Se trata de un fine-tune en tailandes de 0,6B de parametros sobre NVIDIA Nemotron 3.5 Parse, orientado a digitalizar documentos tailandeses e ingleses con tablas, formulas y estructura de layout preservada.

El modelo convierte imagenes de paginas (escaneos, PDFs, capturas de pantalla y fotos de movil) en Markdown con tablas en HTML, manteniendo cajas de layout, clases de bloque y orden de lectura. Su relevancia actual radica en que compite directamente con Typhoon OCR V2 0.8B en el nicho de OCR tailandes, superandolo en documentos con tablas (+6,0 puntos) y texto impreso tailandes (+5,5 puntos) siendo un 25% mas pequeno, y ofreciendo un modo de decodificacion especulativa (DFlash2) que reduce el tiempo de inferencia a 0,51 s por pagina en una H100.

El modelo tiene 630.800.504 parametros, soporta tailandes e ingles, se distribuye bajo licencia openmdw-1.1 y alcanza 150.367 descargas en el Hub, lo que indica una adopcion notable en el ecosistema tailandes de procesamiento documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron Parse (vision-lenguaje, fine-tune de nvidia/Nemotron-3.5-Parse) |
| Parametros totales | 630.800.504 (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuracion de serving usa --max-model-len 16384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y exportacion ONNX) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors, ONNX |
| Pipeline | image-text-to-text |
| Modelo base | nvidia/Nemotron-3.5-Parse |
| Tamano del repositorio | 7,8 GB |
| Fecha de creacion | 2026-11-09 |
| Ultima actualizacion | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Nemotron 3.5 Parse de NVIDIA, un modelo vision-lenguaje disenado para parsing de documentos que produce cajas de layout, clases de bloque y orden de lectura ademas del Markdown de salida. Sobre esa base, iApp realizo un fine-tune especifico para tailandes que conserva la pila de serving original, de modo que el modelo funciona en cualquier entorno donde funcione Parse.

El entrenamiento de la version 2.2 anadio 9.000 imagenes simuladas de fotos de movil con angulos pronunciados y pantallas fotografiadas, lo que mejora el rendimiento en fotos tomadas con telefono. El modelo incorpora un cabezal de borrador integrado de un token y es compatible con DFlash2, el block drafter de NVIDIA incluido en el directorio `dflash2/`, que con 32 tokens especulativos acelera la inferencia aproximadamente 3 veces (0,51 s por pagina frente a 2,6 s sin drafting en una H100) sin perdida apreciable de precision. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Conversion de imagenes de documentos a Markdown, con tablas representadas en HTML (incluyendo rowspan y colspan) y formulas en sintaxis `$$...$$`.
- Extraccion de estructura de layout: cajas delimitadoras y clases de bloque para cada elemento, en orden de lectura.
- Soporte de documentos en tailandes e ingles.
- Procesamiento de escaneos, PDFs, capturas de pantalla y fotos de movil.
- Modo opcional de enderezado de fotos: rotacion de paginas giradas o invertidas (modelo auxiliar OpenThai2.2-OCR-Text, 8 MB) y aplanado de fotos curvadas o inclinadas (UVDoc ONNX, 32 MB).
- Decodificacion especulativa mediante DFlash2 para acelerar la generacion.
- Integracion con vLLM y con la clase `DocumentParser` del paquete `nemotron_parse`.
- Postprocesado configurable mediante `PostprocessOptions` (por ejemplo, conservar o eliminar cabeceras y pies de pagina).
- No dispone de tool calling, modo thinking ni capacidades de audio.

## Casos de uso

- Digitalizacion masiva de archivos tailandeses: el modelo convierte lotes de escaneos y PDFs a Markdown estructurado con tablas en HTML, adecuado para proyectos de archivo historico o administrativo donde se necesita preservar la estructura tabular de los documentos.
- Extraccion de tablas de facturas y formularios: gracias a la representacion HTML con rowspan y colspan, el modelo permite reconstruir tablas complejas de documentos financieros tailandeses para su posterior procesamiento en bases de datos.
- Procesamiento de fotos de movil en campo: con los modos opcionales de orientacion y aplanado, el modelo puede procesar fotos tomadas con telefono de documentos inclinados o girados, util en aplicaciones de captura documental para moviles.
- Indexacion de documentos para RAG: la salida en Markdown con bloques clasificados y orden de lectura facilita trocear documentos en fragmentos coherentes para pipelines de recuperacion aumentada.
- Digitalizacion de documentacion tecnica y academica bilingue: el soporte de tailandes e ingles permite procesar documentos mixtos con formulas y tablas, aunque las formulas son el punto mas debil del modelo.
- Automatizacion de back-office con vLLM: el modelo se sirve con vLLM en Linux (o WSL2 en Windows) y puede integrarse en pipelines de procesamiento por lotes; con DFlash2 el rendimiento alcanza 2,35 s para 16 paginas simultaneas en una H100.
- Conversion de capturas de pantalla de aplicaciones: el modelo procesa capturas sin cambios respecto a escaneos, util para extraer informacion de interfaces o documentos compartidos como imagen.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo con Typhoon OCR V2 0.8B en las mismas paginas y con el mismo sistema de puntuacion:

| Benchmark | OpenThai2.2 0.6B | Typhoon OCR V2 0.8B | Resultado |
|---|---|---|---|
| Documentos tailandeses con tablas | 95,0 | 89,0 | Victoria (+6,0) |
| Texto impreso tailandes (12 conjuntos) | 90,55 | 85,06 | Victoria (+5,5) |
| ThaiOCRBench tables | 67,9 | 67,9 | Empate |
| Fotos de movil (MDPBench) | 86,1 | 84,7 | Empate |
| Fotos solo tailandesas | 84,4 | 81,0 | Empate |
| Paginas fallidas | 0 de 2.270 | no disponible | no disponible |
| Velocidad, una pagina a la vez | 0,51 s | 1,71 s | 3,4x mas rapido |
| Velocidad, 16 paginas a la vez | 2,35 s | 4,70 s | 2,0x mas rapido |

Los intervalos de confianza al 95% indican victoria clara en documentos con tablas (+2,8 a +9,8) y texto tailandes (+4,0 a +7,1), mientras que ThaiOCRBench tables (-3,9 a +4,1), MDPBench (-0,9 a +3,6) y fotos tailandesas (-0,1 a +6,8) se consideran empates.

En los benchmarks donde Typhoon es superior, segun el informe de Typhoon: olmOCR-bench 72,4 frente a 81,7, OmniDocBench v1.6 77,9 frente a 89,4 (las formulas son el punto mas debil) y SEA-DocBench con error por pagina de 0,124 frente a 0,108.

Las mediciones de velocidad se realizaron en una H100, cada modelo con su propio draft model (DFlash2 de 32 tokens para OpenThai2.2, EAGLE-3 de 3 tokens para Typhoon), alternando servidores nuevos, con mediana de tiempo por pagina en documentos tailandeses el 27 de noviembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,6B de parametros, el modelo ocupa aproximadamente 1,2-1,3 GB en fp16/bf16 y menos de 1 GB en cuantizacion de 8 bits; el repositorio completo pesa 7,8 GB por incluir pesos en varios formatos y el draft model DFlash2.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100; las mediciones publicadas se hicieron en H100.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de 8 GB.
- Opciones de despliegue: vLLM (recomendado, en Linux o WSL2 en Windows), con soporte nativo de Nemotron Parse y DFlash2 en vLLM 0.34.0 o builds equivalentes; el cliente `DocumentParser` se instala desde el propio repositorio con extras `[vllm,client]` o `[client]`.
- Latencia y throughput: 0,51 s por pagina en una H100 con DFlash2, 2,35 s para 16 paginas simultaneas; aproximadamente 1,5 s por pagina con el draft head integrado de un token y 2,6 s sin drafting. El enderezado opcional anade unos 0,7 s de CPU por foto de 12 megapixeles y el aplanado unos 0,45 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR tailandes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.2-OCR-Markdown | 0,6B | no disponible (serving a 16.384) | 95,0 en docs con tablas; 90,55 en texto tailandes | openmdw-1.1 | Hugging Face, 150.367 descargas |
| Typhoon OCR V2 | 0,8B | no disponible | 89,0 en docs con tablas; 85,06 en texto tailandes | no disponible en la informacion | no disponible en la informacion |
| nvidia/Nemotron-3.5-Parse | no disponible | no disponible | modelo base, sin fine-tune tailandes | no disponible en la informacion | Hugging Face (modelo base) |

OpenThai2.2 es mas pequeno que Typhoon OCR V2 (0,6B frente a 0,8B) y obtiene mejores resultados en documentos tailandeses con tablas y texto impreso, ademas de ser entre 2 y 3,4 veces mas rapido en las condiciones medidas. Typhoon es superior en ingles, formulas y SEA-DocBench. Frente a su modelo base Nemotron 3.5 Parse, OpenThai2.2 anade el fine-tune especifico para tailandes y los modulos opcionales de enderezado de fotos.

## Limitaciones y advertencias

- Las formulas matematicas son el punto mas debil del modelo: 77,9 en OmniDocBench v1.6 frente a 89,4 de Typhoon OCR V2 0.8B.
- El rendimiento en ingles y en benchmarks con abundancia de formulas es inferior al de Typhoon OCR V2 (olmOCR-bench 72,4 frente a 81,7).
- Solo soporta tailandes e ingles; no hay datos sobre otros idiomas.
- La licencia openmdw-1.1 (etiquetada como "other" en el Hub) debe revisarse antes de uso comercial; las condiciones concretas no se detallan en la informacion disponible.
- Los modos de orientacion y aplanado de fotos estan desactivados por defecto y requieren descargar modelos auxiliares adicionales (OpenThai2.2-OCR-Text de 8 MB y UVDoc ONNX de 32 MB) e instalar dependencias extra (onnxruntime, opencv-python-headless, pyclipper).
- Con DFlash2 en vLLM, el caracter tailandes "ำ" se devuelve como dos caracteres; `DocumentParser` lo recompone con `standard_output=True` (valor por defecto).
- El nombre "dflash" no debe aparecer en la ruta de la carpeta del modelo, porque vLLM elige el metodo de drafting a partir de la ruta.
- vLLM solo funciona en Linux (o WSL2 en Windows); no hay soporte nativo en Windows ni macOS para el serving.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento fuera del dominio documental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Modelo auxiliar de orientacion: https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127
- Modelo UVDoc ONNX: https://huggingface.co/PaddlePaddle/UVDoc_onnx
- Guia de ejecucion en ingles: https://iapp.co.th/en/blog/openthai2p0-ocr-how-to-run
- Guia de ejecucion en tailandes: https://iapp.co.th/blog/openthai2p0-ocr-how-to-run
- Guia de ejecucion en chino: https://iapp.co.th/zh-CN/blog/openthai2p0-ocr-how-to-run
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper referenciado (arxiv:2611.27494): https://arxiv.org/abs/2611.27494
