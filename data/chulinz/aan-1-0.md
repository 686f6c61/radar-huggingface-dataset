# Chulinz/Aan-1.0

## Resumen

Aan-1.0 es un modelo de 0,6 mil millones de parámetros especializado en el parseo de documentos (OCR estructurado) en tailandés e inglés, desarrollado por el usuario Chulinz como un ajuste fino (fine-tuning) del modelo NVIDIA Nemotron 3.5 Parse. Su nombre proviene del tailandés อ่าน ("leer") y su propósito es convertir imágenes de páginas completas en texto con orden de lectura correcto, clases de layout por bloque, cajas delimitadoras y tablas exportadas a LaTeX, manteniendo la arquitectura, el prompt y el formato de salida del modelo base.

El modelo aborda un problema concreto: la práctica totalidad de los parsers de documentos de alto rendimiento están optimizados para inglés o chino, mientras que el tailandés presenta dificultades específicas (recomposición de vocales, orden de lectura, tablas densas). Aan-1.0 se presenta como una alternativa ligera que compite con modelos tailandeses de mayor tamaño como Typhoon OCR V2 2B o AksonOCR-Lite, y supera al propio Nemotron 3.5 Parse del que deriva en los benchmarks publicados por el autor.

La relevancia actual del modelo reside en su relación rendimiento/tamaño: con 630,8 millones de parámetros y un repositorio de 2,5 GB, ofrece resultados cercanos a modelos del doble de tamaño en el benchmark MDPBench (80,8 frente a 79,5 de Typhoon OCR V2 2B en configuración estándar) y en el conjunto privado de 348 páginas reales (91,2 frente a 90,6). La licencia OpenMDW-1.1 permite uso comercial con condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (derivada de nvidia/Nemotron-3.5-Parse) |
| Parametros totales | 630.800.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (librería transformers, código custom) |

## Arquitectura y entrenamiento

Aan-1.0 conserva la arquitectura del modelo base NVIDIA Nemotron 3.5 Parse, un transformer multimodal de tipo image-text-to-text orientado a la lectura de documentos. No se trata de un modelo de lenguaje general, sino de un parser especializado que recibe una imagen de página y emite una secuencia estructurada con el texto en orden de lectura, etiquetas de clase de layout por bloque, coordenadas de cajas delimitadoras y tablas representadas en LaTeX. El modelo mantiene el mismo prompt, formato de salida y pipelines del modelo base, lo que facilita la sustitución directa en infraestructuras ya montadas para Nemotron 3.5 Parse.

El ajuste fino se realizó sobre el modelo de NVIDIA con datos propios del autor, incluyendo documentos impresos en tailandés e inglés, manuscritos y formularios. Según la model card, no se utilizó ninguna imagen de MDPBench ni de ThaiOCRBench durante el entrenamiento, lo que refuerza la validez de los resultados publicados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se detallan innovaciones técnicas adicionales más allá de la herencia del modelo base.

## Capacidades

- Parseo de documentos de página completa con salida en orden de lectura, incluyendo clasificación de layout por bloque (títulos, párrafos, tablas, encabezados, pies de página).
- Extracción de tablas en formato LaTeX, con métrica TEDS reportada en los benchmarks.
- Generación de cajas delimitadoras (bounding boxes) por bloque de contenido.
- OCR de texto impreso en tailandés e inglés.
- Reconocimiento de escritura manuscrita (evaluado en el conjunto privado de 348 páginas, con 100 páginas de manuscrito).
- Procesamiento de formularios y documentos con estructura tabular.
- Manejo de imágenes rotadas (el conjunto de evaluación incluye 60 fotos rotadas a orientación vertical).
- Capacidad conversacional y de image-text-to-text según los tags del repositorio.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio o vídeo.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte escaneos de formularios y documentos oficiales en texto estructurado con orden de lectura correcto, lo que permite indexar y buscar en repositorios históricos sin transcripción manual.
- Extracción de tablas financieras en LaTeX: gracias a su salida de tablas en LaTeX y a la métrica TEDS reportada, puede integrarse en pipelines de contabilidad o auditoría que necesiten tablas editables a partir de PDFs escaneados.
- Procesamiento de manuscritos y notas: el conjunto privado de evaluación incluye 100 páginas manuscritas, por lo que el modelo está diseñado para digitalizar notas y formularios rellenados a mano, un caso habitual en entornos sanitarios y logísticos.
- Automatización de la entrada de datos en back office: al emitir layout por bloques y cajas delimitadoras, permite mapear campos de formularios a bases de datos sin intervención humana en la mayoría de los casos.
- Digitalización bilingüe tailandés-inglés: adecuado para empresas con documentación mixta en ambos idiomas, como bancos o aseguradoras con clientes internacionales.
- Preprocesado para sistemas RAG: el texto en orden de lectura y las tablas en LaTeX sirven como entrada limpia para pipelines de recuperación aumentada, evitando los errores de orden que introducen los OCR convencionales.
- Procesamiento en hardware modesto: con 630,8 millones de parámetros y pesos de 2,5 GB, puede desplegarse en una sola GPU de consumo para tareas de digitalización por lotes.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan Aan-1.0 con seis motores de parseo. La configuración de decodificación de Aan-1.0 y Nemotron 3.5 Parse usa temperatura 0,2, top-k 50, penalización de repetición 1,05, semilla 0 y máximo de 8.744 tokens nuevos. El resto de motores usa la configuración de su model card.

| Benchmark / metrica | Aan-1.0 | AksonOCR-Lite | Typhoon OCR V2 2B | OpenThai 2.2 | OpenThai 2.1 | Nemotron 3.5 Parse | PaddleOCR-VL-1.8 |
|---|---|---|---|---|---|---|---|
| MDPBench overall | 80,8 | 76,9 | 79,5 | 74,8 | 75,4 | 74,2 | 84,4 |
| MDPBench Thai | 83,4 | 79,6 | 80,9 | 76,5 | 76,9 | 74,5 | 84,7 |
| MDPBench table TEDS | 0,624 | no disponible | no disponible | no disponible | no disponible | no disponible | 0,897 |
| ThaiOCRBench (media 3 tareas) | 0,655 | 0,648 | 0,618 | 0,598 | 0,617 | 0,630 | no disponible en la tabla |
| Conjunto privado 348 paginas | 91,2 | no disponible | 90,6 | no disponible | no disponible | no disponible | no disponible |

Rendimiento con preprocesado adicional (reruns frescos frente a la card):

| Configuracion | Aan-1.0 | AksonOCR-Lite | Typhoon OCR V2 2B | OpenThai 2.2 | OpenThai 2.1 | Nemotron 3.5 Parse |
|---|---|---|---|---|---|---|
| Plano (MDPBench / ThaiOCRBench) | 81,1 / 0,652 | 76,8 / 0,648 | 79,0 / 0,615 | 75,0 / 0,602 | 75,4 / 0,616 | 74,6 / 0,629 |
| MonkeyOCRv2 dewarp | 83,4 / 0,647 | 81,9 / 0,647 | 79,1 / 0,613 | 77,5 / 0,603 | 78,1 / 0,613 | 80,0 / 0,627 |
| OpenThai 2.2 orient + dewarp | 83,6 / 0,646 | no disponible | no disponible | 80,1 / 0,601 | no disponible | no disponible |

El autor indica que PaddleOCR-VL-1.8 lidera MDPBench en ejecución de una sola pasada (84,4 frente a 80,8), pero Aan-1.0 empata con Typhoon OCR V2 2B en MDPBench (texto y TEDS de tablas) y lidera a AksonOCR-Lite, OpenThai 2.2 y OpenThai 2.1. En la media de tres tareas de ThaiOCRBench, Aan-1.0 empata con AksonOCR-Lite y supera a Typhoon OCR V2 2B, OpenThai 2.2, OpenThai 2.1 y PaddleOCR-VL-1.8 (este último no aparece con puntuación en la tabla de esa métrica). No se han publicado resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con la naturaleza especializada del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB en fp16 para los 630,8 millones de parámetros, más el espacio del codificador visual y los buffers de activación; el repositorio completo ocupa 2,5 GB.
- GPU recomendadas: el autor ejecutó todas las evaluaciones en una NVIDIA DGX Spark (GPU GB10). Para producción en lote, una RTX 4090 o una A100 son suficientes; el modelo cabe holgadamente en cualquier GPU de consumo con 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: transformers (librería declarada, con código custom), vLLM (usado por el autor para PaddleOCR-VL-1.8 en el mismo entorno, lo que sugiere compatibilidad del stack), y en general cualquier runtime compatible con safetensors y transformers. No se documenta soporte explícito de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona que el conjunto de reproducción se ejecuta en una sola GPU CUDA y que los reruns del resto de motores quedan a menos de 0,5 puntos MDPBench de la card, pero no publica latencias absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MDPBench overall | ThaiOCRBench (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aan-1.0 | 630,8 M | no disponible | 80,8 | 0,655 | openmdw-1.1 | Hugging Face |
| Typhoon OCR V2 2B | 2 B | no disponible | 79,5 | 0,618 | no disponible | Hugging Face / GitHub |
| AksonOCR-Lite | no disponible | no disponible | 76,9 | 0,648 | no disponible | Hugging Face |
| OpenThai 2.2 | no disponible | no disponible | 74,8 | 0,598 | no disponible | no disponible |
| Nemotron 3.5 Parse (base) | no disponible | no disponible | 74,2 | 0,630 | no disponible | Hugging Face |
| PaddleOCR-VL-1.8 | 0,9 B (VLM) + layout | no disponible | 84,4 | no disponible | no disponible | GitHub / pipeline oficial |

Aan-1.0 destaca por ofrecer un rendimiento en MDPBench superior a Typhoon OCR V2 2B con menos de un tercio de sus parámetros, y por empatar con AksonOCR-Lite en ThaiOCRBench. PaddleOCR-VL-1.8 sigue siendo el líder en MDPBench en una sola pasada, aunque requiere un pipeline de dos etapas (layout en CPU y VLM en GPU) y no aparece con puntuación en ThaiOCRBench en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre documentos del autor y páginas públicas, puede presentar sesgos hacia formatos y tipografías concretas.
- Riesgo de alucinación: como todo modelo generativo aplicado a OCR, puede producir texto plausible pero ausente en la imagen, especialmente en regiones de baja calidad o manuscritos difíciles. El autor no reporta tasas de alucinación específicas.
- Limitaciones de idioma: solo tailandés e inglés; no se ha evaluado en otros idiomas, aunque el conjunto privado incluye formularios XFUND en cinco lenguas europeas como parte de las 85 páginas públicas.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada; el límite de 8.744 tokens nuevos en decodificación sugiere un techo práctico para páginas muy densas.
- Restricciones de licencia: OpenMDW-1.1 permite uso comercial con condiciones; conviene revisar los términos exactos antes de integrarlo en productos.
- Caveat de producción: el modelo se distribuye con código custom en transformers, lo que puede requerir versiones específicas de la librería y complicar el despliegue en entornos con dependencias fijadas.
- El conjunto privado de 348 páginas no se publica y no puede reproducirse, por lo que esa métrica no es verificable de forma independiente.
- El modelo está pensado para lectura de páginas completas, no para responder preguntas sobre regiones aisladas (el autor excluye las tareas de QA por región de ThaiOCRBench por este motivo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chulinz/Aan-1.0
- Modelo base NVIDIA Nemotron 3.5 Parse: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Repositorio de reproducción de benchmarks: https://huggingface.co/Chulinz/Aan-1.0/tree/main/reproduce
- Harness de Typhoon OCR (MDPBench): https://github.com/scb-10x/typhoon-ocr
- Modelo AksonOCR-Lite: https://huggingface.co/Remtir/AksonOCR-Lite
