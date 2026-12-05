# Chulinz/Aan-1.0

## Resumen

Aan-1.0 es un modelo de análisis y extracción de documentos (document parsing) para tailandés e inglés, desarrollado por el usuario Chulinz y publicado en Hugging Face. Se trata de un fine-tuning del modelo NVIDIA Nemotron 3.5 Parse, del que conserva la arquitectura, el prompt, el formato de salida y los pipelines. El modelo resuelve el problema de convertir imágenes de páginas (escaneos, fotografías, formularios) en texto estructurado con orden de lectura, clases de layout por bloque, cajas delimitadoras y tablas en LaTeX.

Con 630,8 millones de parámetros (0,6B), Aan-1.0 se posiciona como una alternativa compacta frente a modelos de OCR tailandés de mayor tamaño como Typhoon OCR V2 2B. En ejecuciones de una sola pasada, iguala a Typhoon OCR V2 2B en MDPBench (texto y TEDS de tablas) y supera a AksonOCR-Lite, OpenThai 2.2 y OpenThai 2.1, según los datos reportados por el autor. En la media de tres tareas de ThaiOCRBench empata con AksonOCR-Lite y lidera al resto.

La relevancia actual del modelo reside en su relación calidad/tamaño: consigue resultados competitivos con la mitad de parámetros que su principal competidor tailandés, lo que facilita su despliegue en hardware más modesto. El modelo está disponible bajo licencia openmdw-1.1 y soporta únicamente tailandés e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tuning de nvidia/Nemotron-3.5-Parse |
| Parámetros totales | 630.800.504 (0,6B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Aan-1.0 es un fine-tuning directo de NVIDIA Nemotron 3.5 Parse, del que hereda la arquitectura image-text-to-text y el pipeline de análisis documental. El modelo procesa una imagen de página completa y genera texto en orden de lectura con anotaciones de layout por bloque, coordenadas de cajas delimitadoras y tablas representadas en LaTeX. No se dispone de información detallada sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset de fine-tuning en la información proporcionada.

El autor reporta que ninguna imagen de MDPBench ni de ThaiOCRBench se utilizó en el entrenamiento, lo que refuerza la validez de los resultados publicados. El conjunto privado de evaluación de 348 páginas incluye documentos propios del autor, escritura manual y formularios, lo que sugiere que el fine-tuning se orientó a cubrir casos reales de digitalización documental en tailandés e inglés. No se especifica si hubo RLHF, DPO u otras técnicas de alineación en el proceso de ajuste.

## Capacidades

- Análisis de documentos (document parsing) de páginas completas en tailandés e inglés.
- Extracción de texto en orden de lectura correcto, con métrica de edición de orden de lectura de 0,133 (la mejor de la comparativa).
- Clasificación de layout por bloque (clases de layout por cada región de la página).
- Generación de cajas delimitadoras (bounding boxes) por bloque.
- Extracción de tablas en formato LaTeX, con TEDS de 0,624 en MDPBench.
- Procesamiento de documentos digitales, fotografías de páginas y escaneos.
- Manejo de escritura manual y formularios (evaluado en el conjunto privado de 348 páginas).
- Soporte de orientación y dewarping mediante pipelines externos (MonkeyOCRv2 dewarp, OpenThai 2.2 orient + dewarp), que mejoran sus resultados.
- Capacidad conversacional (tag conversational) según los metadatos del modelo.
- No se reporta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte escaneos de documentos oficiales en texto estructurado con orden de lectura correcto y tablas en LaTeX, lo que facilita su indexación y búsqueda posterior. Su buen rendimiento en documentos digitales (86,5 en MDPBench) lo hace adecuado para este escenario.
- Procesamiento de formularios cumplimentados: con 91,2 puntos en el conjunto privado de 348 páginas (que incluye formularios rellenados y tarjetas de visita), Aan-1.0 puede extraer campos de formularios escaneados o fotografiados en tailandés e inglés.
- Extracción de tablas de informes financieros: su TEDS de 0,624 en MDPBench, muy superior al de AksonOCR-Lite (0,369) y por encima de Typhoon OCR V2 2B (0,614), lo hace idóneo para convertir tablas de balances y estados de resultados a LaTeX para su posterior tratamiento.
- Digitalización de documentación bilingüe tailandés-inglés: al soportar ambos idiomas y obtener 83,4 en tailandés y 78,3 en inglés en MDPBench, cubre entornos empresariales con documentación mixta.
- Procesamiento de manuscritos y notas: el conjunto privado de evaluación incluye 100 páginas de escritura manual; el modelo puede emplearse para transcribir notas y documentos manuscritos en tailandés e inglés.
- Integración en pipelines de gestión documental: con 0,6B de parámetros y pesos en safetensors, puede desplegarse en infraestructura moderada para procesar lotes de páginas en modo single-pass, con un máximo de 8.744 tokens nuevos por página.
- Reconocimiento de documentos con orientación variable: combinado con pipelines de orientación y dewarping, alcanza 83,7 en MDPBench, útil para fotografías de documentos tomadas con móvil.

## Benchmarks y rendimiento

Resultados reportados por el autor en MDPBench (320 páginas tailandés/inglés), ThaiOCRBench (358 páginas completas) y conjunto privado de 348 páginas. Configuración de decodificación: single pass, temperatura 0,2, top-k 50, repetition penalty 1,05, semilla 0, máximo 8.744 tokens nuevos.

| Benchmark / métrica | Aan-1.0 | AksonOCR-Lite | Typhoon OCR V2 2B | OpenThai 2.2 | OpenThai 2.1 | Nemotron 3.5 Parse |
|---|---|---|---|---|---|---|
| MDPBench overall | 80,8 | 76,9 | 79,5 | 74,8 | 75,4 | 74,2 |
| MDPBench tailandés | 83,4 | 79,6 | 80,9 | 76,5 | 76,9 | 74,5 |
| MDPBench inglés | 78,3 | 74,3 | 78,1 | 73,1 | 74,0 | 73,8 |
| MDPBench digital | 86,5 | 85,8 | 82,2 | 81,7 | 81,2 | 85,4 |
| MDPBench foto | 78,9 | 73,9 | 79,3 | 72,4 | 73,5 | 70,4 |
| MDPBench table TEDS | 0,624 | 0,369 | 0,614 | 0,551 | 0,557 | 0,565 |
| MDPBench reading-order edit (menor es mejor) | 0,133 | 0,198 | 0,154 | 0,162 | 0,165 | 0,202 |
| ThaiOCRBench document parsing | 0,462 | 0,648 | 0,422 | 0,320 | 0,372 | 0,463 |
| ThaiOCRBench full-page OCR | 0,875 | 0,855 | 0,867 | 0,895 | 0,891 | 0,847 |
| ThaiOCRBench table parsing | 0,627 | 0,443 | 0,564 | 0,578 | 0,589 | 0,580 |
| ThaiOCRBench media de 3 tareas | 0,655 | 0,648 | 0,618 | 0,598 | 0,617 | 0,630 |
| Conjunto privado 348 páginas | 91,2 | no disponible | 90,6 | no disponible | no disponible | no disponible |

Con MonkeyOCRv2 dewarp, Aan-1.0 alcanza 82,9 en MDPBench overall y 0,646 en la media de ThaiOCRBench. Con OpenThai 2.2 orient + dewarp, alcanza 83,7 en MDPBench overall y 0,650 en ThaiOCRBench. Las reproducciones del autor quedan dentro de 0,5 puntos de MDPBench y 0,004 puntos de ThaiOCRBench respecto a las cifras publicadas en las model cards de los competidores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 630,8M de parámetros en safetensors (pesos en fp32/bf16), el peso del modelo ronda los 1,3-2,5 GB, por lo que la VRAM necesaria para inferencia es modesta (orientativamente por debajo de 8 GB, aunque no se confirma en la información disponible).
- GPU recomendadas: el autor ejecutó las evaluaciones en una NVIDIA DGX Spark; cualquier GPU CUDA moderna con suficiente VRAM debería ser válida.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,6B, aunque no se especifica el modelo concreto en la información disponible.
- Opciones de despliegue: transformers (librería indicada en los metadatos); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El modelo genera hasta 8.744 tokens nuevos por página en single pass.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MDPBench overall | ThaiOCRBench media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aan-1.0 | 0,6B | no disponible | 80,8 | 0,655 | openmdw-1.1 | Hugging Face |
| Typhoon OCR V2 2B | 2B | no disponible | 79,5 | 0,618 | no disponible | Hugging Face |
| AksonOCR-Lite | no disponible | no disponible | 76,9 | 0,648 | no disponible | Hugging Face |
| OpenThai 2.2 | no disponible | no disponible | 74,8 | 0,598 | no disponible | Hugging Face |
| Nemotron 3.5 Parse | no disponible | no disponible | 74,2 | 0,630 | no disponible | Hugging Face |

Aan-1.0 ofrece el mejor MDPBench overall de la comparativa con solo 0,6B de parámetros, por delante de Typhoon OCR V2 2B pese a tener un tercio de su tamaño. En ThaiOCRBench empata con AksonOCR-Lite en la media de las tres tareas, aunque AksonOCR-Lite le supera en document parsing (0,648 frente a 0,462).

## Limitaciones y advertencias

- Solo soporta tailandés e inglés; no se reporta cobertura de otros idiomas.
- El rendimiento en document parsing de ThaiOCRBench (0,462) es notablemente inferior al de AksonOCR-Lite (0,648), lo que puede ser relevante según el tipo de documento.
- En MDPBench foto, Typhoon OCR V2 2B obtiene mejor puntuación (79,3 frente a 78,9); el modelo no lidera en todos los subconjuntos.
- El conjunto privado de 348 páginas no se ha publicado y no puede reproducirse, lo que limita la verificación independiente de esa cifra.
- Los resultados en MDPBench y ThaiOCRBench son reproducciones del autor; pueden existir diferencias menores por la varianza de la decodificación con muestreo (temperatura 0,2).
- Riesgo de alucinación en la transcripción de texto no disponible o de baja calidad: no se reporta explícitamente, pero es inherente a los modelos generativos de OCR.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia openmdw-1.1: deben revisarse sus términos para uso comercial antes de desplegar el modelo en producción.
- El modelo tiene solo 5 descargas y 0 likes en el momento de la consulta, por lo que su adopción y validación por la comunidad es todavía muy limitada.
- No se confirma soporte de tool calling, agentes ni razonamiento multi-paso, lo que restringe su uso a tareas de parsing documental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chulinz/Aan-1.0
- Modelo base NVIDIA Nemotron 3.5 Parse: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Repositorio de reproducción de benchmarks: https://huggingface.co/Chulinz/Aan-1.0/tree/main/reproduce
- Typhoon OCR (harness y benchmarks): https://github.com/scb-10x/typhoon-ocr
- AksonOCR-Lite: https://huggingface.co/Remtir/AksonOCR-Lite
