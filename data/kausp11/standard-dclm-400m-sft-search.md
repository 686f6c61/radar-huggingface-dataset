# Kausp11/standard-dclm-400m-sft-search

## Resumen

Standard 400M (DCLM-Edu) search fine-tuned es un modelo de lenguaje de tipo decoder-only desarrollado por el usuario Kausp11 como artefacto de investigación. Se trata del modelo de control del proyecto QueryLM: parte del checkpoint base `Kausp11/standard-dclm-400m`, entrenado sobre texto plano de DCLM-Edu sin bloques de búsqueda, y recibe un ajuste fino supervisado (SFT) de una época sobre el mismo corpus de conversaciones que su modelo pareado `Kausp11/querylm-dclm-400m-sft-search`. Su función es servir de comparación para estudiar si el preentrenamiento con bloques de búsqueda aporta ventajas frente al preentrenamiento en texto plano cuando ambos consumen el mismo cómputo.

La arquitectura sigue el estilo nanochat: 14 capas, anchura 1.280, 10 cabezas de atención con dimensión 128, feed-forward de 5.120 y una longitud de contexto de 4.095 tokens. El autor reporta 401,2 millones de parámetros, aunque el archivo safetensors almacena 842,2 millones al incluir los value embeddings. El vocabulario es el del tokenizador de SmolLM2 ampliado con cuatro tokens especiales para el bloque de búsqueda, hasta 49.156 entradas.

Es relevante ahora porque documenta de forma transparente la mecánica de un formato de búsqueda integrado en el propio modelo (el modelo escribe la consulta, el llamador aporta el pasaje recuperado y el modelo continúa), con presupuesto de entrenamiento y procedencia detallados. No obstante, es un modelo pequeño, solo en inglés y sin resultados de evaluación publicados, por lo que su interés es estrictamente metodológico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo nanochat (transformer denso) |
| Parametros totales | 401,2 M reportados; 842,2 M almacenados (incluye value embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.095 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, bf16 en el ejemplo de uso) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con código de modelado propio (`modeling_nanochat.py`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 14 capas con anchura 1.280, 10 cabezas de atención de dimensión 128 y capa feed-forward de 5.120. Emplea el tokenizador de SmolLM2 ampliado con cuatro tokens especiales (`<WEB_QUERY>`, `</WEB_QUERY>`, `<WEB_RESPONSE>` y `</WEB_RESPONSE>`, con ids 49152 a 49155). El preentrenamiento usa DCLM-Edu como texto plano, sin bloques de búsqueda ni anotación, con más texto de documento que el modelo pareado para igualar el cómputo total.

El entrenamiento emplea el optimizador Muon para las matrices de pesos (LR pico 0,02828) y AdamW para embeddings y cabeza de salida, con lotes de 256 secuencias de 4.095 tokens (1.048.320 tokens por actualización). El presupuesto de preentrenamiento es de 10.100 actualizaciones, 10,6 mil millones de tokens y 3,09e19 FLOPs en bf16, idéntico en actualizaciones y FLOPs al modelo QueryLM pareado. El ajuste fino reanuda desde el checkpoint con su estado de optimizador durante 33 actualizaciones de una época sobre unas 53.000 conversaciones usuario-asistente (21% con bloques de búsqueda al inicio de frase en los turnos del asistente), con tasas de aprendizaje de 0,8 veces los picos de preentrenamiento, constantes en la primera mitad y con decaimiento lineal hasta cero. El código proviene de nanochat (commit `92d63d4`) con una rama local para datos de búsqueda.

## Capacidades

- Generación de texto en inglés con formato de chat en texto plano mediante prefijos `System:`, `User:` y `Assistant:` (sin plantilla de chat; `apply_chat_template` no aplica).
- Emisión de consultas de búsqueda delimitadas por los tokens `<WEB_QUERY>` y `</WEB_QUERY>` cuando se le induce a abrir un bloque de búsqueda.
- Continuación de la respuesta tras insertar el pasaje recuperado dentro de `<WEB_RESPONSE>` y `</WEB_RESPONSE>` por parte del llamador.
- Generación determinista con decodificación greedy en el ejemplo oficial (`do_sample=False`).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del patrón de un único bloque de búsqueda.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo de búsqueda integrado en tokens; sin visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Estudio controlado de aumentación por búsqueda: sirve como línea base frente a `Kausp11/querylm-dclm-400m-sft-search` para medir el efecto del preentrenamiento con bloques de búsqueda con idéntico cómputo, actualizaciones y datos de ajuste fino.
- Reproducción de experimentos académicos: su procedencia documentada (hashes, commit de código, presupuesto de entrenamiento y estado del optimizador) permite replicar el pipeline completo en entornos de investigación con recursos modestos.
- Prototipado de pipelines RAG en miniatura: el patrón de tres pasos (el modelo escribe la consulta, el llamador ejecuta el retriever, el modelo responde con el pasaje insertado) se puede integrar en un cuaderno o script para validar la mecánica antes de escalar a modelos mayores.
- Docencia y demostraciones: con 842,2 M parámetros almacenados y pesos en bf16, cabe en CPU y en GPU de consumo, lo que facilita ejemplos en clase sobre formatos de búsqueda y tokens especiales.
- Pruebas de integración de retrievers: permite conectar un índice BM25 o una API de búsqueda y comprobar el contrato de tokens y la longitud máxima de pasaje sin coste de inferencia elevado.
- Evaluación de robustez de formatos: útil para medir cómo un modelo que nunca vio bloques de búsqueda en preentrenamiento los maneja tras un ajuste fino breve, como base para estudiar olvido catastrófico y adaptación de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de evaluación se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 842,2 M parámetros almacenados ocupan aproximadamente 1,7 GB; en float32, unos 3,4 GB. El ejemplo oficial se ejecuta en CPU con bf16.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente; también A100 y H100, aunque sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, con holgura en todas las gamas actuales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el repositorio incluye `modeling_nanochat.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la presencia de código personalizado complica su uso en esos motores.
- Latencia y throughput estimados: no disponible; el autor solo reporta una ejecución cualitativa en CPU con torch 2.8.0 y transformers 4.56.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kausp11/standard-dclm-400m-sft-search | 401,2 M reportados (842,2 M almacenados) | 4.095 | Inglés | Apache 2.0 | Modelo de control, sin bloques de búsqueda en preentrenamiento |
| Kausp11/querylm-dclm-400m-sft-search | Mismo tamaño y arquitectura | 4.095 | Inglés | Apache 2.0 | Modelo pareado, preentrenado con bloques de búsqueda |
| Kausp11/standard-dclm-400m | 401,2 M reportados | 4.095 | Inglés | Apache 2.0 | Checkpoint base en texto plano, sin ajuste fino de chat |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo describe explícitamente como modelo de control, no como producto.
- Sin resultados de evaluación publicados, por lo que no hay evidencia cuantitativa de calidad, razonamiento o fidelidad factual.
- El ejemplo oficial muestra una respuesta incorrecta sobre la capital de Australia (atribuye Canberra al estado de Victoria), lo que ilustra el riesgo de alucinación incluso con pasaje recuperado.
- Solo inglés; no se documenta soporte multilingüe.
- Contexto reducido a 4.095 tokens, insuficiente para conversaciones largas o documentos extensos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; el autor recomienda fijar `revision=` a un commit revisado.
- No hay plantilla de chat: el formato es texto plano con prefijos, lo que puede romper integraciones que esperan `apply_chat_template`.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y el tamaño reducido desaconsejan su uso en producción.
- El ajuste fino de una sola época sobre un corpus pequeño limita la generalización fuera del formato de conversación y búsqueda entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kausp11/standard-dclm-400m-sft-search
- Modelo base: https://huggingface.co/Kausp11/standard-dclm-400m
- Modelo pareado QueryLM: https://huggingface.co/Kausp11/querylm-dclm-400m-sft-search
- Dataset de ajuste fino: https://huggingface.co/datasets/Kausp11/querylm-search-sft-data
- Dataset de preentrenamiento DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Referencia arXiv citada en los tags: arxiv:2611.26809 (no verificada en la información disponible)
