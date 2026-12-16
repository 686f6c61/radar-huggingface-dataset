# AmaLS367/Phi-3.5-mini-instruct-AmaFloat

## Resumen

Phi-3.5-mini-instruct-AmaFloat es una redistribución del modelo Phi-3.5-mini-instruct de Microsoft (3.800 millones de parámetros, arquitectura transformer con 32 capas y 32 cabezas de atención de 96 dimensiones) en un formato de pesos propietario denominado AmaFloat, desarrollado por el usuario AmaLS367. El objetivo no es mejorar el modelo, sino reducir el espacio en disco y la memoria de vídeo ocupada por los pesos mediante compresión sin pérdida: los pesos se almacenan codificados con Huffman (byte alto) y byte bajo en bruto, de modo que los logits resultantes son idénticos bit a bit a los del modelo original en BF16.

La relevancia radica en que reduce el tamaño en disco de 7,642 GB a 5,142 GB (67,3 % del original) y la VRAM total del modelo de 9042 MiB a 6930 MiB en una Tesla T4 con contexto de 4096 tokens, sin calibración ni error de cuantización. No es un finetune ni una cuantización: es una recompresión de los mismos pesos BF16.

La contrapartida es que requiere un runtime específico (`amafloat-run`, escrito en Rust) y no puede cargarse directamente con `transformers`, lo que limita su adopción fuera del ecosistema AmaFloat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3), 32 capas, 32 cabezas de atención de 96 dimensiones, sin grouped-query attention |
| Parametros totales | 3.800 millones (3.8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (medido en los benchmarks del autor) |
| Tipos de cuantizacion | No es cuantización: compresión sin pérdida de pesos BF16 (Huffman sobre byte alto + byte bajo en bruto). Opcionalmente KV cache comprimida (`--kvz`) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | `.amaf` (formato propietario AmaFloat, en dos shards); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-3.5-mini-instruct de Microsoft, un transformer decoder-only denso de 3.800 millones de parámetros con 32 capas, 32 cabezas de atención de 96 dimensiones y sin grouped-query attention, lo que implica una KV cache relativamente grande (1,5 GB a contexto 4096). Incluye las particularidades de Phi-3: proyecciones fusionadas `qkv_proj` y `gate_up_proj`, y longrope con factores de frecuencia por par y escalado de cos/sin por el factor de atención.

AmaFloat no modifica el entrenamiento ni los pesos: aplica una codificación Huffman canónica con longitud limitada sobre el byte alto de cada valor BF16 (signo, exponente y bit superior de mantisa, con aproximadamente 2,6 bits de entropía en redes entrenadas) y almacena el byte bajo en bruto. La decodificación se realiza en registros dentro del kernel GEMV, respetando el mismo orden de evaluación FMA que el kernel BF16 estándar, lo que garantiza logits idénticos. El runtime `amafloat-run --hz` mantiene los pesos codificados en VRAM y ejecuta todo el paso de decodificación en un único kernel CUDA persistente. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO, ya que corresponden al modelo base y no se detallan en la model card proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (el modelo base Phi-3.5-mini-instruct está orientado a instrucciones).
- Razonamiento de múltiples pasos y matemáticas, heredados del modelo base.
- Generación de código, heredada del modelo base.
- Soporte de tool calling y function calling, heredado del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode) en la información proporcionada.
- Compresión sin pérdida verificable: el comando `amafloat verify` decodifica ambos shards a los bytes originales.
- Compresión opcional de KV cache (`--kvz`) con logits idénticos y los mismos tokens en decodificación greedy.

## Casos de uso

- Despliegue en GPU con VRAM limitada: en una Tesla T4 de 16 GB, el modelo completo ocupa 6930 MiB con `--hz` frente a 9042 MiB en BF16, lo que permite dejar más espacio para el contexto o para otros procesos en la misma GPU.
- Inferencia en portátiles con RTX 30/40: el autor indica que en GPUs limitadas por ancho de banda los mismos kernels decodifican entre un 7 % y un 20 % más rápido que BF16, lo que hace viable el modelo en equipos consumer con 8 GB de VRAM.
- Servicio de chat conversacional con contexto de 4096 tokens: el modelo base está ajustado para instrucciones y el formato mantiene los logits idénticos, por lo que la calidad de respuesta no se degrada respecto al original.
- Pipelines de generación de código con tool calling: al conservar el comportamiento del modelo base, puede integrarse en flujos que requieran llamadas a funciones, siempre que se ejecute a través del runtime AmaFloat.
- Distribución de modelos con ancho de banda reducido: el tamaño en disco baja de 7,642 GB a 5,142 GB, lo que reduce el tiempo de descarga y el almacenamiento en registros de modelos.
- Evaluación comparativa de formatos de compresión: útil para investigadores que quieran medir el impacto de la compresión sin pérdida en latencia y VRAM frente a cuantizaciones con pérdida (GGUF Q4, AWQ, etc.).
- Entornos de investigación con requisitos de reproducibilidad: la verificación bit a bit de los pesos y la coincidencia de logits permiten reproducir resultados del modelo original sin ambigüedad numérica.

## Benchmarks y rendimiento

Datos medidos por el autor en Tesla T4 (16 GB, 15360 MiB, sm_75, Colab gratuito, driver 580.82, CUDA 13.0, contexto 4096):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamano en disco | 7,642 GB | 5,142 GB (67,3 %) |
| Pesos GEMV en VRAM | 7288 MiB | 4977 MiB (−32 %) |
| VRAM, modelo completo | 9042 MiB | 6930 MiB |
| Decodificacion (batch 1, 400 tokens, media de 3 rondas) | 34,5 tok/s (34,51–34,54) | 29,8 tok/s (29,70–29,92) |
| Perplejidad WikiText-2 (1023 tokens) | 4,6669 | 4,6669 (logits idénticos) |
| Carga (2 nucleos de CPU) | 27–35 s | 48–53 s |

Comparación con `transformers` (misma T4, BF16, atención eager, `transformers` 5.24.1): mismo siguiente token (`Paris`) para el prompt por defecto, logits con diferencia máxima de 0,25 (media 0,058), perplejidad 4,6634 frente a 4,6669 sobre los mismos 1023 tokens (NLL +0,05 %).

Con KV cache comprimida (`--hz --kvz`): KV cache a contexto 4096 de 1536 a 1222 MiB, modelo completo 6642 MiB, decodificación 29,0 tok/s, mismos tokens greedy y logits idénticos bit a bit.

Sin `--hz` (decodificación en carga), `.amaf` ofrece los mismos logits y velocidad que `.safetensors` (34,5 tok/s) y solo ahorra disco.

## Requisitos de hardware

- VRAM estimada: 6930 MiB para el modelo completo con `--hz` a contexto 4096; 6642 MiB con `--hz --kvz`; 9042 MiB en BF16 sin compresión.
- GPU recomendadas: Tesla T4 (16 GB) es la plataforma medida por el autor; cualquier GPU con CUDA sm_75 o superior y al menos 8 GB de VRAM.
- GPU consumer: el autor indica que el modelo no cabe en 4 GB ni siquiera con `--hz`; en GPUs limitadas por ancho de banda como portátiles RTX 30/40 la decodificación es entre un 7 % y un 20 % más rápida que BF16 en otros modelos.
- Despliegue: exclusivamente mediante el runtime AmaFloat (`amafloat-run`, compilado con `cargo build --release` desde el repositorio de GitHub) o el notebook de Colab del autor. No es compatible con vLLM, llama.cpp, Ollama ni TGI, y `transformers` no puede cargar `.amaf` directamente.
- Latencia y throughput: 29,8 tok/s en decodificación con `--hz` en Tesla T4 (batch 1, 400 tokens); 34,5 tok/s sin `--hz`; 29,0 tok/s con `--hz --kvz`. Tiempo de carga de 48–53 s con 2 nucleos de CPU en modo comprimido, frente a 27–35 s en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-3.5-mini-instruct (Microsoft) | 3.8 B | 4096 (medido) | safetensors BF16 | MIT | Hugging Face, `transformers`, vLLM, llama.cpp |
| Phi-3.5-mini-instruct-AmaFloat | 3.8 B | 4096 (medido) | `.amaf` (AmaFloat) | MIT | Hugging Face, solo runtime AmaFloat |
| Cuantizaciones GGUF del mismo modelo base (p. ej. Q4_K_M) | 3.8 B | 4096 | GGUF | MIT | llama.cpp, Ollama, LM Studio |

Frente al modelo original en BF16, AmaFloat reduce el tamaño en disco un 32,7 % y la VRAM un 23,3 % con logits idénticos, pero pierde compatibilidad con el ecosistema estándar y es un 14 % más lento en decodificación en T4. Frente a cuantizaciones con pérdida como GGUF Q4, AmaFloat garantiza fidelidad numérica exacta a cambio de un ahorro menor de memoria y de un ecosistema mucho más restringido. No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información proporcionada para ninguno de los formatos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo hereda los sesgos del modelo base Phi-3.5-mini-instruct.
- Riesgo de alucinación: no cuantificado en la información proporcionada; idéntico al del modelo base, ya que los logits son bit a bit los mismos.
- Limitaciones de contexto o idioma: contexto medido de 4096 tokens; los idiomas soportados no se detallan en la información proporcionada.
- Restricciones de licencia: MIT, con enlace a la licencia del modelo base de Microsoft; permite uso comercial según los términos de dicha licencia.
- Caveat crítico para producción: `transformers` no puede cargar `.amaf`; el despliegue requiere compilar el runtime Rust `amafloat-run` o usar el notebook de Colab del autor. No hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- El autor indica que el modelo no cabe en 4 GB de VRAM ni siquiera con `--hz`.
- La decodificación con `--hz` es un 14 % más lenta en Tesla T4 porque el cuello de botella es la decodificación Huffman, no el ancho de banda; el beneficio de velocidad solo se observa en GPUs limitadas por ancho de banda.
- El tiempo de carga en modo comprimido es un 40–50 % mayor que en BF16 (48–53 s frente a 27–35 s con 2 nucleos de CPU).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (16 de diciembre de 2026), lo que indica un proyecto muy reciente y sin validación externa.
- El formato `.amaf` es propietario y depende de un único mantenedor; no hay garantía de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Phi-3.5-mini-instruct-AmaFloat
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct/blob/main/LICENSE
- Repositorio GitHub de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md#phi-4-mini-and-phi-35-mini
