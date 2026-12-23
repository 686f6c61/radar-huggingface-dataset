# naiss-se/sv-decision-qwen35-4b

## Resumen

`naiss-se/sv-decision-qwen35-4b` (tambien referenciado en la model card como `ting-qwen35-4b-v1`) es un adaptador LoRA de rango 32 sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y entrenado en el supercomputador Berzelius de la Universidad de Linkoping. Su proposito no es la generacion de texto abierta, sino la clasificacion de decisiones administrativas suecas con probabilidades calibradas: dado un estado de expediente y una pregunta con opciones, devuelve una eleccion etiquetada con una distribucion de probabilidad fiable.

El modelo resuelve un problema concreto de administracion publica: la necesidad de modelos que no solo acierten, sino que sepan cuando no saben, para poder derivar casos ambiguos a revisores humanos. Para ello combina entrenamiento con perdida conjunta de entropia cruzada y Brier, escalado de temperatura en el conjunto de desarrollo y un umbral de abstencion conformal. Con 43.971 preguntas de decision filtradas por cumplimiento de cinco agencias publicas suecas, alcanza un 95,16 % de exactitud en held-out frente al 62,46 % del modelo base en zero-shot, con un ECE de 0,0104.

Es relevante ahora porque ocupa el puesto numero 2 en el ranking standalone de `SwedishDecisionBench v1` (23 modelos) con una puntuacion SDB de 94,30, y porque su formato de adaptador LoRA de 82 MB permite despliegue en portatil o en infraestructura propia sin exposicion a APIs externas. La licencia Apache-2.0 lo hace utilizable comercialmente, a diferencia de alternativas de mayor tamano del mismo ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, alpha=64) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (modelo base 4B; adaptador LoRA de 82 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16; la cuantizacion depende del modelo base) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 montado sobre `Qwen/Qwen3.5-4B`, un transformer denso de 4.000 millones de parametros. El adaptador anade 82 MB de pesos entrenables, lo que permite reutilizar el modelo base sin duplicar su huella en disco ni en memoria. El entrenamiento se realizo en BF16 sobre 43.971 preguntas de decision administrativa sueca, filtradas por cumplimiento y procedentes de cinco agencias publicas, excluyendo explicitamente los conjuntos `jo_tillsyn`, `COURTS` y cualquier dato personal identificable.

La innovacion tecnica principal es la calibracion. En lugar de optimizar solo la exactitud, la funcion de perdida combina entropia cruzada con perdida de Brier, lo que empuja las probabilidades predichas a reflejar la frecuencia real de acierto. Tras el entrenamiento se aplica escalado de temperatura en el conjunto de desarrollo (T = 1,20) y se fija un umbral de abstencion conformal (`tau_97 = 0,61`) que permite descartar sistematicamente los casos de baja confianza con una garantia estadistica de cobertura del 97 %. La inferencia se realiza en un unico forward pass, restringiendo la salida a los tokens de las opciones (A, B, C...), lo que evita generacion autoregresiva y reduce la latencia.

## Capacidades

- Clasificacion de decisiones administrativas en sueco con probabilidades calibradas (ECE de 0,0104 en held-out).
- Selectividad: con un umbral conformal, alcanza un 98,60 % de exactitud selectiva al 90 % de cobertura.
- Razonamiento contrafactual: 93,0 % de acierto en preguntas `WhatIf`.
- Inferencia en un solo forward pass restringida a tokens de opcion, sin generacion libre.
- Soporte de cascada: puede actuar como Tier-1 entre un cabezal de embeddings y un modelo mayor, con abstencion humana como ultimo nivel.
- Capacidad de fusion con recuperacion de precedentes mediante el encoder `naiss-se/sv-embed-saga-v2` (kNN de precedentes en menos de 2 ms).
- No soporta tool calling ni function calling de forma nativa; su uso como enrutador de agentes se basa en probabilidades calibradas, no en llamadas a herramientas.
- No dispone de modo de razonamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Soporte a la decision publica y triaje de expedientes: el modelo clasifica casos administrativos con probabilidades calibradas y un umbral de abstencion, de modo que los casos ambiguos se derivan automaticamente a gestores humanos. Es adecuado porque su ECE de 0,0104 garantiza que la confianza predicha sea interpretable y porque puede desplegarse on-premise sin exponer datos a APIs externas.
- Cascada conformal de tres niveles: como Tier-1, el modelo resuelve el 55,3 % del trafico con una exactitud standalone del 95,16 % y unos 80 ms de latencia, escalando el 6,0 % de casos dificiles a un modelo Tier-2 y abstrayendo el 2,1 % restante. La cascada completa alcanza un 96,58 % de exactitud automatizada con 111,1 ms de latencia media.
- Juez de recompensa calibrado para RLVR (`CascadeRLJudge`): el modelo puntua decisiones durante el post-entrenamiento de LLMs suecos, con una puerta de calibracion obligatoria (ECE <= 0,05) al arranque. Su calibracion lo hace mas fiable que un juez generativo para asignar recompensas.
- Enrutamiento determinista de flujos agenticos: sustituye el enrutamiento basado en JSON fragil por probabilidades calibradas en un unico forward pass, lo que reduce la varianza y facilita la auditoria de decisiones.
- Despliegue en portatil o edge: al ser un adaptador LoRA de 82 MB mas un indice de precedentes de 43 MB, cabe en equipos de desarrollo y permite prototipado local sin GPU de datacenter.
- Fusion con recuperacion de precedentes: combinado con `sv-embed-saga-v2`, el modelo alcanza 94,69 SDB y 86,11 % de Macro-F1, y ademas presenta casos de praxis sueca citables para explicabilidad ante el ciudadano.
- Evaluacion de conformidad y auditoria: el modelo puede usarse para revisar decisiones ya tomadas y marcar aquellas con baja confianza, como control de calidad retroactivo en expedientes administrativos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SDB Score (SwedishDecisionBench v1) | 94,30 (#2 standalone de 23 modelos) |
| Exactitud held-out | 95,16 % (base zero-shot: 62,46 %) |
| ECE (↓) | 0,0104 (base zero-shot: 0,0827) |
| Macro-F1 | 85,66 % |
| Exactitud selectiva @ 90 % cobertura | 98,60 % |
| WhatIf (contrafactuales) | 93,0 % |
| Conformidad (excluye jo_tillsyn, COURTS y PII) | Si |

Exactitud por agencia en held-out (n = 5.949):

| Agencia | Exactitud |
|---|---|
| CSN Studiemedel | 98,0 % |
| Förvaltning Nästa Steg | 98,5 % |
| ÖKS Överklagande | 88,2 % |
| ÖNH Överklagande | 47,1 % |
| Skolinspektionen Tillsyn | 87,9 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en BF16 para el modelo base de 4B mas el adaptador; en cuantizacion de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 3 GB (estimaciones basadas en el tamano del modelo base, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para produccion; el modelo cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16 y en RTX 3090 o RTX 4070 Ti en cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 sin cuantizar y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM o TGI con soporte PEFT, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y despliegue directo con `transformers` + `peft` como en el ejemplo de la model card.
- Latencia y throughput estimados: unos 80 ms por caso en Tier-1 segun la model card (entorno no especificado); la cascada completa promedia 111,1 ms. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/sv-decision-qwen35-4b` (este) | 4B (LoRA 82 MB) | No disponible | SDB 94,30; acc 95,16 %; ECE 0,0104 | Apache-2.0 | Hugging Face |
| `naiss-se/ting-nemotron35-8b-v1` | 8,49B | No disponible | SDB 96,31; acc 96,96 %; Macro-F1 90,57 %; ECE 0,0088 | No disponible | Hugging Face |
| `naiss-se/ting-gemma4-31b-v1` | 31B | No disponible | Macro-F1 85,88 % (#1 standalone) | No disponible | Hugging Face |
| `Qwen/Qwen3.5-4B` (base zero-shot) | 4B | No disponible | Acc 62,46 %; ECE 0,0827 | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en sueco y en decisiones administrativas suecas; no es un modelo de proposito general y su rendimiento fuera de ese dominio no esta caracterizado.
- El rendimiento es muy desigual por agencia: 47,1 % en ÖNH Överklagande frente a 98,5 % en Förvaltning Nästa Steg, por lo que no debe desplegarse sin evaluacion por agencia.
- La calibracion esta ajustada para el conjunto de desarrollo; cambios en la distribucion de casos en produccion pueden degradar el ECE y, con ello, la fiabilidad del umbral de abstencion.
- El umbral conformal `tau_97 = 0,61` y la temperatura `T = 1,20` son hiperparametros fijados; usarlos fuera del contexto de calibracion invalida la garantia de cobertura.
- El modelo no genera texto libre ni soporta tool calling nativo; su uso como enrutador agentico se limita a la clasificacion de opciones predefinidas.
- El entrenamiento excluyo explicitamente `jo_tillsyn`, `COURTS` y datos personales identificables, lo que limita su aplicabilidad en esos ambitos.
- Aunque la licencia es Apache-2.0, la model card no detalla las condiciones de la licencia del modelo base `Qwen/Qwen3.5-4B`, que deben verificarse antes de uso comercial.
- El repositorio tiene 89 descargas y 0 likes, por lo que existe poca validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluacion: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder de embeddings: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo flagship Tier-2: https://huggingface.co/naiss-se/ting-nemotron35-8b-v1
- Modelo Tier-2 Gemma: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Paper tecnico (PDF): https://huggingface.co/naiss-se/sv-decision-qwen35-4b/blob/main/paper/paper.pdf
