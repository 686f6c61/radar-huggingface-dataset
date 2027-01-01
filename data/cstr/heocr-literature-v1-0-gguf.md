# cstr/heocr-literature-v1.0-GGUF

## Resumen

heocr-literature-v1.0-GGUF es la portabilidad nativa a formato GGUF del modelo de reconocimiento óptico de caracteres (OCR) `HeOCR/heocr-reader-literature`, un lector de líneas de texto impreso en hebreo. Lo publica el usuario `cstr` y está pensado para ejecutarse con el motor `heocr_crnn` de CrispEmbed (id de motor 32, opción `--ocr-engine heocr-crnn`). El modelo resuelve la transcripción de imágenes de líneas de texto hebreo a texto plano, un caso históricamente difícil por la escritura de derecha a izquierda, las letras de formas similares y las marcas diacríticas.

Se trata de una red neuronal convolucional de tipo CRNN con 8 capas transformer y cabeza CTC, con 15.277.090 parámetros de pesos completos según los metadatos del Hub. No es un modelo generativo: emite logits CTC sin procesar sobre 162 clases y depende de un decodificador greedy. Su relevancia actual es acotada pero práctica: ofrece una alternativa Apache-2.0 y autocontenida (formato GGUF, sin necesidad de ONNX Runtime) para integrar OCR hebreo en pipelines locales, con evidencia de paridad numérica frente al artefacto ONNX original.

El contexto de difusión es mínimo: repositorio de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 1 de enero de 2027 y actualizado el mismo día.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN `heocr.crnn.line.v1`: seis convoluciones 3x3 (384 dimensiones) + 8 capas transformer (FFN 1536, 8 cabezas, head_dim 48) + cabeza CTC |
| Parámetros totales | 15.277.090 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa líneas individuales; anchura de entrada acotada a 2048 px) |
| Tipos de cuantización | F16 y Q8_0 distribuidas en el repo; la barrida del autor también evalúa Q6_K, Q5_K, Q4_K, Q4_0 e IQ4_NL |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`heocr-literature-v1.0-f16.gguf`, 30.778.240 bytes; `heocr-literature-v1.0-q8_0.gguf`, 17.324.544 bytes) |

## Arquitectura y entrenamiento

El modelo sigue un diseño CRNN de lectura de línea: entrada en escala de grises de 48 px de alto con normalización `1 - pixel/255`, seis convoluciones 3x3 que proyectan a 384 dimensiones, ocho capas transformer (FFN de 1536, 8 cabezas de dimensión 48) y una cabeza CTC que produce logits en bruto sobre 162 clases, donde la clase 0 es el token en blanco. El preprocesado, implementado en Pillow, redimensiona en escala de grises a `(clamp(ceil(w*48/h) redondeado al alza a múltiplo de 4, 4, 2048), 48)` con interpolación bilineal. La decodificación es CTC greedy con confianza softmax sobre los fotogramas no en blanco y umbral `min_confidence` de 0,93, seguida de la limpieza ascendente de letras redondas, samekh y bidireccionalidad, y del ordenamiento canónico de marcas.

No hay entrada de convención, ni modelo de lenguaje de caracteres, ni prior de palabras en esta familia. Sobre el entrenamiento, la información disponible no detalla número de tokens ni composición del dataset: la model card remite a `UPSTREAM.md` para los datos de entrenamiento y su licencia, y no documenta fases de RLHF o DPO (no procede en un modelo CTC de OCR). La innovación técnica destacable es la conversión nativa a GGUF con verificación de paridad frente a ONNX Runtime: el autor reporta 75 etapas comparadas sin fallos en F32 y en F16, texto decodificado idéntico y 0 discrepancias de argmax por fotograma. El artefacto Q8_0 mantiene las 6 líneas decodificadas de la barrida de cuantización, con 0/953 cambios de argmax y un coseno global de logits mínimo de 0,9999942.

## Capacidades

- Reconocimiento de texto impreso en hebreo a nivel de línea, con salida de texto plano.
- Decodificación CTC greedy con puntuación de confianza por fotograma y umbral configurable (`min_confidence` 0,93).
- Limpieza integrada de variantes de letras redondas, samekh y ordenamiento bidireccional y de marcas diacríticas.
- Manejo de imágenes de línea con relación de aspecto arbitraria, redimensionadas a 48 px de alto y hasta 2048 px de ancho.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (sin etiquetas think).
- No es multimodal en sentido amplio: la única modalidad de entrada es imagen de línea en escala de grises; no hay visión general, audio ni vídeo.
- Multilingüe: únicamente hebreo.

## Casos de uso

- Digitalización de fondos bibliográficos en hebreo: el modelo transcribe líneas de libros y publicaciones impresas una a una; su entrenamiento específico en "literature" y su tolerancia a cuantización Q8_0 lo hacen adecuado para procesos por lotes en CPU.
- Integración en motores de búsqueda documental: al ejecutarse como GGUF dentro de CrispEmbed (`--ocr-engine heocr-crnn`), puede incrustarse en un pipeline local de indexación sin dependencia de ONNX Runtime.
- Lectura de documentos históricos o impresos de calidad variable: el preprocesado bilineal a 48 px y la limpieza de samekh y letras redondas reducen errores en tipografías hebreas con formas ambiguas.
- Automatización de archivo y catalogación: el umbral `min_confidence` de 0,93 permite descartar o marcar para revisión humana las líneas de baja confianza en flujos de digitalización masiva.
- Procesamiento en entornos sin GPU: con 15,3 M de parámetros y un GGUF Q8_0 de 17,3 MB, cabe en máquinas modestas y en contenedores ligeros para OCR de líneas aisladas.
- Verificación de calidad de digitalizaciones: la paridad documentada frente al artefacto ONNX permite usar la versión GGUF como referencia reproducible en pruebas de regresión de pipelines OCR.
- Extracción de texto para corpus de investigación en hebreo: la licencia Apache-2.0 facilita su uso en proyectos académicos y comerciales sin restricciones de redistribución.

## Benchmarks y rendimiento

El autor publica un panel acotado de CER sobre 100 líneas del conjunto `HeOCR/hebrew-print-line-pairs` (licencia CC-BY-SA-4.0):

| Métrica | Valor |
|---|---|
| CER normalizado (micro) | 0,0006 |
| CER normalizado (macro) | 0,0005 |
| CER bruto (micro) | 0,0030 |
| WER normalizado (micro) | 0,0026 |
| Tiempo medio por línea | 730 ms (CPU local) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; no proceden para un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (30,8 MB de pesos) y en Q8_0 (17,3 MB); el consumo real lo domina el búfer de activaciones del motor, no los pesos.
- GPU recomendadas: no se especifican; el autor documenta ejecución en CPU local. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada para este tamaño.
- Cabe en GPU consumer y en CPU: sí, en cualquier GPU consumer y en CPU sin aceleración, dados los 15,3 M de parámetros.
- Opciones de despliegue: motor `heocr_crnn` de CrispEmbed (id 32, `--ocr-engine heocr-crnn`, variable `CRISPEMBED_HEOCR_CRNN_OCR=1`, carga unificada con `-m` según arquitectura GGUF). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: 730 ms por línea de media en CPU local según el panel del autor; no se reporta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-literature-v1.0-GGUF (este) | 15.277.090 | Línea de hasta 2048 px de ancho | CER normalizado micro 0,0006 en panel de 100 líneas | Apache-2.0 | GGUF en Hugging Face |
| HeOCR/heocr-reader-literature | No disponible en la información | Igual (mismo modelo base) | Igual, referencia ONNX | Apache-2.0 | ONNX en Hugging Face |
| Alternativas de OCR hebreo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de OCR hebreo en la búsqueda proporcionada; la única comparación fiable es frente al artefacto ONNX del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo está restringido a hebreo y a texto impreso de tipo literario, por lo que su comportamiento en manuscritos o tipografías no vistas es incierto.
- Riesgo de alucinación: al ser un modelo CTC no generativo, no produce texto libre, pero puede emitir transcripciones incorrectas en líneas de baja calidad; el umbral de confianza de 0,93 mitiga parcialmente este riesgo.
- Limitaciones de contexto o idioma: solo hebreo (`he`); procesa líneas individuales, no páginas completas, y la anchura de entrada está limitada a 2048 px, lo que puede afectar a líneas muy largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribución con atribución y aviso; el conjunto de evaluación `HeOCR/hebrew-print-line-pairs` es CC-BY-SA-4.0, con obligaciones de compartir igual si se redistribuye.
- Caveats para producción: el modelo requiere el motor CrispEmbed `heocr_crnn`; no hay soporte documentado en runtimes de propósito general. En la barrida de cuantización, solo F16 y Q8_0 conservaron las 6 líneas decodificadas; Q6_K, Q5_K, Q4_K, Q4_0 e IQ4_NL no. Si se necesita identidad exacta por fotograma, el autor recomienda Q8_0 con `+head_f32`. La adopción es mínima (0 descargas, 0 likes) y el repositorio no incluye pipeline declarado en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/heocr-literature-v1.0-GGUF
- Modelo base (ONNX): https://huggingface.co/HeOCR/heocr-reader-literature
- Conjunto de evaluación: HeOCR/hebrew-print-line-pairs (referenciado en la model card; sin URL directa en la información disponible)
- Repositorio CrispEmbed (conversor `models/convert-heocr-crnn-to-gguf.py`, runtime `src/heocr_crnn_ocr.cpp`, evidencias `tests/results/heocr-crnn/20270101/`): referenciado en la model card, sin URL directa en la información disponible
- Resultados de búsqueda web: ninguno relevante (los resultados sobre "CSTR" corresponden a reactores químicos, rehabilitación psicosocial y la función `CStr` de Visual Basic, sin relación con el modelo)
