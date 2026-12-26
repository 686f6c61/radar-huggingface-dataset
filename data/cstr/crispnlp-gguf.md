# cstr/CrispNLP-GGUF

## Resumen

CrispNLP v3 compact models reúne cinco modelos GGUF experimentales de etiquetado de secuencias (token-classification) desarrollados por CrispStrobe para análisis documental offline mediante el runtime CrispEmbed. No son modelos generativos: cada archivo incorpora una LSTM de caracteres, dos capas bidireccionales de oración, un clasificador POS y cabezas de sintaxis y entidades heredadas de la versión v2. Cubren árabe, griego antiguo, hebreo, persa y latín.

La publicación se centra en procesamiento lingüístico de idiomas con escrituras no latinas o clásicas, donde los modelos generalistas suelen tener menor cobertura. El modelo de árabe, hebreo y persa añade predicción de expansiones clíticas. Los pesos se distribuyen en formato GGUF con cuantización Q8_0 y un peso combinado de 6.268.310 parámetros por variante (según los metadatos del Hub), orientados a ejecución local sin dependencias de red.

Su relevancia radica en la combinación de licencia MIT para los pesos experimentales, métricas verificables por idioma (entre el 85,20% y el 95,18% de F1 en POS sobre los conjuntos de prueba indicados) y una arquitectura autocontenida que delega el análisis en un runtime específico, no en plataformas de inferencia genéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de caracteres + dos capas bidireccionales de oración + clasificador POS + cabezas de sintaxis y entidades v2 |
| Parametros totales | 6.268.310 (metadatos del Hub; por variante GGUF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (por defecto); matriz de caracteres en F16 en el archivo mixto de latín |
| Idiomas soportados | árabe (ar), griego antiguo (grc), hebreo (he), persa (fa), latín (la) |
| Licencia | MIT (pesos experimentales; las ediciones fuente conservan sus propias licencias) |
| Formato de pesos | GGUF + SHA256SUMS |

## Arquitectura y entrenamiento

Cada GGUF contiene una pila de etiquetado de secuencias: una LSTM de caracteres como codificador subléxico, dos capas bidireccionales a nivel de oración y, sobre ellas, un clasificador POS junto con cabezas de sintaxis y entidades procedentes del entrenamiento v2 de CrispStrobe. Para árabe, hebreo y persa se añade predicción de expansiones clíticas. La arquitectura exige el runtime CrispEmbed: los motores de texto generativo convencionales no pueden ejecutar estos grafos.

Los pesos POS se entrenaron desde inicialización aleatoria sobre textos permitidos con etiquetas humanas disponibles y predicciones de Stanza 1.11. La sintaxis y las entidades provienen del entrenamiento v2. No se distribuyen tensores de Stanza ni vectores CoNLL17. El pipeline incluyó normalización, tokenización y proyección de superficie. Los datos de entrenamiento incluyen el Arabic E-Book Corpus de Andreas Hallberg y ediciones de Hindawi Foundation (CC BY 4.0), IAHLT Knesset (CC BY 4.0) y material medieval de dominio público para hebreo, obras CC0 de John H. Boyer y campos MACULA SBLGNT (CC BY 4.0) para griego antiguo, ediciones seleccionadas de Latin Library vía CLTK para latín, y pesOPV más contribuyentes de Tatoeba (CC BY 2.0 FR) para persa.

## Capacidades

- Etiquetado de partes de la oración (POS) por token con protocolo de 16 etiquetas de superficie con puntuación.
- Reconocimiento de entidades y análisis sintáctico mediante cabezas v2.
- Segmentación de documentos con offsets de token, segmentos, cabezas, relaciones y spans de entidad en salida JSON.
- Predicción de expansiones clíticas en árabe, hebreo y persa.
- Protocolo alternativo de comprobación en bruto con 17 etiquetas, que exige el intervalo exacto de bytes UTF-8 y la etiqueta sobre oraciones alineables.
- Sin generación de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Anotación POS en corpus árabe: el modelo `ar_v3_md-q8_0.gguf` obtiene un 85,58% en PADT y produce salida JSON con offsets, útil para pipelines de análisis de prensa o literatura árabe.
- Procesamiento de textos legales o parlamentarios en hebreo: con un 90,62% en IAHLT Knesset, permite etiquetado offline de actas y documentos sin enviar datos a servicios externos.
- Análisis de fuentes clásicas griegas: `grc_v3_md-q8_0.gguf` (85,25% en Perseus) se aplica a ediciones textuales para indexación y búsqueda por categorías gramaticales.
- Filología latina: `la_v3_md-q8_0.gguf` alcanza un 95,72% en ITTB, adecuado para anotar ediciones de Latin Library y construir índices POS.
- Procesamiento de persa en entornos sin conexión: `fa_v3_md-q8_0.gguf` (92,46% en PerDT) sirve para analizar colecciones de frases o documentos periodísticos con cuantización Q8.
- Extracción de entidades en corpus históricos: las cabezas de entidad v2 permiten localizar referencias en textos clásicos, con la advertencia de que la supervisión por idioma varía.
- Preprocesamiento para investigación lingüística: la salida estructurada (token, POS, segmento, cabeza, relación) alimenta bases de anotación o estudios de frecuencia.

## Benchmarks y rendimiento

| Idioma | Archivo | Conjunto de prueba | POS sobre tokens suministrados | F1 de span y POS en bruto |
|---|---|---|---|---:|
| Árabe | ar_v3_md-q8_0.gguf | PADT | 85,58% | 85,55% |
| Griego antiguo | grc_v3_md-q8_0.gguf | Perseus | 85,25% | 85,20% |
| Hebreo | he_v3_md-q8_0.gguf | IAHLT Knesset | 90,62% | 89,74% |
| Persa | fa_v3_md-q8_0.gguf | PerDT | 92,46% | 92,38% |
| Latín | la_v3_md-q8_0.gguf | ITTB | 95,72% | 95,18% |

El archivo mixto adicional de latín conserva las matrices de caracteres en F16 y puntúa un 95,70% en ITTB. Q8_0 es la referencia por defecto. No se aportan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se indica; con 6,2 millones de parámetros y Q8_0, el consumo debería ser inferior a 100 MB, aunque no hay cifra confirmada.
- GPU recomendadas: no disponibles; el runtime es GGML/ggml, por lo que puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no hay datos específicos; por el tamaño, cualquier GPU moderna debería ejecutarlo.
- Despliegue: solo mediante el runtime CrispEmbed. Se compila el objetivo `crisp-ar` con CMake y el submódulo ggml inicializado; el servidor y los bindings requieren la build completa con el módulo NLP opcional.
- Latencia y throughput: no disponibles.
- Verificación: comprobar SHA256SUMS antes de cargar el archivo.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Licencia | Despliegue |
|---|---|---|---|---|
| CrispNLP v3 compact | LSTM + capas bidireccionales + POS y entidades | 6.268.310 (metadatos) | MIT | Runtime CrispEmbed |
| Stanza 1.11 | Pipeline NLP por idiomas | No disponible | No disponible en la información | Python, tensores |
| Herramientas genéricas de GGUF | Modelos generativos | No disponible | Variable | llama.cpp, Ollama, vLLM (no compatibles con este grafo) |

Stanza 1.11 se menciona como fuente de predicciones de entrenamiento; no hay comparativa de rendimiento entre ambos en la model card.

## Limitaciones y advertencias

- Los errores del profesor de entrenamiento se propagan a los pesos: las predicciones de Stanza 1.11 incorporan sus propias imprecisiones.
- La supervisión de entidades varía por idioma e incluye listas semilla pequeñas para griego y latín, por lo que la detección de entidades puede ser irregular.
- Los resultados en prensa, parlamentos o autores clásicos concretos no garantizan precisión en otras épocas o textos religiosos.
- El modelo no ofrece lematización completa ni diacritización.
- No hay corrección automática prevista; la salida debe revisarse antes de uso académico o editorial.
- Las ediciones fuente conservan sus propias licencias; debe preservarse el archivo de créditos en redistribuciones.
- Requiere indicar el idioma correcto y emplear el runtime CrispEmbed; no funciona en motores generativos comunes.
- Los pesos son experimentales (versión v3 compact), con cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/CrispNLP-GGUF
- Repositorio CrispEmbed (rama indicada): https://github.com/CrispStrobe/CrispEmbed/tree/feature/crisp-arabic
- Tarjeta de puntuaciones: scorecard.json (incluido en el repositorio del modelo)
- Créditos y fuentes: credits, credits/ar.sources.json, credits/arabic-training.md, credits/he.expand.jsonl.receipt.json, credits/fa-credits.tsv (incluidos en el repositorio)
- Tatoeba (enlaces de frases): https://tatoeba.org/en/sentences/show/
- Licencia CC BY 2.0 FR: https://creativecommons.org/licenses/by/2.0/fr/
