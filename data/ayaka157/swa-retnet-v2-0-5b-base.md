# Ayaka157/SWA-RetNet-v2-0.5B-Base

## Resumen

SWA-RetNet-v2-0.5B-Base es un modelo de lenguaje base de 513 millones de parámetros entrenado desde cero por el desarrollador independiente Ayaka157. Su interés principal no reside en el rendimiento bruto, sino en la arquitectura: un híbrido lineal-recurrente que combina 19 capas de retención delta con compuertas multi-escala y 5 capas de atención local con ventana deslizante (SWA, sliding window attention). El resultado es un modelo con memoria de decodificación constante O(1), sin caché KV global, lo que lo hace especialmente atractivo para escenarios de inferencia con secuencias largas y recursos limitados.

El modelo se ha preentrenado sobre 5.450 millones de tokens únicos bilingües (chino e inglés) con una proporción del 14% de matemáticas, y soporta una longitud de contexto de 4.096 tokens. Los pesos se distribuyen en fp32 dentro de un único archivo safetensors, aunque la model card recomienda cargarlos en bf16 para inferencia.

Se trata de un checkpoint exclusivamente de completado (base), sin ajuste por instrucciones. Para uso conversacional existe una variante SFT denominada Tide, y una línea base SFT v2. Su relevancia actual radica en explorar alternativas a la atención cuadrática clásica en la escala de 0,5B, con código de modelado y kernels personalizados publicados junto al modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida lineal-recurrente: 24 capas (19 Multi-Scale Gated Delta-Retention + 5 Local SWA GQA) |
| Parámetros totales | 513.081.852 (embeddings atados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (pesos en fp32; se recomienda bf16 para inferencia) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |
| Anchura (d_model) | 1.280 |
| Cabezas de atención | 10 cabezas (`head_dim=128`, `kv_heads=2`) |
| FFN | SwiGLU con dimensión 3.200 |
| Convolución depthwise | k=4 |
| Ventana SWA | W=512, en capas [4, 9, 14, 19, 23] |
| Vocabulario | 32.768 BPE bilingüe (`tokenizer_32k.json`) |
| Caché de decodificación | Estado O(1) constante + buffer circular W=512 (14,79 MiB/seq) |
| Tokens de preentrenamiento | 5.452.595.200 |
| SHA-256 (model.safetensors) | `8e4dcfe1cce0a91080195dc91f92b329353b8fb780f4c738d6469af263a64d4e` |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido en el que la mayoría de capas (19 de 24) emplean retención delta con compuertas multi-escala en lugar de atención estándar, y las 5 restantes aplican atención local con ventana deslizante de 512 tokens sobre un esquema GQA de 2 cabezas KV. Esta combinación permite un estado de decodificación constante (O(1)) más un buffer circular de 512 posiciones, eliminando la necesidad de una caché KV global que crezca con la longitud de la secuencia. La cabeza de decaimiento más lenta alcanza un α_max de 0,999948, lo que equivale a una vida media de 13.330 tokens, indicando que el estado recurrente retiene información más allá de la ventana local.

El entrenamiento se realizó desde cero sobre 5.452.595.200 tokens únicos con la siguiente composición: 42% inglés educativo, 24% chino educativo, 20% chino de alta calidad y 14% matemáticas. El schedule combinó una meseta WSD de 2.000 tokens de contexto (18.000 pasos, lr=6e-4) seguida de un decaimiento coseno a 4.000 tokens de contexto (+2.800 pasos, lr de 6e-4 a 6e-5). No se menciona en la información disponible el uso de RLHF o DPO; el modelo es un checkpoint base sin ajuste por instrucciones. El repositorio incluye código de modelado personalizado (`modeling_retnet_v2.py`) y un kernel delta (`delta_kernel.py`), con opciones para activar o desactivar FLA, Liger y Flex SWA.

## Capacidades

- Generación de texto autoregresiva bilingüe (chino e inglés).
- Modelado de lenguaje base: completado de texto, no instrucciones.
- Razonamiento matemático básico, favorecido por el 14% de tokens de matemáticas en el preentrenamiento.
- Procesamiento de contexto de hasta 4.096 tokens con memoria de decodificación constante.
- Capacidad de retención de información a largo plazo dentro del estado recurrente (vida media de 13.330 tokens en la cabeza más lenta).
- Soporte de tool calling / function calling: no disponible (checkpoint base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; las variantes SFT podrían habilitarlo.
- Capacidades multilingües limitadas a chino e inglés.
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo thinking).

## Casos de uso

- Investigación en arquitecturas lineales-recurrentes: el modelo sirve como banco de pruebas reproducible para comparar retención delta frente a atención clásica a escala 0,5B, con código y kernels incluidos.
- Inferencia con secuencias largas en hardware modesto: gracias a su estado O(1) y buffer de 512 posiciones (14,79 MiB/seq), permite decodificar contextos de 4.096 tokens sin caché KV creciente, útil en GPUs de gama media.
- Generación de texto bilingüe zh/en en dominios educativos: su preentrenamiento con 42% inglés educativo y 44% chino (educativo + alta calidad) lo hace adecuado para completado de material didáctico o resúmenes en esos dominios.
- Tareas de completado de código matemático simple: el 14% de tokens de matemáticas permite abordar problemas aritméticos o simbólicos básicos como base para fine-tuning posterior.
- Punto de partida para fine-tuning supervisado: al ser un checkpoint base con licencia MIT, puede adaptarse a tareas específicas (clasificación, extracción, diálogo) mediante SFT, como demuestran las variantes Tide y SFT-v2 del mismo autor.
- Despliegue embebido o en edge: con 513M parámetros y pesos en bf16 (aproximadamente 1 GB), es viable en dispositivos con recursos limitados para generación de texto offline en chino e inglés.
- Evaluación de decodificación especulativa y kernels personalizados: el repo incluye opciones para FLA, Liger y Flex SWA, lo que permite medir el impacto de cada backend en latencia y throughput.

## Benchmarks y rendimiento

La información disponible incluye métricas de validación internas (entropía cruzada en contexto de 4k) en lugar de benchmarks estándar como MMLU o HumanEval:

| Métrica | Valor |
|---|---|
| CE media en held-out 4k | 2,6035 |
| CE en `en_edu` | 2,8440 |
| CE en `zh_edu` | 2,8303 |
| CE en `zh_hq` | 2,8007 |
| CE en `math` | 1,9390 |
| Ganancia marginal de contexto EN (512 vs 4096 en últimos 256 tokens) | +0,0480 |
| Ganancia marginal de contexto ZH (512 vs 4096 en últimos 256 tokens) | +0,0332 |
| α_max de la cabeza de decaimiento más lenta | 0,999948 (vida media 13.330 tokens) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bf16 (513M parámetros × 2 bytes), más el estado recurrente y el buffer circular (14,79 MiB por secuencia). En fp32 serían unos 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes. El cuello de botella no es la memoria sino la implementación de los kernels personalizados.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 en adelante, con bf16 preferible en Ampere o superior).
- Opciones de despliegue: al requerir código personalizado (`modeling_retnet_v2.py` y `delta_kernel.py`), no es compatible de forma nativa con vLLM, llama.cpp, Ollama o TGI sin portar la arquitectura. El despliegue estándar es mediante PyTorch con `trust_remote_code` o cargando los módulos del repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La memoria de decodificación constante sugiere ventajas en secuencias largas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWA-RetNet-v2-0.5B-Base | 513M | 4.096 | Híbrida retención delta + SWA | MIT | Hugging Face, código en GitHub |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer denso | Apache 2.0 | Hugging Face, amplio ecosistema |
| SmolLM2-360M | 362M | 8.192 | Transformer denso | Apache 2.0 | Hugging Face |
| RWKV-6 (0.4B) | ~400M | No disponible | Lineal-recurrente | Apache 2.0 | Hugging Face, código abierto |

La comparación con modelos densos de tamaño similar muestra que SWA-RetNet-v2 ofrece un contexto menor (4.096 frente a 32.768 de Qwen2.5-0.5B) y carece de benchmarks públicos estándar, pero aporta una ventaja estructural en memoria de decodificación constante. Frente a RWKV-6, comparte la filosofía lineal-recurrente, aunque SWA-RetNet-v2 incorpora capas SWA híbridas y un buffer circular explícito.

## Limitaciones y advertencias

- Checkpoint base sin ajuste por instrucciones: no sigue instrucciones ni mantiene diálogos de forma fiable sin SFT previo.
- Conocimiento del mundo y razonamiento multi-paso limitados: solo 5,45B tokens de preentrenamiento a escala 0,5B, según reconoce el propio autor.
- Contexto máximo de 4.096 tokens, inferior al de modelos densos contemporáneos de tamaño similar.
- Idiomas limitados a chino e inglés; no se declara soporte para castellano ni otras lenguas.
- Riesgo de alucinación inherente a un modelo base de este tamaño y volumen de datos; no se han publicado evaluaciones de sesgo.
- Compatibilidad limitada con ecosistemas de inferencia estándar (vLLM, llama.cpp, Ollama, TGI) debido al código personalizado; requiere PyTorch y los módulos del repositorio.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia de los datos de entrenamiento antes de un despliegue en producción.
- Sin datos publicados de benchmarks estándar, latencia ni throughput medidos, lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Base
- Modelo SFT v3 (Tide): https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide
- Modelo SFT v2: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-SFT-v2
- Código y scripts de entrenamiento: https://github.com/Ayaka157/RetNet
- Informe técnico (inglés, 16 páginas): https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide/resolve/main/SWA-RetNet-v2-Tide-Technical-Report-EN-US.pdf
- Informe técnico (chino, 15 páginas): https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide/resolve/main/SWA-RetNet-v2-Tide-Technical-Report-ZH-CN.pdf
