# Huggyb/slm-125m-dpo

## Resumen

SLM 125M DPO es un modelo de lenguaje de 125 millones de parámetros entrenado desde cero por el usuario Huggyb, con una arquitectura de estilo Llama (transformer decoder-only con RoPE) y una ventana de contexto de 32.768 tokens derivada del tokenizador BPE de 32K utilizado. Se trata del resultado de aplicar Optimización Directa de Preferencias (DPO) sobre el checkpoint SFT `Huggyb/slm-125m-sft`, que a su vez parte de un preentrenamiento sobre FineWeb-Edu.

El modelo está orientado a experimentación en post-entrenamiento a pequeña escala: su propósito declarado es servir como punto de partida reproducible para experimentos de DPO, SFT y ajuste de alineación en modelos de 125M. No es un modelo de producción: el propio autor lo describe como un modelo de investigación pequeño que escribe inglés fluido pero inventa hechos y sigue instrucciones de forma laxa.

Su relevancia radica en la transparencia del proceso (checkpoints, logs de entrenamiento, código propio en GitHub) y en que permite estudiar el efecto de DPO sobre un modelo mínimo con métricas concretas: la precisión de preferencia en validación sube de 0,48 a 0,69 con un coste de alineación del 0,5 % en la pérdida de validación del SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (con RoPE), implementación propia desde cero |
| Parametros totales | 125M (según el nombre del modelo; el checkpoint pesa 571 MB en fp32) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (derivada del tokenizador BPE de 32K; no se especifica explícitamente en la model card) |
| Tipos de cuantizacion | No disponible (solo se publican pesos PyTorch en fp32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (dict con `model` y `config`), no compatible con `transformers` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama implementado desde cero en el repositorio `slm-from-scratch` (módulos `model.py`, `attention.py`, `block.py`, `rope.py`). Usa RoPE (Rotary Position Embeddings) y un tokenizador BPE propio de 32.000 tokens (`fineweb_32k.json`), con tres tokens especiales de ChatML: `<|endoftext|>` (32765), `<|im_start|>` (32766) y `<|im_end|>` (32767).

El entrenamiento tiene tres fases: preentrenamiento sobre FineWeb-Edu (ODC-By 1.0), SFT y chat replay sobre smol-smoltalk (Apache-2.0), y finalmente DPO sobre UltraFeedback binarizado (MIT). La fase DPO usó 47.082 pares de preferencia (descartando empates y pares de más de 1.025 tokens), 1 época de 735 pasos con 64 pares por paso, beta 0,1 y learning rate 1e-6. En validación (320 pares), la pérdida bajó de 0,693 a 0,585 y la precisión de preferencia subió de 0,48 a 0,69, con un coste de alineación de solo +0,5 % en la pérdida de validación del SFT (1,3951 → 1,4016). Como efecto secundario, el DPO aprendió el sesgo de longitud de UltraFeedback: las respuestas crecieron alrededor de un 30 % y terminan por sí solas con menos frecuencia.

## Capacidades

- Generación de texto en inglés con formato de chat ChatML (turnos `user`/`assistant`).
- Razonamiento básico y aritmética elemental, limitada a los formatos entrenados (sumas de dos dígitos).
- Recuento de letras en palabras inglesas de un solo token, también limitado al formato entrenado.
- Seguimiento de instrucciones conversacionales de forma laxa (el autor advierte que solo sigue instrucciones de manera aproximada).
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Investigación en post-entrenamiento: reproducir el pipeline SFT → DPO sobre un modelo de 125M para estudiar el efecto del coste de alineación y del sesgo de longitud introducido por UltraFeedback, usando los logs `log_dpo.csv` y `log_dpo_samples.txt`.
- Educación y docencia: ilustrar cómo funciona DPO con un modelo lo bastante pequeño para entrenar en una sola GPU consumer, partiendo de los checkpoints publicados.
- Experimentos de ablación: comparar hiperparámetros de DPO (beta, learning rate, número de pares) contra este checkpoint como línea base, como sugiere el propio autor con los repos `slm-125m-experiments` y `slm-125m-grid`.
- Generación de texto de bajo coste en entornos de prueba: prototipar pipelines de inferencia con formato ChatML antes de escalar a modelos mayores, validando el formato de prompt y el tokenizador.
- Benchmarking de tokenizadores BPE: evaluar el tokenizador `fineweb_32k.json` y su comportamiento en tareas de recuento de tokens y longitudes de secuencia.
- Estudio del sesgo de longitud en DPO: analizar cuantitativamente cómo una época de DPO sobre UltraFeedback alarga las respuestas un 30 % y reduce la tasa de parada natural, usando las muestras registradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de evaluación son los de validación de DPO:

| Métrica (validación DPO, 320 pares) | Antes (SFT) | Después (DPO) |
|---|---|---|
| Pérdida DPO | 0,693 | 0,585 |
| Precisión de preferencia | 0,48 | 0,69 |
| Pérdida de validación SFT | 1,3951 | 1,4016 (+0,5 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (571 MB de pesos); en fp16 rondaría 0,25 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los checkpoints son archivos `.pt` del código propio del proyecto, no modelos de `transformers`. La carga se hace clonando `github.com/SaurabhKumbhar24/slm-from-scratch`, instalando sus dependencias y cargando el dict con `torch.load(..., weights_only=False)` y `GPT(**ckpt["config"])`. Para chat: `python post-training/01_SFT/chat.py --checkpoint path/to/file.pt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SLM 125M DPO | 125M | 32K (tokenizador) | Apache-2.0 | PyTorch `.pt` propio | DPO sobre UltraFeedback; inglés; sin benchmarks públicos |
| SmolLM-135M (HuggingFace) | 135M | 2K | Apache-2.0 | safetensors / GGUF | Compatible con `transformers` y llama.cpp; benchmarks publicados |
| Qwen2.5-0.5B | 500M | 32K | Apache-2.0 | safetensors / GGUF | Multilingüe, tool calling, benchmarks publicados |
| GPT-2 124M | 124M | 1K | MIT | safetensors | Referencia histórica; sin post-entrenamiento de chat |

La comparación con SmolLM-135M y Qwen2.5-0.5B es orientativa: no se dispone de benchmarks del modelo evaluado para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Modelo de investigación: el autor advierte explícitamente que inventa hechos, sigue instrucciones solo de forma laxa y no tiene ajuste de seguridad más allá de una época de DPO sobre UltraFeedback.
- Habilidades aritméticas y de recuento de letras muy limitadas: solo funcionan en los formatos entrenados (sumas de dos dígitos, palabras inglesas de un token).
- Sesgo de longitud inducido por DPO: las respuestas son un 30 % más largas y terminan por sí solas con menos frecuencia.
- Solo inglés; no hay soporte multilingüe.
- Licencia Apache-2.0 para los pesos, pero deben respetarse las licencias de los datos de entrenamiento (FineWeb-Edu ODC-By 1.0, smol-smoltalk Apache-2.0, UltraFeedback MIT).
- Carga insegura: `torch.load` con `weights_only=False` ejecuta el cargador pickle de Python; solo deben cargarse archivos de fuentes de confianza.
- No es compatible con el ecosistema `transformers`, vLLM ni llama.cpp; requiere el código propio del proyecto.
- No debe usarse en aplicaciones donde una respuesta incorrecta tenga consecuencias.
- Sin descargas ni likes registrados en Hugging Face en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Huggyb/slm-125m-dpo
- Modelo base SFT: https://huggingface.co/Huggyb/slm-125m-sft
- Repositorio de experimentos: https://huggingface.co/Huggyb/slm-125m-experiments
- Repositorio de grid: https://huggingface.co/Huggyb/slm-125m-grid
- Código fuente: https://github.com/SaurabhKumbhar24/slm-from-scratch
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset de DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
