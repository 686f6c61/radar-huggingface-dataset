# hutubros-lab/EmbeddingGemma-2-XDNA2

## Resumen

EmbeddingGemma-2-XDNA2 es una redistribución cuantizada del modelo de embeddings multimodales `google/embeddinggemma-2`, publicada por el usuario `hutubros-lab` en formato nativo `.xdna` (cuantización `Planar Q8_BF16`) generado con la herramienta `trihelix-forge` v1.0.6. El modelo base combina tres codificadores en un único espacio de embeddings de 768 dimensiones con soporte Matryoshka (128/256/512/768): 270M parámetros para texto, 170M para visión y 300M para audio, sumando 740M parámetros totales.

Su relevancia radica en que empaqueta las tres modalidades en un único checkpoint de 784,26 MB que se puede mapear en memoria (mmap) y ejecutar sin Python, PyTorch ni ONNX Runtime, con 0 % de uso de GPU y 0 % de NPU. Está orientado a la inferencia en CPU sobre plataformas x86_64 (el autor lo valida en un Ryzen AI 9 HX 370 con Windows 11 y Linux/WSL2), lo que lo hace útil para búsqueda semántica multimodal y sistemas RAG en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de embeddings multimodal; codificadores separados de texto, visión y audio) |
| Parametros totales | 740M (270M texto + 170M visión + 300M audio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los casos de prueba llegan a 512 tokens de texto) |
| Tipos de cuantizacion | Planar Q8_BF16 (formato nativo `.xdna`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xdna` (checkpoint cuantizado listo para mmap); el modelo base usa safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base `google/embeddinggemma-2` es un modelo de embeddings multimodal con tres codificadores independientes (texto, visión y audio) que proyectan a un espacio común de 768 dimensiones con truncamiento Matryoshka a 128, 256 y 512 dimensiones. Esta variante XDNA2 no reentrena el modelo: aplica una cuantización directa en un solo paso desde los safetensors BF16 de origen mediante `trihelix-forge` v1.0.6, produciendo checkpoints `.xdna` con cuantización `Planar Q8_BF16`.

La model card reporta paridad verificada frente a PyTorch BF16 en 12 casos dorados: paridad exacta de tokens en el 100 % de los casos y coseno global mínimo de 0,999265 en la dimensión 768, con valores entre 0,999431 y 0,999918 según modalidad. No se detallan en la información disponible los datos de entrenamiento del modelo base, el uso de RLHF/DPO ni innovaciones de atención.

## Capacidades

- Generación de embeddings de texto con dimensiones Matryoshka seleccionables (128, 256, 512 y 768).
- Embeddings de imagen en formatos PNG, JPEG, BMP y PPM.
- Embeddings de audio WAV PCM a 16 kHz.
- Embeddings de vídeo mediante procesamiento de fotogramas (validado con 2 fotogramas de 192×144).
- Consultas intercaladas multimodal (imagen + texto, audio + texto).
- Inferencia sin dependencias de Python, PyTorch ni ONNX Runtime, con 0 % de GPU y 0 % de NPU.
- Ejecución en CPU x86_64 con checkpoint único mapeable en memoria.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica multimodal en local: indexar documentos de texto, imágenes y fragmentos de audio en un mismo espacio de 768 dimensiones y consultar con cualquiera de las modalidades sin infraestructura GPU.
- RAG sobre corpus mixtos en entornos sin GPU: usar el checkpoint de 784,26 MB en servidores CPU para generar embeddings de consultas y pasajes, con latencias de 34 a 360 ms para textos de 64 a 512 tokens en el hardware de referencia.
- Clasificación y deduplicación de imágenes en pipelines de datos: generar embeddings de PNG/JPEG en aproximadamente 3,4 s por imagen en CPU y agrupar por similitud coseno.
- Búsqueda por voz en archivos de audio: indexar WAV de 16 kHz con procesamiento 15,2 veces más rápido que tiempo real (98,86 ms para 1,5 s de audio) para recuperación por similitud.
- Recuperación de fotogramas de vídeo: embeber fotogramas clave (1,98 s para 2 fotogramas) y buscar escenas por consulta textual o visual.
- Despliegue en dispositivos con recursos restringidos: el subconjunto solo-texto de 286,21 MB permite integrar búsqueda semántica en aplicaciones de escritorio o embebidas sin dependencias de runtime pesadas.
- Evaluación de similitud entre modalidades: comparar directamente embeddings de texto, imagen y audio en el espacio común para tareas de alineación y filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. La model card sí reporta métricas de paridad y latencia frente a PyTorch BF16:

| Modalidad | Caso | Paridad de tokens | Coseno 768 vs BF16 | Latencia (12 hilos, 0 % GPU) |
|---|---|---|---|---|
| Texto | 6 casos (query, doc, código, unicode, 512 tokens) | Exacta | 0,999754 – 0,999886 | 34,29 ms (64 tok) / 69,47 ms (128 tok) / 360,34 ms (512 tok) |
| Imagen PNG | 240×180 RGB | Exacta (270/270) | 0,999918 | 3,37 s mediana |
| Imagen JPEG | 320×240 4:2:0 | Exacta (270/270) | 0,999431 | 3,42 s |
| Imagen + texto | Consulta intercalada | Exacta (281/281) | 0,999788 | 3,38 s |
| Audio WAV | 1,5 s, 16 kHz PCM (42 tok) | Exacta (42/42) | 0,999265 | 98,86 ms mediana (15,2× tiempo real) |
| Audio + texto | Consulta intercalada | Exacta (55/55) | 0,999827 | 102,10 ms |
| Vídeo (2 fotogramas) | 2 × 192×144 PNG | Exacta (266/266) | 0,999758 | 1,98 s |

## Requisitos de hardware

- VRAM: 0 MB; la inferencia se ejecuta íntegramente en CPU (0 % GPU, 0 % NPU).
- Memoria RAM: el checkpoint completo ocupa 784,26 MB en disco y se mapea en memoria; el subconjunto de texto ocupa 286,21 MB.
- CPU: validado en AMD Ryzen AI 9 HX 370 con 12 hilos en Windows 11; también soportado en Linux x86_64 y WSL2.
- GPU: no requerida; no se documenta soporte de aceleración por GPU.
- Despliegue: runtime `trihelix` (v1.0.6+) y lanzador `EmbeddingGemma-2-XDNA2-Ryzen-AI-HX370` con scripts `start.ps1` (Windows) y `start.sh` (Linux/WSL2). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks; destaca el audio a 15,2× tiempo real y el texto a 34,29 ms para 64 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| EmbeddingGemma-2-XDNA2 | 740M (270M texto + 170M visión + 300M audio) | No disponible | Apache-2.0 | `.xdna` cuantizado Q8_BF16, 784,26 MB |
| google/embeddinggemma-2 (base) | 740M | No disponible | Apache-2.0 | Safetensors BF16, requiere PyTorch |
| EmbeddingGemma-2-Text-Q8.xdna (subconjunto) | No disponible (solo texto) | No disponible | Apache-2.0 | `.xdna`, 286,21 MB |

No se dispone de datos de rendimiento de otros modelos de embeddings multimodales en la información proporcionada, por lo que la comparación se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, código ni respuestas; no soporta tool calling ni razonamiento multi-paso.
- La cuantización Q8_BF16 introduce una desviación mínima pero no nula frente a BF16 (coseno mínimo 0,999265 en audio); aplicaciones sensibles a la precisión deberían validar con su propio corpus.
- No se documentan sesgos, cobertura de idiomas ni riesgos de alucinación del modelo base en la información disponible.
- El runtime `trihelix` es una implementación de terceros (MIT) no oficial de Google; el soporte y la madurez del ecosistema son limitados (0 descargas y 0 likes en el momento de la consulta).
- El repo solo publica checkpoints `.xdna`; no incluye los pesos originales en safetensors ni scripts de conversión propios más allá de `trihelix-forge`.
- La latencia de imagen (aproximadamente 3,4 s por imagen en CPU) puede ser insuficiente para cargas de trabajo de alto volumen sin procesamiento por lotes.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/embeddinggemma-2` y de las dependencias del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hutubros-lab/EmbeddingGemma-2-XDNA2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Lanzador turnkey (Ryzen AI HX 370): https://github.com/Mikehutu/EmbeddingGemma-2-XDNA2-Ryzen-AI-HX370
- Runtime y cuantizador trihelix: https://github.com/Mikehutu/trihelix
