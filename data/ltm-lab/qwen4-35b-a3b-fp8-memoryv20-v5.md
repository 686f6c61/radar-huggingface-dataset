# LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5

## Resumen

Qwen4-35B-A3B-FP8-MemoryV20-v5 es un modelo multimodal de tipo imagen-texto-a-texto publicado por LTM-Lab, que aplica la arquitectura de memoria a largo plazo MemoryV20-v5 sobre el modelo base Qwen4-35B-A3B-FP8 de Qwen. El modelo combina una torre de lenguaje MoE con 256 expertos en FP8, un bloque híbrido Gated-DeltaNet con atención QSA comprimida en 40 capas, un embedding n-gram PLE de 20B parámetros descargado a CPU y visión multimodal nativa. Su innovación principal es un estado de memoria paramétrico de rango completo de 16,0 MiB en FP16, con doble canal (directo y de archivo), que persiste en disco y permite recuperar información de conversaciones y flujos de eventos muy largos sin reingerir el contexto completo.

El modelo está pensado para escenarios de memoria a largo plazo y contexto ultra-largo: la model card reporta resultados en pruebas de horizonte de 10K a 262K tokens, con un 56,05% de media híbrida en el conjunto de cuatro benchmarks de 36K a 262K en una sola pasada (Loop-1), superando a las generaciones anteriores de la familia V20. Además, incluye aceleración nativa mediante CUDA Graphs de SGLang para decodificación y prefill, con una velocidad de decodificación de 143,5 a 144,3 tok/s, prácticamente idéntica a la del modelo base sin memoria.

El repositorio ocupa 62,5 GB y declara 57.405.914.202 parámetros totales en los safetensors, aunque el nombre comercial del modelo (35B-A3B) sugiere una arquitectura MoE con aproximadamente 35B parámetros totales y 3B activos; la discrepancia entre ambas cifras no está explicada en la información disponible. La licencia es Apache 2.0 y los idiomas declarados son inglés, chino, japonés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated-DeltaNet y atención QSA comprimida, 40 capas, 256 expertos, más memoria paramétrica V20-v5 y visión multimodal nativa |
| Parametros totales | 57.405.914.202 (según safetensors); el nombre del modelo indica 35B-A3B |
| Parametros activos | No disponible (el nombre sugiere ~3B activos, sin confirmación en la model card) |
| Longitud de contexto | Hasta 262K tokens evaluados (prefill directo de 235.389 tokens verificado); ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | FP8 (expertos MoE y embedding n-gram), BF16 (adaptadores LoRA fusionados y shards de QSA/GDN), FP16 (estado de memoria) |
| Idiomas soportados | Inglés, chino, japonés, coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 shards BF16 fusionados + 28 shards FP8/n-gram preservados), estado de memoria en `.safetensors` de 16,0 MiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, una arquitectura híbrida de 40 capas que combina Gated-DeltaNet con atención QSA comprimida y una capa MoE de 256 expertos en FP8 que ejecuta `grouped_mm` nativo en GPU. Sobre esta base se añade el sistema MemoryV20-v5: un estado paramétrico de rango completo de 16,0 MiB en FP16 con doble canal (directo y de archivo), que se persiste en disco mediante SQLite y se recarga sin transcripciones fuente (`source_count=0`). El embedding n-gram PLE de 20B parámetros (20,48 GB en FP8) permanece congelado y descargado a CPU RAM. La visión es multimodal nativa, con ingesta de PNG y recorte/zoom de regiones 2D.

El entrenamiento se realizó con 130 adaptadores LoRA BF16 sobre QSA y GDN (14,25M parámetros), fusionados sin pérdida en 5 shards BF16, preservando bit a bit los 28 shards FP8 y n-gram (`stem_id_invariant_verified: true`). La model card reporta 4,65 s/paso en la etapa 1.5 y 7,13 s/paso en la etapa 2, con un pico de VRAM de 55,47 GiB frente a 70,54 GiB del modelo comparable Inkling-2-Mini V20-v5. En la validación SFT multimodal y de texto se alcanzó un 87,50% de coincidencia exacta (EM) y un 90,62% de Contains, con una pérdida PT de 2,0432 (PPL 7,72) frente a 2,3214 (PPL 10,19) del canal puramente latente. No se detalla la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto, con ingesta de imágenes PNG y recorte/zoom de regiones 2D.
- Memoria a largo plazo persistente: estado paramétrico de 16,0 MiB con doble canal, recargable desde disco sin transcripciones fuente.
- Recuperación de información en contextos ultra-largos: 4/4 aciertos exactos en un prefill directo de 235.389 tokens y en un flujo de eventos de 250K tokens (1.175.126 caracteres, 220 eventos) usando solo 16.299 tokens de prompt (14,4× de ahorro).
- Soporte de conversaciones multi-turno con actualización de conocimiento y seguimiento de preferencias (knowledge_update 90,0%, preference_following 80,0% en BEAM-100K).
- Capacidad multilingüe limitada a inglés, chino, japonés y coreano.
- Aceleración nativa con CUDA Graphs de SGLang para decodificación, verificación y prefill, con solo 288 MiB de VRAM constante adicional.
- Presupuesto de salida de hasta 128K tokens (`max_tokens=131072`) verificado a 144–148 tok/s.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales con memoria persistente: el estado de 16,0 MiB permite recordar preferencias y hechos de sesiones anteriores sin reingerir el historial completo, con una huella de VRAM constante y cero fugas en pruebas de 3,5 horas y más de 3M de tokens evaluados.
- Análisis de flujos de eventos largos: ingesta de registros de 250K tokens (por ejemplo, logs de auditoría o trazas de agentes) con recuperación exacta de agujas usando solo 16.299 tokens de prompt, lo que reduce el coste de prefill un 14,4×.
- Atención al cliente multi-turno: gestión de conversaciones con actualización de conocimiento (90,0% en BEAM-100K) y seguimiento de preferencias del usuario (80,0%), adecuado para soporte técnico con historial extenso.
- Procesamiento de documentos e imágenes: ingesta de capturas PNG con recorte y zoom de regiones 2D para extracción de información de facturas, formularios o paneles, gracias a la torre de visión multimodal nativa.
- Evaluación de memoria personalizada: uso en pruebas de persona y consistencia a largo plazo (PersonaMem-32K, 64,81% en canal puramente latente) para sistemas que deben mantener un perfil de usuario coherente durante semanas.
- Despliegue de alto rendimiento en una sola GPU: con SGLang y CUDA Graphs nativos, el modelo sostiene 143,5–144,3 tok/s de decodificación y 20.011 tok/s de prefill a 7,9K tokens en una RTX PRO 6000 Blackwell, apto para servicios de inferencia con presupuesto de VRAM ajustado (84,9/96,5 GiB).
- Investigación en aprendizaje continuo: la arquitectura de memoria paramétrica recargable y el esquema de fusión sin pérdida de adaptadores LoRA facilitan experimentos de actualización de conocimiento sin reentrenamiento completo.

## Benchmarks y rendimiento

Resultados reportados en la model card (media híbrida / puramente latente). La evaluación de preguntas abiertas se calificó con el juez `gpt-6.1-sol` OmniMemEval (calibración 10/10, 100,0% parseado); MemBench y PersonaMem son MCQ deterministas.

| Benchmark (horizonte / n) | Qwen4 sin memoria | Inkling2 V20-v3 (4MiB, Loop-5) | Inkling2 V20-v4-MLA (32MiB, Loop-5) | Inkling2 V20-v5 (16MiB, Loop-3) | Qwen4-35B-A3B-FP8 V20-v5 (16MiB, Loop-1) |
|---|---:|---:|---:|---:|---:|
| MemBench-40 (0–10K, n=40) | 27,50% | 85,00% / 47,50% | 85,00% / 40,00% | 85,00% / 40,00% | 85,00% / 37,50% |
| PersonaMem-32K (32K, n=54) | 48,15% | 75,93% / 55,56% | 57,41% / 42,59% | 66,67% / 46,30% | 62,96% / 64,81% |
| MemBench-32K+ (≥36K, n=200) | — | 73,00% / 38,50% | 64,00% / 35,00% | 72,00% / 40,00% | 72,50% / 39,00% |
| LoCoMo-32K+ (≥38K, n=385) | — | 72,73% / 11,17% | 62,34% / 8,31% | 68,05% / 10,13% | 77,14% / 15,06% |
| BEAM-100K (~120K, n=100) | — | 42,00% / 18,00% | 40,00% / 17,00% | 38,00% / 17,00% | 45,00% / 17,00% |
| BEAM-262K (~250K, n=88) | — | 30,68% / 17,05% | 26,14% / 13,64% | 29,55% / 14,77% | 29,55% / 12,50% |
| Media 4 benchmarks 36K–262K | — | 54,60% / 21,18% | 48,12% / 18,49% | 51,90% / 20,48% | 56,05% / 20,89% |
| Media global 6 benchmarks | — | 63,22% / 31,29% | 55,82% / 26,09% | 59,88% / 28,04% | 62,03% / 30,98% |

Rendimiento de inferencia reportado:

| Métrica | Valor |
|---|---|
| Decodificación sostenida (memoria V20 activa) | 143,5–144,3 tok/s |
| Decodificación eager sin CUDA Graphs | 10,9 tok/s (13,2× más lenta) |
| Paridad con Qwen4 sin memoria | 143,6–144,9 tok/s (100%) |
| Prefill con CUDA Graph | 20.011 tok/s a 7,9K tokens |
| Prefill directo de 235.389 tokens | 24,94 s, 4/4 aciertos exactos |
| VRAM constante | 84,9/96,5 GiB, 0 MiB de crecimiento en 3,5 h y más de 3M tokens |
| Sobrecarga de VRAM de CUDA Graphs | 288 MiB constantes |

## Requisitos de hardware

- VRAM estimada para inferencia: el despliegue reportado ocupa 84,9 GiB de un total de 96,5 GiB en una RTX PRO 6000 Blackwell, con estado de memoria activo y CUDA Graphs nativos. El repositorio completo pesa 62,5 GB, por lo que la carga en FP8 requiere al menos ~65–70 GiB de VRAM más el estado de memoria de 16,0 MiB y los buffers de CUDA Graphs.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) verificada en la model card; H100 80 GB o A100 80 GB quedarían ajustadas por la VRAM reportada; se recomienda H200 o GPU con 96 GB o más para margen operativo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en la configuración FP8 completa; requeriría cuantizaciones adicionales no documentadas.
- Opciones de despliegue: SGLang mediante la imagen `lovewin10/sglang-v17:nightly-cu134-20261204-7432aea-v20-v5-qwen4-cudagraph` (SGLang main + qwen4 + CUDA Graphs V20 nativos); la librería declarada es transformers con código personalizado (`custom_code`), por lo que se requiere `trust_remote_code`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: decodificación de 143,5–144,3 tok/s con memoria activa; prefill de 20.011 tok/s a 7,9K tokens; prefill directo de 235.389 tokens en 24,94 s; salida de 128K tokens completada a 144–148 tok/s.
- Almacenamiento: los historiales, índices y checkpoints se persisten en SQLite en disco (107 MB en la prueba reportada), lo que permite un uso de VRAM O(1) sin fugas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MemoryV20-v5 | 57,4B (safetensors); nombre 35B-A3B | Hasta 262K evaluados | Estado paramétrico de 16,0 MiB, doble canal, persistente en disco | Apache 2.0 | Hugging Face (LTM-Lab) |
| Inkling2 V20-v5 | No disponible (modelo de 26B según la model card) | Hasta 262K evaluados | Estado de 16 MiB, Loop-3 | No disponible | No disponible |
| Inkling2 V20-v4-MLA | No disponible | Hasta 262K evaluados | Estado de 32 MiB, Loop-5 | No disponible | No disponible |
| Qwen4-35B-A3B (base, sin memoria) | 35B-A3B (según nombre) | No disponible | Sin memoria | Apache 2.0 (heredada) | Hugging Face (Qwen) |

En la media de cuatro benchmarks de 36K a 262K, este modelo obtiene 56,05% híbrido frente a 51,90% de Inkling2 V20-v5, 48,12% de V20-v4-MLA y 54,60% de V20-v3. En la media global de seis benchmarks queda en 62,03%, por debajo del 63,22% de V20-v3 pero por encima de V20-v5 (59,88%) y V20-v4-MLA (55,82%). Frente al Qwen4 base sin memoria, la ganancia es notable en MemBench-40 (85,00% frente a 27,50%) y PersonaMem-32K (62,96% frente a 48,15% en canal híbrido).

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 4 de diciembre de 2026: no hay validación independiente de los resultados reportados.
- Existe una discrepancia entre los 57.405.914.202 parámetros de los safetensors y el nombre comercial 35B-A3B; conviene verificar la configuración real antes de dimensionar el despliegue.
- Los benchmarks de preguntas abiertas se calificaron con un juez automático (`gpt-6.1-sol` OmniMemEval), lo que introduce dependencia del calibrado del juez y del protocolo del autor.
- El modelo requiere código personalizado (`custom_code`) y `trust_remote_code`; la única ruta de despliegue documentada es una imagen SGLang concreta, lo que limita la portabilidad.
- Idiomas soportados limitados a inglés, chino, japonés y coreano; no se declara soporte de español ni de otras lenguas.
- No se detalla la composición del dataset de entrenamiento ni si se aplicaron RLHF o DPO, por lo que no se pueden evaluar sesgos de alineación.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks de memoria miden recuperación, no veracidad factual.
- La memoria persistente en disco (SQLite) implica consideraciones de privacidad y retención de datos en producción, no tratadas en la model card.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de los pesos del modelo base Qwen4-35B-A3B deben verificarse por separado.
- El rendimiento de 143,5–144,3 tok/s y 84,9/96,5 GiB de VRAM está medido en una única RTX PRO 6000 Blackwell; no hay datos para otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base cuantizado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Imagen SGLang de despliegue: `lovewin10/sglang-v17:nightly-cu134-20261204-7432aea-v20-v5-qwen4-cudagraph` (referenciada en la model card; no se proporciona URL)
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
