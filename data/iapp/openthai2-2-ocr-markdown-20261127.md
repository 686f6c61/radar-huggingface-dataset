# iapp/OpenThai2.2-OCR-Markdown-20261127

## Resumen

OpenThai2.2-OCR-Markdown-20261127 es un modelo especializado en conversion de documentos a Markdown, desarrollado por iApp Technology dentro de la familia OpenThai (anteriormente OpenThaiGPT) y lanzado junto con AIEAT. Se trata de un fine-tune sobre NVIDIA Nemotron 3.5 Parse, orientado a paginas de documentos en tailandes e ingles, que produce Markdown con tablas representadas como HTML (con rowspan y colspan) y formulas en notacion $$...$$. Con 630,8 millones de parametros, es un modelo compacto pensado para despliegue en produccion con vLLM.

El modelo resuelve el problema del parseo estructurado de documentos (OCR con preservacion de layout, orden de lectura y estructura tabular) en un idioma con poca cobertura de herramientas de calidad, el tailandes. Mantiene las cajas de layout, las clases de bloque y el orden de lectura del modelo base, de modo que funciona con el mismo stack de serving que Nemotron Parse (paquete `nemotron_parse` y la clase `DocumentParser`).

La version 2.2 incorpora nuevos pesos entrenados con 9.000 fotos de movil en angulo pronunciado y pantallas fotografiadas, y anade dos pasos opcionales de preprocesado (enderezado de orientacion y aplanado de perspectiva) que elevan los resultados en fotos de movil. Ademas incluye un borrador especulativo (DFlash2 de NVIDIA) que acelera la inferencia aproximadamente 3 veces respecto al serving por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Nemotron Parse, con cabezas de layout y clases de bloque); incluye cabeza de borrador especulativo de un token y borrador DFlash2 opcional |
| Parametros totales | 630.800.504 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de serving con DFlash2 usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible (el repo incluye pesos safetensors y ONNX para componentes auxiliares) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors; ONNX para los componentes auxiliares (UVDoc de dewarp y modelo de orientacion) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Parse, un modelo image-text-to-text que combina un codificador visual con un decodificador de lenguaje y devuelve, ademas del Markdown, una caja delimitadora y una clase para cada bloque en orden de lectura. iApp ha realizado un fine-tune sobre este modelo base para adaptarlo al tailandes y al ingles, conservando la interfaz de inferencia (clase `DocumentParser` del paquete `nemotron_parse`) y el stack de serving con vLLM.

En cuanto a datos de entrenamiento, la model card indica que la version 2.2 se entreno adicionalmente sobre 9.000 imagenes simuladas de fotos de movil en angulo pronunciado y pantallas fotografiadas. No se detalla el numero total de tokens ni la composicion completa del dataset, ni se menciona el uso de RLHF o DPO. La innovacion tecnica mas destacable es la integracion de decodificacion especulativa mediante DFlash2 (un block drafter de NVIDIA con 32 tokens especulativos), que reduce el tiempo por pagina de aproximadamente 1,5 s (con la cabeza de borrador integrada de un token) a 0,51 s en una H100, sin perdida apreciable de precision. Tambien se anaden modulos opcionales de preprocesado: un modelo de orientacion (iapp/OpenThai2.2-OCR-Text, 8 MB) y un modelo de dewarp basado en UVDoc en ONNX (32 MB).

## Capacidades

- Conversion de paginas de documento (escaneos, PDFs, capturas de pantalla y fotos de movil) a Markdown.
- Representacion de tablas como HTML con `rowspan` y `colspan` preservando la estructura.
- Representacion de formulas matematicas en notacion `$$...$$`.
- Extraccion de layout: caja delimitadora y clase para cada bloque, en orden de lectura.
- Enderezado opcional de paginas giradas o invertidas (modelo de orientacion separado).
- Aplanado opcional de fotos curvadas o inclinadas (dewarp UVDoc).
- Procesamiento por lotes (el benchmark reporta 16 paginas simultaneas).
- Soporte de tailandes e ingles; no se documentan otras lenguas.
- Inferencia acelerada con decodificacion especulativa DFlash2.
- No se documentan capacidades de tool calling, agentes, audio ni vision general mas alla del parseo de documentos.

## Casos de uso

- Digitalizacion de archivos administrativos tailandeses: el modelo convierte escaneos de documentos con tablas a Markdown estructurado, preservando la estructura tabular como HTML, lo que facilita la ingestion en sistemas de gestion documental.
- Extraccion de datos de facturas y formularios: gracias a la salida de bloques con cajas y clases, se pueden mapear campos a un esquema posterior y validar posiciones en la pagina.
- Procesamiento de documentos fotografados con movil: con los pasos opcionales de orientacion y dewarp, es adecuado para aplicaciones de campo donde el usuario fotografia documentos en angulo (por ejemplo, inspecciones o tramites).
- Construccion de corpus para RAG sobre documentacion tecnica en tailandes: la salida Markdown con tablas HTML permite indexar contenido estructurado en pipelines de recuperacion aumentada.
- Digitalizacion de documentacion bilingue tailandes-ingles: el soporte de ambos idiomas permite procesar expedientes mixtos sin cambiar de modelo.
- Serving de alto rendimiento en produccion: con vLLM y DFlash2 alcanza 0,51 s por pagina en una H100 y 2,35 s para 16 paginas simultaneas, lo que lo hace viable para volumenes altos por GPU.
- Preprocesado de pipelines de NLP: la salida estructurada (Markdown mas bloques) sirve como etapa previa a traduccion automatica, resumen o extraccion de entidades.

## Benchmarks y rendimiento

Resultados publicados en la model card frente a Typhoon OCR V2 0.8B (mismas paginas y mismo scoring; mayor es mejor):

| Benchmark | OpenThai2.2 0.6B | Typhoon OCR V2 0.8B | Resultado |
|---|---|---|---|
| Documentos tailandeses con tablas | 95,0 | 89,0 | Victoria (+6,0) |
| Texto impreso tailandes (12 conjuntos) | 90,55 | 85,06 | Victoria (+5,5) |
| ThaiOCRBench tablas | 67,9 | 67,9 | Empate |
| Fotos de movil (MDPBench) | 86,1 | 84,7 | Empate |
| Fotos solo tailandesas | 84,4 | 81,0 | Empate |
| Paginas fallidas | 0 de 2.270 | no disponible | no disponible |
| Velocidad, una pagina a la vez | 0,51 s | 1,71 s | 3,4x mas rapido |
| Velocidad, 16 paginas a la vez | 2,35 s | 4,70 s | 2,0x mas rapido |

Benchmarks donde Typhoon OCR V2 0.8B supera al modelo (segun el informe de Typhoon):

| Benchmark | OpenThai2.2 0.6B | Typhoon OCR V2 0.8B |
|---|---|---|
| olmOCR-bench | 72,4 | 81,7 |
| OmniDocBench v1.6 | 77,9 | 89,4 |
| SEA-DocBench (error por pagina) | 0,124 | 0,108 |

Notas de medicion: velocidades medidas en una H100 con el borrador especulativo de cada modelo (DFlash2 con 32 tokens para OpenThai2.2; cabeza EAGLE-3 con 3 tokens para Typhoon), con servidores nuevos alternados y tiempo mediano por pagina en documentos tailandeses, el 27 de noviembre de 2026. Los intervalos de confianza al 95% se obtuvieron por remuestreo: documentos con tablas +2,8 a +9,8; texto tailandes +4,0 a +7,1; ThaiOCRBench tablas -3,9 a +4,1; MDPBench -0,9 a +3,6; fotos tailandesas -0,1 a +6,8.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 630,8 millones de parametros en safetensors (repo de 7,8 GB), la inferencia en fp16 requiere del orden de 1,3 GB solo para pesos, mas overhead de KV cache y codificador visual. Cabe holgadamente en GPUs de consumo.
- GPU recomendadas: los benchmarks se realizaron en NVIDIA H100. Por tamano, deberia funcionar en RTX 4090, RTX 3090 y GPUs con 8 GB o mas de VRAM, aunque no se publican mediciones en estas.
- Cabe en GPU de consumo: si, segun el tamano del modelo, aunque no se confirma con mediciones publicadas.
- Opciones de despliegue: vLLM (recomendado, con `--trust-remote-code`), con soporte de decodificacion especulativa DFlash2 que requiere vLLM 0.34.0 o una build con soporte nativo de Nemotron Parse y DFlash2. En Windows, vLLM funciona bajo WSL2. Los componentes de preprocesado (orientacion y dewarp) usan onnxruntime y OpenCV.
- Latencia y throughput: 0,51 s por pagina con DFlash2 en una H100 (una pagina a la vez) y 2,35 s para 16 paginas simultaneas; aproximadamente 1,5 s por pagina con la cabeza de borrador integrada y 2,6 s sin drafting. El enderezado cuesta unos 0,7 s de CPU para una foto de 12 megapixeles y el aplanado unos 0,45 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| OpenThai2.2-OCR-Markdown 0.6B | 630,8 M | no disponible (ejemplo con 16.384) | th, en | openmdw-1.1 | 95,0 en documentos tailandeses con tablas; 0,51 s por pagina en H100 |
| Typhoon OCR V2 0.8B | 0,8 B (segun nombre) | no disponible | no disponible | no disponible | 81,7 en olmOCR-bench; 89,4 en OmniDocBench v1.6; 0,108 de error en SEA-DocBench |
| NVIDIA Nemotron 3.5 Parse (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |

OpenThai2.2 es mas pequeno que Typhoon OCR V2 y esta optimizado para tailandes, donde supera a Typhoon en documentos con tablas y texto impreso, y es notablemente mas rapido. En cambio, Typhoon es superior en benchmarks de ingles y con muchas formulas (olmOCR-bench y OmniDocBench v1.6), que la propia model card identifica como el punto debil de OpenThai2.2.

## Limitaciones y advertencias

- El rendimiento en formulas matematicas es el punto mas debil: 77,9 en OmniDocBench v1.6 frente a 89,4 de Typhoon OCR V2.
- Inferior en benchmarks centrados en ingles (olmOCR-bench 72,4 frente a 81,7) y en SEA-DocBench (error 0,124 frente a 0,108).
- Solo soporta tailandes e ingles; no se documentan otros idiomas.
- Los pasos de orientacion y dewarp estan desactivados por defecto y requieren descargar modelos auxiliares adicionales; sin ellos, el rendimiento en fotos de movil baja (MDPBench 82,5 frente a 86,1).
- La decodificacion DFlash2 requiere una version especifica de vLLM (0.34.0 o equivalente) y un entorno separado sin el extra `[vllm]` del paquete; ademas, la palabra "dflash" no debe aparecer en la ruta de la carpeta del modelo porque vLLM infiere el metodo de drafting de la ruta.
- Ciertas builds de vLLM devuelven el caracter tailandes ำ como dos caracteres; `DocumentParser` lo recompone con `standard_output=True` (por defecto).
- La licencia openmdw-1.1 esta etiquetada como `other`; conviene revisar sus terminos en el enlace oficial antes de un uso comercial.
- Riesgo de alucinacion en contenido textual no presente en la imagen: no se documenta en la informacion disponible, pero es un riesgo inherente a los modelos generativos de OCR.
- No se publican datos sobre sesgos, contexto maximo exacto ni cuantizaciones soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Guia de ejecucion (ingles): https://iapp.co.th/en/blog/openthai2p0-ocr-how-to-run
- Guia de ejecucion (tailandes): https://iapp.co.th/blog/openthai2p0-ocr-how-to-run
- Guia de ejecucion (chino): https://iapp.co.th/zh-CN/blog/openthai2p0-ocr-how-to-run
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Modelo de orientacion: https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127
- Modelo de dewarp (UVDoc ONNX): https://huggingface.co/PaddlePaddle/UVDoc_onnx
- Paper referenciado en los tags (arXiv:2611.27494): https://arxiv.org/abs/2611.27494
