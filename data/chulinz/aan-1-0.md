# Chulinz/Aan-1.0

## Resumen

Aan-1.0 (อ่าน, "leer" en tailandés) es un modelo de parseo de documentos para tailandés e inglés, afinado a partir de NVIDIA Nemotron 3.5 Parse por el autor independiente Chulinz. Con 630,8 millones de parámetros, conserva la arquitectura, el prompt, el formato de salida y los pipelines del modelo base, y produce texto en orden de lectura con clases de layout por bloque, cajas delimitadoras (bounding boxes) y tablas en LaTeX.

El modelo resuelve un problema concreto: la digitalización estructurada de documentos tailandeses (formularios, escrituras, tarjetas de visita, texto manuscrito) manteniendo el orden de lectura y la estructura de tablas, algo que los OCR genéricos suelen degradar. Es relevante ahora porque compite en su categoría con modelos de mayor tamaño (Typhoon OCR V2 2B) empatando en MDPBench y en la media de tres tareas de ThaiOCRBench, con un coste de inferencia menor.

La ficha se basa exclusivamente en la model card y los metadatos publicados en Hugging Face. No hay información sobre la composición exacta del dataset de afinado, el número de tokens de entrenamiento ni detalles internos de la arquitectura más allá de la herencia del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (heredada de nvidia/Nemotron-3.5-Parse; requiere `custom_code` y `trust_remote_code`) |
| Parámetros totales | 630.800.504 (0,63 B) |
| Parámetros activos | no disponible (no es MoE según los datos publicados) |
| Longitud de contexto | no disponible; la decodificación usa un máximo de 8.744 tokens nuevos por página |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el repo ocupa 2,5 GB) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Modelo base | nvidia/Nemotron-3.5-Parse (finetune) |
| Descargas / likes | 55 / 0 |
| Fecha de creación / actualización | 2026-12-03 / 2026-12-05 |

## Arquitectura y entrenamiento

Aan-1.0 es un finetune del modelo NVIDIA Nemotron 3.5 Parse, del que hereda la arquitectura multimodal de entrada imagen-texto y salida texto, así como el prompt de sistema, el formato de salida estructurado y los pipelines de preprocesado y postprocesado. El modelo recibe una imagen de página y emite texto en orden de lectura con anotaciones de layout por bloque, coordenadas de bounding boxes y tablas serializadas en LaTeX. Al tratarse de un finetune, no se documentan cambios arquitectónicos respecto al base.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset de afinado, ni si se emplearon técnicas de RLHF o DPO. Sí se documenta el protocolo de evaluación: ninguna imagen de MDPBench ni de ThaiOCRBench se usó en entrenamiento, y la decodificación se realizó en una sola pasada con temperatura 0,2, top-k 50, penalización de repetición 1,05, semilla 0 y un máximo de 8.744 tokens nuevos. El autor publica un directorio `reproduce/` con código, datos y pesos fijados para replicar todos los benchmarks públicos en una única GPU CUDA.

## Capacidades

- Parseo de documentos: extracción de texto en orden de lectura con clases de layout por bloque (títulos, párrafos, tablas, etc.).
- Detección de layout: emisión de bounding boxes por bloque detectado.
- Parseo de tablas: serialización de tablas en LaTeX, con métrica TEDS reportada.
- OCR de página completa en tailandés e inglés, incluyendo texto impreso y manuscrito.
- Procesamiento de formularios y documentos con estructura compleja (el conjunto privado incluye formularios rellenados y tarjetas de visita).
- Manejo de imágenes rotadas: el conjunto privado aplicó rotación a 60 fotos para enderezarlas; el modelo también se evaluó con pipelines externos de orientación y dewarping (MonkeyOCRv2, OpenThai 2.2).
- Entrada multimodal imagen-texto con salida de texto estructurado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte escrituras, certificados y formularios escaneados en texto estructurado con orden de lectura correcto, lo que permite indexarlos en sistemas de gestión documental sin postprocesado manual del orden de bloques.
- Extracción de datos de formularios rellenados: al emitir bounding boxes por bloque, se pueden mapear campos del formulario a valores extraídos y validarlos contra un esquema, útil en procesos de onboarding bancario o seguros.
- Procesamiento de facturas y tablas financieras: la salida de tablas en LaTeX con TEDS de 0,624 en MDPBench permite reconstruir tablas de facturas y albaranes para contabilidad automatizada.
- Digitalización de tarjetas de visita y contactos: el conjunto privado del autor incluye tarjetas de visita; el modelo puede extraer nombre, cargo y datos de contacto de fotos de móvil para poblar una CRM.
- OCR de manuscritos en tailandés e inglés: el conjunto privado incluye 100 páginas manuscritas; el modelo es adecuado para digitalizar notas y apuntes manuscritos en ambos idiomas.
- Ingesta documental en pipelines RAG: al preservar el orden de lectura y separar bloques, la salida se puede trocear por secciones y alimentar un sistema de recuperación aumentada sobre corpus tailandeses.
- Procesamiento en el borde o en hardware modesto: con 0,63 B de parámetros y 2,5 GB de pesos, el modelo puede desplegarse en una sola GPU de consumo para digitalización local sin enviar documentos sensibles a la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación en una sola pasada; Aan-1.0 y Nemotron 3.5 Parse con ajustes base; el resto con los ajustes de su card):

| Benchmark / métrica | Aan-1.0 | AksonOCR-Lite | Typhoon OCR V2 2B | OpenThai 2.2 | OpenThai 2.1 | Nemotron 3.5 Parse |
|---|---|---|---|---|---|---|
| MDPBench overall | **80,8** | 76,9 | 79,5 | 74,8 | 75,4 | 74,2 |
| MDPBench thai | **83,4** | 79,6 | 80,9 | 76,5 | 76,9 | 74,5 |
| MDPBench english | **78,3** | 74,3 | 78,1 | 73,1 | 74,0 | 73,8 |
| MDPBench digital | **86,5** | 85,8 | 82,2 | 81,7 | 81,2 | 85,4 |
| MDPBench photo | 78,9 | 73,9 | **79,3** | 72,4 | 73,5 | 70,4 |
| MDPBench table TEDS | **0,624** | 0,369 | 0,614 | 0,551 | 0,557 | 0,565 |
| MDPBench reading-order edit (menor es mejor) | **0,133** | 0,198 | 0,154 | 0,162 | 0,165 | 0,202 |
| ThaiOCRBench document parsing | 0,462 | **0,648** | 0,422 | 0,320 | 0,372 | 0,463 |
| ThaiOCRBench full-page OCR | 0,875 | 0,855 | 0,867 | **0,895** | 0,891 | 0,847 |
| ThaiOCRBench table parsing | **0,627** | 0,443 | 0,564 | 0,578 | 0,589 | 0,580 |
| ThaiOCRBench media de 3 tareas | **0,655** | 0,648 | 0,618 | 0,598 | 0,617 | 0,630 |

En el conjunto privado de 348 páginas reales (100 impresas en tailandés, 100 impresas en inglés, 100 manuscritas y 48 de otros tipos), Aan-1.0 obtiene 91,2, empatado con Typhoon OCR V2 2B (90,6) y por encima del resto. La métrica es F1 de trigramas de caracteres × 100 con el marcado y los espacios eliminados, más CER % que penaliza el orden de lectura.

Con dewarping de MonkeyOCRv2, Aan-1.0 sube a 82,9 en MDPBench overall y 0,646 en la media de ThaiOCRBench; con orientación y dewarping de OpenThai 2.2, alcanza 83,7 y 0,650. Las reproducciones del autor quedan dentro de 0,5 puntos MDPBench y 0,004 puntos ThaiOCRBench de las cifras de la card.

## Requisitos de hardware

- VRAM estimada: con 630,8 M de parámetros en safetensors (2,5 GB de repo), la inferencia en precisión nativa requiere aproximadamente 2,5-3 GB de VRAM; con cuantización a 8 bits bajaría a unos 1,3-1,5 GB y a 4 bits a unos 0,7-1 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: el autor ejecutó todas las pruebas en una NVIDIA DGX Spark; cualquier GPU CUDA con al menos 4 GB de VRAM debería ser suficiente en precisión nativa, y una RTX 3060, RTX 4060 o superior es adecuada.
- Cabe en GPU de consumo: sí, con holgura, incluidas GPUs de gama media con 8 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere el código personalizado del modelo base); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; la decodificación usa un máximo de 8.744 tokens nuevos por página en una sola pasada, lo que da una idea del coste por documento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MDPBench overall | ThaiOCRBench media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aan-1.0 | 0,63 B | no disponible | 80,8 | 0,655 | openmdw-1.1 | Hugging Face |
| Typhoon OCR V2 2B | 2 B | no disponible | 79,5 | 0,618 | no disponible en la información | Hugging Face / GitHub |
| AksonOCR-Lite | no disponible | no disponible | 76,9 | 0,648 | no disponible en la información | Hugging Face |
| OpenThai 2.2 | no disponible | no disponible | 74,8 | 0,598 | no disponible en la información | no disponible |
| Nemotron 3.5 Parse (base) | no disponible | no disponible | 74,2 | 0,630 | no disponible en la información | Hugging Face |

Aan-1.0 ofrece el mejor MDPBench overall de la comparativa con un tercio de los parámetros de Typhoon OCR V2 2B, y lidera en TEDS de tablas y en orden de lectura. En cambio, AksonOCR-Lite le supera claramente en document parsing de ThaiOCRBench (0,648 frente a 0,462) y OpenThai 2.2 en full-page OCR (0,895 frente a 0,875). El detalle de licencias de los competidores no está en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre tailandés e inglés; no se documenta soporte de otros idiomas, aunque el conjunto privado incluye formularios XFUND en cinco lenguas europeas como parte de las 85 páginas públicas.
- El modelo lee páginas completas, no responde preguntas sobre regiones aisladas; por eso el autor excluyó las dos tareas de QA por región de ThaiOCRBench.
- En document parsing de ThaiOCRBench queda por debajo de AksonOCR-Lite (0,462 frente a 0,648), lo que sugiere debilidad relativa en la estructuración fina de documentos complejos frente a ese competidor.
- En MDPBench photo, Typhoon OCR V2 2B le supera ligeramente (79,3 frente a 78,9), por lo que en fotos de documentos el margen es mínimo.
- Riesgo de alucinación en texto manuscrito o de baja calidad: no se documentan tasas de error específicas ni análisis de alucinación; el conjunto privado incluye 100 páginas manuscritas pero no se publica su desglose de errores.
- Sesgos conocidos: no documentados en la model card.
- Licencia openmdw-1.1: es necesario revisar sus términos antes de uso comercial; la card no aclara restricciones adicionales ni obligaciones de atribución.
- Requiere `trust_remote_code=True` y el código personalizado del modelo base, lo que implica ejecutar código no auditado en el entorno de inferencia.
- El conjunto privado de 348 páginas no se publica y no puede reproducirse; las cifras de ese conjunto no son verificables de forma independiente.
- El modelo tiene 55 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía muy limitada.
- No se documentan versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que puede complicar el despliegue en entornos sin transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chulinz/Aan-1.0
- Directorio de reproducción de benchmarks: https://huggingface.co/Chulinz/Aan-1.0/tree/main/reproduce
- Modelo base NVIDIA Nemotron 3.5 Parse: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- AksonOCR-Lite: https://huggingface.co/Remtir/AksonOCR-Lite
- Repositorio de Typhoon OCR (harness de MDPBench): https://github.com/scb-10x/typhoon-ocr
