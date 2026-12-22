# batschu/NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-LoRA

## Resumen

NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-LoRA es un adaptador LoRA publicado por el usuario batschu sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de arquitectura MoE propiedad de Mistral. El adaptador se centra en razonamiento matematico, programacion, logica y problemas STEM en ingles, y forma parte de una serie de experimentos de fine-tuning del autor sobre el mismo backbone.

Tecnicamente es un LoRA de rango 64 y alpha 128 con 111.738.880 parametros FP32 distribuidos en 216 modulos, entrenado con secuencias de hasta 8.192 tokens durante 2.659 pasos sobre una unica NVIDIA RTX PRO 6000 Blackwell Server Edition. El repositorio ocupa 0,4 GB porque solo contiene el adaptador, no los pesos base (que el autor cifra en unos 59 GiB). Emplea un cargador nativo de NeMo AutoModel y no sigue el formato estandar de PEFT, lo que condiciona su despliegue.

Su relevancia es acotada: se trata de una publicacion experimental con cero descargas y cero likes en el momento de la consulta, orientada a quien quiera reproducir o reutilizar el pipeline de entrenamiento del autor sobre el backbone NemoChonk. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), solo metricas de perplejidad sobre un conjunto de validacion propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) heredada del base; adaptador LoRA sobre backbone congelado |
| Parametros totales | 95B en el modelo base (A7B); adaptador de 111.738.880 parametros FP32 en 216 modulos |
| Parametros activos | 7B (segun la nomenclatura A7B del modelo base) |
| Longitud de contexto | 8.192 tokens de secuencia maxima de entrenamiento |
| Tipos de cuantizacion | MXFP4 en los expertos enrutados del base (packed MXFP4); no se detallan otras cuantizaciones del adaptador |
| Idiomas soportados | Ingles para el fine-tuning; el modelo base es multilingue |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | lora_adapter.safetensors y lora_config.json (nombres nativos de NeMo AutoModel, no PEFT estandar) |

Datos adicionales del adaptador: rango 64, alpha 128, paso final de entrenamiento 2.659 de 2.659, optimizador AdamW, learning rate pico 5e-5, ocho ejemplos por paso de optimizador, una sola pasada programada. SHA-256 del adaptador: `cd027797fde1f45a745f3b6b51067e0da59b2ca4c200bb7d1e17f4fc21cd5f55`.

## Arquitectura y entrenamiento

El backbone es un modelo MoE de Mistral con 95B parametros totales y 7B activos, cuyos expertos enrutados se almacenan en MXFP4 empaquetado. Sobre ese backbone congelado se entrena un LoRA de rango 64 y alpha 128 en 216 modulos, con nombres de modulo nativos de NeMo AutoModel. El entrenamiento se ejecuto en una sola NVIDIA RTX PRO 6000 Blackwell Server Edition, con AdamW, learning rate pico de 5e-5, ocho ejemplos por paso de optimizador y una unica pasada programada. La cache de entrenamiento contenia 21.273 ejemplos, de los que el schedule usa 21.272 en grupos completos de ocho.

La mezcla de datos v3 en ingles combina 15 datasets publicos de Hugging Face orientados a razonamiento, matematicas, programacion competitiva y logica: trazas de codigo y depuracion, blends de programacion competitiva en Python, destilaciones de modelos tipo DeepSeek y GLM, problemas verificables de Codeforces, Nemotron-Math-v2, puzzles logicos y conjuntos de razonamiento cientifico. La mezcla EN excluye los datasets dedicados en aleman presentes en otras variantes de la serie. El autor advierte que las revisiones individuales de los datasets no se fijaron (no estan pinneadas), lo que limita la reproducibilidad exacta. El release no incluye ejemplos de entrenamiento, estado del optimizador ni cache de entrenamiento.

No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El cargador de referencia usa decodificacion greedy sin cache KV en el ejemplo corto.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento matematico y problemas STEM.
- Programacion: el mix de datos incluye programacion general, programacion competitiva en Python y trazas de depuracion, aunque el autor aclara que no hay dataset dedicado a Godot.
- Razonamiento logico y resolucion de puzzles, segun los datasets de logica incluidos en el mix.
- Razonamiento en cadena (chain-of-thought) entrenado sobre datasets de trazas CoT y problemas verificables.
- Capacidad multilingue heredada del modelo base, aunque el fine-tuning se realizo solo en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el adaptador se describe como text-only.

## Casos de uso

- Generacion asistida de codigo en entornos de desarrollo: el adaptador se entrena sobre trazas de codigo y depuracion y blends de programacion competitiva, por lo que puede usarse como asistente de autocompletado y explicacion de codigo en inglés dentro de un IDE o pipeline de revision.
- Resolucion de problemas matematicos paso a paso: los datasets Nemotron-Math-v2 y de razonamiento matematico del mix lo orientan a explicar derivaciones y comprobar resultados, util en herramientas educativas o de validacion de ejercicios.
- Analisis de problemas de logica y puzzles: el mix incluye datasets especificos de puzzles logicos, lo que lo hace adecuado para tareas de evaluacion de razonamiento estructurado o generacion de explicaciones logicas.
- Prototipado de pipelines de razonamiento sobre el backbone NemoChonk: al ser un LoRA nativo de NeMo AutoModel, permite a investigadores comparar el efecto del fine-tuning frente al base usando el mismo loader y el mismo conjunto de validacion.
- Generacion de soluciones para programacion competitiva: el entrenamiento con problemas verificables de Python y CoT de Codeforces lo orienta a producir soluciones y explicaciones para problemas de algoritmia.
- Experimentacion academica en fine-tuning eficiente: con 111,7 M de parametros entrenables sobre un backbone de 95B congelado, sirve como caso de estudio reproducible de LoRA de rango 64 sobre un MoE cuantizado en MXFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta perplejidad (PPL) sobre tokens de respuesta supervisados en un conjunto de validacion propio, comparando base y adaptador:

| Dominio | Muestras | Tokens | PPL base | PPL original | Cambio |
|---|---:|---:|---:|---:|---:|
| Global | 205 | 414.736 | 2,268 | 1,939 | -14,51% |
| Codigo | 56 | 126.266 | 2,159 | 1,960 | -9,22% |
| Matematicas | 51 | 144.100 | 2,376 | 1,899 | -20,08% |
| Logica | 43 | 24.487 | 1,511 | 1,253 | -17,07% |
| STEM y razonamiento | 55 | 119.883 | 2,454 | 2,151 | -12,35% |

El propio autor advierte que estas cifras no miden precision de resolucion de problemas ni exito de ejecucion de codigo, y que los conjuntos de validacion DE y EN difieren, por lo que solo deben compararse las columnas emparejadas dentro de la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint base ocupa aproximadamente 59 GiB en disco; en MXFP4 empaquetado cabe en GPUs de 80 GB (A100 80GB, H100 80GB) con margen para cache KV. No se dispone de cifras de VRAM en tiempo de ejecucion publicadas por el autor.
- GPU recomendadas: NVIDIA A100 80GB, H100 80GB o superior para el backbone completo. El entrenamiento del adaptador se realizo en una NVIDIA RTX PRO 6000 Blackwell Server Edition.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en configuracion completa; no se documentan opciones de cuantizacion adicional del adaptador ni del base para reducir huella.
- Opciones de despliegue: el autor proporciona un cargador nativo (`load_adapter.py`) que requiere CUDA, NeMo AutoModel, Flash Linear Attention, mistral-common, Transformers, Triton y huggingface_hub. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato no es PEFT estandar, por lo que los flujos habituales de PEFT no aplican directamente.
- Latencia y throughput: no disponibles. El ejemplo de referencia usa decodificacion greedy sin cache KV con limite de 2.048 tokens, lo que implica un rendimiento bajo y no representativo de un despliegue en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| batschu/NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-LoRA | 95B totales / 7B activos (base) + 111,7 M adaptador | 8.192 tokens (entrenamiento) | Solo PPL propio; sin benchmarks publicos | mistral-5-ecosystem-open-weight-license | Repo de 0,4 GB, 0 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | Base de referencia del adaptador | mistral-5-ecosystem-open-weight-license | Publico en Hugging Face |
| batschu/NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA | Mismo backbone + LoRA | no disponible | Validacion propia en aleman | mistral-5-ecosystem-open-weight-license | Publico en Hugging Face; variante DE de la misma serie |

No se dispone de comparativas con modelos de la misma categoria (otros MoE de ~95B con fine-tuning de razonamiento) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse solo en ingles, el adaptador puede degradar el comportamiento multilingue del base en otros idiomas.
- Riesgo de alucinacion: no evaluado. Las metricas de perplejidad no miden exactitud factual ni correccion de codigo.
- Limitaciones de contexto: la secuencia maxima de entrenamiento es de 8.192 tokens; no se garantiza comportamiento correcto por encima de esa longitud.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license impone condiciones para uso comercial y alojado que deben revisarse en LICENSE.md antes de cualquier despliegue en produccion.
- El adaptador no sigue el formato PEFT estandar; requiere el cargador nativo de NeMo AutoModel y las dependencias listadas en runtime.json, lo que complica la integracion con servidores de inferencia convencionales.
- Las revisiones de los datasets de entrenamiento no estan fijadas, por lo que la replicacion exacta del entrenamiento no esta garantizada.
- El release no incluye datos de entrenamiento, estado del optimizador ni cache, limitando la auditoria del proceso.
- El ejemplo de inferencia incluido no usa cache KV y limita la salida a 2.048 tokens; no debe tomarse como referencia de rendimiento en produccion.
- El autor indica que la mezcla v3 no incluye un dataset dedicado a Godot, por lo que no debe esperarse calidad especifica en ese dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/batschu/NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision fijada del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Runtime nativo del autor: https://huggingface.co/batschu/NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA/tree/ea7c5b11239db431ef78a6094cd88947b7b3b4f7/scripts
- Licencia (LICENSE.md en el repo del adaptador): https://huggingface.co/batschu/NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-LoRA/blob/main/LICENSE.md
