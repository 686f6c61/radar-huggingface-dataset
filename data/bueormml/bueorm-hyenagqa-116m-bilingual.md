# BueormML/Bueorm-HyenaGQA-116M-Bilingual

## Resumen

Bueorm-HyenaGQA-116M-Bilingual es un modelo de lenguaje fundacional (base model) bilingüe inglés/español desarrollado por BueormML, entrenado desde cero con una arquitectura híbrida que intercala convoluciones largas implícitas tipo Hyena con atención local causal mediante Grouped Query Attention (GQA). Con 117,11 millones de parámetros, está diseñado para equilibrar la calidad lingüística en ambos idiomas (50 % inglés / 50 % español medido en caracteres) y procesar contextos largos de hasta 8.192 tokens en entrenamiento y 12.288 tokens en inferencia, con crecimiento lineal en memoria sobre hardware asequible.

Su relevancia radica en que explora una alternativa a la atención completa cuadrática en un presupuesto de entrenamiento muy reducido (600 millones de tokens) y en hardware de gama media (2× NVIDIA T4 de 16 GB), lo que lo convierte en un caso de estudio útil para investigar arquitecturas híbridas de contexto largo y para experimentación con modelos pequeños bilingües. Es un modelo base preentrenado con objetivo de predicción del siguiente token, sin etapa de ajuste supervisado (SFT) ni alineación, por lo que no está pensado para seguir instrucciones de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: `[HyenaConv, HyenaConv, LocalGQA] × 6` (18 capas: 12 bloques Hyena + 6 bloques Local GQA) |
| Parametros totales | 117.109.632 (117,11 M), embeddings de entrada y salida atados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en entrenamiento; 12.288 tokens en inferencia (extrapolación verificada) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) y español (es), con tokens especiales de idioma `<en>` y `<es>` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), con `config.json`, `tokenizer.json` y `modeling_hyena_localgqa.py` en el repositorio |

Datos adicionales de arquitectura: vocabulario de 4.160 tokens (Byte-Level BPE, 4.096 BPE + 10 especiales, redondeado a múltiplo de 64, sin `<unk>`), `d_model` de 640, MLP SwiGLU (640 → 2.560 → 640, sin sesgos), GQA con 8 cabezas Q y 2 cabezas KV (`head_dim` = 64), QK-RMSNorm, RoPE con theta = 100.000 y ventana causal local de 256 tokens. Dropout desactivado (0,0) durante el preentrenamiento.

## Arquitectura y entrenamiento

El modelo sigue un patrón intercalado de tres bloques por ciclo repetido seis veces. Los bloques Hyena (`HyenaConvBlock`) aplican Pre-RMSNorm, una proyección en tres ramas, una `Conv1d` causal depthwise con kernel de tamaño 3, un filtro largo implícito dependiente de posición con ventana exponencial implementado mediante convolución por FFT en FP32, compuertas SiLU y conexión residual. Los bloques de atención (`LocalGQABlock`) aplican Pre-RMSNorm, GQA con 8 cabezas de consulta y 2 de clave/valor, QK-RMSNorm, RoPE y una ventana causal local de 256 tokens, con coste O(L·W) en lugar de O(L²). Esta combinación busca capturar dependencias de largo alcance mediante las convoluciones Hyena y dependencias locales precisas mediante la atención, manteniendo un coste de memoria lineal respecto a la longitud de secuencia.

El entrenamiento consumió 600 millones de tokens en 2.288 pasos con batch efectivo de 262.144 tokens por paso, con un currículo en dos fases: la fase 1 (70 %, 420 M tokens) usó contexto progresivo de 512 → 1.024 → 2.048 tokens con empaquetado de documentos; la fase 2 (30 %, 180 M tokens) usó contexto de 8.192 tokens combinando documentos largos naturales y secuencias sintéticas de recuperación tipo Needle-in-a-Haystack. Las fuentes fueron `HuggingFaceFW/fineweb-edu` (sample-10BT) y `wikimedia/wikipedia` (20231101.en) para inglés, y `HuggingFaceFW/fineweb-2` (spa_Latn) y `wikimedia/wikipedia` (20231101.es) para español, con un balance de aproximadamente 972 M de caracteres por idioma. Se entrenó en 2× NVIDIA T4 (16 GB) con DDP (`torchrun`), precisión mixta FP16 con pesos maestros y FFT en FP32, optimizador AdamW (β1 = 0,9, β2 = 0,95, weight decay 0,1 en matrices), warmup lineal de 2.000 pasos hasta un pico de 6e-4 y decaimiento coseno hasta el 5 % (3e-5). No se documenta RLHF, DPO ni SFT.

## Capacidades

- Generación de texto autorregresiva (predicción del siguiente token) en inglés y español, con etiquetas de idioma explícitas `<en>` y `<es>`.
- Modelado de contexto largo: ventana de entrenamiento de 8.192 tokens y extrapolación verificada a 12.288 tokens con logits finitos (sin NaN ni Inf).
- Recuperación en contexto largo (Needle-in-a-Haystack) en fase de preentrenamiento: el modelo reconoce la estructura de respuesta (`<sep>` → salida `<eos>`), aunque requiere SFT para copiar valores arbitrarios de forma fiable.
- Capacidad de modelado de lenguaje base: perplejidad de validación de 15,98, útil como punto de partida para fine-tuning.
- Tokens especiales de estructura conversacional (`<user>`, `<assistant>`, `<sep>`, `<needle>`), pensados para facilitar etapas posteriores de ajuste.
- No soporta de forma nativa tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (no es un modelo instruct).

## Casos de uso

- Fine-tuning para clasificación y etiquetado de texto bilingüe: al ser un modelo base con 117 M de parámetros y licencia Apache 2.0, se puede ajustar con recursos modestos para tareas como análisis de sentimiento o detección de idioma en corpus mixtos inglés/español.
- Investigación en arquitecturas híbridas de contexto largo: sirve como banco de pruebas reproducible para comparar Hyena + GQA local frente a transformers con atención completa, dado que el código de modelado (`modeling_hyena_localgqa.py`) y la configuración están publicados.
- Experimentos de extrapolación de contexto: su capacidad verificada de pasar de 8.192 a 12.288 tokens lo hace adecuado para estudiar técnicas de extensión de contexto y su impacto en la perplejidad.
- Generación de texto en entornos con VRAM limitada: con 117 M de parámetros en FP16 ocupa aproximadamente 0,23 GB de pesos, por lo que puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 o superiores) o incluso en CPU para pruebas.
- Base para modelos conversacionales pequeños bilingües: los tokens `<user>`, `<assistant>` y `<sep>` permiten una etapa corta de SFT para obtener un asistente básico en español e inglés con baja latencia.
- Prototipado de búsqueda y recuperación en documentos largos: la ventana de 12.288 tokens permite experimentar con tareas de question answering sobre documentos extensos antes de escalar a modelos mayores.
- Educación y divulgación: al estar entrenado desde cero con presupuesto y hardware documentados, es un ejemplo didáctico completo de pipeline de preentrenamiento (tokenizador, currículo, DDP en T4, métricas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de entrenamiento y validación:

| Métrica | Valor |
|---|---|
| Train loss final (paso 2.287, fase P2-8192) | 1,9267 |
| Validation loss final | 2,7716 |
| Validation perplexity (PPL) | 15,98 |
| Extrapolación a 12.288 tokens | Verificada (logits finitos, sin NaN/Inf) |
| Throughput promedio en 2× NVIDIA T4 | ~16.500 – 18.270 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,23 GB en FP16 para los pesos (117 M × 2 bytes); en FP32, unos 0,47 GB. La memoria adicional depende de la longitud de contexto y del coste de las FFT en FP32 de los bloques Hyena.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en FP16; el autor entrenó en 2× NVIDIA T4 (16 GB), por lo que T4, RTX 3060, RTX 4090, A100 o H100 son más que suficientes para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) e incluso en GPUs de portátil con 4 GB o más.
- Opciones de despliegue: el repositorio proporciona carga directa con PyTorch, `safetensors`, `tokenizers` y `huggingface_hub` mediante el módulo `modeling_hyena_localgqa.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no existir pesos GGUF publicados, estas herramientas no son utilizables sin conversión previa.
- Latencia y throughput: el autor reporta ~16.500 – 18.270 tokens/s durante el entrenamiento en 2× T4; no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bueorm-HyenaGQA-116M-Bilingual | 117,11 M | 8.192 (entrenamiento) / 12.288 (inferencia) | Híbrida Hyena + GQA local | Apache 2.0 | Hugging Face (repo propio, 0 descargas) |
| GPT-2 (small) | 124 M | 1.024 | Transformer con atención completa | MIT | Ampliamente disponible |
| SmolLM-135M | 135 M | 2.048 | Transformer (Llama-like) | Apache 2.0 | Hugging Face |
| Pythia-160M | 162 M | 2.048 | Transformer (GPT-NeoX) | Apache 2.0 | Hugging Face |

La principal diferencia frente a estos modelos de tamaño comparable es la ventana de contexto (hasta 12.288 tokens frente a 1.024–2.048) y el uso de convoluciones Hyena con FFT en lugar de atención completa, lo que reduce el coste de memoria en secuencias largas. No se dispone de benchmarks comparativos publicados que permitan contrastar calidad lingüística con estas alternativas.

## Limitaciones y advertencias

- Es un modelo base preentrenado sin SFT ni alineación: no sigue instrucciones de forma fiable y puede producir texto incoherente o repetitivo en formato conversacional.
- Riesgo de alucinación alto en tareas de recuperación o factuales, dado el reducido presupuesto de entrenamiento (600 M tokens) y la ausencia de ajuste.
- En pruebas zero-shot de Needle-in-a-Haystack el modelo reconoce la estructura de respuesta pero no copia valores arbitrarios con fiabilidad; se requiere SFT para ello.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; al entrenarse sobre FineWeb-Edu, FineWeb-2 y Wikipedia, hereda los sesgos de esas fuentes.
- Limitaciones de idioma: solo inglés y español; no se garantiza un rendimiento correcto en otros idiomas aunque el tokenizador BPE pueda codificarlos.
- Limitaciones de contexto: la ventana de entrenamiento es de 8.192 tokens; la extrapolación a 12.288 está verificada solo en cuanto a estabilidad numérica, no a calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el autor no impone restricciones adicionales documentadas.
- Caveats para producción: no hay integraciones con servidores de inferencia estándar (vLLM, TGI, llama.cpp), no existen pesos cuantizados publicados y el modelo tiene 0 descargas y 0 likes, por lo que no cuenta con validación comunitaria.
- El repositorio incluye una petición de apoyo económico en la model card; no afecta a la licencia pero conviene tenerlo en cuenta al citar el proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/BueormML/Bueorm-HyenaGQA-116M-Bilingual
- Web del autor: https://bueorm.netlify.app
- FineWeb-Edu (dataset de entrenamiento): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineWeb-2 (dataset de entrenamiento): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Wikipedia en inglés (20231101.en): https://huggingface.co/datasets/wikimedia/wikipedia
- Wikipedia en español (20231101.es): https://huggingface.co/datasets/wikimedia/wikipedia
