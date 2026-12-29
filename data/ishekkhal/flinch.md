# ishekkhal/flinch

## Resumen

Flinch es un modelo de visión por computador de código abierto orientado a la privacidad visual, desarrollado por ishekkhal (Abhishek Khanra). Detecta y redacta secretos visibles en pantalla —credenciales, datos personales y códigos QR— de forma completamente local mediante ONNX Runtime, sin llamadas a APIs en la nube, sin motores OCR externos y sin LLMs.

Con 3,69 millones de parámetros en total (14,84 MB en FP32 repartidos en tres ficheros ONNX), es un modelo extremadamente ligero pensado para ejecutarse en tiempo real en portátiles y equipos de sobremesa. Su pipeline encadena tres etapas: un detector de texto y QR, un OCR de líneas basado exclusivamente en CNN y un transformer espacial 2D de cuatro capas que clasifica cada caja como sensible o no.

Es relevante ahora porque demuestra que la redacción automática de información sensible puede hacerse íntegramente en dispositivo con un coste de cómputo mínimo, alcanzando decenas de milisegundos por fotograma y manteniendo los datos del usuario fuera de terceros. La versión v0.12.0 amplía la cobertura a ocho idiomas en el OCR y mejora notablemente la precisión sobre la versión anterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de 3 etapas: detector CNN de texto/QR, OCR CNN puro y transformer espacial 2D de 4 capas |
| Parámetros totales | 3.691.649 (suma de los tres ficheros ONNX) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (almacena hasta 128 tokens de carácter en Stage 3) |
| Tipos de cuantización | FP32 (pesos publicados en ONNX con precisión completa) |
| Idiomas soportados | en, de, fr, es, pt, pl, tr, ru, kk (OCR); scripts fuera de este conjunto se mapean a `<UNK>` |
| Licencia | Apache-2.0 (Copyright 2026 Abhishek Khanra) |
| Formato de pesos | ONNX (tres ficheros: `det_v9.onnx`, `ocr_v8_b32.onnx`, `layout_v12b.onnx`) |

Desglose de ficheros de la versión v0.12.0:

| Fichero | Etapa | Parámetros | Tamaño |
|---|---|---|---|
| `det_v9.onnx` | Detector texto y QR | 824.450 | 3,31 MB |
| `ocr_v8_b32.onnx` | OCR de líneas (CNN puro) | 1.367.817 | 5,48 MB |
| `layout_v12b.onnx` | Transformer espacial 2D | 1.499.382 | 6,05 MB |
| **Total** | **3 etapas** | **3.691.649** | **14,84 MB** |

## Arquitectura y entrenamiento

La arquitectura combina tres módulos independientes que trabajan en serie. El primero, `det_v9`, es un detector CNN que recibe un fotograma BGR de tamaño [1, 3, 544, 960] y produce un mapa de logits [1, 2, 272, 480] para localizar regiones con texto y códigos QR. La segunda etapa, `ocr_v8_b32`, es un OCR puro basado en CNN que procesa recortes de [32, 1, 32, 320] y devuelve logits de [32, 80, 265], cubriendo hasta 264 caracteres con una ventana de contexto de 80 pasos y un vocabulario de 265 símbolos. La tercera etapa, `layout_v12b`, es un transformer espacial 2D de cuatro capas que recibe los identificadores de carácter [N, 128] y la geometría de cajas [N, 6] para emitir un logit por caja (`box_logits`, clasificación sensible/no sensible) y un logit por carácter (`char_logits`), lo que permite refinar la extensión exacta de la redacción.

El entrenamiento se realizó exclusivamente con datos sintéticos: la model card afirma explícitamente que no se usaron fotogramas, vídeos, anotaciones ni cadenas de StreamBench en el entrenamiento ni en la generación de datos sintéticos, lo que reduce el riesgo de contaminación con el benchmark de evaluación. Los datasets y profesores (teachers) de entrenamiento están documentados en el fichero NOTICE del repositorio. No se han publicado datos sobre el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO. El repositorio también conserva los pesos heredados de las versiones v0.9.0 y v0.10.0 (`det_v8.onnx`, `ocr_v7_b32.onnx`, `layout_v9.onnx`, `layout_v10d.onnx`) para compatibilidad hacia atrás.

## Capacidades

- Detección de texto en pantalla y de códigos QR mediante un detector CNN nativo.
- OCR integrado basado en CNN puro, sin dependencia de motores externos como Tesseract o PaddleOCR.
- Clasificación y redacción selectiva de datos sensibles mediante un transformer espacial que distingue cada caja individualmente.
- Redacción en múltiples modos; la CLI expone al menos el modo `black` y la API permite configuración adicional a través de `apply_redaction`.
- Soporte multilingüe de OCR para nueve conjuntos de scripts (en, de, fr, es, pt, pl, tr, ru, kk); otros scripts como árabe, coreano, chino o japonés se mapean a `<UNK>`.
- Ejecución completamente local en ONNX Runtime, con proveedores de ejecución concretos: `CoreMLExecutionProvider` para las etapas 1 y 2 y `CPUExecutionProvider` para la etapa 3 en el hardware de benchmark.
- Detección orientada a flujos de vídeo o captura de pantalla en continuo, con parámetros de retención (`HOLD_FRAMES=2`) para evitar parpadeos de la redacción entre fotogramas.
- Sin soporte publicado de tool calling, function calling, agentes multi-paso, visión generativa ni modo de razonamiento.

## Casos de uso

- **Redacción automática de capturas y tutoriales**: antes de publicar screenshots de paneles de administración, el modelo localiza campos como correos, tokens o números de tarjeta y los tapa con cajas negras. La latencia media de ~26 ms por fotograma en la suite Classic permite procesar lotes grandes o aplicar la redacción en tiempo real mientras se graba.
- **Grabación de pantalla en streaming o docencia**: el pipeline mantiene `HOLD_FRAMES=2` para estabilizar la redacción entre fotogramas consecutivos, lo que evita parpadeos durante demostraciones en vivo de terminales, editores o navegadores.
- **Cumplimiento de privacidad en herramientas internas de empresa**: al ejecutarse localmente con ONNX Runtime sin APIs en la nube, encaja en flujos donde capturas de pantalla de empleados no pueden salir del dispositivo; se integra en scripts Python mediante `FlinchPipeline().detect(frame)` y `apply_redaction`.
- **Anonimización previa a pipelines de datos**: los equipos que recopilan imágenes sintéticas o de usuario pueden usar Flinch como primer filtro para tapar credenciales y PII antes de alimentar modelos de visión o datasets de entrenamiento.
- **Protección de grabaciones de videollamadas o sesiones compartidas**: el modelo detecta cuadros de texto superpuestos (chat, notas, URLs) gracias a su detector CNN y su OCR interno, cubriendo un vector que las herramientas faciales no tratan.
- **Aplicación de escritorio o portátil sin GPU**: con 14,15 MiB de pesos FP32 y 3,69 M de parámetros, Flinch cabe en cualquier equipo con CPU; el SOFTWARE puede empaquetar los tres ONNX en un instalador pequeño para herramientas de privacidad de usuario final.
- **Filtro previo a OCR semántico**: el transformer de layout refina las cajas a nivel de carácter (`char_logits` [N, 128]), útil para pipelines que primero identifican segmentos sensibles y solo después aplican anonimización fina.

## Benchmarks y rendimiento

Evaluación oficial en el conjunto completo StreamBench 1.1 (560 sesiones) sobre MacBook Pro M4 Pro, con `CoreMLExecutionProvider` en las etapas 1 y 2 y `CPUExecutionProvider` en la etapa 3. Duración del run: 3 h 37 min 01 s. Configuración: `det_text_thresh=0.85`, `max_single_ar=10.0`, `ocr_stride=0.60`, `ocr_pad_x=2`, `BOX_THRESH=0.50`, `HOLD_FRAMES=2`.

| Track | Métrica | v0.10.0 (`v10d`) | v12b (`AR=36`) | v0.12.0 (`v12b`) |
|---|---|---|---|---|
| Classic (400) | Score (IC 95%) | 50,23 (48,58-52,04) | 53,76 (51,98-55,46) | **60,23 (58,19-62,27)** |
| Classic (400) | Half-exposed leaks | 7.113/13.034 (42,46%) | 5.753/13.034 (42,24%) | **5.553/13.034 (35,10%)** |
| Classic (400) | Frames > 200 ms | 23,86% | 24,62% | **18,95%** |
| Classic (400) | Open exposure | 7.386,4 s | 5.780,4 s | **5.465,3 s** |
| Classic (400) | LookVis / TxtVis / GameVis | 72,27% / 91,25% / 98,37% | 87,27% / 92,61% / 99,35% | **87,10% / 91,85% / 99,45%** |
| Classic (400) | Mean / p95 latencia | 21,89 / 35,22 ms | 24,66 / 42,66 ms | 26,09 / 45,26 ms |
| Street (60) | Score (IC 95%) | 10,79 (8,12-14,20) | 10,52 (5,93-16,66) | **10,45 (5,93-16,48)** |
| Street (60) | Leaked | 1.355/1.506 | 1.340/1.506 | 1.342/1.506 |
| Street (60) | LookVis | 91,95% | 96,71% | **96,87%** |
| Street (60) | Mean / p95 latencia | 15,29 / 23,41 ms | 18,52 / 30,31 ms | 19,01 / 30,55 ms |
| Clean (100) | Word loss (`covered_50_pct`) | 0,674% | 2,295% | **0,108%** |
| Clean (100) | Interrupted frames | 10,90% | 20,03% | **10,03%** (21/100 hit) |

La model card señala que v0.12.0 intercambia latencia por precisión: compara +4,20 ms de media y +10,04 ms en p95 en Classic frente a v0.10.0, a cambio de detección nativa a 960×544, OCR multilingüe de 32×320 y chunking con `AR=10` y `stride=0.60`.

## Requisitos de hardware

- Tamaño del modelo: 14,15 MiB (14,84 MB) en FP32, distribuidos en tres ficheros ONNX; cabe en cualquier equipo moderno.
- VRAM/RAM estimada para inferencia en CPU o CoreML: muy reducida; el propio autor ejecuta el benchmark completo sobre un MacBook Pro M4 Pro sin GPU dedicada.
- GPU recomendadas: no se han publicado resultados de evaluación con GPU dedicadas (A100, H100, RTX 4090). El proveedor de ejecución por defecto en CPU/CoreML no requiere GPU.
- Cabe en GPU de consumo: no disponible (no hay drivers cuantizados publicados para CUDA/TensorRT ni benchmarks GPU).
- Opciones de despliegue: ONNX Runtime (proveedores documentados `CoreMLExecutionProvider` y `CPUExecutionProvider`); la CLI `redact.py` y la API `FlinchPipeline` se ejecutan en Python con `onnxruntime`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM.
- Latencia estimada (medida en M4 Pro, StreamBench 1.1): 26,09 ms de media y 45,26 ms en p95 en el track Classic; 19,01 ms y 30,55 ms respectivamente en el track Street. En la demo de la model card se mencionan 30,8 ms para una imagen sintética de escritorio con 9 cajas.
- Throughput: no se ha publicado un valor explícito; con latencias medias de ~26 ms por fotograma en Classic, el orden de magnitud es de decenas de fotogramas por segundo en el hardware citado, siempre dependiendo de la resolución y del número de cajas detectadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Flinch v0.12.0** | Pipeline ONNX de 3 etapas | 3,69 M | N/A (almacena 128 chars) | Score Classic 60,23; Clean word loss 0,108% | Apache-2.0 | HF + GitHub |
| Tesseract OCR | Motor OCR clásico | No aplica | No aplica | Detección de texto sin clasificación PII integrada | Apache-2.0 | Local |
| PP-OCR / PaddleOCR | Pipeline OCR | Decenas de M | No aplica | OCR multilingüe sin capa de layout sensible | Apache-2.0 | Local |
| Detección de caras con OpenCV/YuNet | Detector facial | < 5 M | No aplica | Redacta caras, no texto ni secretos en pantalla | Apache-2.0 | Local |

Los tres alternativos resuelven parcialmente el mismo problema —localizar datos sensibles en imagen— pero Flinch añade específicamente la combinación de detección de texto/QR, OCR interno y clasificación de layout sensible en un único pipeline. Los datos comparativos cuantitativos con esos modelos no están publicados, por lo que la comparabilidad de rendimiento no disponible.

## Limitaciones y advertencias

- Los scripts fuera del vocabulario `OCR_V8_CHARS` (árabe, coreano, chino, japonés) se mapean a `<UNK>` en la etapa 3, por lo que su redacción no es fiable en esos idiomas.
- En el layout `settings` del track Clean, la pérdida de palabra (word loss) sigue en 2,151% (5/10 sesiones); el resto de layouts queda en ≤ 0,312% (`editor`, `media` y `scoreboard` en 0,000%; `browser` en 0,015%).
- Vídeo de calle grabado a mano (track Street) obtiene 10,45/100, lo que indica un rendimiento bajo en ángulos pequeños o sesgados.
- La tasa global de "half-exposed leaks" en Classic es 35,10% (5.553/13.034 cajas), por lo que puede quedar información parcialmente legible tras la redacción en un número no despreciable de casos.
- El pipeline no usa LLMs ni OCR externos, así que no realiza interpretación semántica del contenido: clasifica cajas a nivel de layout y de carácter.
- La evaluación se ha hecho en un único entorno (MacBook Pro M4 Pro con CoreML y CPU); no hay medidas publicadas en GPUs CUDA ni en Windows/Linux de forma separada, por lo que las cifras de latencia pueden variar en otras plataformas.
- Licencia Apache-2.0: permite uso comercial, redistribución y derivados; hay que mantener las atribuciones correspondientes (Copyright 2026 Abhishek Khanra y el fichero NOTICE). StreamBench 1.1 es un benchmark externo de solo lectura y no se distribuye en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ishekkhal/flinch
- Repositorio GitHub: https://github.com/IshekKhal/flinch
- Release v0.12.0: https://github.com/IshekKhal/flinch/releases/tag/v0.12.0
- Aviso de atribución (NOTICE): https://github.com/IshekKhal/flinch/blob/main/NOTICE
- GitHub Sponsors: https://github.com/sponsors/IshekKhal
