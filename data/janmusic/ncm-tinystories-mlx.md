# janmusic/ncm-tinystories-mlx

## Resumen

NCM-TinyStories-89M-Upstream-MLX es la conversión a formato MLX del checkpoint TinyStories de Next-Concept Modeling (NCM), desarrollado originalmente por HazyResearch (Hermann Kumbong) y portado a Apple Silicon por el usuario janmusic. NCM es una arquitectura de generación de texto no autorregresiva que escribe de grueso a fino: en lugar de predecir un token por llamada, cada llamada del generador predice un nivel completo de códigos latentes discretos en paralelo, de modo que el modelo completo realiza 11 llamadas al generador (más un nivel 0 muestreado de un unigram almacenado) para producir una secuencia de hasta 128 tokens.

El modelo es un transformer de 12 bloques con anchura 768, 12 cabezas y atención diagonal por bloques, con cabezas de salida atadas al codebook, y un codec separado (encoder de lookup, GroupNorm, remuestreo aprendido del nivel 0 y un bloque decodificador) que traduce entre tokens y latentes. Está entrenado sobre el dataset TinyStories (texto narrativo infantil en inglés) y es un modelo de investigación sin condicionamiento: genera de forma incondicional a partir de un prefijo de un solo token.

La relevancia de esta ficha es doble: por un lado, documenta una arquitectura alternativa al transformer autorregresivo clásico (decodificación paralela por niveles); por otro lado, es un ejemplo práctico de portabilidad de pesos entre PyTorch y MLX con paridad verificada. El repositorio ocupa 0,5 GB y el checkpoint contiene 88.605.707 valores float32 en el generador y 36.434.816 en el codec.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo con Next-Concept Modeling (NCM), 12 bloques, anchura 768, 12 cabezas, atención diagonal por bloques, cabezas de salida atadas al codebook; codec separado con encoder de lookup, GroupNorm, remuestreo aprendido del nivel 0 y un bloque decodificador |
| Parámetros totales | 88.605.707 en el generador (float32) + 36.434.816 en el codec (float32) + 4.096 en el unigram del nivel 0 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128 posiciones de token; jerarquía de 12 niveles con longitudes 1, 8, 16, 24, 32, 40, 52, 64, 76, 92, 108, 128 |
| Tipos de cuantización | No disponible (la conversión es float32 a float32, sin cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors para MLX (conversión sin pérdida float32 a float32) |

## Arquitectura y entrenamiento

NCM sustituye la decodificación token a token por una decodificación jerárquica de códigos latentes discretos. El generador, un transformer de 12 bloques con anchura 768 y 12 cabezas, emplea atención diagonal por bloques y cabezas de salida atadas al codebook. El codec (encoder de lookup, GroupNorm, remuestreo aprendido del nivel 0 y un bloque decodificador) convierte entre tokens BPE y los latentes discretos. La generación recorre 12 niveles: el nivel 0 se muestrea de un unigram almacenado y los 11 niveles restantes los predice el generador en paralelo, cada uno con una longitud creciente (1, 8, 16, 24, 32, 40, 52, 64, 76, 92, 108, 128). El tokenizador es un BPE de 8.192 tokens con hasta 128 posiciones.

El entrenamiento se realizó sobre el dataset TinyStories (roneneldan/TinyStories), un corpus de narrativa infantil en inglés. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esa información no está disponible en el material proporcionado. La innovación técnica principal es la decodificación paralela por niveles con cuantización vectorial residual, que reduce el número de llamadas al modelo por secuencia generada. El modelo es incondicional: no admite prompts de condicionamiento, solo un prefijo de un token.

## Capacidades

- Generación de texto no autorregresiva de grueso a fino: produce una secuencia completa en 11 llamadas al generador, con refinamiento progresivo por niveles.
- Decodificación paralela por niveles con cuantización vectorial residual (residual-vector-quantization) sobre latentes discretos.
- Generación incondicional a partir de un prefijo de un solo token; no soporta condicionamiento por prompt.
- Tokenizador BPE de 8.192 tokens y ventana de hasta 128 posiciones.
- Capacidad de inspección intermedia: la opción `--levels` imprime la decodificación del latente acumulado tras cada nivel (el texto intermedio puede ser incoherente y no constituye una traza de razonamiento).
- Muestreo con temperatura (por defecto 1.0) y nivel 0 muestreado del unigram almacenado.
- Ejecución en GPU de Apple Silicon vía Metal, con opción de ejecución en CPU (`--cpu`).
- Sin soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en arquitecturas no autorregresivas: el modelo permite reproducir y estudiar la decodificación paralela por niveles frente a la generación autorregresiva clásica, usando el replay demo para inspeccionar el refinamiento nivel a nivel.
- Validación de portabilidad PyTorch a MLX: sirve como caso de referencia para verificar paridad numérica entre implementaciones (el informe de paridad documenta diferencias máximas de 2,9e-6 en embeddings del codec y 0,10 en logits fp32).
- Docencia y divulgación: al ser un modelo pequeño (0,5 GB) entrenado sobre TinyStories, es adecuado para explicar generación de lenguaje, cuantización vectorial y decodificación jerárquica en un entorno controlado.
- Pruebas de inferencia en Apple Silicon: permite medir latencia y throughput en GPU Metal (39,8 ms p50 por lote de 1 en M5 Pro) sin depender de PyTorch ni de CUDA.
- Generación de narrativa corta en inglés: produce historias infantiles sencillas de hasta 128 tokens, útil para prototipos de generación de cuentos o datasets sintéticos de texto simple.
- Benchmarking de decodificación especulativa y paralela: el modelo sirve para comparar estrategias de decodificación por niveles frente a decodificación token a token en términos de llamadas al modelo y latencia.
- Reproducción de experimentos: el script de conversión con revisión fijada y comprobación SHA-256 permite reconstruir el checkpoint desde la release original de HazyResearch para replicar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye datos de paridad y velocidad:

| Comprobación | Resultado |
|---|---|
| Pre-tokenización BPE, ids y round trip (13 casos) | idénticos |
| Embedding del codec, diferencia absoluta máxima | 2,9e-6 |
| Códigos del codec desde entradas reales | 97,4–100 % por nivel (cascadas de casi-empate) |
| Logits por nivel, fp32, diferencia absoluta máxima | 0,10 sobre escala de hasta 853 (1,2e-4 relativo) |
| Misma comprobación en fp64 exacto | 3,2e-10 |
| Generación greedy, códigos y texto decodificado | idénticos, 8/8 muestras |

| Latencia p50 / p95 (ms) | Lote 1 | Lote 16 |
|---|---:|---:|
| MLX, GPU Metal (M5 Pro, 64 GB, MLX 0.32.3) | 39,8 / 40,8 | 519 / 742 |
| PyTorch upstream, CPU | 280 / 290 | 3.883 / 4.076 |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 500,2 MB en float32 (excluyendo tokenizador y metadatos); en memoria unificada de Apple Silicon se recomienda al menos 2 GB libres para el modelo y buffers de inferencia.
- GPU recomendadas: Apple Silicon con Metal (medido en M5 Pro de 64 GB); no requiere GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; también puede ejecutarse en CPU con `--cpu`.
- Opciones de despliegue: `ncm-mlx` 0.4.0 (Python 3.12, Apple Silicon) mediante `python -m ncm_mlx official generate`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,8 ms p50 y 40,8 ms p95 por lote de 1 en GPU Metal; 519 ms p50 y 742 ms p95 por lote de 16; en CPU PyTorch upstream, 280 ms p50 por lote de 1 y 3.883 ms p50 por lote de 16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NCM-TinyStories-89M-Upstream-MLX | 88,6 M (generador) + 36,4 M (codec) | 128 tokens | No autorregresivo, decodificación paralela por niveles | MIT | Hugging Face, MLX |
| Checkpoint original HazyResearch NCM TinyStories | 88,6 M (generador) + 36,4 M (codec) | 128 tokens | No autorregresivo, PyTorch | MIT | Hugging Face (`hazyresearch/ncm-checkpoints`) |
| Transformers autorregresivos pequeños tipo GPT-2 small | 124 M | 1.024 tokens | Autorregresivo token a token | MIT | Amplia disponibilidad |

No se dispone de datos de benchmarks comparativos de calidad entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación sin condicionamiento: no acepta prompts; solo genera de forma incondicional desde un prefijo de un token, lo que limita su uso como asistente o generador guiado.
- Entrenado exclusivamente sobre TinyStories en inglés: el vocabulario y el estilo están acotados a narrativa infantil simple; no es adecuado para texto técnico, multilingüe ni de dominio general.
- Ventana de contexto de solo 128 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Riesgo de alucinación y de texto incoherente, especialmente en los niveles intermedios de refinamiento; la propia model card advierte que el texto intermedio no es una traza de razonamiento.
- Sin datos publicados sobre sesgos; al entrenarse sobre un corpus sintético infantil en inglés, cabe esperar sesgos de dominio y de estilo no caracterizados.
- La licencia MIT permite uso comercial, pero el modelo no está pensado para producción: es un artefacto de investigación y su calidad de generación no está evaluada con benchmarks estándar.
- Requiere Apple Silicon y `ncm-mlx` 0.4.0 (Python 3.12); no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- El muestreo no greedy no coincide muestra a muestra con PyTorch upstream porque usa el generador de números aleatorios de MLX.
- El port no está afiliado ni respaldado por HazyResearch; los pesos originales son de HazyResearch (Copyright (c) 2025 Hermann Kumbong).

## Enlaces

- Hugging Face: https://huggingface.co/janmusic/ncm-tinystories-mlx (redirige a `janmusic/NCM-TinyStories-89M-Upstream-MLX`)
- Checkpoints originales de HazyResearch: https://huggingface.co/hazyresearch/ncm-checkpoints
- Paper NCM (Kumbong et al., arXiv:2610.14162): https://arxiv.org/abs/2610.14162
- Código original de HazyResearch: https://github.com/HazyResearch/ncm
- Port MLX en GitHub: https://github.com/janmus1c/ncm-mlx
- Informe de paridad: https://janmus1c.github.io/ncm-mlx/official-checkpoints/
- Demo de replay: https://huggingface.co/spaces/janmusic/NCM-Refinement-Replay
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
