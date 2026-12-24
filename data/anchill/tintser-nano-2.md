# AnChill/Tintser-Nano-2

## Resumen
Tintser Nano 2.0 es un modelo de lenguaje vietnamita de escala extrema (~0,76 millones de parámetros) desarrollado por AnChill (Tintser AI) y publicado en formato GGUF para su uso con llama.cpp. Se trata de un experimento de transparencia de proceso: el autor documenta de forma abierta el entrenamiento desde cero, la cuantización y los resultados obtenidos, incluyendo sus limitaciones. La arquitectura es de tipo GPT-2 clásica (LayerNorm, embeddings posicionales aprendidos, FFN con GELU y self-attention causal), con 7 capas, dimensión 64 y ventana de contexto de 512 tokens.

La relevancia del modelo es metodológica, no práctica: sirve como referencia para comprender el flujo completo de entrenamiento, SFT, exportación a GGUF y cuantización con llama.cpp en un tamaño que cabe en cualquier máquina. El propio autor lo califica explícitamente de experimental, sin suficientes épocas, y advierte de que no debe usarse como asistente de chat en producción. El repositorio incluye múltiples cuantizaciones (F32, F16, Q8_0, Q5_0/Q5_1, Q4_0/Q4_1) y checkpoints en PyTorch para reanudar o reconvertir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 style (transformer decoder-only: LayerNorm eps 1e-5, learned positional embedding, GELU FFN, causal self-attention) |
| Parametros totales | 762.752 (incluyendo `head.weight` atado a `tok_emb.weight`); 574.784 según metadatos del Hub (sin contar cabeza atada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`seq_len`) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q5_0, Q5_1, Q4_0, Q4_1 (más `q2_k` / `q3_k_s` nominales, no reales de 2/3 bits) |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`arch = gpt2`) y PyTorch (`.pt` checkpoint completo) |

Otros detalles de la arquitectura: `d_model` = 64, `n_layer` = 7, `n_head` = 4 (`head_dim` = 16), `n_ff` = 256, vocabulario de 3000 tokens (BPE byte-level estilo GPT-2, 2743 merges). Token especial únicamente `<eos>` = id 0; no hay BOS, pad ni unk.

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de estilo GPT-2 de tamaño ultrapequeño: 7 capas, dimensión 64, 4 cabezas de atención (16 dimensiones por cabeza), FFN de 256 unidades con activación GELU, normalización LayerNorm con épsilon 1e-5 y embeddings posicionales aprendidos (no rotatorios). El vocabulario es de 3000 tokens con un tokenizer BPE byte-level de 2743 merges entrenado específicamente para vietnamita.

El entrenamiento se realizó desde cero (no es un fine-tuning) y se completó con una fase de SFT de chat sobre el conjunto `Nano_SFT_Final` (51.135 muestras) combinado con `generalization_lite` repetido 5 veces (55.327 líneas totales). El checkpoint publicado corresponde al paso 600, con `val_loss` 4.4856, lo que equivale a aproximadamente 0,18 épocas: el autor señala explícitamente que está "sin suficientes épocas". No se reporta uso de RLHF, DPO ni decodificación especulativa.

En cuanto a la exportación a GGUF, se usó `gguf-py` y `llama.cpp b13559` para la cuantización. Debido a que `d_model` = 64 no es múltiplo de 256, la mayoría de tensores no son elegibles para K-quant y caen a formatos Q4_0/Q5_0/Q8_0; por eso los archivos etiquetados como `q2_k` y `q3_k_s` son en realidad mezclas (~7,48 BPW) y no cuantizaciones reales de 2 o 3 bits, y el autor los marca con el sufijo `NOMINAL` en una carpeta experimental.

## Capacidades
- Generación de texto en vietnamita con formato de chat concreto `User: ...\nAssistant: ...`.
- Conversación de un solo turno en la práctica; el autor no reporta funcionamiento fiable en multiturno.
- Capacidad de continuar texto tras un prefijo, útil para pruebas de tokenización y generación determinista.
- Soporte de cuantización y ejecución con llama.cpp (llama-cli, llama-completion, llama-perplexity).
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, thinking mode ni capacidades multilingües más allá del vietnamita.
- Su utilidad real es pedagógica: sirve como ejemplo mínimo reproducible del pipeline de entrenamiento, SFT, exportación a GGUF y cuantización.

## Casos de uso
- Docencia de pipelines de entrenamiento: sirve como ejemplo mínimo (0,76 M de parámetros, ~0,8 MB) para ilustrar el ciclo completo desde un transformer GPT-2 hasta GGUF cuantizado y medido con `llama-perplexity`. Es adecuado porque el autor documenta todas las decisiones y artefactos.
- Validación de flujos de exportación a GGUF: permite verificar la coincidencia de token IDs entre `tokenizers` y `llama-tokenize`, y de las salidas greedy entre PyTorch y llama.cpp. Es útil porque el modelo es tan pequeño que las cuantizaciones y comparaciones se ejecutan en segundos.
- Estudio de cuantización en modelos diminutos: permite medir el impacto de Q8_0, Q5_0/1 y Q4_0/1 sobre perplexity y estabilidad de salida cuando `d_model` no es múltiplo de 256, un caso de borde poco frecuente en la literatura.
- Experimentos de tokenización para vietnamita: su vocabulario BPE de 3000 tokens sobre vietnamita es un banco de pruebas para estudiar compresión y comportamiento del tokenizer en un idioma de baja densidad de recursos.
- Pruebas de integración con llama.cpp en entornos sin GPU: con menos de 2 MB y contexto de 512 tokens, se puede cargar y ejecutar en cualquier máquina como test de humo de una instalación de llama.cpp o Ollama.
- Reproducción de SFT con presupuesto mínimo: el checkpoint incluye el optimizador y el script de chat en PyTorch, lo que permite reanudar el entrenamiento (por ejemplo, completar épocas) como experimento académico de bajo coste.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplexity F32 | 146.12 |
| Perplexity F16 | 146.12 |
| Perplexity Q8_0 | 145.81 |
| Perplexity Q5_0 | 146.36 |
| Perplexity Q5_1 | 145.43 |
| Perplexity Q4_0 | 149.33 |
| Perplexity Q4_1 | 149.78 |
| Perplexity Q2_K / Q3_K nominal | 147.90 |
| Benchmark chat 2.0 (4 grupos × 25 prompts) | 0/100 prompts cumplen criterio |
| VMLU | 28.76 % (mayoría 27.15 %) |
| VSFC | 78.77 % |
| VSMEC | 23.03 % (mayoría 31.20 %) |
| val_loss (step 600) | 4.4856 |

La perplexity se midió con `llama-perplexity` sobre un extracto de 82 pasajes (12.750 caracteres) de `generalization_lite/train.jsonl`. Las métricas de clasificación (VMLU, VSFC, VSMEC) son datos secundarios que el propio autor relativiza, ya que el modelo está diseñado como chat.

## Requisitos de hardware
- VRAM estimada: menos de 10 MB para los GGUF cuantizados (0,66–0,84 MB) y ~2,5 MB para F32; el mayor consumo proviene del contexto (512 tokens) y del propio runtime.
- GPU recomendadas: cualquier GPU sirve; no requiere A100, H100 ni RTX 4090. Funciona igual de bien en CPU.
- Cabe en cualquier GPU de consumo, incluso integradas, y en Raspberry Pi o microcontroladores con llama.cpp compilado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-completion`, `llama-perplexity`), `llama-quantize`; el formato GGUF es compatible con Ollama, aunque el autor no lo documenta; también ejecutable en PyTorch con `torch` y `tokenizers` mediante `pytorch/chat_tintser_nano.py`.
- Latencia y throughput: no se han publicado cifras. Con este tamaño, la generación es prácticamente instantánea en cualquier hardware moderno, pero no hay mediciones documentadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tintser Nano 2.0 | ~0,76 M | 512 | vietnamita | Apache 2.0 | Hugging Face (GGUF + PyTorch) |
| TinyLlama 1.1B | 1,1 B | 2048 | inglés (principal) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5 B | 32 768 | multilingüe (incl. vietnamita) | Apache 2.0 | Hugging Face |
| GPT-2 pequeño | ~124 M | 1024 | inglés | no disponible (uso libre) | Hugging Face |

Los tres comparables son entre dos y tres órdenes de magnitud mayores en parámetros. Tintser Nano 2.0 no tiene un par directo en el ecosistema; el modelo más cercano por tamaño sería alguna variante minúscula tipo "nanoGPT", pero no existen benchmarks públicos comparables en vietnamita.

## Limitaciones y advertencias
- Entrenamiento incompleto: 600 pasos de SFT equivalen a ~0,18 épocas sobre 55 000 muestras; el autor reporta salidas repetitivas y sin sentido.
- Benchmark de chat 2.0: 0/100 prompts cumplen criterio.
- Conocimiento casi nulo: con 0,76 M de parámetros no se debe esperar razonamiento, conocimiento factual ni matemáticas.
- Idioma único: solo vietnamita; no hay soporte para castellano ni otros idiomas.
- Contexto muy corto (512 tokens) y formato de prompt fijo (`User: ...\nAssistant: ...`), sin BOS y con `<eos>` = id 0.
- Cuantizaciones Q2_K y Q3_K_NOMINAL no son reales de 2/3 bits y no deben tomarse como tales.
- Riesgo alto de alucinación y de repetición: no es apto para producción ni para atención al cliente, RAG ni agentes.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja su uso en producción por calidad insuficiente.
- No se reporta sesgo lingüístico específico, aunque la ausencia de datos masivos implica un sesgo implícito hacia los patrones del corpus SFT usado.

## Enlaces
- Hugging Face: https://huggingface.co/AnChill/Tintser-Nano-2
- Imagen de benchmark https://cdn-uploads.huggingface.co/production/uploads/6a657abbdb1f118750893996/QWew_BVD8EknzJiaxk0XE.png
- llama.cpp (motor de ejecución y cuantización): https://github.com/ggml-org/llama.cpp
- Tokenizers (BPE): https://huggingface.co/docs/tokenizers
- No se han publicado papers, blogs ni demos adicionales en la información disponible.
