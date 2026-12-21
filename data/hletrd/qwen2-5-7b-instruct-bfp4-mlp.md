# hletrd/Qwen2.5-7B-Instruct-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada y empaquetada por el usuario hletrd (proyecto comunitario Xylolabs) para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal, TT-NN y tensix-runner. El modelo base es un transformer decoder-only de 7.000 millones de parametros con 128.000 tokens de contexto, orientado a generacion de texto, razonamiento y codigo.

La particularidad de esta version es el uso de block floating point (BFP): el MLP se cuantiza a `bfloat4_b` (4 bits por bloque) y la atencion a `bfloat8_b`, manteniendo el resto de capas en bf16. Se distribuye en dos carpetas empaquetadas como tiles Tensix: `bfp4-packed/` (6,269 GB) y `bfp8-packed/` (9,121 GB), con metricas de divergencia KL frente a BF16 de 0,0470 y 0,00158 respectivamente.

Es relevante porque demuestra una via de despliegue de un LLM de 7B en hardware NPU no-GPU con cifras de rendimiento publicadas (hasta 102 tok/s en decodificacion sostenida con 4 chips Blackhole) y consumo energetico medido, lo que interesa a quienes evaluan alternativas a CUDA en inferencia de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct), cuantizado en block floating point |
| Parametros totales | 7B (heredados del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4: MLP `bfloat4_b`, atencion `bfloat8_b`, resto bf16; BFP8: atencion y MLP `bfloat8_b`, resto bf16 |
| Idiomas soportados | Ingles (declarado en la model card); el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ sobre block floating point) del Qwen2.5-7B-Instruct original. No se ha reentrenado: se parte de los pesos BF16 del modelo base y se transforman a formatos `bfloat4_b` y `bfloat8_b` por bloques, empaquetandolos como tiles Tensix para su ejecucion en NPUs Wormhole y Blackhole. El pipeline de cuantizacion y desempaquetado es `tensix-bfp-gptq`; el runtime de inferencia es `tensix-runner` sobre TT-NN 0.83.0.

La validacion de calidad se hizo midiendo la divergencia KL frente a BF16 sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). La variante BFP4 obtiene KL 0,0470 y la BFP8 0,00158. Ademas, la decodificacion greedy-32 coincide con transformers en 31/32 tokens para BFP4 (1, 2 y 4 chips) y 32/32 para BFP8, con un PCC minimo por capa de 0,999813. No se dispone de informacion sobre el dataset de calibracion ni sobre el proceso de entrenamiento original del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles (idioma declarado); el modelo base Qwen2.5-7B-Instruct soporta multiples idiomas, aunque la model card de esta cuantizacion solo declara ingles.
- Razonamiento, matematicas y generacion de codigo heredados del modelo base.
- Soporte de tool calling y function calling (capacidad del modelo base Qwen2.5-7B-Instruct).
- Capacidad de agentes y razonamiento multi-paso (heredada del modelo base).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner y TT-NN.
- Dos niveles de precision seleccionables por carpeta: BFP4 (menor huella, mayor divergencia) y BFP8 (mayor fidelidad).
- Desempaquetado a BF16 para inspeccion o reutilizacion con tensix-bfp-gptq.
- No se declaran capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia de LLM de 7B en hardware Tenstorrent: el modelo esta empaquetado como tiles Tensix y se ejecuta directamente con `tensix-runner` sobre Wormhole o Blackhole, lo que permite desplegar generacion de texto sin GPU NVIDIA.
- Evaluacion de alternativas a CUDA en produccion: las metricas publicadas (prefill pp512 de 4.277,98 tok/s con 1 chip Blackhole; decodificacion sostenida de 102,11 tok/s con 4 chips) permiten comparar coste energetico (1,305 J/tok en BFP4 con 1 chip) frente a soluciones GPU.
- Prototipado de asistentes conversacionales: el contexto de 128.000 tokens del modelo base permite conversaciones multi-turno largas y procesamiento de documentos extensos en ingles.
- Generacion de codigo asistida: al heredar el soporte de tool calling y codigo de Qwen2.5-7B-Instruct, puede integrarse en flujos de autocompletado o revision de codigo ejecutados en NPU.
- Despliegue con restricciones de memoria: la variante BFP4 ocupa 6,269 GB empaquetada frente a 9,121 GB de BFP8, adecuada para entornos con presupuesto de memoria ajustado en NPU.
- Investigacion en cuantizacion block floating point: el repo incluye metricas KL y comparativas para estudiar el impacto de BFP4/BFP8 en la calidad del modelo.
- Fine-tuning o analisis posterior: el desempaquetado a BF16 con tensix-bfp-gptq permite recuperar pesos en formato estandar para inspeccion o experimentacion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Metricas de calidad de cuantizacion (KL frente a BF16 sobre 16.104 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 6,269 | 0,0470 |
| `bfp8-packed/` | 9,121 | 0,00158 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto; el modelo se ejecuta en NPUs Tenstorrent (Wormhole, Blackhole), no en GPU.
- Memoria en NPU: 6,269 GB empaquetados para BFP4 y 9,121 GB para BFP8, distribuibles entre 1, 2 o 4 chips Blackhole segun las tablas de rendimiento.
- GPU recomendadas: no disponible; no hay informacion de ejecucion en GPU en la model card.
- Cabe en GPU consumer: no disponible; el formato de pesos es especifico de Tenstorrent Tensix y no es directamente cargable en llama.cpp ni en GPUs convencionales sin desempaquetar a BF16.
- Opciones de despliegue: `tensix-runner` (runtime de Xylolabs) junto con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: prefill pp512 de 4.277,98 tok/s (BFP4, 1 chip) a 9.213,78 tok/s (BFP4, 4 chips); decodificacion sostenida de 44,11 tok/s (BFP8, 1 chip) a 102,11 tok/s (BFP4, 4 chips); energia de 1,305 J/tok (BFP4, 1 chip) a 2,562 J/tok (BFP8, 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen2.5-7B-Instruct-BFP4-MLP (este) | 7B | 128K | Tenstorrent Tensix (Wormhole, Blackhole) | Apache 2.0 | Hugging Face (cuantizacion comunitaria) |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K | GPU/CPU (transformers, vLLM, etc.) | Apache 2.0 | Hugging Face (oficial) |
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix | 7B | 128K | Tenstorrent Tensix | Apache 2.0 | Hugging Face (repo referenciado en la model card) |

La comparativa con modelos de otros fabricantes (Llama, Mistral) no se incluye porque la informacion proporcionada no ofrece datos de rendimiento de esos modelos en Tenstorrent ni metricas comparables.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,0470 frente a BF16 y hace que la decodificacion greedy coincida con transformers en 31 de 32 tokens; para tareas sensibles a la precision puede ser preferible BFP8 (KL 0,00158).
- El modelo esta empaquetado en formato propietario de Tenstorrent Tensix; no es directamente utilizable en GPUs, llama.cpp, Ollama, vLLM o TGI sin desempaquetar a BF16.
- La model card declara unicamente ingles como idioma, aunque la validacion KL incluyo texto en coreano; el soporte multilingue del modelo base no esta garantizado en esta cuantizacion.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parametros del repo no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los heredados del modelo base Qwen2.5-7B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero las modificaciones deben documentarse (el repo incluye un archivo NOTICE).
- El rendimiento medido corresponde a configuraciones especificas (Blackhole p300c, batch 1, decodificacion trazada sin MTP, versiones concretas de tensix-runner y tensix-kernels); otros entornos pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repo referenciado en la model card: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
