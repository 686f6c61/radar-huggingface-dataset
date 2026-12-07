# dihazkawsar/Ember-1-Preview

## Resumen

Ember 1 Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el usuario independiente dihazkawsar y publicado en Hugging Face bajo licencia MIT. Se trata de una implementación desde cero en PyTorch limpio de la arquitectura DeepSeek-V4.1-Flash a una escala reducida y accesible para investigación, con aproximadamente 438M de parámetros entrenados (504M en la exportación BF16 con pesos destrabados). El modelo es text-only y está entrenado únicamente en inglés.

Su relevancia radica en que replica las innovaciones arquitectónicas del flagship DeepSeek-V4.1-Flash (atención dispersa comprimida CSA2, memorias condicionales Engram, hiper-conexiones mHC, MoE sin pérdida auxiliar y cuantización FP4 del KV-cache con QAT) en un tamaño que cabe en hardware de consumo. Esto lo convierte en una plataforma útil para estudiar y validar estas técnicas antes de escalar a modelos mayores.

El modelo es una base preentrenada (Stage 1) con una ventana de contexto entrenada de 2.048 tokens, aunque la arquitectura está diseñada para alcanzar 1.048.576 tokens mediante YaRN en una futura Stage 2. Se distribuye en safetensors BF16 y cuenta con una familia de cuantizaciones GGUF (de 1-bit a 16-bit) en un repositorio complementario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV41ForCausalLM (`deepseek_v41`, text-only), Causal Encoder-Decoder con CSA2 |
| Parametros totales | 437,89M entrenados; 504,08M en exportación BF16 destrabada |
| Parametros activos | 4 expertos enrutados + 1 compartido por token (63+1 MoE) |
| Longitud de contexto | 2.048 tokens entrenados (Stage 1); diseño para 1.048.576 tokens vía YaRN en Stage 2 |
| Tipos de cuantizacion | GGUF de 1-bit a 16-bit (IQ1_S a BF16, 10 cuantizaciones verificadas); FP4 KV-cache QAT nativo |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), GGUF (repositorio complementario) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Causal Encoder-Decoder de 12 capas (6 encoder + 6 decoder) con hidden size de 512. La atención CSA2 (Compressed Sparse Attention 2) opera con 8 cabezas (head_dim 64, rope_head_dim 32), ventana deslizante de 128 y ratios de compresión variables. Las capas 2-5 comprimen estados KV globales 2x y destilan un Indexer disperso de 4 cabezas (top-k 256) mediante divergencia KL; las capas 6-11 reutilizan los KV comprimidos y los índices dispersos. El modelo incorpora 4-stream Single-Pass mHC (hiper-conexiones con Sinkhorn-Knopp FP32 de 20 iteraciones), memorias condicionales Engram en las capas 1 y 4 (n-gramas N=2..4 con tablas hash de ~937k filas) y un MoE de 63 expertos enrutados + 1 compartido con enrutamiento sqrtsoftplus y sesgo dinámico sin pérdida auxiliar. El KV-cache usa cuantización FP4 E2M1 con escalado E4M3 por bloque de 16 canales, con QAT activo desde el primer paso.

El entrenamiento se realizó sobre 1.000.079.360 tokens (1.0B) en 3.815 pasos, con una pérdida de validación final de 3,0033 (perplejidad 21,34 verificada en llama.cpp). Los datasets utilizados son FineWeb-Edu, OpenCoder fineweb-code-corpus, codeparrot-clean, finemath y smollm-corpus. El tokenizador es el BPE de DeepSeek-V4.1 con 129.280 tokens. La ventana de entrenamiento fue de 2.048 tokens con `use_yarn = False`; no se incluyeron pesos DSpark/MTP en esta exportación (reservados para Stage 2).

## Capacidades

- Generación de texto en inglés: modelo base de lenguaje con capacidad de continuación y generación condicionada.
- Razonamiento y código: entrenado sobre corpus de código (opc-fineweb-code-corpus, codeparrot-clean) y matemáticas (finemath).
- Memoria condicional Engram: recuperación determinista de n-gramas mediante tablas hash, útil para patrones repetitivos y consistencia léxica.
- Eficiencia de contexto: la atención CSA2 con índice disperso permite manejar ventanas largas con menor coste de KV-cache, aunque el contexto entrenado es de 2.048 tokens.
- Cuantización FP4 del KV-cache: reduce el coste de memoria en inferencia con pérdida mínima por QAT.
- No se ha verificado soporte de tool calling, function calling, agentes ni capacidades multimodales (visión o audio) en la información disponible.
- Capacidad multilingüe limitada: solo inglés declarado.

## Casos de uso

- Investigación de arquitecturas MoE a pequeña escala: permite estudiar el comportamiento de enrutamiento 63+1, sqrtsoftplus y sesgo dinámico sin pérdida auxiliar en un modelo que cabe en una GPU de consumo.
- Validación de atención CSA2: útil para experimentar con compresión de KV e indexación dispersa y medir su impacto en perplejidad y latencia antes de escalar.
- Estudio de memorias Engram: permite analizar cómo las tablas hash de n-gramas afectan a la coherencia en dominios con vocabulario repetitivo (código, fórmulas).
- Despliegue en CPU con llama.cpp u Ollama: las cuantizaciones GGUF (desde IQ1_S de 164,9 MiB) permiten ejecutar el modelo en equipos sin GPU a 50-71 tok/s.
- Fine-tuning experimental: al ser una base preentrenada de 438M con licencia MIT, sirve como punto de partida para adaptaciones de dominio en inglés con recursos limitados.
- Pruebas de cuantización FP4 en producción: el KV-cache FP4 con QAT nativo permite evaluar el impacto de esta técnica en calidad y memoria en pipelines reales.
- Educación y divulgación: implementación desde cero en PyTorch limpio que documenta cada innovación de DeepSeek-V4.1-Flash de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación final de 3,0033 (perplejidad 21,34) y una velocidad de 50-71 tok/s en CPU con cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo BF16 de 504M parámetros ocupa aproximadamente 1,0 GB en disco; en FP16/BF16 requiere ~1 GB de VRAM, y las cuantizaciones GGUF reducen esto hasta ~165 MiB (IQ1_S).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este tamaño y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama, Unsloth; el repositorio GGUF complementario incluye 10 cuantizaciones verificadas.
- Latencia y throughput: 50-71 tok/s en CPU según el autor con cuantizaciones GGUF; no se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ember 1 Preview | 438M (504M BF16) | 2.048 (diseño 1M) | MIT | Hugging Face, GGUF |
| SmolLM2-360M | 360M | 8.192 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face |
| DeepSeek-V4.1-Flash | 552B (flagship) | 1M | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos para Ember 1 Preview, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo base preentrenado: no ha pasado por RLHF ni DPO, por lo que puede generar contenido incoherente o inapropiado sin fine-tuning adicional.
- Riesgo de alucinación elevado: con solo 1.000M de tokens de entrenamiento, la cobertura de conocimiento es limitada.
- Contexto entrenado corto: 2.048 tokens; el soporte de 1M tokens es solo arquitectónico y no está validado en esta exportación.
- Solo inglés: no soporta otros idiomas de forma fiable.
- Sin capacidades multimodales: la visión fue eliminada respecto al flagship.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K).
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Escala de investigación: no recomendado para producción crítica sin evaluación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/dihazkawsar/Ember-1-Preview
- Repositorio GGUF: https://huggingface.co/dihazkawsar/Ember-1-Preview-GGUF
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenCoder code corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-fineweb-code-corpus
- Dataset codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
