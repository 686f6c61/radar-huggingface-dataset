# MaklukGabut/GabutGPT-v3

## Resumen

GabutGPT-v3 (también llamado Billy) es un modelo de lenguaje de tipo GPT, decoder-only, de aproximadamente 50,1 millones de parámetros, desarrollado por MaklukGabut y entrenado desde cero para el idioma indonesio. Se trata de un modelo base (base model) sin ajuste por instrucciones, diseñado para continuar texto en lugar de seguir órdenes.

El modelo emplea una arquitectura Transformer decoder-only de 8 capas con `n_embd=640`, 10 cabezas de atención, SwiGLU, RMSNorm, QK-Norm y RoPE, con una longitud de contexto de 1024 tokens y un vocabulario de 16.384 tokens mediante BPE a nivel de byte. Se entrenó sobre aproximadamente 950 millones de tokens procedentes de CulturaX, FineWeb-2 y Wikipedia en indonesio.

Su relevancia radica en ser un ejemplo reproducible de entrenamiento desde cero de un modelo pequeño para un idioma de recursos medios como el indonesio, con scripts de entrenamiento, tokenizador y datos incluidos en el repositorio. No obstante, su tamaño reducido, el entrenamiento incompleto (menos de una época) y la ausencia de filtrado de spam limitan seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 8 capas, `n_embd=640`, 10 cabezas (`head_dim=64`), SwiGLU (`ffn_hidden=1728`), RMSNorm, QK-Norm, RoPE |
| Parametros totales | ~50,1 M (incluye embedding de tokens de 16.384 × 640, atado a la cabeza de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp16; el repositorio no publica variantes cuantizadas) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), librería PyTorch |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 8 capas con dimensión de embedding de 640, 10 cabezas de atención de dimensión 64, capa feed-forward SwiGLU con dimensión oculta 1728, normalización RMSNorm con QK-Norm y codificación posicional rotatoria (RoPE). La atención utiliza `scaled_dot_product_attention` de PyTorch, que selecciona automáticamente kernels Flash o memory-efficient. El vocabulario es de 16.384 tokens mediante BPE a nivel de byte, entrenado sobre las mismas fuentes de datos. Los tokens especiales incluyen `<|pad|>`, `<|eos|>`, `<|user|>`, `<|assistant|>`, `<|system|>` y `<|reserved0..2|>`, aunque los tokens de chat no tienen significado aprendido porque el entrenamiento solo usó texto plano.

Los datos de entrenamiento provienen de tres fuentes mezcladas round-robin con igual número de documentos por fuente: CulturaX (`id`), FineWeb-2 (`ind_Latn`) y Wikipedia (`20231101.id`). El conjunto de entrenamiento contiene 1.000.414.403 tokens y el de validación 5.080.083 tokens, dividido por hash de documento para evitar fugas. La limpieza incluyó normalización Unicode NFC, eliminación de líneas en blanco y descarte de documentos de menos de 200 caracteres o con menos del 70 % de letras y espacios; no se aplicó deduplicación ni filtrado de spam. El entrenamiento usó 65.536 tokens por iteración (batch 8 × acumulación de gradiente 8 × 1024), con LR pico de 5e-4, 400 iteraciones de calentamiento y decaimiento coseno hasta el 10 %. Se planeó 1 época (15.259 iteraciones), pero el último checkpoint guardado está en el paso 14.500 (~950 M de tokens, ~0,95 épocas). El throughput medio fue de ~22.000 tokens/s. La pérdida de validación final fue de 3,149 (perplejidad ≈ 23,3) y el BPB de 0,986.

## Capacidades

- Generación de texto en indonesio mediante continuación de texto (no es un asistente instruccional).
- Modelo base sin ajuste por instrucciones, sin RLHF ni DPO: no sigue órdenes ni mantiene diálogos.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al indonesio; el tokenizador no se entrenó para otros idiomas.
- No tiene visión, audio ni modo de razonamiento (thinking).
- Decodificación con muestreo configurable: temperatura 0,8, top-k 50, top-p 0,9, penalización de repetición 1,1, no-repeat 4-gram y caché KV.
- No carga con `transformers`; requiere los scripts incluidos en el repositorio (`generate_billy.py`).

## Casos de uso

- Experimentación educativa y de investigación: sirve para estudiar el entrenamiento desde cero de un modelo pequeño en un idioma de recursos medios, con scripts de tokenización, preparación de datos y entrenamiento reproducibles en el repositorio.
- Generación de texto sintético en indonesio para prototipos: puede producir continuaciones de texto fluido en indonesio para pruebas de pipelines de NLP, siempre que no se requiera precisión factual.
- Benchmark de referencia para modelos pequeños: su pérdida de validación y BPB publicados permiten comparar arquitecturas o tokenizadores propios en el mismo idioma.
- Pruebas de despliegue en CPU: con ~50 M de parámetros cabe en CPU sin GPU, por lo que es útil para validar infraestructura de inferencia (scripts, tokenizador, formato safetensors) antes de escalar a modelos mayores.
- Filtrado y análisis de spam: el propio autor incluye `spam_check.py`; el modelo puede usarse como caso de estudio de cómo el spam de apuestas presente en datos web sin filtrar se filtra en la salida.
- Fine-tuning como punto de partida: al ser un modelo base con licencia MIT, puede ajustarse para tareas concretas en indonesio (clasificación, resumen o continuación de dominio) en entornos con recursos limitados.
- Investigación sobre tokenización BPE a nivel de byte: el tokenizador incluido (4,63 caracteres por token, 1,55 tokens por palabra) puede reutilizarse o compararse en estudios de tokenización para indonesio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta pérdida de validación y BPB durante el entrenamiento:

| Paso | Pérdida de validación | BPB de validación |
|---|---|---|
| 0 | 9,823 | 3,074 |
| 250 | 5,784 | 1,810 |
| 1000 | 4,006 | 1,254 |
| 2000 | 3,733 | 1,168 |
| 4750 | 3,464 | 1,084 |
| 12000 | 3,173 | 0,993 |
| 13250 | 3,158 | 0,988 |
| 14500 (final) | 3,149 | 0,986 |

La pérdida de validación final es de 3,149 (perplejidad ≈ 23,3) y seguía mejorando lentamente al detenerse el entrenamiento. El registro de entrenamiento conservado está incompleto (cubre los pasos 0–4.760 y 11.520–13.320).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~50 M de parámetros en bf16/fp16 los pesos ocupan aproximadamente 100 MB, por lo que la huella es muy reducida.
- GPU recomendadas: no se especifican modelos concretos; el autor indica precisión bf16 en GPU Ampere o superiores y fp16 con GradScaler en otras GPU (por ejemplo, T4).
- Cabe en GPU de consumo y en CPU: el autor indica que no se requiere GPU y que el modelo es lo bastante pequeño para CPU.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere ejecutar `generate_billy.py` con PyTorch, tokenizers, safetensors y huggingface_hub.
- Latencia y throughput: no disponible para inferencia; el throughput de entrenamiento fue de ~22.000 tokens/s de media.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada. A continuación se comparan parámetros, contexto, licencia y disponibilidad con alternativas de tamaño similar, marcando como no disponible lo que no consta en la información:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GabutGPT-v3 | ~50,1 M | 1024 | MIT | Hugging Face (68 descargas, 0 likes) |
| GPT-2 (small, referencia) | ~124 M | 1024 | MIT | Hugging Face |
| Modelos indonesios de ~50 M | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Modelo pequeño y poco entrenado: 50 M de parámetros y menos de una época de datos; el texto suele ser fluido pero fabrica hechos con frecuencia. No debe usarse para nada factual.
- Spam de apuestas en línea: los datos web en bruto contienen spam de apuestas en indonesio y no se filtró. En una muestra del paso 12.000, el prompt "Indonesia adalah" produjo texto de sitios de apuestas, y este tipo de salida puede seguir apareciendo.
- Solo modelo base: sin ajuste por instrucciones, sin ajuste de seguridad y sin comportamiento de rechazo; puede reproducir sesgos y contenido inseguro presente en texto web.
- Solo indonesio: no se entrenó para otros idiomas y el tokenizador no está preparado para ellos.
- Contexto corto: 1024 tokens.
- Sin deduplicación ni filtrado de spam en los datos de entrenamiento.
- No es compatible con `transformers` ni con herramientas estándar de despliegue; requiere los scripts del repositorio.
- Entrenamiento incompleto: se detuvo en el paso 14.500 de los 15.259 planeados, y el registro de entrenamiento conservado está incompleto.
- Licencia MIT: permite uso comercial, pero las limitaciones de calidad y contenido descritas hacen desaconsejable su uso en producción sin filtrado y validación adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/MaklukGabut/GabutGPT-v3
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
