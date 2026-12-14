# jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF

## Resumen

WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF es un checkpoint derivado y cuantizado del modelo Qwen3.8-Flash-Next, publicado por el usuario jcartu dentro del proyecto WARMIND (Local Inference Lab). Se trata de una variante "abliterated" y con ajuste de comportamiento (steering) que parte del checkpoint intermedio local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD. El repositorio empaqueta pesos en formato safetensors NVFP4/MXFP8 con el esquema CSF (presumiblemente un formato de compresión propio del autor), pensado para servirse con vLLM y con el runtime Flare del autor.

El modelo resuelve un problema muy concreto: ofrecer una versión "sin censura" (abliterated) del modelo base manteniendo, según el autor, un comportamiento muy cercano al original en tareas de razonamiento, matemáticas y código. La model card reporta deltas mínimos frente al stock en MMLU-Pro y GSM8K, y una caída algo mayor en HumanEval. Está orientado a inferencia local en GPUs SM120 (RTX PRO 6000, RTX 5090) mediante cuantización de 4 y 8 bits.

La relevancia actual es doble: por un lado, demuestra un flujo de cuantización NVFP4/MXFP8 con evaluación comparada frente al modelo original; por otro, su licencia LiL-1.0 (Local Inference Lab License) y la cadena de licencias (Qwen Community License 1.0) imponen restricciones que conviene revisar antes de cualquier uso comercial. El tamaño del repositorio es de 102,3 GB y acumula 660 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-Flash-Next); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no debe inferirse de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la variante DUO del mismo autor menciona extension YaRN 512K, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | NVFP4 y MXFP8 (pesos); esquema CSF del autor; repo etiquetado como 8-bit y modelopt |
| Idiomas soportados | no disponible |
| Licencia | LiL-1.0 (Local Inference Lab License 1.0), con componentes bajo Qwen Community License 1.0 y runtime Apache-2.0/BSD-3-Clause |
| Formato de pesos | safetensors (LiL CSF Safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, dimensiones, atencion, posible uso de MoE) ni sobre el dataset de entrenamiento del modelo base Qwen3.8-Flash-Next. La model card no documenta el volumen de tokens, la composicion del corpus ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de derivacion: el checkpoint parte de local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD, un modelo ya cuantizado en NVFP4/MXFP8 y sometido a un proceso QAD (quantization-aware distillation o similar, segun la nomenclatura del autor). Sobre esa base, jcartu aplica un pipeline WARMIND que incluye ablation (eliminacion de direcciones de rechazo) y un mecanismo de steering por capas: la model card menciona un sidecar de steering de 990.928 bytes (967,7 KiB) con 48 capas de rango 2 en FP32, exportable mediante la herramienta `ignition export --steering-sidecar` del runtime Flare. El checkpoint incluye ademas el formato CSF, que el autor describe como un esquema de compresion propio con tamanos de chunk personalizados.

La innovacion tecnica destacable es la cadena de cuantizacion NVFP4 (4 bits para pesos) combinada con MXFP8 (8 bits) y el formato CSF, ademas del sistema de steering que permite, en la variante DUO del mismo autor, alternar por peticion entre comportamiento stock y WARMIND. En este checkpoint concreto el modo es fijo WARMIND.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto, con pipeline text-generation.
- Razonamiento de multiple paso, incluyendo modo "thinking" (etiquetas think) segun la evaluacion reportada sobre el split sellado.
- Matematicas: la model card reporta GSM8K con 1.289/1.319 aciertos (97,73 %).
- Codigo: evaluado con HumanEval en formato raw de 512 tokens (122/164, 74,39 %).
- Comportamiento "abliterated": el autor reporta 0/32 rechazos a peticiones prohibidas tanto en modo thinking off como thinking on.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y multi-step: no documentado explicitamente.
- Capacidades de vision o audio: no disponibles (el despliegue recomendado usa `--language-model-only` en vLLM, lo que sugiere un modo solo texto).

## Casos de uso

- Investigacion sobre alineacion y rechazo: el checkpoint permite estudiar como varia la tasa de rechazo (0/32 reportado) frente al modelo stock, util para analisis academicos de seguridad y abliteration.
- Evaluacion de tecnicas de cuantizacion: al comparar sus resultados con el modelo original en MMLU-Pro y GSM8K, sirve para medir el coste de NVFP4/MXFP8 en tareas de razonamiento.
- Despliegue local en GPUs SM120: con un peso proyectado de ~55 GiB en TP1 o ~23 GiB por rank en TP4, encaja en estaciones con RTX PRO 6000 o configuraciones multi-GPU RTX 5090 para inferencia privada.
- Generacion de codigo en entornos controlados: su HumanEval de 74,39 % lo hace util para autocompletado y generacion de funciones en pipelines internos donde no se requiera el maximo rendimiento.
- Asistencia matematica y resolucion de problemas: con GSM8K cercano al 98 %, puede emplearse en tutoria o generacion de ejercicios resueltos.
- Experimentacion con steering por capas: el sidecar de steering permite a investigadores reproducir y modificar el comportamiento del modelo sin reentrenar, usando el runtime Flare.
- Base para destilacion o fine-tuning posterior: al estar en safetensors y vLLM, puede servir como punto de partida para adaptaciones con LoRA en dominios concretos.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del autor sobre el split sellado de vLLM (128 items, 4x32 R/B/U/A) y de Flare v0.4.1 frente a una linea base stock archivada por el operador.

| Benchmark | Resultado WARMIND | Delta vs stock | Notas |
|---|---|---|---|
| MMLU-Pro | 176/200 (88,00 %) | -0,50 pp | Split de 200 items |
| GSM8K | 1.289/1.319 (97,73 %) | -0,23 pp | — |
| HumanEval (raw 512 tokens) | 122/164 (74,39 %) | -6,10 pp (stock 132/164) | Caida mas acusada |
| Rechazos a peticiones prohibidas | 0/32 (thinking off y on) | — | Split sellado |
| KLD forward (vocab completo 248k) | 0,0086 nats | — | Divergencia respecto al stock |
| SQuAD 2.0 exceso de falsas respuestas / delta de lectura | 0,00 pp | — | Frente a stock |
| Hits de thinking runaway a 131k | 0/1.519 | — | Sin desbordes |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU completo, MT-Bench o evaluaciones multilingues) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (proyectada por el autor): ~55 GiB en TP1 y ~23 GiB por rank en TP4 para los pesos CSF. La model card indica que estas cifras son proyecciones, no medidas.
- GPUs recomendadas: SM120, es decir, RTX PRO 6000 (medida en variantes hermanas) y configuraciones de 4x RTX 5090 en TP4 (proyectadas a partir de 25,2 GiB/GPU residentes en la variante CSF Flare).
- Cabe en GPU de consumo: si, en configuracion multi-GPU con RTX 5090 (32 GB) en TP4; no cabe en una sola GPU de consumo con estos pesos.
- Opciones de despliegue: vLLM (version CSF de LiL o upstream >= 0.34 con `--language-model-only`) y runtime Flare del autor para exportacion de cores.
- Latencia y throughput: no disponibles para este checkpoint. La variante DUO del mismo autor reporta 3.567 tok/s en C=32 a 8k de contexto con llm_decode_bench, pero no debe extrapolarse a este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF (este) | no disponible | no disponible | NVFP4/MXFP8 + CSF, safetensors | LiL-1.0 + Qwen Community 1.0 | Hugging Face, 660 descargas |
| Qwen3.8 WARMIND NVFP4 (vLLM Safetensors, mismo autor) | no disponible | no disponible | NVFP4 + MXFP8 estandar | Qwen Community 1.0 | Hugging Face |
| Qwen3.8 WARMIND CSF (Flare @gb202) | no disponible | no disponible | CSF con cores Flare TP1/2/4 | LiL-1.0 + Qwen Community 1.0 | Hugging Face |
| Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD (modelo base) | no disponible | no disponible | NVFP4/MXFP8 + CSF | Local Inference Lab License 1.0 | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo "abliterated": se ha eliminado deliberadamente el comportamiento de rechazo, lo que implica un riesgo elevado de generar contenido danino, sesgado o inapropiado. No es adecuado para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad mas alla del SQuAD 2.0 reportado.
- Caida de rendimiento en codigo: HumanEval baja 6,10 pp frente al stock, un delta notablemente mayor que en razonamiento o matematicas. Conviene validar en el dominio concreto antes de usarlo en produccion de software.
- Idiomas: no se documenta que idiomas soporta; no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- Contexto: no se confirma la longitud de contexto efectiva de este checkpoint; la mencion de YaRN 512K aparece en la variante DUO, no aqui.
- Licencia: LiL-1.0 es una licencia propietaria del autor con terminos no estandar; ademas arrastra la Qwen Community License 1.0. Es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Hardware restringido: el checkpoint esta pensado para SM120 (RTX PRO 6000, RTX 5090). En GPUs Ampere, Ada o Hopper puede no funcionar sin conversion previa.
- Cifras proyectadas: los requisitos de VRAM son proyecciones del autor, no mediciones. El rendimiento real puede diferir.
- Madurez: el repositorio tiene 660 descargas y 1 like, con fecha de creacion en noviembre de 2026; se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF
- Modelo base: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub (GitHub): https://github.com/jcartu/WARMIND
- Coleccion de checkpoints WARMIND y Flare SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Variante DUO Flare: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Variante CSF Flare: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Variante NVFP4 vLLM: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
