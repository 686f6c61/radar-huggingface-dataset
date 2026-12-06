# ChukarAI/Qwen3.5-2B-JAX-TPU

## Resumen

ChukarAI/Qwen3.5-2B-JAX-TPU es un port de inferencia en JAX/XLA del modelo Qwen/Qwen3.5-2B, desarrollado por Chukar AI y publicado en su version v1.1.0. No se trata de un modelo nuevo entrenado desde cero, sino de una implementacion independiente y cargada en streaming del checkpoint original de Qwen (revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`), disenada especificamente para ejecutarse sobre TPU v5e-8 (8 chips TPU v5 lite con 16,9 GB de HBM por chip). El repositorio de Hugging Face contiene unicamente la model card: los pesos se transmiten directamente desde el checkpoint upstream de Qwen y el codigo vive en la release de GitHub.

El modelo base es un decoder hibrido de 24 capas que combina 18 capas Gated DeltaNet con 6 capas de atencion completa (una de atencion completa cada cuatro capas), con tamano oculto 2048, FFN de 6144, vocabulario de 248.320 tokens y dimension de cabeza 256. El port carga exclusivamente la ruta de texto (320 tensores, 3,76 GB en BF16), excluyendo los tensores visuales y los de MTP (multi-token prediction). Tras el reparto en malla con TP=8, el consumo de HBM es de 4,97 GB.

La relevancia de esta ficha es acotada pero concreta: demuestra que un modelo hibrido con Gated DeltaNet puede portarse a JAX/XLA sobre TPU con paridad numerica verificada frente a la referencia, sin necesidad de GPU en ningun punto del pipeline. El alcance esta deliberadamente limitado a batch size 1, decodificacion greedy, texto unicamente y contexto de hasta 4096 tokens. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido: 18 capas Gated DeltaNet + 6 capas de atencion completa (atencion completa cada 4 capas) |
| Parametros totales | no disponible (el port documenta 3,76 GB de payload de texto en BF16, no el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (limite del port verificado) |
| Tipos de cuantizacion | BF16 para pesos almacenados, FP32 para activaciones; no se documentan otras cuantizaciones |
| Idiomas soportados | en, eo, fa, de, fr, zh, ja, ko, it, es, ru, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), cargados en streaming desde el checkpoint upstream; el repo de Hugging Face no contiene pesos |
| Capas (GDN + full) | 24 (18 + 6) |
| Tamano oculto | 2048 |
| FFN | 6144 |
| Vocabulario | 248.320 |
| Dimension de cabeza | 256 |
| `lm_head` | atado (tied) |
| Tensores de texto | 320 |
| Payload de texto almacenado (BF16) | 3,76 GB |
| HBM de malla tras carga (TP=8) | 4,97 GB |
| TP validado | TP=8 |
| Libreria | jax |
| Hardware objetivo | TPU v5e-8 (8 chips, 16,9 GB HBM por chip) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida de decoder en la que la mayoria de capas usan Gated DeltaNet (un mecanismo de estado recurrente con compuerta) y solo una de cada cuatro capas emplea atencion completa. Esta combinacion reduce el coste de atencion en secuencias largas manteniendo la capacidad de recuperacion exacta de contexto en las capas de atencion completa. El port documenta la geometria completa: 24 capas, hidden 2048, FFN 6144, vocabulario 248.320 y head dim 256, con `lm_head` atado.

En cuanto al entrenamiento, esta ficha no dispone de informacion sobre el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos corresponden a la model card de Qwen/Qwen3.5-2B y no se incluyen en la informacion proporcionada. La innovacion tecnica destacable de este repositorio no es el entrenamiento sino la implementacion: un port JAX/XLA que carga los 320 tensores de la ruta de texto en streaming, reparte el modelo con tensor parallelism de 8 vias sobre TPU v5e y verifica paridad numerica de logits en la ultima posicion frente a una referencia. El pipeline de referencia reconstruye las secuencias de tokens sin ejecutar PyTorch ni tokenizer, y la comparacion de paridad se realiza con un CLI dedicado (`compare_parity.py`). El port excluye explicitamente los tensores visuales y los de MTP.

## Capacidades

- Generacion de texto autoregresiva en modo greedy, con batch size 1, sobre la ruta de texto del modelo.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-2B (no verificados de forma independiente en este port).
- Soporte multilingue declarado para 12 idiomas: ingles, esperanto, persa, aleman, frances, chino, japones, coreano, italiano, espanol, ruso e hindi.
- Capacidad de prefill y decodificacion en TPU con latencias documentadas (ver seccion de rendimiento).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo thinking, vision ni audio en este port; los tensores visuales se excluyen explicitamente de la carga.
- Aceptacion de generacion sobre 6 prompts incluida en la ejecucion TPU verificada.

## Casos de uso

- Validacion de paridad de ports JAX/XLA: el flujo documentado (descarga del informe de referencia, ejecucion en TPU, comparacion con `compare_parity.py`) sirve para verificar que una implementacion alternativa de un modelo hibrido reproduce los logits de la referencia dentro de tolerancia.
- Investigacion en arquitecturas hibridas Gated DeltaNet: permite estudiar el comportamiento de las 18 capas GDN frente a las 6 capas de atencion completa en hardware TPU sin depender de GPU.
- Prototipado en TPU gratuita: el modelo cabe en Kaggle TPU v5e-8 y, segun los picos publicados (3,05 GB de HBM), en el TPU v2-8 gratuito de Colab con 8 GB por nucleo, lo que facilita experimentos sin coste de GPU.
- Benchmarking de inferencia en TPU: las latencias de prefill (16,07 ms para 512 tokens, 29,92 ms para 1024) y decodificacion (5,70 ms/token en caliente) permiten comparar el rendimiento de XLA frente a otras pilas de inferencia.
- Generacion de texto acotada en produccion interna: para tareas de batch 1 con prompts de hasta 4096 tokens y salida greedy determinista, el port ofrece un camino de despliegue sobre TPU sin GPU.
- Estudio de consumo de memoria en tensor parallelism: los datos de HBM de malla (4,97 GB con TP=8) y RSS de host (10,674 GB de pico) sirven para dimensionar despliegues TPU de modelos de este tamano.
- Base para ports de mayor escala: la model card remite al patron de loader y `greedy_generate` documentado en el port de 27B, lo que permite reutilizar el codigo para otras geometrias.

## Benchmarks y rendimiento

Los datos publicados son de rendimiento de inferencia y paridad, no de calidad de tarea (no hay MMLU, HumanEval ni GSM8K en la informacion disponible).

| Metrica | Valor |
|---|---|
| Tiempo de carga | ~2,921 s |
| RSS de host, pico | ~10,674 GB |
| HBM de malla, pico | ~3,052 GB |
| Prefill BF16, 512 tokens | 16,07 ms |
| Prefill BF16, 1024 tokens | 29,92 ms |
| Decodificacion BF16 en caliente | 5,70 ms/token |
| Configuracion | batch size 1, greedy, BF16 pesos, FP32 activaciones, TP=8 |
| Paridad de logits | verificada en ultima posicion frente a referencia (detalle en el dataset de benchmarks) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: TPU v5e-8, es decir, 8 chips TPU v5 lite con 16,9 GB de HBM cada uno; el port requiere exactamente 8 dispositivos TPU.
- HBM de malla tras la carga con TP=8: 4,97 GB en total; pico medido de 3,052 GB en la ejecucion verificada.
- Memoria de host: pico de RSS de aproximadamente 10,674 GB durante la carga en streaming.
- GPU: no se necesita GPU en ningun punto del pipeline; `torch` solo se usa como lector BF16 de safetensors en CPU.
- Consumer GPU: no aplica; el port esta escrito para TPU con JAX/XLA y no documenta ruta CUDA.
- Kaggle: TPU v5e-8 gratuito, ruta verificada; usar el stack `jax`/`jaxlib`/`libtpu` de la imagen sin reinstalar y anadir solo `safetensors` con `--no-deps`.
- Google Cloud: TPU VM v5e-8 con la build de JAX TPU que coincida con la imagen, mas `safetensors numpy transformers sentencepiece huggingface_hub` y `torch` CPU.
- Google Colab: el TPU v2-8 gratuito tiene 8 GB de HBM por nucleo y el pico de 3,05 GB del modelo 2B cabe; la model card indica que esta ruta es inferida de los picos publicados y no ha sido verificada.
- Despliegue: CLI propio de la release v1.1.0 (`run_tpu.py`, `compare_parity.py`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este port.
- Throughput: con 5,70 ms/token en decodificacion en caliente y batch 1, el rendimiento es de aproximadamente 175 tokens por segundo en esa configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChukarAI/Qwen3.5-2B-JAX-TPU | no disponible (payload de texto 3,76 GB BF16) | 4096 tokens (limite del port) | TPU v5e-8 | Apache 2.0 | Repo de solo card; codigo en GitHub, pesos upstream |
| Qwen/Qwen3.5-2B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | GPU/CPU (upstream) | Apache 2.0 | Hugging Face, checkpoint completo |
| ChukarAI/Qwen3.8-27B-JAX-TPU | 27B (segun nombre) | no disponible | TPU (port hermano) | no disponible en la informacion proporcionada | Hugging Face y GitHub |

La comparacion con alternativas de la misma categoria (modelos de ~2B con contexto largo) no esta disponible en la informacion proporcionada; no se aportan datos de MMLU ni de otros benchmarks que permitan situar el modelo frente a competidores.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos: solo la model card. Los pesos se transmiten desde Qwen/Qwen3.5-2B y el codigo desde la release de GitHub; sin acceso a ambos, el modelo no es utilizable.
- Alcance restringido: batch size 1, decodificacion greedy unicamente, sin sampling, sin batch mayor que 1, solo texto y contexto de hasta 4096 tokens.
- El port excluye los tensores visuales y los de MTP, por lo que no hay capacidades multimodales ni de prediccion multi-token en esta implementacion.
- Requiere exactamente 8 dispositivos TPU; no hay ruta documentada para GPU ni para TPU con otra topologia.
- La ruta de Google Colab con TPU v2-8 no ha sido verificada; solo se infiere de los picos de memoria publicados.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- No se documenta soporte de tool calling, agentes ni modo thinking en este port; conviene no asumirlos en produccion sin verificacion propia.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y de los pesos upstream deben verificarse en la model card de Qwen/Qwen3.5-2B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es del 5 de diciembre de 2026; se trata de un artefacto reciente y sin validacion comunitaria independiente.
- Los benchmarks publicados son de rendimiento y paridad numerica, no de calidad de tarea; no hay evidencia publica de MMLU, HumanEval ni GSM8K para este port.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChukarAI/Qwen3.5-2B-JAX-TPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Release v1.1.0 en GitHub: https://github.com/ChukarAI/qwen3.8-27b-jax-tpu/releases/tag/v1.1.0
- Dataset de benchmarks y paridad: https://huggingface.co/datasets/ChukarAI/qwen-hybrid-jax-tpu-benchmarks
- Port hermano de 27B: https://huggingface.co/ChukarAI/Qwen3.8-27B-JAX-TPU
