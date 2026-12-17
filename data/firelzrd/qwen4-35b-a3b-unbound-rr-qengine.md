# firelzrd/Qwen4-35B-A3B-Unbound-RR-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-RR-QEngine es un checkpoint cuantizado en formato A-KF para el motor de inferencia QEngine, derivado de Qwen4-35B-A3B-Unbound-RR (a su vez basado en el modelo MoE Qwen4-35B-A3B de Alibaba Cloud y en la variante Unbound de nokeep). El modelo aplica una ablacion de cabezas de atencion: las cabezas 9 y 12 de la ultima capa estan desactivadas (sus columnas de entrada en `o_proj` son cero) con el objetivo de reducir bucles de repeticion durante el modo de razonamiento extendido.

La cuantizacion de los expertos enrutados se realiza con GPTQ por capas sobre una rejilla no uniforme de 16 niveles ("kf") con una escala fp16 por grupo de 128, mientras que atencion, expertos compartidos y `lm_head` se almacenan en BF16 (QEngine los redondea a INT8 al cargar). Es un modelo experimental: la calidad de cuantizacion frente a BF16 se midio sobre texto retenido (KL de siguiente token 0.0781, acuerdo top-1 del 91.9%), pero el efecto sobre los bucles, la velocidad y la precision en tareas no se han medido en este checkpoint.

Su relevancia radica en que demuestra una via practica de servir modelos MoE grandes en GPUs de consumo mediante cuantizacion agresiva de expertos combinada con decodificacion especulativa (DFlash2), a costa de depender de un motor concreto (QEngine, solo CUDA) y de un formato propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cabezas 9 y 12 de la ultima capa desactivadas; no es una arquitectura de capas en bucle |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 262144 tokens (valor usado en el ejemplo de despliegue con `--max-ctx 262144`) |
| Tipos de cuantizacion | Expertos enrutados en 4 bits sobre rejilla "kf" de 16 niveles (escala fp16 por grupo de 128); atencion, expertos compartidos y `lm_head` en BF16 (redondeados a INT8 al cargar); tabla n-gram en INT8 |
| Idiomas soportados | No disponible (los tags indican "multilingual"; el calibrado incluye ingles y japones) |
| Licencia | Apache-2.0 (con obligacion de atribucion a "Qwen4-35B-A3B-Unbound by nokeep" si se ofrece como servicio o producto) |
| Formato de pesos | safetensors (layout A-KF de QEngine), con `ngram_int8.safetensors`, `token_rank.bin`, `expert_prior.bin` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parametros totales y 3B activos, segun la nomenclatura del modelo base Qwen4-35B-A3B. Sobre esa base, la variante Unbound de nokeep introduce el checkpoint Unbound v1.4 (commit `51d1db6`), y la variante RR aplica una ablacion de cabezas: las cabezas de atencion 9 y 12 de la ultima capa se anulan poniendo a cero sus columnas de entrada en `o_proj`, lo que reduce los bucles de repeticion durante el razonamiento extendido. El autor indica explicitamente que no se trata de una arquitectura de capas en bucle.

La cuantizacion se realizo con GPTQ capa por capa: tamano de grupo 128, damping 0.01, sin act-order, escala igual a absmax/8 multiplicada por el mejor de seis factores, y redondeo al nivel mas cercano de la rejilla "kf" de 16 niveles leida del checkpoint A-KF publicado. Las activaciones se propagaron a traves de las capas ya cuantizadas y los pesos densos se redondearon a INT8 como hace QEngine. El calibrado empleo 128 fragmentos de 2048 tokens de fuentes publicas con esta composicion por caracteres: codigo de la biblioteca estandar de Python (35%), `glaiveai/glaive-function-calling-v2` (20%), Wikipedia en ingles 20231101 (13%), Wikipedia en japones 20231101 (12%), `openai/gsm8k` train (10%) y `kunishou/databricks-dolly-15k-ja` (10%). No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional y modo de razonamiento extendido (el modelo esta orientado a mitigar bucles de repeticion en fase de "thinking").
- Razonamiento matematico: el calibrado incluye GSM8K, lo que sugiere soporte de tareas aritmeticas de varios pasos.
- Generacion de codigo: el calibrado incluye codigo de la biblioteca estandar de Python.
- Tool calling / function calling: el calibrado incluye el dataset `glaive-function-calling-v2`.
- Capacidades multilingues: los tags indican "multilingual" y el calibrado incluye japones e ingles.
- Decodificacion especulativa opcional mediante el modelo borrador DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`).
- Tabla n-gram incluida (`ngram_int8.safetensors`) para aceleracion de decodificacion.
- No se indica soporte de vision en la informacion disponible (el ejemplo de despliegue pasa `--vision 0`).

## Casos de uso

- Servicio de generacion de texto en produccion con QEngine: el checkpoint esta disenado para cargarse directamente en el motor QEngine (CUDA, version 1.7.3 o superior), con contexto configurable hasta 262144 tokens, por lo que encaja en despliegues que ya usan este motor y necesitan un MoE de 35B con 3B activos.
- Razonamiento multi-paso con bucles de repeticion mitigados: la ablacion de las cabezas 9 y 12 de la ultima capa busca reducir repeticiones durante el modo de pensamiento, lo que resulta relevante en tareas de analisis o resolucion de problemas donde el modelo genera cadenas de razonamiento largas.
- Asistentes con tool calling: el calibrado con `glaive-function-calling-v2` (20% de la composicion) indica que el modelo mantiene capacidad de invocar funciones, adecuado para agentes que llaman a APIs.
- Generacion asistida de codigo en pipelines internos: el calibrado incluye un 35% de codigo Python de la biblioteca estandar, por lo que el modelo es util para autocompletado y generacion de codigo Python en entornos con GPUs CUDA.
- Atencion al cliente multilingue: con contexto de hasta 262144 tokens y soporte declarado de varios idiomas (calibrado en ingles y japones), puede gestionar conversaciones multi-turno largas con historial extenso.
- Evaluacion de tecnicas de cuantizacion: el checkpoint incluye metricas de calidad frente a BF16 (KL 0.0781, acuerdo top-1 91.9%), lo que lo convierte en una referencia para estudiar el impacto de la cuantizacion GPTQ sobre rejilla no uniforme en modelos MoE.
- Decodificacion acelerada con borrador DFlash2: combinando el checkpoint con `RadixArk/Qwen4-35B-A3B-Dflash2` y `FLASH_DFLASH=1` se puede reducir la latencia de decodificacion en despliegues con dos GPUs en paralelo (TP2), como en la configuracion probada con 2 x RTX 3090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de calidad de cuantizacion frente al modelo BF16 (Qwen4-35B-A3B-Unbound-RR) sobre 16 fragmentos retenidos de 2048 tokens:

| Metrica | Valor |
|---|---|
| KL de siguiente token (cuantizado vs BF16) | 0.0781 |
| Acuerdo top-1 | 91.9% |
| NLL de los tokens verdaderos (BF16) | 1.6277 |
| NLL de los tokens verdaderos (cuantizado) | 1.6249 |

El autor advierte que estas cifras no son comparables con las del checkpoint A-KF, que usan otro texto y otro procedimiento. Tampoco se midieron el efecto sobre los bucles de repeticion, la velocidad ni la precision en tareas en este checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 66.4 GB en disco. El autor indica que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPUs recomendadas: el autor reporta que la version anterior del motor se probo con 2 x RTX 3090 en TP2 con DFlash2; no hay datos de rendimiento en A100, H100 u otras GPUs.
- GPU de consumo: el ejemplo de despliegue con 2 x RTX 3090 (24 GB cada una) sugiere que el modelo puede servirse en GPUs de consumo de gama alta en configuracion tensor-parallel de 2 vias, aunque no se indica la VRAM exacta necesaria.
- Opciones de despliegue: exclusivamente QEngine (CUDA, version 1.7.3 o superior; el build anterior se probo en 2.1.0) mediante la imagen Docker `ghcr.io/bpx03/qengine:2.1.0`, con variables como `QE_MODEL`, `QE_EXTRA_ARGS=--max-ctx 262144 --replicas 0 --vision 0`, `FLASH_PAR=pp_prefill` y `FLASH_DFLASH=1`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-RR-QEngine (este) | 35B totales, 3B activos (no verificado) | Hasta 262144 tokens | A-KF para QEngine (CUDA) | Apache-2.0 con atribucion a nokeep | Experimental; ablacion de cabezas 9 y 12 |
| firelzrd/Qwen4-35B-A3B-Unbound-RR | 35B totales, 3B activos (no verificado) | No disponible | BF16 safetensors | Apache-2.0 con atribucion a nokeep | Modelo base de este checkpoint; referencia de calidad |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales, 3B activos (no verificado) | No disponible | A-KF para QEngine | No disponible | Checkpoint A-KF de referencia para el layout y la rejilla kf |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos (no verificado) | No disponible | No disponible | Apache-2.0 | Modelo base original de Alibaba Cloud |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el autor declara explicitamente que el efecto de la ablacion sobre los bucles de repeticion, la velocidad y la precision en tareas no se ha medido en este checkpoint.
- Dependencia de motor: solo funciona en QEngine (CUDA, version 1.7.3 o superior); no hay soporte documentado para vLLM, llama.cpp, Ollama u otros motores, lo que limita su portabilidad.
- Calidad de cuantizacion medida solo con KL y acuerdo top-1 sobre texto retenido; no hay evaluaciones de tareas que confirmen el impacto real en razonamiento, codigo o matematicas.
- El archivo `expert_prior.bin` se copia del checkpoint A-KF sin volver a medirse para este modelo, por lo que los modos de ahorro de memoria pueden no estar optimizados.
- El modelo borrador DFlash2 no esta incluido y es necesario descargarlo aparte para aprovechar la decodificacion especulativa.
- Obligacion de atribucion: segun el NOTICE de nokeep, cualquier servicio alojado, API o producto que ofrezca este modelo o un derivado debe acreditar "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al ser un modelo experimental cuantizado, se recomienda validacion en produccion.
- Idiomas: los tags indican "multilingual", pero no se detalla la lista de idiomas soportados ni su calidad; el calibrado solo cubre ingles y japones.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM ni tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-QEngine
- Modelo base (Unbound-RR): https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- Revision anterior del checkpoint: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-QEngine/tree/a349993cb3d1c5e3ab864a58376fea866167014e
- Checkpoint A-KF de referencia: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Motor QEngine: https://github.com/bpx03/QEngine
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- nokeep: https://nokeep.ai
- Discusion sobre la ablacion de cabezas: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/130
