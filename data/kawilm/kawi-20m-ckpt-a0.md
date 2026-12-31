# KawiLM/kawi-20m-ckpt-a0

## Resumen

Kawi 20M (checkpoint `kawi-20m-ckpt-a0`) es un modelo de lenguaje decoder-only de 21,7 millones de parametros, de arquitectura estilo Llama, desarrollado por Arya Septian Anggara (Indonesia) bajo el proyecto KawiLM. Se trata de un modelo entrenado integramente desde cero ("from scratch"): sin pesos preentrenados, sin destilacion y sin llamadas a APIs de terceros, con un tokenizador BPE propio de 32k tokens.

El modelo resuelve un objetivo de investigacion mas que de producto: es el punto de partida (baseline, "a0") de una serie de ablaciones F2 sobre mezclas de datos. Se entreno con 3,3 mil millones de tokens sobre el corpus propio `KawiLM/kawi-corpus`, que combina contenido en ingles, indonesio, codigo, repositorios git y texto tecnico.

Su relevancia es acotada pero clara: sirve como referencia reproducible de entrenamiento a escala 20M en hardware de consumo (2x Tesla T4 en Kaggle), documentando perdida de validacion, bits por byte por fuente y tokens vistos. No es un modelo instruido ni apto para uso en produccion: la propia model card advierte de que la demo publica ya migro a Kawi-100M-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama: RMSNorm, RoPE, SwiGLU, GQA (6 cabezas query / 2 KV), embeddings atados |
| Parametros totales | 21,7M (clase 20M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en fp16 en `weights_fp16.npz`; no se documentan GGUF ni cuantizaciones de 4/8 bits) |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 (con atribuciones y restricciones adicionales derivadas de los datasets de origen) |
| Formato de pesos | `.npz` en fp16 (arrays numpy planos), checkpoints `.pt` (`best.pt`, `ckpt.pt`), `config.json` en formato Llama de Hugging Face |

## Arquitectura y entrenamiento

El modelo sigue el diseno clasico de Llama aplicado a escala 20M: decoder-only con normalizacion RMSNorm, embeddings rotatorios (RoPE), activacion SwiGLU, atencion con consultas agrupadas (GQA) de 6 cabezas de consulta y 2 de clave/valor, y embeddings de entrada y salida atados. El tokenizador es un BPE de 32.000 tokens entrenado desde cero sobre el corpus del proyecto (publicado como `KawiLM/kawi-tokenizer`), con una fertilidad de 0,2983 en Python y sin tokens especiales.

El entrenamiento se hizo en dos fases registradas: 3,3B tokens acumulados, de los cuales 786M corresponden a esta ejecucion baseline `a0`. La mezcla de datos por defecto es py 0,18 / code 0,20 / git 0,07 / tech 0,15 / en 0,25 / id 0,15. El hardware fueron 2x Tesla T4 en Kaggle con paralelismo de datos (DDP) y autocast en fp16; optimizador AdamW con scheduler coseno de 1.0e-3 a 1.0e-4 y 200 pasos de warmup. El corpus completo `KawiLM/kawi-corpus` tiene 11.729.405.914 tokens en 12 shards, con filtros de calidad por fuente. Los resultados medidos el 2026-12-06 fueron val loss 2,9755 y 1,1283 bpb globales (bpb por fuente: id 1,2767; en 1,3478; code 0,8238; git 1,0064).

## Capacidades

- Generacion y continuacion de texto autorregresiva en ingles e indonesio.
- Modelado de codigo y de repositorios git a nivel de lenguaje (senalan los bajos bpb de code y git, 0,8238 y 1,0064), limitado a completar texto, no a resolver tareas.
- Codigo Python y texto tecnico presentes en el reparto de datos de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: unicamente en e id, ambos con peso en la mezcla de entrenamiento.
- Capacidades de vision, audio o modo de razonamiento explicito (etiquetas think): no disponibles.
- Modelo base, no instruido: no sigue instrucciones ni mantiene formato de chat; se comporta como predictor de continuacion.

## Casos de uso

- Referencia y linea base de ablaciones: este checkpoint es el punto cero de la serie F2; se usa para medir el efecto marginal de cambios en la mezcla de datos (peso de code, git, id, etc.) con las mismas condiciones de entrenamiento.
- Investigacion sobre escalado a 20M con hardware de consumo: sirve para validar curvas de perdida, configuraciones de GQA o RoPE y costes de entrenamiento en 2x T4 sin presupuesto de GPU.
- Pruebas de infraestructura de entrenamiento y despliegue: al caber holgadamente en memoria y disponer de `config.json` compatible con Llama en transformers, permite arrancar rapidamente pipelines de evaluacion (perplexity, bits-per-byte) antes de escalar a modelos de 100M o mayores.
- Tokenizacion de corpus en ingles e indonesio: el tokenizador de 32k BPE puede evaluarse de forma aislada (fertilidad, cobertura) en el pipeline de procesamiento de `KawiLM/kawi-corpus`.
- Analisis comparado de dominio: la evaluacion bpb por fuente (id, en, code, git) permite cuantificar la especializacion relativa del modelo en texto frente a codigo, util para calibrar pesos de una mezcla futura.
- Generacion de texto en aplicaciones de demostracion o didacticass: continuaciones cortas en contexto de 1024 tokens para ejemplos pedagogicos sobre modelos desde cero, siempre con la advertencia de que no es un modelo en produccion.

## Benchmarks y rendimiento

Resultados medidos publicados por el autor (2026-12-06):

| Metrica | Valor |
|---|---|
| Val loss | 2.9755 |
| Bits per byte (global) | 1.1283 |
| bpb – indonesio (id) | 1.2767 |
| bpb – ingles (en) | 1.3478 |
| bpb – codigo | 0.8238 |
| bpb – git | 1.0064 |
| HumanEval pass@1 | 0.0 |
| MBPP pass@1 | 0.0 |

No se han publicado resultados de MMLU, GSM8K ni de otros benchmarks estandar en la informacion disponible; los dos resultados pass@1 nulos son los esperados para un modelo base de 21,7M parametros sin SFT.

## Requisitos de hardware

- VRAM en fp16: los pesos ocupan ~43 MB (21,7M parametros x 2 bytes), por lo que la inferencia cabe en cualquier GPU con margen amplio, incluso en CPU.
- GPU recomendadas: inferencia en cualquier GPU consumer (RTX 3090, RTX 4090, RTX 3060); el entrenamiento documentado se realizo en 2x Tesla T4 (Kaggle) con DDP.
- Cabe en GPU de consumo: si, con sobrecarga minima; tambien en portatiles con GPU integrada o en CPU.
- Opciones de despliegue: la demo del proyecto usa un servidor propio cargando `weights_fp16.npz`; al publicar `config.json` en formato Llama y relativos a `transformers`, es compatible con stacks basados en Hugging Face (TGI, vLLM) y `llama.cpp` si se convierte a ggml (conversion no documentada).
- Latencia y throughput: no disponibles en la informacion proporcionada; el contexto de 1024 tokens permite manejar peticiones cortas en cualquier hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kawi 20M (este) | 21,7M | 1024 | en, id | Apache 2.0 (más términos de datasets) | Base desde cero, 3,3B tokens vistos, val loss 2,9755 |
| Kawi 100M Instruct | 100M-class | No disponible | en, id | Apache 2.0 | Modelo activo de la demo del proyecto; version instruida y mayor |
| Modelos Llama-style de 20-30M en Hugging Face | ~20-30M | Variable | Variable | Variable | No disponibles datos fiables comparables en la informacion proporcionada |

No hay comparativa con benchmarks estandar disponible: el modelo no reporta MMLU, GSM8K ni evaluaciones de instrucciones, lo que impide una comparacion cuantitativa directa con alternativas.

## Limitaciones y advertencias

- Modelo base sin SFT: continuara texto en lugar de responder preguntas; la fiabilidad factual es debil, como el autor indica.
- HumanEval/MBPP pass@1 de 0,0: la generacion de codigo eficaz no es posible en este tamano y sin instrucciones.
- Ventana de contexto muy corta (1024 tokens), limitante para conversaciones multi-turno o documentos largos.
- Solo ingles e indonesio; no hay capacitacion documentada en otras lenguas ni en castellano.
- Riesgo de alucinacion alto en un modelo de 21,7M parametros entrenado con 3,3B tokens.
- Licencia Apache 2.0 del modelo, pero los datos de entrenamiento imponen condiciones adicionales: FineWeb-2 y FineWeb-Edu bajo ODC-By 1.0 con terminos de CommonCrawl; Wikipedia (id) bajo CC BY-SA 4.0 con implicaciones de share-alike no resueltas legalmente; codigo derivado de The Stack v2 / StarCoderData con Data Sharing Agreement, opt-outs de creadores y prohibicion de copias casi textuales del codigo de entrenamiento sin cumplimiento de licencia.
- Requiere atribucion al producir salidas casi literales de Wikipedia.
- El checkpoint no es el modelo de la demo publica; esta desactualizado respecto a Kawi-100M-Instruct y esta marcado como estado de ablacion.
- No se documentan cuantizaciones ni formatos GGUF, por lo que el despliegue en `llama.cpp`/Ollama requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KawiLM/kawi-20m-ckpt-a0
- Tokenizador: https://huggingface.co/KawiLM/kawi-tokenizer
- Corpus de entrenamiento: https://huggingface.co/datasets/KawiLM/kawi-corpus
- Repositorio y pipeline: https://github.com/aryasep-a/Kawi
- Incidencias, opt-out y takedown: https://github.com/aryasep-a/Kawi/issues
- Demo del autor: https://aryaseptian.my.id
- GitHub del autor: https://github.com/aryasep-a
- Hugging Face del autor: https://huggingface.co/aryasptn-a
- Paper referenciado (gobernanza de BigCode): https://arxiv.org/abs/2312.03872
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Wikipedia (id): https://huggingface.co/datasets/wikimedia/wikipedia
- StarCoderData (The Stack v2): https://huggingface.co/datasets/bigcode/starcoderdata
