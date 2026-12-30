# moconnor/nemochonk-nano-95b-a7b-preview-qb2-regen

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 95,2B parámetros totales y aproximadamente 6,7B parámetros activos por token. El modelo combina una arquitectura híbrida de 32 capas GDP, 8 capas DSA Sparse MQA y una capa MoE de 512 expertos con Latent Shortcut, junto con un codificador visual Pixtral ViT de 30 capas y un drafter MTP-3 de 3 pasos secuenciales. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo sitúa en la categoría de modelos de contexto largo con capacidad de entrada imagen-texto para generar texto.

La ficha se centra en la variante empaquetada por el usuario moconnor, que distribuye un motor de inferencia en C++20 denominado `runtime/tt-lab` diseñado para ejecutarse sobre hardware de Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips, 128 GiB de GDDR6). La propuesta elimina dependencias de Python, PyTorch, TT-Metal y Docker, y ofrece un empaquetado `tt-model-manager` v6 con firmware RISC-V embebido. Es relevante porque demuestra la viabilidad de servir un modelo MoE multimodal de 95B con cuantización mixta (BFP4 en expertos enrutados, BFP8 en densas/GDP/DSA/KV) en una plataforma de inferencia específica con decodificación especulativa MTP y 568,5 tok/s agregados a B=8 en entrada de 8K.

La licencia del modelo base es la Mistral-5-ecosystem-open-weight-license, de peso abierto con condiciones; cualquier uso comercial debe revisarla antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 32 capas GDP + 8 capas DSA Sparse MQA + capa MoE de 512 expertos con Latent Shortcut; encoder visual Pixtral ViT de 30 capas; drafter MTP-3 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M; máx. 1.572.095 tokens de prompt reportados) |
| Tipos de cuantizacion | BFP4 (expertos enrutados) + BFP8 (densas, GDP, DSA, KV) en modo Performance; All-BFP8 en modo Accuracy |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (upstream) + .ttq propietario para cache de Tenstorrent |

## Arquitectura y entrenamiento

La arquitectura combina capas GDP (con mecanismo de decodificación especulativa mediante drafter MTP-3 secuencial de 1 capa), 8 capas DSA Sparse MQA (atención de consulta única y clave múltiple con indexado disperso) y una capa MoE con 512 expertos y Latent Shortcut, con 6,7B parámetros activos sobre 95,2B totales. Incluye un codificador de visión Pixtral ViT de 30 capas para entrada de imágenes y texto, y el sistema soporta decodificación especulativa nativa con MTP-3 (propuesta Top-64 en dispositivo y readback de banda partida de 64B). El runtime en C++20 integra firmware RISC-V embebido (BRISC, NCRISC, TRISC0-2, ERISC1) y ejecuta prefill sparse-attention con Ulysses SP=4 y split-KV adaptativo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni de si se empleó RLHF o DPO en la información proporcionada. El modelo base fue entrenado por Mistral AI; la variante distribuida aquí es una regen/empaquetado de inferencia para Blackhole, no un entrenamiento adicional documentado.

## Capacidades

- Generación de texto y razonamiento de contexto largo (hasta 1M de tokens).
- Capacidad multimodal de imagen-texto a texto: codificador Pixtral ViT de 30 capas.
- Soporte de tool calling y function calling (verificado con `tt-model check --tools`).
- Soporte de agentes y razonamiento multi-paso mediante modo de razonamiento de alta intensidad (`reasoning_effort="high"`).
- Decodificación especulativa nativa MTP-3 con propuestas Top-64 en dispositivo.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de precisión seleccionable: Performance (BFP4/BFP8) y Accuracy (All-BFP8).
- Servidor compatible con API OpenAI en el puerto configurable (por defecto 20000/8000).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, adecuado para hilos extensos y recuperación de información en el historial de la conversación sin resumido destructivo.
- Generación y revisión de código en pipelines de CI/CD: soporta tool calling y puede integrarse en flujos automatizados para análisis y generación de parches con trazabilidad de herramientas.
- Asistentes documentales con imágenes: gracias al codificador Pixtral ViT, puede procesar capturas, diagramas y tickets escaneados junto con texto para extracción y resumen de información.
- Agentes multi-paso: la combinación de tool calling, razonamiento de alto esfuerzo y decodificación especulativa permite construir agentes que planifican, invocan funciones y verifican resultados en secuencias largas.
- Procesamiento de expedientes regulatorios o legales: la ventana de 1M tokens permite analizar contratos y documentación extensa en una única pasada sin troceado agresivo.
- Despliegue en borde con hardware Tenstorrent: la variante `tt-model-manager` v6 ofrece un servidor OpenAI-compatible en QuietBox 2 con arranque en frío de ~13-14 s tras conversión inicial, apto para entornos sin stack Python/PyTorch.
- Evaluación comparativa de rendimiento y eficiencia energética: con medición INA228 a 10 Hz, el modelo sirve de referencia para estudios de tok/s/W en MoE multimodal (0,344 a B=1 hasta 0,833 tok/s/W a B=8 en 8K).

## Benchmarks y rendimiento

Se han reportado resultados de rendimiento de servicio en SPEED-Bench low_entropy (prefijo sin cache, muestreo exacto: T=1.0, top_p=1.0, min_p=0.005, top_k=0, 1.024 tokens de salida) sobre QuietBox 2:

| Concurrencia | E2E agregado (tok/s) | Estable agregado (tok/s) | Decode por usuario (tok/s) | TTFT p50 (s) | Potencia placa (W) | Eficiencia (tok/s/W) |
|---:|---:|---:|---:|---:|---:|---:|
| B=1 | 224,5 | — | 269,0 | 0,760 | 653,4 | 0,344 |
| B=2 | 324,0 | 340,8 | 189,5 | 0,732 | 662,2 | 0,489 |
| B=4 | 453,6 | 479,8 | 131,3 | 0,768 | 677,6 | 0,669 |
| B=8 | 568,5 | 609,3 | 82,9 | 0,815 | 682,4 | 0,833 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/espacio: ~125 GiB de disco local (≈59 GiB safetensors upstream + ≈57 GiB cache .ttq convertida en modo Performance). El modo Accuracy requiere ~100 GiB adicionales de cache .ttq.
- Hardware objetivo: Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips, 480 cores Tensix, 128 GiB GDDR6), KMD ≥ 2.11.0, Linux x86_64.
- GPU consumer: no disponible; el runtime está compilado en C++20 para Blackhole RISC-V, no para CUDA.
- Opciones de despliegue: `tt-model-manager` v6 (pull/serve/stop/ps/check) o lanzamiento directo con `./run.sh`; servidor OpenAI-compatible; sin soporte documentado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT p50 entre 0,73 y 0,815 s en 8K a B=1..8; 224,5-568,5 tok/s agregados; conversión inicial ~90-150 s, arranque en caliente ~13-14 s con carga BAR4 WC a ~5,1 GiB/s.
- Relojes operativos: 1.100 MHz en prefill/visión y 1.350 MHz en decode, con guarda de asentamiento INA228 de 10 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Modalidad | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (esta variante) | 95,2B | 6,7B | 1M | imagen-texto-a-texto | mistral-5-ecosystem-open-weight-license | Tenstorrent Blackhole (C++20 bare-metal) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (upstream) | 95,2B | 6,7B | 1M | imagen-texto-a-texto | mistral-5-ecosystem-open-weight-license | stack estándar de Mistral AI |
| Alternativas MoE de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo de pesos abiertos, deben evaluarse sesgos de género, idioma y dominio antes de producción.
- Riesgo de alucinación: inherente a modelos de lenguaje; la ventana de 1M no elimina la necesidad de validación de hechos.
- Cobertura idiomática: no declarada; el caso más seguro es inglés, pero no está confirmado.
- Licencia: `mistral-5-ecosystem-open-weight-license` impone condiciones de uso (uso comercial posiblemente sujeto a términos específicos); debe revisarse el enlace de licencia antes de desplegar en producción.
- Plataforma altamente específica: solo funciona en Tenstorrent Blackhole QuietBox 2 con KMD ≥ 2.11.0; no es portable a CUDA ni a GPUs convencionales sin reempaquetado.
- Espacio en disco: ~125 GiB en modo Performance y ~225 GiB en modo Accuracy; planificar almacenamiento y tiempos de conversión (~90-150 s).
- Precisión: el modo Performance usa BFP4 en expertos enrutados, lo que puede degradar tareas sensibles a precisión; para producción crítica, evaluar Accuracy (All-BFP8).
- Métricas: solo se han reportado resultados de servicio (SPEED-Bench) y no de calidad; no se han presentado MMLU, HumanEval ni GSM8K.
- Repo grande en Hugging Face: 0,0 GB reportado; los pesos se descargan en tiempo de ejecución de la fuente upstream, con dependencia de red en el primer arranque.

## Enlaces

- Hugging Face: https://huggingface.co/moconnor/nemochonk-nano-95b-a7b-preview-qb2-regen
- Modelo base upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Código fuente C++20 y firmware (dentro del bundle): `extra_code/nemochonk_nano_95b_regen/`
- Imagen comparativa de rendimiento y calidad: `assets/summary_comparison_2x2.png`
