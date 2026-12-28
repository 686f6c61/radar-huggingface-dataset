# ggufvault/bge-m3-GGUF

## Resumen
`ggufvault/bge-m3-GGUF` es una reedición cuantizada en formato GGUF del modelo de embeddings `BAAI/bge-m3`, publicada por el usuario `ggufvault`. Se trata de un modelo de extracción de características (no generativo) de arquitectura `XLMRobertaModel`, orientado a la producción de embeddings densos, dispersos y multi-vector para búsqueda semántica y sistemas RAG. Sus pesos completos suman 566.703.104 parámetros, y la ventana máxima de contexto declarada en la model card es de 8.194 tokens.

El repositorio pone a disposición cinco niveles de cuantización estática (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con `llama.cpp`, con tamaños de fichero entre 0,50 GB y 0,92 GB. Esto permite ejecutar el modelo en CPU, Apple Silicon o GPU de gama media sin salir del ecosistema llama.cpp, Ollama, LM Studio o Jan, y consumir los embeddings desde `llama-server` con `--embeddings` y pooling medio.

Su relevancia inmediata radica en que la familia bge-m3 es una de las referencias más extendidas para recuperación multilingüe de largo alcance en RAG; esta reedición en GGUF ofrece un camino de despliegue local con licencia MIT y sin dependencia de PyTorch, manteniendo la API de vectores esperada por los pipelines de búsqueda. La model card no detalla la composición del corpus original ni resultados de evaluación de las cuantizaciones, por lo que la ficha marca esos puntos como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaModel (familia xlm-roberta) |
| Parametros totales | 566.703.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.194 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF estático) |
| Idiomas soportados | no disponible en la model card (el modelo base bge-m3 es multilingüe) |
| Licencia | MIT |
| Formato de pesos | GGUF (generados con llama.cpp); el modelo base se distribuye además en safetensors/ONNX |
| Pipeline | feature-extraction |
| Kiwiji nombre de la arquitectura en el Hub | XLMRobertaModel |
| Descargas | 4.405 |
| Likes | 0 |
| Tamaño del repo | 3,1 GB |
| Creado | 2026-12-14 |
| Actualizado | 2026-12-28 |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura `XLMRobertaModel` del backbone XLM-RoBERTa, un encoder transformer de 24 capas y 1.024 de dimensión oculta (según la configuración estándar de XLM-R; no se detalla en la model card de esta reedición). Actúa como encoder de frases: recibe texto y produce un vector de representación agregado mediante pooling medio, tal como se indica en el comando de ejemplo (`--pooling mean`). No es un modelo generativo ni está destinado a completar texto.

No se dispone de información del entrenamiento original en los datos aportados: la model card de la reedición no describe el número de tokens, la composición del corpus, ni si el modelo base empleó estrategias de entrenamiento contrastivo o supervisión multi-objetivo. Igualmente, no se documenta en esta ficha la utilización de técnicas de decodificación especulativa o atención lineal. La innovación práctica del repositorio es el proceso de cuantización GGUF mediante `llama.cpp` y la exposición de una matriz de compromisos calidad/memoria: el fichero Q4_K_M ocupa 0,50 GB y se recomienda como opción equilibrada, mientras que F16 (0,92 GB) actúa como referencia de precisión.

## Capacidades
- Generación de embeddings densos a partir de texto (pipeline `feature-extraction`).
- Similitud semántica entre frases y documentos (`sentence-similarity`).
- Búsqueda semántica y recuperación de información para sistemas RAG.
- Soporte de pooling configurable vía `llama-server` (ej.: `--pooling mean`).
- Compatible con las interfaces de `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI.
- Etiquetas del Hub que declaran capacidades adicionales del modelo base: embeddings dispersos y multi-vector en `BAAI/bge-m3` (la model card de esta reedición no detalla la preservación de estas capacidades tras la cuantización).
- No es un modelo de chat ni soporta generación de texto, tool calling ni agentes multi-paso.
- Capacidad multilingüe plausible por herencia del backbone XLM-R, pero no verificada en esta model card.

## Casos de uso
- Recuperación aumentada (RAG) local autocontenida: usar `llama-server --embeddings --pooling mean` con el fichero Q4_K_M (0,50 GB) para vectorizar fragmentos de documentación interna y servirlos a un recuperador; el reducido tamaño permite desplegar en una máquina sin GPU dedicada.
- Búsqueda semántica en corpus personales o de PYME: indexar artículos, correos o manuales usando el cuantizado Q8_0 (0,63 GB) para mantener alta fidelidad en similitud del coseno, con un requisito de VRAM inferior a 1,5 GB.
- Clasificación y deduplicación de contenidos: calcular embeddings y agrupar por similitud para detectar casi-duplicados o clústeres temáticos; la ventana de 8.194 tokens permite procesar documentos largos sin dividirlos en exceso.
- Filtrado previo a la inferencia en pipelines de LLM: situar este encoder como primera etapa que selecciona los 20-50 fragmentos más relevantes y pasa solo esos al modelo generador, reduciendo coste y latencia.
- Búsqueda en catálogos multilingües: explotar el backbone XLM-R para recuperar productos o documentación entre idiomas, sirviendo los embeddings con `llama.cpp` en un contenedor pequeño.
- Sistemas de recomendación de documentos o noticias: usar los vectores densos para construir el índice de similitud y actualizarlo incrementalmente a medida que entran nuevos elementos.
- Extracción de representaciones como entrada a un clasificador supervisado (regresión logística o red pequeña) en pipelines de moderación o etiquetado automático, evitando entrenar un encoder desde cero.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible para esta reedición. La model card etiqueta el repositorio con `eval-results` y `bge-m3` publica tradicionalmente métricas en MTEB y MIRACL, pero en los datos proporcionados no hay cifras concretas que se puedan citar. Tampoco se documentan tasas de throughput ni latencias por cuantización.

## Requisitos de hardware
- VRAM estimada por cuantización (según la model card):
  - F16: fichero 0,92 GB, mínimo ~1,5 GB de RAM/VRAM.
  - Q8_0: 0,63 GB, mínimo ~1,2 GB.
  - Q6_K: 0,56 GB, mínimo ~1,2 GB.
  - Q5_K_M: 0,53 GB, mínimo ~1,1 GB.
  - Q4_K_M: 0,50 GB, mínimo ~1,1 GB.
- Todos los ficheros caben en GPU de consumo; incluso un portátil con GPU integrada o Apple Silicon de gama base puede servir Q4_K_M con holgura. No se especifican GPU concretas recomendadas.
- Regla indicada en la model card: seleccionar la cuantizacion más alta cuyo tamaño de fichero más 1-2 GB de headroom para KV-cache quepa en VRAM (o en VRAM + RAM en modo offload híbrido).
- Opciones de despliegue compatibles: `llama-server` con `--embeddings`, Ollama (`ollama run hf.co/ggufvault/bge-m3-GGUF:Q4_K_M`), LM Studio, Jan, Open WebUI y el resto de clientes de llama.cpp. También se admite descarga directa con `hf download ggufvault/bge-m3-GGUF`.
- Latencia y throughput: no disponibles (la model card no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ggufvault/bge-m3-GGUF` (este) | 566.703.104 | 8.194 | MIT | Hugging Face (GGUF) | Cuantizaciones F16–Q4_K_M para llama.cpp/Ollama |
| `BAAI/bge-m3` (base) | ~568 M | 8.192 | MIT | Hugging Face (safetensors, ONNX) | Modelo de referencia; sin cuantizar en GGUF |
| `BAAI/bge-large-en-v1.5` | ~335 M | 512 | MIT | Hugging Face | Solo inglés, contexto corto |
| `intfloat/multilingual-e5-large` | ~560 M | 512 | MIT | Hugging Face | Multilingüe, contexto 512 |
| `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` | ~278 M | 384 | Apache 2.0 | Hugging Face | Multilingüe, contexto corto |

Nota: los parámetros de los modelos comparables y la disponibilidad de sus cuantizaciones no se detallan en la model card proporcionada; las cifras se incluyen a título orientativo basado en la información pública de cada modelo y deben verificarse antes de un uso en producción.

## Limitaciones y advertencias
- Es un modelo de embeddings, no de generación: no puede usarse para completar texto, chatear, razonar ni invocar herramientas.
- La model card no documenta sesgos conocidos ni el idioma exacto de entrenamiento; el multilingüismo del backbone XLM-R no está garantizado por la documentación de esta reedición.
- La cuantización puede degradar la fidelidad de la similitud del coseno; conviene validar con el conjunto de evaluación del proyecto antes de sustituir F16 por Q4_K_M.
- La etiqueta `eval-results` está presente en el Hub, pero no hay resultados publicados en la model card que respalden esa afirmación.
- La licencia MIT del modelo base debe respetarse en usos comerciales; mantener la atribución a BAAI y a ggufvault.
- El pooling debe configurarse explícitamente (`--pooling mean`) al servirse con `llama-server`; un pooling distinto altera la geometría de los embeddings y rompe la compatibilidad con índices generados previamente.
- La ventana de 8.194 tokens es el máximo del encoder; los documentos más largos deben fragmentarse.
- No se han documentado latencias ni throughputs; los planificadores de capacidad deben medirlos en su propio hardware.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/bge-m3-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Motor de cuantización (llama.cpp): https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantizaciones GGUF (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ficheros cuantizados:
  - F16: https://huggingface.co/ggufvault/bge-m3-GGUF/resolve/main/bge-m3-F16.gguf
  - Q8_0: https://huggingface.co/ggufvault/bge-m3-GGUF/resolve/main/bge-m3-Q8_0.gguf
  - Q6_K: https://huggingface.co/ggufvault/bge-m3-GGUF/resolve/main/bge-m3-Q6_K.gguf
  - Q5_K_M: https://huggingface.co/ggufvault/bge-m3-GGUF/resolve/main/bge-m3-Q5_K_M.gguf
  - Q4_K_M: https://huggingface.co/ggufvault/bge-m3-GGUF/resolve/main/bge-m3-Q4_K_M.gguf
