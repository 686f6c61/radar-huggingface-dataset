# litert-community/MiniCPM-OCR-Decision-2B-LiteRT

## Resumen

MiniCPM-OCR-Decision-2B-LiteRT es una conversion del modelo openbmb/MiniCPM-OCR-Jev a formato LiteRT (TFLite) realizada por la comunidad litert-community mediante litert-torch 0.10.0, dirigida a la API CompiledModel de ai-edge-litert 2.3.0. No es un modelo de OCR generativo al uso: es un verificador de OCR. Dado un recorte de imagen de una region de texto, una imagen renderizada a partir de una transcripcion candidata y una puntuacion de 0 a 1 que mide si el texto candidato corresponde a lo que aparece en la imagen.

El modelo base tiene aproximadamente 2.000 millones de parametros, procesa imagenes y texto (pipeline image-text-to-text) y se distribuye cuantizado en float16 con formatos especificos de LiteRT. El repo incluye grafos para distintas longitudes de peticion (de 256 a 4.096 tokens) y distintos tamanos de imagen (de 400 a 4.096 patches), junto con un host en Python que no requiere PyTorch ni transformers.

Su relevancia actual es la inferencia en dispositivo: el autor reporta una mediana de 179,4 ms por puntuacion de candidato en un Apple M4 Max con Metal (fecha 2026-11-06), y existen grafos compilados a priori para la NPU Qualcomm SM8850 del Galaxy S26. Es un caso de uso muy concreto (verificacion, no transcripcion) orientado a reducir errores de sistemas OCR desplegados en movil o escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de imagen con proyector + decodificador de texto), formato LiteRT/TFLite |
| Parametros totales | 2B (según nombre del modelo; no se detalla el desglose en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 4.096 tokens (buckets de 256, 384, 512, 768, 1.024, 1.536, 2.048, 3.072 y 4.096) |
| Tipos de cuantizacion | float16 (formato f16sfc en grafos de decision; fp16fc en la torre de imagen) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT, ademas de tables.safetensors (embeddings y cabecera) y tokenizer.json |

Tamano del repo: 105,8 GB en total. Cada grafo de decision individual ocupa entre ~2,75 GB y ~2,81 GB; cada torre de imagen ~659 MB. La carpeta npu/sm8850 suma ~14,1 GB, y tables.safetensors ocupa ~1,02 GB.

## Arquitectura y entrenamiento

El modelo es una conversion directa de openbmb/MiniCPM-OCR-Jev, un modelo base de 2B orientado a image-text-to-text, reformulada como verificador de OCR: el modelo recibe la imagen de la region y una imagen renderizada del texto candidato, y devuelve una puntuacion entre 0 y 1 sobre si la transcripcion candidata coincide con el contenido. La arquitectura sigue el esquema de un tower de vision con proyector seguido de un decodificador de texto, exportado a LiteRT. En los grafos de decision, la normalizacion final se mantiene dentro del rango de float16, y los grafos de decision individuales utilizan ademas las formas de kernel bt y cv.

La model card no proporciona datos de entrenamiento del checkpoint original (numero de tokens, composicion del dataset, si hubo RLHF/DPO), ni detalles de parametros activos. La conversion se realizo con litert-torch 0.10.0 para ai-edge-litert 2.3.0, con scripts de exportacion y verificacion en la carpeta conversion/ y un REPRODUCE.md que documenta entornos, pasos y origen de cada cifra. Para GPU se menciona el uso de Metal en Apple; para NPU se aportan grafos compilados a priori para el SM8850.

## Capacidades

- Verificacion de OCR: puntua un candidato de 0 a 1 dada la imagen de la region original y una imagen renderizada del texto candidato.
- Operaciones best-of-of-N: la API del host incluye best_of para elegir entre varias transcripciones candidatas.
- Procesamiento multimodal: entrada de imagen (hasta 4.096 patches) y texto (hasta 4.096 tokens en buckets).
- Ejecucion en dispositivo sin PyTorch ni transformers: el host solo depende de tokenizers, numpy, pillow y ai-edge-litert.
- Soporte de multiples buckets para ajustar latencia y memoria al tamano de la peticion (los grafos calculan todas las posiciones de su longitud, eligiendo el bucket minimo suficiente).
- Grafos multi-firma: un solo archivo con varias firmas (ej. 256, 512, 1.024, 2.048 y 4.096 tokens) sobre una copia de los pesos.
- Compilacion a priori para NPU Qualcomm SM8850 (Galaxy S26) en el directorio npu/sm8850.
- Idiomas: ingles y chino.
- No se documenta tool calling, agentes, thinking mode ni otras capacidades generativas; el modelo esta especializado en puntuacion de candidatos.

## Casos de uso

- Verificacion de pipelines OCR en movil: para cada region detectada, renderizar el candidato y obtener la puntuacion; si baja de umbral, marcar para revision humana o reintento por otra ruta OCR. Adecuado por su tamano de 2B y la disponibilidad de grafos LiteRT/NPU en dispositivo.
- Galerias de fotos y documentos en smartphone: validar transcripciones de capturas, tickets o matrículas sin enviar imagenes a la nube, usando los grafos SM8850 cuando el dispositivo sea compatible.
- Seleccion best-of entre varios motores OCR: ejecutar dos o tres motores (por ejemplo Tesseract y un OCR neuronal) y usar best_of del host para escoger la mejor transcripcion por region.
- Filtrado de ruido en extraccion de datos: descartar candidatos claramente erroneos (baja puntuacion) antes de procesar JSON o tablas extraidas, reduciendo errores aguas abajo en facturas o formularios.
- Revisiones de accesibilidad en escritorio: ejecutar el host en Mac o CPU con imagenes de libros o documentos en ingles y chino, verificando transcripciones antes de exportar a EPUB o texto plano.
- Auditoria de calidad de datasets OCR: puntuar transcripciones humanas frente a derivadas automaticamente para construir un set de validacion o identificar ejemplos dificiles.
- Prototipos de pantalla: evaluar si una region de texto de videojuegos o mapas (ingles/chino) puede leerse con suficiente confianza antes de recurrir a modelos mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, etc.) en la informacion disponible. La model card reporta una metrica de latencia:

| Metrica | Valor |
|---|---|
| Mediana de tiempo por puntuacion de candidato (Apple M4 Max, Metal, 2026-11-06) | 179,4 ms |
| Memoria aproximada en ejecucion (GPU/Metal, multi-firma) | ~8 GiB |
| Latencia en NPU SM8850 | no disponible |
| Latencia en CPU (XNNPACK, 4 hilos) | no disponible |

## Requisitos de hardware

- VRAM estimada: la via GPU (Metal) se documenta con ~8 GiB de memoria en ejecucion para los grafos multi-firma; cada grafo individual de decision pesa ~2,75–2,81 GB y la torre ~659 MB.
- GPU recomendadas: Apple M4 Max con Metal (reportado); no se dan recomendaciones explicitas para A100, H100 ni RTX 4090, pero dada la huella (~8 GiB) caben en GPUs consumer con >= 8 GB (por ejemplo RTX 3060 12 GB o RTX 4090).
- Conexion a consumer GPU: si, con el soporte de LiteRT/Metal o via ai-edge-litert 2.3.0; en CPU, XNNPACK con 4 hilos es la ruta documentada.
- Opciones de despliegue: ai-edge-litert 2.3.0 (CompiledModel API), grafos TFLite/LiteRT; npu/sm8850 para NPU Qualcomm SM8850 (Galaxy S26); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no encajan con el formato LiteRT de este modelo.
- Alta memoria en disco: repo completo de 105,8 GB; la descarga minima recomendada (--include "multi_*" y compañia) es ~4,5 GB.
- Latencia: 179,4 ms medianos por candidato en M4 Max con Metal; sin cifras de CPU ni NPU.
- Almacenamiento para tables.safetensors: ~1,02 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Formato | Licencia |
|---|---|---|---|---|---|
| MiniCPM-OCR-Decision-2B-LiteRT | ~2B | hasta 4.096 tokens | Verificador de OCR | LiteRT/TFLite | Apache 2.0 |
| openbmb/MiniCPM-OCR-Jev | ~2B | hasta 4.096 tokens | Solo OCR (generativo) | safetensors | Apache 2.0 (heredada) |
| Otros OCR neuronales de tamano similar (por ejemplo PaddleOCR rec / TrOCR base) | no disponible | no disponible | OCR / extraccion | no disponible | no disponible |

La comparativa con alternativas concretas no esta documentada en la informacion disponible. La diferencia clave frente al modelo base es que MiniCPM-OCR-Decision-2B-LiteRT esta especializado en puntuar candidatos, no en transcribir, y en que se distribuye en formato LiteRT para ejecucion en dispositivo.

## Limitaciones y advertencias

- Alcance restringido: es un verificador, no un OCR generativo; no produce transcripciones, solo puntuaciones.
- Idiomas limitados a ingles y chino segun la model card; comportamiento en otros idiomas no documentado.
- Riesgo de alucinacion: no se documenta evaluacion de falsos positivos en la verificacion; la puntuacion 0-1 debe calibrarse por aplicacion (no se aportan umbrales recomendados).
- Repo muy grande (105,8 GB): requiere descarga selectiva o almacenamiento amplio.
- La via CPU (XNNPACK) necesita descargar los grafos individuales por bucket, mientras que la via GPU usa archivos multi-firma; no se documentan equivalencias de latencia entre ambas.
- Soporte NPU limitado al Qualcomm SM8850; en otros SoC no hay grafos compilados.
- Rendimiento no verificado con benchmarks publicos: solo hay una cifra de latencia del autor, y la velocidad sigue en ajuste ("Speed still being tuned").
- Licencia Apache 2.0 permite uso comercial; se recomienda revisar LICENSE y NOTICE del repo al redistribuir.
- No se detallan datos de entrenamiento ni sesgos del checkpoint base en la model card.
- La calidad de la verificacion depende de la calidad de la imagen renderizada del candidato; posibles diferencias de renderizado pueden afectar la puntuacion.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/MiniCPM-OCR-Decision-2B-LiteRT
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-Jev
- Paper referenciado en tags: arXiv:2502.18443
- Repositorio de LiteRT: https://github.com/google-ai-edge/LiteRT
- litert-torch (conversion tool): https://github.com/google-ai-edge/litert-torch
- Directorio NPU: npu/sm8850/ dentro del repo (ver Galaxy S26 NPU en la model card)
- Scripts de conversion y reproduccion: conversion/ y REPRODUCE.md dentro del repo
