# 96kevinli29/Qwen3-4B-Math-SFT-Russian-10k

## Resumen

Qwen3-4B-Math-SFT-Russian-10k es un ajuste fino de parámetro completo del modelo Qwen3-4B de Alibaba, entrenado por el autor 96kevinli29 como checkpoint de control para el artículo académico "What Does Post-Training Change in Multilingual Reasoning?" (AAAI 2027). El modelo parte de Qwen3-4B y se entrena sobre 9.179 trazas de razonamiento matemático de cadena de pensamiento larga escritas en ruso, traducidas automáticamente desde las trazas en inglés del conjunto OpenR1-Math. El objetivo es aislar el efecto de entrenar en un solo idioma frente a entrenar en seis idiomas simultáneamente.

La relevancia del modelo es metodológica más que de producto: sirve como referencia experimental para medir si el entrenamiento multilingüe conjunto degrada el rendimiento por idioma. No está pensado como modelo de producción, sino como una pieza de comparación en un estudio sobre post-entrenamiento y razonamiento multilingüe. El checkpoint publicado corresponde a la época 1 de un entrenamiento configurado a 3 épocas.

El modelo conserva la arquitectura densa de Qwen3-4B (4.411 millones de parámetros totales), su licencia Apache 2.0 y el template de chat de Qwen3 con modo de razonamiento activado. Solo se ha evaluado en ruso e inglés, y los autores advierten explícitamente de que se trata de un checkpoint de control con una sola semilla, un solo idioma y datos de entrenamiento traducidos automáticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | ruso (entrenamiento y evaluación); inglés solo en evaluación |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetro completo de Qwen3-4B, un transformer causal denso. El entrenamiento se realizó con el trainer SFT de verl sobre FSDP, con precisión bfloat16, clip de gradiente 1.0, optimizador AdamW con learning rate 2e-5 y decaimiento coseno hasta 0,1x, warmup ratio 0,01 y weight decay 0,1. El batch fue de 4 trazas con contexto de hasta 32.768 tokens, sobre 4 GPU A100-40GB en un nodo de MeluXina (LuxProvide). Se configuraron 3 épocas y se publica el checkpoint de la época 1.

El objetivo es entropía cruzada a nivel de token sobre la respuesta completa, incluyendo el razonamiento. Los datos son 9.179 soluciones matemáticas de cadena de pensamiento larga en ruso, traducidas automáticamente desde las trazas en inglés de OpenR1-Math-220k. No se documenta RLHF ni DPO; es SFT puro. La innovación es metodológica: el modelo es un control de un solo idioma frente a un modelo de seis idiomas entrenado con el mismo pipeline, para medir el coste o beneficio del entrenamiento multilingüe conjunto.

## Capacidades

- Generación de texto y razonamiento matemático con cadena de pensamiento larga (modo thinking de Qwen3, con etiquetas think).
- Resolución de problemas de competición (AIME, AMC) con presupuesto de generación de hasta 24.576 tokens.
- Razonamiento visible en ruso, lo que permite al usuario auditar los pasos intermedios.
- Conversación multi-turno mediante el template de chat de Qwen3.
- Capacidad multilingüe residual heredada de Qwen3-4B, aunque solo evaluada en ruso e inglés.
- Soporte de tool calling y function calling heredado del modelo base (no validado en este checkpoint).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre razonamiento multilingüe: sirve como control de un solo idioma para comparar con el modelo de seis idiomas del mismo paper y aislar el efecto del entrenamiento multilingüe.
- Reproducción de experimentos académicos: permite replicar la tabla de resultados del artículo con el mismo dataset de evaluación Multilingual-Math-Reasoning-Eval.
- Auditoría de razonamiento en ruso: usuarios que necesitan verificar los pasos intermedios de una solución matemática en su propio idioma en lugar de en inglés.
- Tutoría matemática en ruso: con 32.768 tokens de contexto puede mantener sesiones de resolución guiada de problemas de competición paso a paso.
- Estudio de fallos de terminación: el 27,9% de respuestas no terminadas en ruso lo convierte en un caso útil para investigar bucles de repetición en modelos de razonamiento.
- Base para experimentos de destilación o ajuste posterior en ruso: al ser Apache 2.0 y un checkpoint intermedio, puede servir de punto de partida para trabajos que necesiten un modelo matemático en ruso.
- Evaluación comparativa de traductores automáticos en datos de entrenamiento: permite medir el impacto de trazas traducidas frente a trazas nativas.

## Benchmarks y rendimiento

Evaluación sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. Una respuesta se considera "entregada" (J) cuando es correcta, está en el idioma solicitado y termina.

| Idioma | Correcto | En idioma | Sin terminar | J@1 | J@16 | J@1 Qwen3-4B publicado | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 68,1% | 99,7% | 8,1% | 67,9% | 88,6% | 80,4% | 71,7% |
| Ruso | 61,4% | 99,7% | 27,9% | 59,1% | 84,3% | 69,1% | 61,2% |

El modelo fue evaluado únicamente en ruso e inglés.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 10-12 GB para inferencia con contexto moderado.
- En cuantización de 8 bits: unos 4,5 GB de pesos; en 4 bits, unos 2,5 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100-40GB u H100 para contexto completo de 32.768 tokens; RTX 4090 (24 GB) suficiente para bfloat16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y tarjetas con 12 GB o más en cuantización de 8 bits.
- Opciones de despliegue: transformers (4.x y 5.x según el autor), text-generation-inference, vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Russian-10k | 4,41B | 32.768 | ruso (entrenamiento), inglés (eval) | Apache 2.0 | Control de un solo idioma |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B | 32.768 | seis idiomas | Apache 2.0 | Modelo recomendado por el autor para construir sobre él |
| Qwen/Qwen3-4B (base publicado) | 4,41B | 32.768 | multilingüe | Apache 2.0 | Referencia sin ajuste matemático; J@1 superior en inglés (80,4%) y ruso (69,1%) |
| Qwen3-4B-Math-SFT-English-10k | 4,41B | 32.768 | inglés | Apache 2.0 | Control equivalente en inglés |

## Limitaciones y advertencias

- Checkpoint de control: una sola semilla, un solo idioma y solo matemáticas; no es un modelo de propósito general.
- Los datos de entrenamiento son trazas traducidas automáticamente del inglés, con posibles artefactos de traducción.
- Tiende a entrar en bucles de repetición en problemas largos: 27,9% de respuestas sin terminar en ruso frente al 8,1% en inglés.
- Solo evaluado en ruso e inglés; el comportamiento en otros idiomas no está validado.
- El rendimiento en inglés y ruso es inferior al Qwen3-4B publicado en J@1 (67,9% frente a 80,4% en inglés; 59,1% frente a 69,1% en ruso), lo que sugiere cierto olvido catastrófico tras el ajuste.
- Es un checkpoint de la época 1 de 3 configuradas; no representa el resultado final del entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado ni validado para producción.
- Riesgo de alucinación inherente a los modelos de razonamiento; la cadena de pensamiento visible en ruso facilita la auditoría pero no garantiza corrección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingüe recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en inglés: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Control en chino: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k
- Control en español: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k
- Control en francés: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k
- Control en árabe: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k
- Control en inglés a 43K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento verl: https://github.com/volcengine/verl
