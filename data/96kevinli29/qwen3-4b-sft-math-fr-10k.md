# 96kevinli29/Qwen3-4B-SFT-Math-fr-10k

## Resumen

Qwen3-4B-Math-SFT-French-10k es un ajuste fino de parámetros completos (full-parameter SFT) sobre el modelo base Qwen3-4B de Alibaba, entrenado exclusivamente con 9.400 trazas de razonamiento matemático de cadena de pensamiento larga escritas en francés. Estas trazas se tradujeron automáticamente desde el corpus en inglés OpenR1-Math-220k. El modelo lo publica 96kevinli29 (Hongyang Li y colaboradores) en el contexto de la investigación recogida en el artículo "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027).

No se trata de un modelo de propósito general, sino de un *checkpoint de control* experimental: su función es aislar el efecto de entrenar en un solo idioma frente a entrenar en seis simultáneamente. La tabla de resultados del autor lo compara directamente con el modelo multilingüe Qwen3-4B-Multilingual-Reasoning-SFT sobre los mismos problemas de competición, de modo que sirve para medir si el entrenamiento monolingüe aporta ventajas o penalizaciones en razonamiento matemático.

Con 4.411.424.256 parámetros reales (según safetensors) y licencia Apache 2.0, es un modelo pequeño y desplegable en hardware de consumo, pero su alcance está deliberadamente acotado: matemáticas, francés, una sola semilla y datos de entrenamiento traducidos por máquina. Es relevante ahora como pieza de reproducibilidad para estudiar transferencia de razonamiento entre idiomas, no como candidato para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), decoder-only |
| Parámetros totales | 4.411.424.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa hasta 32.768 tokens y la evaluación un presupuesto de 24.576 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no mencionadas) |
| Idiomas soportados | francés (idioma de entrenamiento); evaluado en francés e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal decoder-only con modo de pensamiento activado mediante la plantilla de chat de Qwen3; el razonamiento visible aparece dentro de etiquetas think. El ajuste fino es de parámetros completos con objetivo de entropía cruzada a nivel de token sobre la respuesta entera, incluyendo el razonamiento. Se usó el entrenador SFT de verl con FSDP, precisión bfloat16, AdamW con learning rate 2e-5 y decaimiento coseno hasta 0,1×, warmup del 1 %, weight decay 0,1 y gradient clipping de 1,0. El batch fue de 4 trazas con contexto de hasta 32.768 tokens.

El corpus de entrenamiento son 9.400 soluciones largas de matemáticas en francés, traducidas por máquina desde OpenR1-Math (open-r1/OpenR1-Math-220k). Se configuraron 3 épocas, pero solo se publica el checkpoint de la época 1. El entrenamiento se ejecutó en 4 × A100-40GB en un nodo de MeluXina (LuxProvide). No se menciona RLHF ni DPO: es SFT puro sobre trazas de razonamiento.

## Capacidades

- Generación de texto y razonamiento matemático de cadena de pensamiento larga en francés.
- Resolución de problemas de competición (AIME, AMC) con razonamiento visible paso a paso.
- Modo de pensamiento de Qwen3 (etiquetas think) activado por la plantilla de chat.
- Conversación multi-turno mediante la plantilla de chat estándar de Qwen3.
- Capacidad residual en inglés, evaluada por el autor (70,9 % de respuestas correctas en inglés frente a 63,4 % en francés).
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades de agente y multi-step reasoning más allá del razonamiento matemático: no documentadas.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre transferencia multilingüe de razonamiento: usar este checkpoint como control monolingüe frente al modelo de seis idiomas sobre el mismo conjunto de problemas, tal como plantea el artículo asociado.
- Evaluación de la degradación por traducción automática: comparar su rendimiento en francés con el del control inglés (Qwen3-4B-Math-SFT-English-10k) para cuantificar la pérdida atribuible a datos traducidos.
- Reproducción de experimentos académicos: el checkpoint de época 1 permite replicar las cifras de la tabla de resultados con temperatura 0,7 y presupuesto de 24.576 tokens.
- Tutoría matemática en francés para problemas de nivel competición: el modelo genera trazas de razonamiento largas y legibles en francés, útiles como material de estudio o para anotación asistida.
- Generación de datos sintéticos de razonamiento en francés: sus trazas pueden servir como semillas para destilación o para aumentar corpus matemáticos francófonos, con revisión humana posterior.
- Estudio de bucles de repetición en modelos pequeños: el 13,6 % de respuestas no terminadas en francés lo convierte en un caso útil para analizar fallos de terminación en decodificación larga.
- Despliegue ligero en investigación con GPU de consumo: al ser un modelo de 4B en safetensors, cabe en una RTX 4090 o similar para experimentos de evaluación a pequeña escala.

## Benchmarks y rendimiento

Resultados del autor sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. J@1 exige respuesta correcta, razonamiento en el idioma solicitado y terminación.

| Idioma | Correcto | En idioma | No terminado | J@1 | J@16 | J@1 Qwen3-4B publicado | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 70,9 % | 100,0 % | 6,2 % | 70,7 % | 91,4 % | 80,4 % | 71,7 % |
| Francés | 63,4 % | 99,6 % | 13,6 % | 62,9 % | 84,3 % | 0,0 % | 64,6 % |

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 4.411.424.256 parámetros ocupan aproximadamente 8,8 GB de pesos, más overhead de activaciones y caché KV; el repositorio completo pesa 8,8 GB.
- GPU recomendadas: A100-40GB o H100 para evaluación a gran escala con contexto largo; el entrenamiento se hizo en 4 × A100-40GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 y en GPUs de 12-16 GB con cuantización de 8 bits o 4 bits, aunque no se publican cuantizaciones oficiales.
- Despliegue: transformers 4.x y 5.x según el autor; compatible con text-generation-inference y endpoints según los tags. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El presupuesto de evaluación de 24.576 tokens implica generaciones largas y costosas en tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-French-10k (este) | 4,41B | no disponible (entrena a 32.768) | SFT matemático monolingüe francés | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B (base Qwen3-4B) | no disponible | SFT matemático en seis idiomas | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-10k | 4,41B (base Qwen3-4B) | no disponible | SFT matemático monolingüe inglés | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base publicado) | 4,41B | no disponible en esta ficha | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face |

En la evaluación del autor, el modelo multilingüe obtiene 64,6 % J@1 en francés frente al 62,9 % de este control monolingüe, y el Qwen3-4B base publicado obtiene 0,0 % en francés por no responder en el idioma solicitado.

## Limitaciones y advertencias

- Checkpoint de control: una sola semilla, un solo idioma, solo matemáticas y datos de entrenamiento traducidos por máquina; no está pensado como modelo de producción.
- Bucles de repetición: puede no terminar en problemas largos; el 13,6 % de respuestas no terminadas en francés es un fallo relevante para uso automatizado.
- Solo evaluado en francés e inglés; el comportamiento en otros idiomas no está caracterizado.
- Riesgo de alucinación en razonamiento matemático fuera de la distribución de competición (AIME/AMC) y en problemas no matemáticos.
- Sesgos: no documentados por el autor; al derivar de Qwen3-4B y de traducciones automáticas, hereda los sesgos del modelo base y posibles artefactos de traducción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B y las condiciones de los datos OpenR1-Math deben verificarse por separado.
- El contexto máximo efectivo no está declarado en la model card; el entrenamiento usa hasta 32.768 tokens, pero no se garantiza comportamiento estable más allá.
- No hay cuantizaciones oficiales publicadas, lo que limita el despliegue en hardware muy restringido sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-fr-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingüe recomendado por el autor: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control inglés: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Control chino: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k
- Control español: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k
- Control árabe: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k
- Control ruso: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Control inglés a 43K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento verl: https://github.com/volcengine/verl
