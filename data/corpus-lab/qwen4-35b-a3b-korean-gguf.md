# Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF

## Resumen

Qwen4-35B-A3B-Korean-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B-Korean-FP8, publicado por Corpus-Lab. Se trata de una adaptación al coreano del modelo base Qwen/Qwen4-35B-A3B-FP8 de Alibaba, con un ajuste fino orientado a comprensión lectora en coreano, extracción de fragmentos, supresión de mezcla de idiomas y matemáticas de respuesta directa. La relevancia de esta publicación radica en que empaqueta el modelo en archivos GGUF de un solo fichero, ejecutables en hardware de consumo (RTX 3090/4090/5090, Apple Silicon de 24-32 GB) mediante llama.cpp, LM Studio y Ollama.

La arquitectura es un transformer con mezcla de expertos (MoE) que combina módulos de atención, módulos de espacio de estados (SSM, etiquetados como `ssm_*`) y expertos compartidos (`shexp`), además de una tabla de n-gramas por capa (PLE) de aproximadamente 20B de parámetros. El repositorio declara 55.518.065.792 parámetros totales en safetensors, con 35B nominales en el nombre y 3B activos por token. El contexto de ejecución recomendado en los ejemplos de la model card es de 32.768 tokens.

La licencia es Apache 2.0 y los idiomas declarados son coreano e inglés. El pipeline declarado es image-text-to-text, con un módulo de proyección multimodal (`mmproj`) opcional en Q8_0. La estrategia de cuantización es inusual: preserva en Q8_0 las 190 proyecciones lineales ajustadas (atención, SSM y expertos compartidos), las embeddings y la cabeza de salida, mientras comprime solo los 256 expertos enrutados a Q4_K o Q2_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con módulos SSM (`ssm_*`), expertos compartidos (`shexp`), hiperconexiones (`hc_*`) y tabla PLE de n-gramas por capa |
| Parametros totales | 55.518.065.792 (según safetensors del repo); 35B nominales en el nombre del modelo |
| Parametros activos | 3B (según nomenclatura A3B); desglose por token no disponible |
| Longitud de contexto | 32.768 tokens en los ejemplos de ejecución de la model card; máximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (30,8 GiB), Q2_K calibrado con imatrix (26,0 GiB); núcleo en Q8_0, hiperconexiones en BF16, PLE en IQ4_NL, sidecars mmproj Q8_0 y MTP Q8_0/Q4_0 |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un solo fichero); modelo base en FP8 |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE híbrida que combina capas de atención con capas de espacio de estados (SSM), siguiendo la tendencia de modelos híbridos que reducen el coste de atención en contextos largos. Incorpora 256 expertos enrutados más expertos compartidos (`shexp`) y una tabla de embeddings por capa (PLE) de aproximadamente 20B de parámetros que actúa como memoria n-gram. El ajuste fino coreano se realizó sobre la variante FP8 de Qwen y se distribuye aquí en GGUF mediante el formato `qwen4exp` implementado en llama.cpp (PR #33626).

La cuantización aplicada es selectiva: las 190 proyecciones lineales del núcleo ajustado (atención, SSM y expertos compartidos), las embeddings y la cabeza de salida se mantienen en Q8_0, y las hiperconexiones en BF16, para preservar el comportamiento del ajuste fino coreano. Solo los 256 expertos enrutados (`ffn_*_exps`) se comprimen a Q4_K o, en la variante Q2_K, a Q2_K con calibración imatrix manteniendo `ffn_down_exps` en Q4_K. La tabla PLE en IQ4_NL no se carga en RAM/VRAM por defecto: con `--lazy-mode auto` se hace mmap desde SSD y se leen solo las filas necesarias. El repositorio incluye además sidecars de decodificación especulativa MTP (multi-token prediction) actualizados al upstream del 7 de diciembre. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con ajuste específico para comprensión lectora, extracción de fragmentos y respuesta directa.
- Razonamiento y matemáticas de respuesta directa (el ajuste busca preservar la "respuesta directa" en lugar de cadenas de razonamiento largas).
- Supresión de mezcla de idiomas no solicitada, con un harness de post-procesado opcional (`harness/korean_guard_client.py`) que corrige caracteres extranjeros preservando bloques de código y citas.
- Entrada de imagen y texto mediante el módulo `mmproj` opcional (pipeline image-text-to-text).
- Decodificación especulativa con sidecars MTP (Q8_0 o Q4_0) para acelerar la generación.
- Ejecución local vía llama.cpp, LM Studio y Ollama con API compatible con OpenAI (`--jinja`, endpoint `/v1/chat/completions`).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: no confirmadas en la información disponible.

## Casos de uso

- Resumen y extracción de fragmentos de documentación coreana: el ajuste está orientado a lectura comprensiva y extracción de pasajes, por lo que resulta adecuado para procesar contratos, informes o artículos largos y devolver citas literales con el contexto de 32.768 tokens.
- Asistente de atención al cliente en coreano: al suprimir la mezcla de idiomas y mantener respuestas directas con temperatura baja (0,3), puede gestionar conversaciones multi-turno en un servidor local con llama-server y API compatible con OpenAI.
- Generación de respuestas de matemáticas de resultado directo: útil en entornos educativos o de cálculo donde se prefiere la respuesta final sin cadenas de razonamiento extensas.
- Procesamiento de documentos con imágenes en local: cargando el `mmproj` Q8_0 se pueden enviar capturas o escaneos junto a preguntas en coreano, sin salir del equipo.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: la variante Q4_K_M ocupa unos 19-21 GiB de memoria activa, lo que permite servir el modelo en una RTX 3090/4090/5090 con contexto de 32K.
- Ejecución en portátiles Apple Silicon: con `--lazy-mode auto` y mmap de la tabla PLE desde SSD, la variante Q4_K_M cabe en Mac de 24-32 GB, habilitando asistentes de escritura y corrección en coreano sin conexión.
- Evaluación y ajuste de pipelines de NLP coreano: el harness de post-procesado y los sidecars MTP permiten medir latencia con decodificación especulativa y comparar la calidad del núcleo Q8_0 frente a cuantizaciones más agresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha del modelo superior (`Corpus-Lab/Qwen4-35B-A3B-Korean-FP8`) para la tabla comparativa de benchmarks, que no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM/RAM activa estimada con `--lazy-mode auto`: Q4_K_M unos 19-21 GiB; Q2_K unos 14-16 GiB; módulo de visión `mmproj` Q8_0 unos 0,6 GiB; sidecar MTP Q8_0 unos 1,9 GiB y Q4_0 unos 1,1 GiB.
- Tamaño en disco: 30,8 GiB (Q4_K_M), 26,0 GiB (Q2_K), 586 MiB (mmproj), 1,9 GiB / 1,1 GiB (MTP).
- GPU recomendadas: RTX 3090, RTX 4090 y RTX 5090 (24 GB o más) para Q4_K_M; entornos de 16-24 GB para Q2_K.
- Apple Silicon: MacBook Pro, Mac Studio y Mac mini con 24-32 GB o más de memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 3090/4090/5090 con Q4_K_M y en GPUs de 16 GB con Q2_K.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio, Ollama (`ollama run hf.co/...`) y cualquier cliente compatible con la API OpenAI del servidor local. Requiere builds con soporte del formato `qwen4exp` (PR #33626).
- Latencia y throughput: no disponibles. La decodificación especulativa MTP está pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-GGUF (este) | 55,5B totales / 3B activos | 32.768 en ejemplos | Apache 2.0 | GGUF en HF, llama.cpp/LM Studio/Ollama | Ajuste coreano, núcleo en Q8_0, PLE con mmap |
| Corpus-Lab/Qwen4-35B-A3B-Korean-FP8 | mismo modelo base | no disponible | Apache 2.0 | Pesos FP8 en HF | Versión de referencia sin cuantizar en GGUF |
| Qwen/Qwen4-35B-A3B-FP8 | mismo modelo base | no disponible | Apache 2.0 | Pesos FP8 en HF | Modelo original sin ajuste coreano |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a coreano e inglés; el rendimiento en castellano u otros idiomas no está garantizado y el ajuste puede degradar la calidad fuera de esos dos idiomas.
- Riesgo de mezcla de caracteres extranjeros en la salida, mitigado solo parcialmente mediante el harness opcional de post-procesado.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas de error ni evaluaciones de fidelidad.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La cuantización Q2_K, aunque calibrada con imatrix, puede degradar la calidad del núcleo ajustado frente a Q4_K_M; la model card recomienda Q4_K_M como versión principal.
- El uso de `--lazy-mode auto` depende del mmap desde SSD: el rendimiento puede caer si el almacenamiento es lento o si la tabla PLE no cabe en caché.
- Requiere builds recientes de llama.cpp, LM Studio u Ollama con soporte del formato `qwen4exp` (PR #33626); versiones anteriores no cargarán el modelo.
- El pipeline declarado es image-text-to-text, pero la visión es opcional y requiere cargar el `mmproj` por separado; sin él, el modelo solo procesa texto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste coreano deben verificarse por separado en sus respectivas fichas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del comportamiento en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF
- Modelo base ajustado en FP8: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-FP8
- Modelo original de Qwen en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- PR de llama.cpp con soporte `qwen4exp`: https://github.com/ggml-org/llama.cpp/pull/33626
