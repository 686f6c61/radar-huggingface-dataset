# cstr/kraken-genizah-blla-GGUF

## Resumen

`cstr/kraken-genizah-blla-GGUF` es una conversión al formato GGUF del modelo de segmentación de líneas base y regiones de texto `isaacmg/kraken-genizah-segmenter`, un baseline-line segmentation model (BLLA) de kraken 7 afinado sobre 2.000 páginas de la Genizah de El Cairo (manuscritos literarios en hebreo, arameo y judeoárabe). Lo publica el usuario `cstr` como artefacto específico para CrispEmbed, un runtime nativo en C/C++ que reproduce la aritmética del grafo VGSL de kraken.

El modelo no genera texto ni reconoce caracteres: su tarea es `image-segmentation` sobre imágenes de página completas, produciendo un mapa de calor de cuatro clases (inicio de separador de línea, fin de separador, línea base y región de texto) a resolución 1/4. Con 1.260.516 parámetros tras plegar los pares de sesgo de las LSTM (1.261.540 en el checkpoint original), es un modelo muy pequeño: el fichero F16 ocupa 4.751.200 bytes y el Q8_0 recomendado 1.381.728 bytes.

Su relevancia es de nicho pero técnica: demuestra que un segmentador kraken puede exportarse a GGUF y ejecutarse con paridad numérica prácticamente exacta frente a PyTorch (diferencias de argmax de clase de 0/2.431.800 píxeles en F32 y 64/2.431.800 en Q8_0 sobre una página real), lo que permite integrar la segmentación de manuscritos históricos en pipelines ligeros sin dependencias de PyTorch. No es compatible con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGSL de kraken 7: 6 convoluciones + cabeza 1x1 (ReLU, GroupNorm de 32 grupos), 4 LSTM bidireccionales separables (hidden 32) y cabeza sigmoide de 4 clases; mapa de calor a 1/4 de resolución |
| Parametros totales | 1.260.516 tras plegar los pares `bias_ih + bias_hh` de las LSTM (1.261.540 en el checkpoint upstream) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No aplica (modelo de visión); entrada RGB redimensionada a altura 1800 px y anchura `int(w * 1800 / h)` |
| Tipos de cuantizacion | F16 (política por defecto del conversor: 49 tensores F32 + `blla.l4.w` en F16) y Q8_0; el autor no publica recetas de 4 bits |
| Idiomas soportados | he (hebreo), arc (arameo), jrb (judeoárabe), ar (árabe); aplica a la escritura de los manuscritos, no a texto generado |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`general.architecture = kraken_blla`), exclusivo de CrispEmbed; no compatible con llama.cpp |

## Arquitectura y entrenamiento

El grafo VGSL es `[1,1800,0,3 Cr{C_0}7,7,64,2,2 Gn{Gn_1}32 Cr{C_2}3,3,128,2,2 Gn{Gn_3}32 Cr{C_4}3,3,128 Gn{Gn_5}32 Cr{C_6}3,3,256 Gn{Gn_7}32 Cr{C_8}3,3,256 Gn{Gn_9}32 Lbx{L_10}32 Lby{L_11}32 Cr{C_12}1,1,32 Gn{Gn_13}32 Lby{L_14}32 Lbx{L_15}32 O{l_16}2l4]`: seis convoluciones más una cabeza 1x1 con ReLU y GroupNorm de 32 grupos, cuatro LSTM bidireccionales separables de 32 unidades ocultas y una salida de mapa de calor de cuatro clases a 1/4 de resolución (450 filas; columnas = `ceil(width/4)`). Las clases son 0 = separador de inicio, 1 = separador de fin, 2 = línea base y 3 = región de texto. El preprocesado redimensiona con Pillow LANCZOS, escala los píxeles a /255 e invierte la imagen con `max - image`.

El checkpoint liberado es `ktivseg_e10.safetensors` (época 10), afinado desde el BLLA base model de kraken 2026 (Kiessling, Zenodo, Apache-2.0) sobre 2.000 páginas de la Genizah de El Cairo con objetivos de línea KTIV y 112 manuscritos reservados. En el repositorio solo se redistribuyen los pesos, no los datos de entrenamiento. El conversor (`models/convert-kraken-safetensors-to-gguf.py`, con stdlib, numpy y gguf) parsea el JSON/VGSL de `kraken_meta`, suma los sesgos de las LSTM y mantiene la cabeza sigmoide como logits del grafo, igual que hace kraken antes del upsampling por vecino más cercano y la sigmoide. La paridad con el runtime nativo es prácticamente exacta: en F32, `cos_min` entre 0.9999999 y 1.0000000 y `max_abs <= 3.2e-3` en 72 comprobaciones de etapa y recorte sobre cuatro recortes reales de la Genizah, con 0 discrepancias de argmax de clase.

## Capacidades

- Segmentación de líneas base (BLLA) sobre imágenes de página de manuscritos de la Genizah: detecta inicios y fines de línea, líneas base y regiones de texto.
- Producción de un mapa de probabilidad de 4 clases que CrispEmbed convierte en baselines y regiones mediante su vectorizador simplificado.
- Exposición de mapa de calor mediante la API C `crispembed_blla_init`, `crispembed_blla_segment` y `crispembed_blla_heatmap`.
- Soporte de cuantización reproductible: `crispembed-quantize ... q8_0` sobre el F16 publicado regenera el Q8_0 byte a byte con una build Release de CPU.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso, agentes, visión general ni audio.
- Multilingüismo limitado a la escritura de los manuscritos objetivo: hebreo, arameo, judeoárabe y árabe.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalización de colecciones de la Genizah: aplicar el segmentador a páginas completas escaneadas para obtener líneas base antes de pasar un reconocedor HTR; los 1,38 MB del Q8_0 permiten procesar lotes en CPU sin GPU.
- Integración en un pipeline CrispEmbed: usar la API C desde un servicio en C/C++ para segmentar y vectorizar lotes de imágenes sin cargar PyTorch, manteniendo la paridad numérica con kraken verificada en las pruebas del repositorio.
- Investigación en filología hebrea y aramea: generar regiones de texto y líneas base como entrada para el estudio de layout de manuscritos literarios, con la ventaja de que el modelo está afinado sobre 2.000 páginas de la Genizah con 112 manuscritos reservados.
- Preprocesado en dispositivos con recursos limitados: el fichero F16 de 4,75 MB y el Q8_0 de 1,38 MB permiten ejecutar la segmentación en entornos embebidos o contenedores mínimos donde PyTorch no es viable.
- Validación de sistemas HTR: usar el segmentador como referencia para comparar baselines y regiones detectadas por otros pipelines frente a las 23 líneas y 1 región medidas en la página pública `File:Ms. Heb. e. 39.78b.jpg`.
- Archivística y catalogación: extraer automáticamente el número de líneas y la extensión de las regiones de texto de fragmentos para métricas de descripción de manuscritos.
- Reproducibilidad de experimentos: el `manifest.json` del repositorio registra hashes SHA-256 del upstream, del F16 y del Q8_0, lo que permite auditar la conversión en flujos de publicación de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta medidas de paridad y de cuantización, no métricas de precisión de segmentación frente a un conjunto de test:

| Medida | Resultado |
|---|---|
| Paridad de etapa F32 (4 recortes reales, 18 etapas) | 18/18 PASS por recorte; `cos_min` 0.9999999–1.0000000; 0 discrepancias de argmax de clase |
| Paridad de etapa F16 | 18/18 PASS por recorte; `cos_min` mínimo 0.9995027; 0 discrepancias de argmax |
| Paridad BLLA en página real (3293x4385 px, 2.431.800 píxeles) F32 | `cos_global` 1.0000000, `max_abs` 6.7e-6, 0/2.431.800 discrepancias de argmax, 23/23 líneas base, 1/1 región; distancia de polilínea mediana 2.6 px, media 3.1 px, p95 7.1 px |
| Misma página, F16 | 0/2.431.800 discrepancias de argmax, 23/23 líneas base |
| Misma página, Q8_0 | 64/2.431.800 discrepancias (99,9974 % de acuerdo), 23/23 líneas base, mediana 2.56 px |
| Misma página, Q6_K | 48/2.431.800 discrepancias, 23/23 líneas base |
| Barrido de cuantización (4 recortes, 143.550 píxeles del mapa de calor) | Q8_0: 12 discrepancias; Q6_K: 9; Q5_0: 56; Q5_K: 49; Q4_0: 115; Q4_K: 123; IQ4_NL: 89; override conv-F32/LSTM-Q8_0: 3 |

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; el F16 ocupa 4,75 MB y el Q8_0 1,38 MB en memoria. La página de entrada sí consume memoria: una imagen de 3293x4385 px redimensionada a altura 1800 con los mapas intermedios del grafo conviene procesarla con varios cientos de MB de RAM.
- GPU recomendadas: no se especifican; el modelo se evalúa y se distribuye con foco en CPU (las pruebas de paridad y el barrido de cuantización se ejecutaron en CPU con CrispEmbed).
- Cabe en cualquier GPU de consumo y en CPUs sin aceleración; no es un caso de uso de VRAM intensiva.
- Opciones de despliegue: exclusivamente CrispEmbed, vía su API C (`crispembed_blla_init`, `crispembed_blla_segment`, `crispembed_blla_heatmap`) o el binario de pruebas `build/test-kraken-blla`. No es compatible con llama.cpp, vLLM, TGI, Ollama ni llama-cpp-python. La segmentación no está integrada en el registro CLI de OCR ni en la ruta de auto-descarga, por lo que no existe alias en `model_mgr`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; solo se indica que la conversión y las pruebas se ejecutaron en CPU y que el Q8_0 se reproduce byte a byte con una build Release de CPU.

## Comparativa con modelos similares

| Aspecto | cstr/kraken-genizah-blla-GGUF | isaacmg/kraken-genizah-segmenter | BLLA base model (Kiessling, 2026) |
|---|---|---|---|
| Formato | GGUF (`kraken_blla`) | safetensors (kraken 7) | safetensors / kraken |
| Parametros | 1.260.516 (plegados) | 1.261.540 | No disponible |
| オぶjetivo | Segmentación BLLA de Genizah | Segmentación BLLA de Genizah | Segmentación BLLA base |
| Contexto | No aplica; altura 1800 px | No aplica; altura 1800 px | No aplica |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Tamaño del artefacto | 4.751.200 B (F16) / 1.381.728 B (Q8_0) | 5.054.432 B | No disponible |
| Rendimiento | Paridad con upstream; sin métrica de precisión propia | Referencia; el README upstream usa CER de reconocimiento con MiDRASH, no precisión de segmentación | Base del afinado |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento se limita a 2.000 páginas de la Genizah de El Cairo, por lo que la generalización fuera de ese corpus y de esas escrituras no está verificada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el vectorizador nativo puede producir endpoints de líneas base distintos de los de kraken: la coincidencia de puntos medios a 25 px fue del 69,6 % en la página medida, aunque los recuentos de líneas y regiones coincidieron.
- No se ha portado la búsqueda multi-vista de escala y rotación de `views.py`; la evidencia es de una sola vista.
- El vectorizador de baselines y regiones es la implementación simplificada de CrispEmbed, no la poligonización de `segmentation.py` de kraken.
- Q8_0 es la cuantización recomendada; el autor desaconseja y no publica recetas de 4 bits (en el barrido, Q4_0 llegó a 115 discrepancias de argmax sobre 143.550 píxeles frente a 12 de Q8_0).
- Los datos de entrenamiento (páginas KTIV de la Genizah del NLI) no se redistribuyen; solo los pesos.
- La model card aparece truncada en el apartado de límites, en la frase sobre entrada JPEG; no se dispone del resto del contenido.
- Restricciones de licencia: Apache-2.0 para los pesos; el reconocedor MiDRASH `Gen_01` mencionado en el README upstream es CC BY-NC-SA y no se usa, distribuye ni evalúa aquí.
- Los ficheros no funcionan en llama.cpp ni en los runners GGUF habituales: dependen de CrispEmbed y del valor `kraken_blla` de `general.architecture`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/kraken-genizah-blla-GGUF
- Modelo base upstream: https://huggingface.co/isaacmg/kraken-genizah-segmenter
- Repositorio CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- BLLA base model (Kiessling, 2026), Zenodo: https://doi.org/10.5281/zenodo.22879549
- Página de referencia en Wikimedia Commons: https://commons.wikimedia.org/wiki/File:Ms._Heb._e._39.78b.jpg
- No se han encontrado resultados web adicionales relevantes: las búsquedas sobre "cstr" devuelven entradas sobre centros de rehabilitación, reactores CSTR y la función `CStr` de Visual Basic, ajenas a este modelo.
