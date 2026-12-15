# matoaka/PaddleOCR-VL-1.8-fp16-ov

## Resumen

PaddleOCR-VL-1.8-fp16-ov es una conversión a formato OpenVINO del modelo PaddleOCR-VL-1.8 de PaddlePaddle (Baidu), preparada por el usuario Matoaka para OCR en local de documentos de oficina en indonesio. El modelo original combina un codificador visual de estilo NaViT con un decodificador ERNIE-4.5-0.3B, sumando aproximadamente 0,9B de parámetros, y está diseñado para tareas de reconocimiento de texto, tablas, fórmulas, gráficos, sellos y detección de texto en imágenes.

Esta copia concreta exporta los tres grafos (codificador visual, embeddings y decodificador con caché KV como estado de OpenVINO) en precisión fp16 para ejecución en CPU Intel. Es relevante porque permite desplegar un modelo de OCR multimodal en hardware de consumo sin GPU, con un consumo de memoria de pico de 5,3 GiB y una latencia de 27,5 segundos por página A4 en un Intel Core Ultra X9 378H a 4 hilos.

La conversión mantiene fidelidad de salida respecto al modelo original en decodificación greedy: en una página de ley indonesia de 1.245 tokens de prompt produjo exactamente los mismos 421 tokens que el modelo original en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual NaViT (27 capas) + decodificador ERNIE-4.5-0.3B (18 capas) |
| Parametros totales | ~0,9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (OpenVINO); el original admite GGUF |
| Idiomas soportados | indonesio (etiquetado); no se detallan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (vision.xml/bin, llm_embd.xml/bin, llm_stateful.xml/bin) |

## Arquitectura y entrenamiento

El modelo sigue un esquema visión-lenguaje: un codificador visual de estilo NaViT de 27 capas procesa la imagen redimensionada a entre 112.896 y 1.003.520 píxeles, dividida en parches de 14 px que se fusionan 2 × 2. Cada parche fusionado produce un embedding de 1.024 dimensiones que alimenta al decodificador ERNIE-4.5-0.3B de 18 capas.

La conversión a OpenVINO se realizó con el script oficial `ov_paddleocr_vl.py` de openvino_notebooks (commit `c0ec1fc08d01f1537b249e5000fffdf7ae152eef`), ejecutado sin cambios sobre la versión 1.8, que comparte arquitectura con la 1.6. El decodificador mantiene la caché KV como estado interno de OpenVINO y devuelve solo los logits del último token. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento de texto en imágenes mediante el prompt `OCR:`.
- Reconocimiento de tablas mediante `Table Recognition:`.
- Reconocimiento de fórmulas mediante `Formula Recognition:`.
- Reconocimiento de gráficos mediante `Chart Recognition:`.
- Detección de texto (spotting) mediante `Spotting:`.
- Reconocimiento de sellos mediante `Seal Recognition:`.
- Generación de texto conversacional en pipeline image-text-to-text.
- Soporte multilingüe limitado: la model card etiqueta indonesio, sin detallar otros idiomas.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de documentos legales indonesios: el modelo reconoce páginas escaneadas de regulaciones con un CER del 1,52 % en las pruebas del autor, adecuado para indexar normativa en un buscador documental.
- Extracción de tablas de informes administrativos: con el prompt `Table Recognition:` se pueden convertir tablas impresas en texto estructurado para su carga en bases de datos.
- Procesamiento de formularios con sellos oficiales: el prompt `Seal Recognition:` permite detectar y transcribir sellos en documentos escaneados, útil en flujos de verificación documental.
- OCR en equipos sin GPU: al ejecutarse en CPU Intel con OpenVINO y un pico de 5,3 GiB de RAM, es viable en estaciones de trabajo de oficina o portátiles con Core Ultra.
- Reconocimiento de fórmulas en documentación técnica: el prompt `Formula Recognition:` permite extraer expresiones matemáticas de PDFs escaneados para su conversión a LaTeX.
- Digitalización de documentos dañados: las pruebas del autor con fotocopias, fotos de móvil y sellos superpuestos muestran un CER estable (1,48–1,57 %), lo que lo hace apto para archivos históricos o copias de baja calidad.
- Extracción de gráficos de informes: con `Chart Recognition:` se pueden transcribir datos de gráficos impresos en informes financieros o técnicos.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 40 páginas de regulaciones indonesias (10 limpias, 10 con fotocopia simulada, 10 con foto de móvil y 10 con sello), comparando con el GGUF oficial en llama.cpp. Métrica: tasa de error de caracteres (CER, %) con prompt `OCR:` y decodificación greedy.

| Paginas | Esta copia (OpenVINO) | GGUF oficial (llama.cpp) |
|---|---|---|
| Limpias | 1,50 | 1,51 |
| Fotocopia | 1,54 | 1,57 |
| Foto de movil | 1,50 | 1,48 |
| Sello | 1,54 | 1,54 |
| Todas (40) | 1,52 | 1,53 |

Estos resultados son del autor en su propio conjunto de páginas y no constituyen un benchmark general. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Para los benchmarks oficiales del modelo original, se remite a la model card de PaddlePaddle/PaddleOCR-VL-1.8.

## Requisitos de hardware

- VRAM/RAM estimada: pico de RSS de 5,3 GiB en CPU durante la inferencia (medido por el autor).
- GPU recomendadas: no se documentan; la conversión está orientada a CPU Intel con OpenVINO.
- Cabe en hardware de consumo: sí, en CPU (probado en AMD Ryzen 9 5950X e Intel Core Ultra X9 378H).
- Opciones de despliegue: OpenVINO Runtime con la clase `OVPaddleOCRVLForCausalLM` del notebook `ov_paddleocr_vl.py`; el modelo original admite llama.cpp vía GGUF.
- Latencia y throughput: 27,5 s por página A4 en Core Ultra X9 378H a 4 hilos (mediana de 40 páginas), de los cuales 16 s corresponden al codificador visual; decodificación a ~78 tokens/s.
- Precisión de inferencia: mantener fp32 por defecto en CPU; forzar fp16 o bf16 duplicó y triplicó el tiempo respectivamente sin cambiar los tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-fp16-ov (esta copia) | ~0,9B | no disponible | CER 1,52 % en 40 páginas propias | Apache-2.0 | OpenVINO IR, CPU |
| PaddleOCR-VL-1.8 (original) | ~0,9B | no disponible | Referencia de la comparativa (CER 1,53 % en GGUF) | Apache-2.0 | Transformers, GGUF |
| PaddleOCR-VL-1.6 | ~0,9B (misma arquitectura) | no disponible | no disponible | Apache-2.0 | Transformers |

No se dispone de datos de otros modelos OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; en tareas OCR el riesgo se manifiesta como caracteres o palabras inventadas en texto degradado.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; el único idioma etiquetado es indonesio, por lo que el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; el autor pide citar el trabajo original en investigación.
- Caveats para producción: el `generation_config.json` original (con `use_cache: false`) no se incluye; en transformers hay que activar la caché para decodificar. En las pruebas entre dos CPU distintas, 31 de 34 páginas dieron tokens idénticos y 3 divergieron a partir del token 400. La conversión está pensada para CPU; no hay datos de rendimiento en GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matoaka/PaddleOCR-VL-1.8-fp16-ov
- Modelo original: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Script de conversión OpenVINO: https://github.com/openvinotoolkit/openvino_notebooks (ruta `notebooks/paddleocr_vl/ov_paddleocr_vl.py`, commit `c0ec1fc08d01f1537b249e5000fffdf7ae152eef`)
