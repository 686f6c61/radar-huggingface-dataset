# ishekkhal/flinch

## Resumen
Flinch es un modelo de visión artificial de código abierto con 2,70 millones de parámetros (10,31 MB en ONNX FP32) orientado a la detección y redacción de secretos visibles en pantalla en tiempo real. Lo desarrolla IshekKhal (Abhishek Khanra) y se distribuye con licencia Apache 2.0 a través de Hugging Face bajo el identificador `ishekkhal/flinch`. Resuelve un problema de privacidad cotidiano: identificar contraseñas, credenciales, datos bancarios o direcciones criptográficas que aparecen en capturas y retransmisiones de pantalla sin recurrir a APIs en la nube, motores OCR externos ni modelos de lenguaje.

La versión destacada, v0.10.0 (denominada `v10d`), mantiene el recuento de parámetros en 2.698.373 y consta de tres etapas encadenadas: un detector (829.954 parámetros), un OCR basado en CNN pura (942.401 parámetros) y un transformador de layout 2D (926.018 parámetros). Su relevancia radica en la eficiencia y la privacidad: se ejecuta en un portátil con GPU integrada o en CPU mediante ONNX Runtime, con latencias medias de entre 15 y 22 ms por fotograma, y obtiene una puntuación de 50,23 sobre 100 en el conjunto oficial StreamBench 1.1 Classic (400 vídeos), lo que supone una mejora de 10,86 puntos frente a la versión anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 3 etapas: detector CNN + OCR CNN pura + layout transformer 2D |
| Parametros totales | 2.698.373 (bundle activo v0.10.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); MAX_CHARS=128 en el layout transformer |
| Tipos de cuantizacion | FP32 (ONNX); no se documentan otras variantes |
| Idiomas soportados | inglés (`en`); OCR limitado a 97 clases ASCII |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`det_v8.onnx`, `ocr_v7_b32.onnx`, `layout_v10d.onnx`) |

## Arquitectura y entrenamiento
Flinch procesa una imagen de pantalla en tres fases. La primera es un detector alimentado con entradas BGR de 640x640 que produce mapas de 320x320 con dos canales. La segunda es un OCR CNN puro de tipo batch 32 que reconoce hasta 97 clases ASCII. La tercera es un transformador de layout 2D que recibe hasta 128 caracteres y aplica un umbral de caja (`BOX_THRESH`) de 0,75 para clasificar qué regiones contienen secretos y deben redactarse.

El entrenamiento de `v10d` se realizó en una única NVIDIA RTX 4060 de 8 GB con AMP en `bf16`. La etapa 1 se destiló offline sobre 3.429 imágenes de COCO val2017 utilizando `PaddlePaddle/PP-OCRv6_tiny_det_onnx` como profesor. La etapa 3 se afinó durante 5 épocas con tasa de aprendizaje 5e-5, aplicando destilación de logits del profesor `v9` con peso 0,5 sobre un conjunto de 80.000 muestras que combina replay de datos v7, v8 y v9, ejemplos positivos de `CobuildX-AI/CredDetX`, `nvidia/Nemotron-PII` (CC-BY 4.0) y `piimb/privy` (MIT), además de negativos duros específicos para reducir falsos positivos. Según la model card, no se utilizó ningún dato de StreamBench 1.1 durante el entrenamiento.

## Capacidades
- Detección y redacción visual de secretos en pantalla en tiempo real, en modo de máscara negra o equivalente.
- Reconocimiento OCR integrado de texto ASCII (97 clases), sin dependencias de Tesseract ni de APIs externas.
- Clasificación de layout 2D para distinguir campos sensibles dentro de formularios, paneles o widgets.
- Categorías de secretos cubiertas documentadas en la evaluación: `seed`, `connstr`, `widget`, `expiry`, `dob`, `password`, `cvc`, además de `apikey`, `walletaddr`, `isbn`, `coords`, `placeholder`, `seedmap`, `uuid` y `server`.
- Ejecución totalmente local, sin LLM ni servicios en la nube.
- Aceleración mediante ONNX Runtime con CoreML EP en macOS para las etapas 1 y 2 y CPU EP para la etapa 3.
- No dispone de tool calling, capacidades de agente, generación de texto libre ni procesamiento de audio.

## Casos de uso
- Redacción en directo de retransmisiones y grabaciones de pantalla: el modelo procesa fotogramas a 15-22 ms de media y enmascara contraseñas, tokens o cadenas de conexión antes de que se emita la señal, evitando fugas en directo.
- Screenshots seguros en soporte técnico: `redact.py --mode black` permite enmascarar capturas enviadas por usuarios antes de almacenarlas o remitirlas a tickets, con una pérdida de palabras limpias del 0,674 %.
- Cumplimiento de privacidad en herramientas internas: al ejecutarse en local con ONNX Runtime sobre CPU o CoreML, encaja en flujos con requisitos estrictos de no enviar datos a terceros.
- Documentación de entrenamiento y datasets: sirve para anonimizar capturas de paneles web o bases de datos antes de publicarlas en repositorios de datos o en artículos.
- Automatización de auditorías de exposición de UI: el pipeline detecta campos `widget`, `connstr` o `apikey` en maquetas y prototipos, permitiendo filtrar antes de publicar.
- Integración en clips de soporte o demos de producto: el modelo enmascara credenciales en vídeos de tutoriales y demos sin necesidad de una estación con GPU dedicada.
- Protección de terminales compartidas: un script de captura puede ejecutar Flinch sobre la pantalla periódicamente y guardar imágenes ya redactadas.

## Benchmarks y rendimiento
Resultados oficiales de StreamBench 1.1 (suite completa, 560 sesiones) ejecutados en un MacBook Pro M4 Pro de 24 GB con ONNX Runtime CoreML EP y CPU EP:

| Metrica | v0.9.0 (t=0.35) | v0.10.0 (t=0.75) | Delta |
|---|---:|---:|---:|
| Classic Score (400 videos, 13.034 secretos) | 39,37 / 100 | 50,23 / 100 | +10,86 |
| Classic Half-Exposed Leaks | 8.718 / 13.034 (57,53 %) | 7.113 / 13.034 (42,46 %) | -1.605 |
| Classic fugas > 200 ms | 6.507 (39,31 %) | 4.838 (23,86 %) | -1.669 |
| Classic latencia media / p95 | 21,07 / 33,66 ms | 21,89 / 35,22 ms | +0,82 / +1,56 ms |
| Street Score (60 videos, 1.506 secretos) | 11,61 / 100 | 10,79 / 100 | -0,82 |
| Street latencia media / p95 | 15,49 / 23,61 ms | 15,29 / 23,41 ms | -0,20 / -0,20 ms |
| Clean Word Loss (100 sesiones, 18.000 fotogramas) | 0,742 % | 0,674 % | -0,068 pp |
| Clean Interrupted Frames | 9,77 % | 10,90 % | +1,13 pp |

Desglose específico de 7 tipos en Classic (v0.9.0 → v0.10.0):

| Tipo de secreto | Fuga v0.9.0 | Fuga v0.10.0 | Delta |
|---|---:|---:|---:|
| `seed` | 100,00 % (65/65) | 21,54 % (14/65) | -78,46 pp |
| `connstr` | 80,61 % (133/165) | 24,85 % (41/165) | -55,76 pp |
| `widget` | 87,18 % (102/117) | 40,17 % (47/117) | -47,01 pp |
| `expiry` | 91,93 % (205/223) | 67,71 % (151/223) | -24,22 pp |
| `dob` | 91,87 % (113/123) | 75,61 % (93/123) | -16,26 pp |
| `password` | 93,41 % (1.573/1.684) | 79,57 % (1.340/1.684) | -13,84 pp |
| `cvc` | 93,27 % (208/223) | 80,27 % (179/223) | -13,00 pp |

## Requisitos de hardware
- Tamaño total del bundle activo: 10,81 MB en ONNX FP32; VRAM mínima despreciable, apto para inferencia en CPU.
- GPU recomendadas: no requiere GPU dedicada. Se ha validado en Apple MacBook Pro M4 Pro (24 GB) con CoreML EP; entrenado en una NVIDIA RTX 4060 de 8 GB.
- Cabe en cualquier GPU de gama doméstica y en CPU convencional; no se dispone de cifras de throughput en GPU discreta.
- Opciones de despliegue: ONNX Runtime (CPU y CoreML), scripts `redact.py`, `flinch.py` y adaptador de StreamBench 1.1 desde el repositorio GitHub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de visión/pipeline, no un LLM.
- Latencia medida en el benchmark: Classical 21,89 ms de media (p95 35,22 ms); Street 15,29 ms de media (p95 23,41 ms).
- Duración total de la suite StreamBench 1.1 en M4 Pro: 3 h 4 min 25 s, sin cierres inesperados.

## Comparativa con modelos similares
No hay modelos comparables directos documentados en la información proporcionada, porque Flinch combina detección, OCR CNN y layout transformer con un total de 2,70 M de parámetros y una licencia Apache 2.0 atípica en este nicho. A título orientativo, la model card menciona `PaddlePaddle/PP-OCRv6_tiny_det_onnx` como profesor de destilación en la etapa 1, también con licencia Apache 2.0, aunque no se han publicado comparaciones cuantitativas entre ambos.

| Modelo | Parámetros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Flinch v0.10.0 | 2,70 M | Detección + OCR + layout; contexto 128 caracteres | Apache 2.0 | Hugging Face + GitHub |
| PP-OCRv6_tiny_det_onnx (profesor) | no disponible | Detector de texto | Apache 2.0 | Hugging Face |
| Otros sistemas de redacción | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sobre-enmascarado de cadenas parecidas: `lookalike_visible` bajó de 83,52 % a 72,27 %, con aumentos notables en `walletaddr` (5,6 % → 91,0 %), `isbn` (0,9 % → 60,4 %), `coords` (12,3 % → 52,4 %), `placeholder` (31,5 % → 68,6 %), `seedmap` (9,2 % → 37,9 %), `uuid` (1,4 % → 24,0 %) y `server` (10,5 % → 28,0 %).
- Aumento de pérdida de palabras limpias en `teamchat` (subió de 3,289 %); el resto de la cifra no está disponible en el extracto proporcionado.
- Fugas parciales aún elevadas en `password` (79,57 %), `cvc` (80,27 %), `dob` (75,61 %) y `expiry` (67,71 %) según la evaluación target de 7 tipos en Classic.
- Street Score empeoró ligeramente (-0,82) en v0.10.0 frente a v0.9.0, con 1.355 fugas de 1.506 secretos.
- OCR restringido a 97 clases ASCII; no cubre alfabetos no latinos ni alfabetos nacionales.
- `Clean Interrupted Frames` subió 1,13 puntos porcentuales (9,77 % → 10,90 %), lo que puede implicar falsas positivas de redacción sobre texto limpio.
- No se proporciona detalle sobre sesgos demográficos o culturales; el modelo no ha sido evaluado en idiomas distintos del inglés según la documentación disponible.
- Requiere reproducir vídeo o disponer de capturas de pantalla; no está pensado para generación de texto, agentes ni tool calling, y no debe asumirse como tal.
- La licencia Apache 2.0 permite uso comercial con atribución; revisar las condiciones de redistribución y la atribución al autor original (`Copyright 2026 Abhishek Khanra`).

## Enlaces
- Hugging Face: https://huggingface.co/ishekkhal/flinch
- Repositorio GitHub: https://github.com/IshekKhal/flinch
- Notas de release v0.10.0: https://github.com/IshekKhal/flinch/releases/tag/v0.10.0
- Patrocinadores: https://github.com/sponsors/IshekKhal
- StreamBench 1.1: https://github.com/IgorBlink/StreamBench
- Dataset COCO val2017: http://images.cocodataset.org/zips/val2017.zip
- Profesor PP-OCRv6_tiny_det_onnx: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx
- Dataset CobuildX-AI/CredDetX: https://huggingface.co/datasets/CobuildX-AI/CredDetX
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset piimb/privy: https://huggingface.co/datasets/piimb/privy
