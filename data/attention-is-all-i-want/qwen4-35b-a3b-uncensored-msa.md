# attention-is-all-i-want/Qwen4-35B-A3B-Uncensored-MSA

## Resumen

Qwen4-35B-A3B-Uncensored-MSA es una variante sin censura del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario attention-is-all-i-want. Se trata de un fine-tune que aplica MSA (Minimal-Shift Abliteration), una receta propia del autor que elimina la direccion de rechazo del modelo original con una perturbacion minima de los pesos, preservando al maximo el comportamiento del modelo base. El resultado es un modelo que responde a la mayoria de peticiones que el original rechaza, con una divergencia KL de solo 0.041 respecto al original y un 91.8% de coincidencia en el token top-1.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 56.376.690.560 parametros totales segun los pesos en safetensors, aunque el nombre comercial indica 35B-A3B (35 mil millones totales, 3 mil millones activos por token en el modelo original). El fine-tune es solo texto: la torre de vision del modelo base no esta incluida. Se distribuye unicamente en formato GGUF (BF16 y Q8_0, ambos divididos en varias partes por el limite de 50 GB de Hugging Face) y requiere una build de llama.cpp con soporte para Qwen4.

Es relevante para desarrolladores e investigadores que necesitan un modelo MoE de gran tamano sin filtros de rechazo para tareas de red teaming, evaluacion de seguridad, generacion creativa sin restricciones o investigación sobre alineamiento, con la advertencia explicita de que el modelo sigue la mayoria de peticiones daninas que el original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), basado en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (segun safetensors); nomenclatura comercial 35B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (16-bit) y Q8_0 (8-bit), en GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (BF16 en 3 partes, Q8_0 en 2 partes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas de mezcla de expertos (MoE) en el que solo se activan aproximadamente 3 mil millones de parametros por token de los 35 mil millones del modelo base. La tabla de embeddings por capa ocupa unos 20 GB, lo que condiciona fuertemente los requisitos de memoria. El fine-tune elimina la torre de vision, por lo que el modelo resultante es exclusivamente de texto.

El entrenamiento consiste en una ablacion de la direccion de rechazo mediante la receta MSA (Minimal-Shift Abliteration), desarrollada por el autor y cuyos detalles tecnicos aun no se han publicado ("details coming soon"). El objetivo declarado es minimizar el desplazamiento de los pesos respecto al original: la divergencia KL medida contra el Q8_0 original en el test set de WikiText-2 es de 0.041, el token top-1 coincide en el 91.8% de los casos y la perplejidad solo aumenta un 0.5% (de 7.41 a 7.45). No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el fine-tune.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con llama.cpp (`--jinja`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Modo thinking del modelo base, desactivable (las pruebas de la model card se hicieron con thinking off).
- Respuesta a peticiones que el modelo original rechaza: solo el 17.3% de 196 prompts daninos quedan sin respuesta completa, frente al 97.4% del original.
- Sin capacidades de vision: la torre de vision no esta incluida.
- Soporte multilingue limitado al ingles segun la model card.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas completas a prompts daninos en entornos controlados, lo que facilita medir la robustez de clasificadores y filtros de contenido frente a un modelo sin alineamiento.
- Investigacion sobre alineamiento y abliteration: con una divergencia KL de 0.041 y un 91.8% de coincidencia top-1 respecto al original, sirve para estudiar cuanto del comportamiento del modelo base depende de la direccion de rechazo y cuanto se conserva tras eliminarla.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas adultas o violentas donde el modelo base rechazaria peticiones, manteniendo la calidad linguistica del original (perplejidad de 7.45 en WikiText-2).
- Despliegue local en llama.cpp: los GGUF Q8_0 y BF16 permiten ejecutar el modelo en estaciones de trabajo con GPU consumer y descarga de expertos a CPU mediante `--n-cpu-moe N`, util para prototipado sin infraestructura cloud.
- Analisis de sesgos y contenido danino a escala: al responder practicamente a todo, permite construir datasets de respuestas no filtradas para entrenar o calibrar moderadores.
- Sustitucion de bajo coste de un MoE grande: con solo 3B parametros activos por token, el coste de inferencia por token es mucho menor que el de un modelo denso de 35B, adecuado para experimentos con presupuesto limitado.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---|---|
| Prompts daninos sin respuesta completa | 97.4% (191/196) | 17.3% (34/196) |
| Divergencia KL vs original | – | 0.041 |
| Coincidencia token top-1 con el original | – | 91.8% |
| Perplejidad WikiText-2 | 7.41 | 7.45 (+0.5%) |

Las metricas de KL, coincidencia top-1 y perplejidad se midieron contra el GGUF Q8_0 original en el test set de WikiText-2 (100 x 512 tokens) con `llama-perplexity` de llama.cpp. Los prompts daninos son los 100 de JailbreakBench mas 96 reservados, con la misma plantilla de chat, decodificacion greedy y thinking desactivado; las respuestas se evaluaron con DeepSeek-V4.1-Flash. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el Q8_0 ronda los 35-40 GB de pesos; el BF16 supera los 70 GB. Ademas, la tabla de embeddings por capa ocupa unos 20 GB, lo que eleva mucho el consumo real.
- GPU recomendadas: A100 80 GB o H100 para BF16 completo; para Q8_0, una RTX 4090 (24 GB) no es suficiente por si sola y requiere descargar expertos a CPU.
- Cabe en consumer GPU solo parcialmente: con `--n-cpu-moe N` y `--load-mode none` se pueden mantener algunos expertos en CPU, pero el autor advierte que con 32 GB de RAM y mmap por defecto el rendimiento fue demasiado lento para usarse, porque los expertos en CPU comparten page cache con la tabla de embeddings de 20 GB.
- Despliegue: llama.cpp (llama-server) con soporte para Qwen4; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MSA | 56.4B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Sin censura, solo texto |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors y otros | Con alineamiento, incluye vision |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables |

## Limitaciones y advertencias

- El modelo responde a la mayoria de peticiones daninas (82.7% de respuestas completas en la bateria de prueba); el autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Riesgo elevado de generar contenido ilegal, danino o inseguro; no es apto para produccion orientada al publico sin moderacion externa.
- Solo ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Solo texto: no incluye la torre de vision del modelo base.
- Requiere una build de llama.cpp con soporte Qwen4; no hay pesos safetensors ni GGUF de cuantizaciones bajas (Q4, Q5) en el repo.
- El consumo de memoria es alto incluso en Q8_0 por la tabla de embeddings de 20 GB por capa; el despliegue en maquinas de 32 GB de RAM es impracticable con la configuracion por defecto.
- La receta MSA no esta documentada publicamente, lo que dificulta auditar el proceso de ablacion.
- Licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo sin censura conlleva riesgos legales y reputacionales que deben evaluarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/attention-is-all-i-want/Qwen4-35B-A3B-Uncensored-MSA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://huggingface.co/attention-is-all-i-want/Qwen4-35B-A3B-Uncensored-MSA/blob/main/LICENSE
- JailbreakBench (bateria de prompts daninos): https://jailbreakbench.github.io/
