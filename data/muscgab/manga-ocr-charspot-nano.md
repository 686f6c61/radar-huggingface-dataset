# muscgab/manga-ocr-charspot-nano

## Resumen
manga-ocr-charspot-nano es un modelo de reconocimiento de texto en recuadros de manga japones, desarrollado por el usuario muscgab, con tan solo 1,7 millones de parámetros. Se trata de la variante más pequeña y rápida de la familia CharSpot, que también incluye los modelos base (44,2 millones) y small (11,0 millones). El modelo detecta cada carácter dentro de un recuadro ya recortado, lo clasifica y predice el orden de lectura, devolviendo además la caja delimitadora y una puntuación de confianza por carácter.

A diferencia de las arquitecturas OCR tradicionales encoder-decoder con decodificador de texto, CharSpot funciona sin decodificador: directamente sobre la imagen predice qué carácter aparece en cada posición y cuál es su secuencia de lectura. Esto reduce drásticamente los parámetros y la latencia, lo que lo hace adecuado para dispositivos con recursos limitados y para pipelines que procesan miles de recuadros de manga.

Es relevante ahora porque ofrece una alternativa ultraligera y de código abierto (Apache-2.0) para OCR de manga japonés, un dominio con requisitos de formato muy concretos (varios tamaños de fuente, texto vertical, orden de lectura variable), con un tamaño de modelo de 6,9 MB en FP32 que cabe en cualquier CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sin decodificador de texto; predicción directa por carácter (detalle completo en TECHNICAL_REPORT y FIRST_SERIES) |
| Parametros totales | 1.703.269 (metadata Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de 196 celdas, según config.json) |
| Tipos de cuantizacion | FP32 (model_fp32.onnx, model_gpu.onnx, model.safetensors), 8 bits MatMulNBits (model_q8.onnx); original model.onnx |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32, NHWC, Q8) y safetensors (PyTorch FP32) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura sin decodificador de texto: toma una imagen de recuadro recortado y, sobre una rejilla de 196 celdas declarada en config.json, detecta cada carácter, lo clasifica contra un vocabulario de 6.817 caracteres (vocab.json) y predice el orden de lectura. En lugar de generar una cadena token a token, produce directamente cajas, etiquetas y puntuaciones por carácter, lo que elimina la sobrecarga del decodificador autoregresivo. Los detalles completos de arquitectura, umbrales de decodificación (heat > 0.30) y configuración de entrada se documentan en FIRST_SERIES.md y en el informe técnico del autor.

El entrenamiento se realizó sobre el conjunto de datos JustANormalTinkerer/animetext-ocr, un corpus de recuadros de texto de manga japonés (la provenance se detalla en NOTICE.md). No se han publicado en la información disponible datos concretos sobre número de tokens de entrenamiento, composición exacta del dataset, ni el uso de RLHF o DPO. Los resultados de evaluación se reportan sobre JMangaBench_Read v1.3.4 (7.745 recuadros) y JMangaBench_Hard v1.2 (2.939 recuadros) usando el script oficial eval/score.py (RIN v1.2).

## Capacidades
- Reconocimiento de texto japonés en recuadros de manga recortados, con detección, clasificación y predicción del orden de lectura por carácter.
- Devuelve, además del texto, la caja delimitadora y una puntuación de confianza por cada carácter (API `ocr.read(...)`).
- No emplea decodificador de texto, lo que reduce parámetros (1,7 M) y latencia.
- Optimizado para texto impreso; el rendimiento en texto no impreso es notablemente inferior según los benchmarks (71,37 % EM no impreso frente a 96,10 % EM impreso).
- Soporta inferencia en CPU (ONNX FP32 y Q8 ARM64) y GPU (ONNX CUDA EP con model_gpu.onnx, y PyTorch con safetensors).
- Capacidades multilingües limitadas al japonés.
- No hay información disponible sobre tool calling, capacidades de agente, visión general o audio.

## Casos de uso
- Digitalización y traducción asistida de manga: el modelo procesa los recuadros recortados de una página para extraer el texto japonés con coordenadas y confianza por carácter, permitiendo construir pipelines de traducción o búsqueda sobre colecciones escaneadas.
- Apps móviles o de escritorio con OCR offline: con 6,9 MB y 6,5 ms por imagen en CPU (M1 Pro, 4 hilos), puede embeberse en aplicaciones en dispositivos sin GPU para reconocer texto de manga en local.
- Procesamiento en lote de archivos manga de gran volumen: la latencia de 6,29 ms por imagen en Xeon 6148 (8 hilos) permite procesar miles de recuadros por minuto en un servidor CPU único.
- Integración en pipelines editoriales de manga: el uso de ONNX Runtime (CPU o CUDA) permite incorporar el modelo como etapa en flujos de trabajo de limpieza, indexación o CAB (computer-assisted translation) sin depender de TensorFlow o PyTorch.
- Herramientas de anotación y control de calidad: las cajas y puntuaciones por carácter que devuelve `ocr.read()` permiten localizar caracteres problemáticos y revisar la salida de OCR de forma granular, útil para anotadores y editores.
- Filtro y clasificación previa en bloques de texto: el modelo puede aplicarse selectivamente a recuadros detectados por otro modelo de detección para filtrar contenido, obtener estadísticas de texto o indexar visualmente páginas.
- Sistemas de búsqueda visual sobre manga: al guardar el texto reconocido con las coordenadas y la página, se puede habilitar búsqueda de texto en el interior de la obra y navegación a la viñeta correspondiente.

## Benchmarks y rendimiento

| Métrica | base (44,2M) | small (11,0M) | nano |
|---|---|---|---|
| Parámetros | 44,2M | 11,0M | 1,7M |
| ONNX FP32 por defecto | 176,9 MB | 44,0 MB | 6,9 MB |
| Read v1.3.4 Composite ↑ | 98,62 | 97,37 | 96,03 |
| Read v1.3.4 CER % ↓ | 0,84 | 1,28 | 2,01 |
| Read v1.3.4 EM % ↑ | 95,44 | 93,01 | 90,10 |
| EM impreso / no impreso % ↑ | 97,37 / 89,41 | 96,88 / 80,95 | 96,10 / 71,37 |
| EM horizontal % ↑ (435 cajas) | 88,05 | 76,09 | 66,21 |
| JMB-Hard v1.2 Score ↑ | 96,56 | 90,63 | 85,66 |
| JMB-Hard v1.2 CER % ↓ | 4,05 | 10,68 | 17,15 |
| JMB-Hard v1.2 EM % ↑ | 90,23 | 75,77 | 66,59 |
| CPU M1 Pro (fp32, 8T / 4T) ↓ | 75,4 / — ms | 24,7 / 26,4 ms | 6,96 / 6,54 ms |
| CPU Xeon 6148 (fp32, 8T) ↓ | 68,1 ms | 21,9 ms | 6,29 ms |
| GPU RTX 2080 Ti (PyTorch) por imagen ↓ | 3,70 ms | 7,2 ms | 5,2 ms |
| GPU RTX 2080 Ti (ONNX CUDA EP) ↓ | 15,2 ms | 10,7 ms | 9,3 ms |

Los datos provienen de JMangaBench_Read v1.3.4 y JMangaBench_Hard v1.2 con ONNX FP32 por defecto y el script oficial eval/score.py (RIN v1.2). Por archivo, `model_fp32.onnx` da 90,10 % / 66,59 % (EM Read / Hard) con 6,54 ms (4T M1 Pro), 6,29 ms (Xeon) y 26,4 ms (2080 Ti CUDA EP); `model_gpu.onnx` mantiene la precisión con 9,3 ms en la 2080 Ti; `model_q8.onnx` (2,2 MB) baja ligeramente a 89,97 % / 66,49 % con 5,74 ms (4T M1 Pro) y 12,9 ms en Xeon; `model.safetensors` (6,8 MB) usa 5,2 ms en PyTorch GPU.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra explícita; el modelo pesa 6,9 MB en FP32 y 2,2 MB en Q8, por lo que el uso de memoria es mínimo.
- GPU recomendadas: no se especifican requisitos mínimos; los benchmarks se realizaron en RTX 2080 Ti, RTX 4070 (pruebas CUDA) y Apple M1 Pro (CPU).
- Cabe sobradamente en cualquier GPU consumer y en CPU consumer; incluso en dispositivos ARM64 con la variante Q8.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA EP), PyTorch (safetensors), paquete Python `manga-ocr-charspot` con CLI `manga-ocr-charspot --model nano`, y descarga individual de archivos con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 6,29 ms por imagen en Xeon 6148 (8 hilos, FP32), 6,54 ms en M1 Pro (4 hilos, FP32), 5,74 ms en M1 Pro con Q8 (4 hilos), 9,3 ms en RTX 2080 Ti con model_gpu.onnx (ONNX CUDA EP) y 5,2 ms con PyTorch.
- Notas de compatibilidad: `model_q8.onnx` requiere onnxruntime >= 1.18 y es más lento en x86 sin VNNI. En GPUs con ONNX Runtime CUDA no debe usarse `q8`. En RTX 4070 con onnxruntime-gpu 1.23.2 y cuDNN 9.10, cada imagen de tamaño distinto al anterior tarda unos 0,6 s; se recomienda cuDNN 9.1 o ejecutar en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño FP32 | Read EM | Hard EM | CPU M1 Pro (4T) | Licencia |
|---|---|---|---|---|---|---|
| manga-ocr-charspot-nano | 1,7M | 6,9 MB | 90,10 % | 66,59 % | 6,54 ms | Apache-2.0 |
| manga-ocr-charspot-small | 11,0M | 44,0 MB | 93,01 % | 75,77 % | 26,4 ms | Apache-2.0 |
| manga-ocr-charspot-base | 44,2M | 176,9 MB | 95,44 % | 90,23 % | — | Apache-2.0 |
| manga-ocr-charspot-v2-nano | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La familia CharSpot es la comparativa natural; el modelo card indica que existe una versión más nueva, manga-ocr-charspot-v2-nano, pero no aporta sus cifras. No se han proporcionado comparativas con otros modelos OCR de manga (como Manga OCR de otros autores) en la información disponible.

## Limitaciones y advertencias
- Está entrenado y evaluado únicamente para japonés; no debe usarse para otros alfabetos o idiomas.
- Rendimiento inferior en texto no impreso (71,37 % EM frente a 96,10 % en impreso) y en texto horizontal (66,21 % EM en 435 cajas).
- Tasa de error de caracteres del 2,01 % en Read v1.3.4 y 17,15 % en JMB-Hard v1.2: no es adecuado para transcripción crítica sin revisión humana.
- Riesgo de alucinación o clasificación errónea de caracteres ante tipografías inusuales, ruido, fondos complejos o texto pequeño; las puntuaciones de confianza por carácter permiten mitigar este riesgo.
- La ventana de entrada está limitada a 196 celdas (config.json), lo que puede afectar a recuadros con muchos caracteres.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación de avisos, pero conviene revisar NOTICE.md sobre la procedencia de los datos de entrenamiento.
- En ONNX Runtime CUDA con cuDNN 9.10 y GPU RTX 4070 se observa una penalización de ~0,6 s por imagen cuando cambia el tamaño de imagen; usar cuDNN 9.1 o CPU.
- El archivo `model.onnx` original se conserva por compatibilidad pero es más lento en CUDA EP (29,2 ms en RTX 2080 Ti frente a 9,3 ms de `model_gpu.onnx`).
- Existe una versión más reciente (manga-ocr-charspot-v2-nano) recomendada por el autor; esta ficha corresponde a la versión v1.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Repositorio GitHub (código y documentación): https://github.com/muscgab/manga-ocr-charspot
- Informe técnico (nano / v1): https://github.com/muscgab/manga-ocr-charspot/blob/main/nano/TECHNICAL_REPORT.md
- README de nano en GitHub: https://github.com/muscgab/manga-ocr-charspot/blob/main/nano/README.md
- Documentación ONNX y arquitectura: https://github.com/muscgab/manga-ocr-charspot/blob/main/FIRST_SERIES.md
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Colección CharSpot en Hugging Face: https://huggingface.co/collections/muscgab/manga-ocr-charspot-6b2db961fcb7fc2add6020ba
- Versión más reciente (v2): https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano
- Modelo base: https://huggingface.co/muscgab/manga-ocr-charspot-base
- Modelo small: https://huggingface.co/muscgab/manga-ocr-charspot-small
