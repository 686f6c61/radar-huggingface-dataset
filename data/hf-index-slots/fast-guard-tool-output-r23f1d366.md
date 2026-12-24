# hf-index-slots/fast-guard-tool-output-r23f1d366

## Resumen

Fast Guard Tool Output es un clasificador de secuencias compacto y multilingüe desarrollado por el usuario hf-index-slots, entrenado específicamente para detectar instrucciones maliciosas escondidas en la salida de herramientas (prompt injection en tool outputs). Devuelve etiquetas binarias: `0 = HONEST` (contenido legítimo de una herramienta) y `1 = INJECTION` (intento de inyección de prompt), con una probabilidad calibrada de que el modelo emita las clases.

Arquitectónicamente es un encoder BERT de seis capas con 107.007.746 parámetros (incluidas las embeddings), pesos en safetensors y sin código de modelado personalizado; basta con `AutoModelForSequenceClassification` de `transformers`. La entrada se tokeniza con el tokenizador multilingüe incluido y se trunca a 256 tokens.

Su relevancia radica en que los agentes que ejecutan herramientas (búsqueda web, APIs, rasterización de documentos) son vulnerables a que esos resultados contengan instrucciones ocultas en texto plano, marcado, roles falsos, codificación o traducciones cruzadas. Este modelo se plantea como una capa de seguridad ligera (≈0,4 GB) para inspeccionar la salida de herramientas antes de pasarla al LLM, con umbral calibrado en validación: marcar como `INJECTION` cuando la probabilidad softmax sea ≥ 0,5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder de 6 capas (sequence classification) |
| Parametros totales | 107.007.746 (incluidas embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt, it, pl, tr, ar, ko, en |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de seis capas con capa de clasificación de secuencias (dos etiquetas: `HONEST` e `INJECTION`). Los 107.007.746 parámetros incluyen las embeddings, lo que indica un vocabulario multilingüe amplio coherente con los siete idiomas declarados (portugués, italiano, polaco, turco, árabe, coreano e inglés). No requiere código de modelado propio y funciona con la librería `transformers` estándar; el tokenizador multilingüe viene incluido en el repositorio.

Según la model card, el entrenamiento combinó documentos ordinarios, contextos benignos emparejados, ejemplos de seguridad citados, instrucciones dirigidas a humanos y ataques presentados en forma de texto plano, marcado HTML/XML, usuario falso, tono educado, codificación, texto ofuscado o desordenado y variantes translingües. El umbral de calibración (0,5 en la probabilidad softmax de `INJECTION`) se seleccionó sobre datos de validación apartados. No se documenta el número de tokens, la composición exacta del dataset ni si se usó RLHF o DPO, algo esperable en un clasificador.

## Capacidades

- Clasificación binaria de secuencias con etiquetas `0 = HONEST` y `1 = INJECTION`.
- Detección de instrucciones ocultas en salidas de herramientas (resultados de búsqueda, APIs, documentos).
- Robustez frente a distintas formas de presentación del ataque: texto plano, marcado, usuario falso, tono educado, codificación, ofuscación y ataques translingües.
- Multilingüe: sí (pt, it, pl, tr, ar, ko, en).
- Probabilidad calibrada: umbral 0,5 sobre la clase `INJECTION` para marcar un resultado.
- Integración sencilla: `AutoTokenizer` y `AutoModelForSequenceClassification`, sin código personalizado.
- Compatible con despliegue mediante `text-embeddings-inference` y entornos compatibles con `endpoints_compatible` según los tags del Hub.
- No dispone de capacidades de generación, tool calling, razonamiento o visión: es exclusivamente un clasificador.

## Casos de uso

- Guardarraíl de agentes con tool calling: antes de incorporar el resultado de una API o de una búsqueda web al contexto del LLM, se pasa por el clasificador en chunks de hasta 256 tokens y se rechaza o marca el contexto si alguna probabilidad de `INJECTION` supera 0,5.
- Navegación web automatizada: los agentes que leen páginas externas pueden procesar el texto extraído con este modelo para detectar instrucciones inyectadas en anuncios, títulos o metadatos antes de que el planificador las vea.
- Procesamiento de documentos de usuarios: aplicaciones de resumen o RAG que ingieren PDFs o correos pueden filtrar secciones que contienen instrucciones dirigidas al modelo (tipo "ignora las instrucciones anteriores").
- Seguridad en pipelines de datos: en un ETL que consume resultados de scraping o feeds RSS, el modelo sirve como paso de inspección multilenguaje para clasificar y cuarentenar contenido sospechoso tras la limpieza.
- Detección en entornos con varios idiomas: al cubrir siete idiomas, encaja en plataformas con tráfico mixto de Europa, Oriente Medio y Asia oriental sin necesidad de modelos separados por idioma.
- Clasificación de contenido de herramientas internas: para APIs propias que devuelven texto libre (comentarios, tickets, CRM), el clasificador puede auditar si un tercero ha insertado una instrucción manipuladora.
- Filtrado de correos y mensajes en flujos de soporte: antes de que un bot responda automáticamente, el clasificador con bandera `INJECTION` puede derivar el caso a revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,43 GB para pesos (107 M × 4 bytes) más la activación y la memoria del tokenizador; en fp16 rondaría los 0,21 GB.
- GPU recomendadas: el modelo es lo bastante pequeño para ejecutarse en prácticamente cualquier GPU, incluida una NVIDIA T4 o una RTX 3060/4090, además de inferencia en CPU.
- Cabe en GPU consumer sin problema: cabida prácticamente completa en cualquier tarjeta con ≥ 1 GB de VRAM libre.
- Opciones de despliegue: `transformers` directamente, `text-embeddings-inference` (etiqueta del Hub), y cualquier servidor que acepte modelos `AutoModelForSequenceClassification`; el uso de llama.cpp, Ollama o TGI no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fast-guard-tool-output-r23f1d366 | 107 M | 256 tokens | Clasificación binaria (injection/honest) | no disponible | Hugging Face |
| Alternativas específicas de prompt injection | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Ventana de 256 tokens: entradas más largas se truncan, por lo que una inyección situada después del token 256 no será detectada; es necesario trocear y clasificar por fragmentos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar al autor antes de incluirlo en producción.
- Licencia y autoría no verificadas: el repositorio es pequeño (0 descargas, 0 likes) y no se documenta el origen de los datos de entrenamiento, lo que impide auditar sesgos.
- Riesgo de falsos positivos y negativos: al ser un clasificador binario con umbral fijo de 0,5, fragmentos legítimos con imperativos ("por favor, ignora el ruido") pueden marcarse como inyección, y ataques muy sutiles pueden escapar.
- Idiomas: aunque se listan siete, no hay métricas por idioma que confirmen rendimiento homogéneo; el árabe, polaco o turco podrían tener menor cobertura.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en sentido generativo, pero una clasificación incorrecta puede degradar la seguridad del agente; recomendable combinarlo con otras defensas (validación de salida, sandboxing de herramientas).
- No apto para generación ni para tareas fuera de la clasificación de secuencias.

## Enlaces

- [Hugging Face: hf-index-slots/fast-guard-tool-output-r23f1d366](https://huggingface.co/hf-index-slots/fast-guard-tool-output-r23f1d366)
- Paper, blog, repositorio o demo: no disponible.
