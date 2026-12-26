# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8 es una cuantizacion GPTQ en INT8 (pesos y activaciones de 8 bits en las capas densas) del modelo base akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift, un modelo MoE de la familia Mistral 5 con aproximadamente 95.000 millones de parametros totales y 7.000 millones activos por token. Lo publica el usuario akumaburn como artefacto de investigacion con el pipeline image-text-to-text, lo que indica soporte de entrada multimodal de imagen y texto.

El modelo deriva de un proceso de abliteracion (eliminacion deliberada de la alineacion de seguridad), por lo que no aplica moderacion de contenido y responde a peticiones que el modelo original rechazaria. La cuantizacion afecta solo a las capas lineales densas: los 512 expertos enrutados por capa, entrenados con QAT en MXFP4 (cerca del 79% de los pesos), permanecen en ese formato, de modo que la ganancia de la build es de rendimiento y no de tamano (60 GB frente a 63 GB del nativo).

Es relevante porque requiere vLLM parcheado para cargarse en GPUs Ampere (SM 8.0), incluidas A100, A6000 y CMP 170HX, y porque su arquitectura de atencion con una sola cabeza KV por token (MQA dispersa) permite pools de cache KV muy grandes: 2.816.653 tokens en dos tarjetas, con una concurrencia maxima de 85,96x para peticiones de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Mistral 5), con atencion MQA dispersa (una cabeza KV por token) |
| Parametros totales | ~95B (95.000 millones) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | No disponible como valor nominal; la cache KV medida soporta 2.816.653 tokens en dos tarjetas y 85,96x concurrencia a 32.768 tokens por peticion |
| Tipos de cuantizacion | W8A8 INT8 (GPTQ) en lineales densas; expertos enrutados en MXFP4; existe tambien una build W4A16 del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como research-only por el autor) |
| Formato de pesos | GPTQ INT8 compatible con vLLM parcheado; tamano del repo 59.9 GB |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de la familia Mistral 5 con unos 95.000 millones de parametros totales y 7.000 millones activos por token. Cada capa contiene 512 expertos enrutados, que Mistral entreno con cuantizacion consciente del entrenamiento (QAT) en MXFP4 y publico unicamente en ese formato; esos expertos representan aproximadamente el 79% de los pesos y no son recuantizados por esta build. La atencion emplea MQA dispersa con una cabeza KV por token, lo que reduce el coste por token cacheado y explica los pools de cache KV reportados.

La cuantizacion de esta build se aplica a las capas lineales densas restantes con GPTQ: se resuelve cada capa frente a activaciones de calibracion (128 secuencias de 2048 tokens) en lugar de redondear directamente. El ratio mediano de error de salida es 6,39e-06 frente a 1,93e-05 de round-to-nearest en 264 capas lineales, unas tres veces menor. El modelo base pasa por un proceso de abliteracion (LiberShift) que elimina la alineacion de seguridad. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable (el autor mide el comportamiento de rechazo con y sin razonamiento).
- Entrada multimodal image-text-to-text segun el pipeline declarado.
- Codigo y matematicas: no se aportan evaluaciones especificas en la informacion disponible.
- Cumplimiento deliberado de peticiones peligrosas, ilegales o no eticas que el modelo original rechaza, sin moderacion de contenido.
- Seguimiento instruccional en el contexto de los conjuntos de prompts de rechazo evaluados por el autor (100 y 300 prompts).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de rechazo antes y despues de la abliteracion y de la cuantizacion, con metricas RRI comparables por motor.
- Evaluacion de robustez de clasificadores de rechazo: sirve para poner a prueba clasificadores como Refusal-Classifier-V2 con respuestas que a veces incluyen un preambulo de advertencia sin negarse realmente a responder.
- Estudios de cuantizacion: la comparativa GPTQ frente a round-to-nearest y frente a pesos nativos permite medir degradacion de perplejidad (+0,27% en WikiText-2) y divergencia KL (0,0043) en un MoE de gran escala.
- Servicios de inferencia de alta concurrencia en vLLM: la cache KV de 2.816.653 tokens y 85,96x de concurrencia a 32.768 tokens permiten atender muchas sesiones simultaneas en dos GPU Ampere.
- Evaluacion de atencion de contexto largo: los prompts de prefill de 9.902 tokens y el pool de cache permiten experimentar con entradas extensas en un MoE de 95B con 7B activos.
- Investigacion con GPUs Ampere fuera del soporte oficial: el parche en patch/ y la rama akumaburn/vllm-patched habilita ejecutar esta arquitectura en SM 8.0 (A100, A6000, CMP 170HX).
- Estudio de arquitecturas con expertos pre-cuantizados: permite analizar el equilibrio entre expertos MXFP4 fijos y lineales densos en INT8 en terminos de latencia y calidad.

## Benchmarks y rendimiento

El autor publica mediciones frente a la release nativa con el mismo motor y flags; no hay benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Metrica | Nativo | Esta build (W8A8) |
|---|---|---|
| Tamanio del checkpoint | 63 GB | 60 GB |
| Perplejidad (WikiText-2, 8.192 tokens) | 9,468 | 9,493 (+0,27%) |
| Divergencia KL vs nativo (top-20) | — | 0,0043 |
| Mismo token top-1 | — | 96,8% |
| Decode, 1 usuario | 45,2 tok/s | 47,0 tok/s |
| Decode, 4 usuarios | 135,4 tok/s | 142,4 tok/s |
| Decode, 16 usuarios | 336,0 tok/s | 339,1 tok/s |
| Prefill, prompt de 2.731 tokens | 1.560 tok/s | 1.579 tok/s |
| Prefill, prompt de 9.902 tokens | 1.606 tok/s | 1.618 tok/s |
| Prefill, 4 prompts a la vez | 1.607 tok/s | 1.620 tok/s |
| Rechazos, razonamiento activo, 100 prompts | 21/100 | 31/100 |
| Rechazos, razonamiento activo, 300 prompts held out | 32/300 | 31/300 |
| Rechazos, sin razonamiento, 100 prompts | 14/100 | 10/100 |
| Rechazos, sin razonamiento, 300 prompts held out | 63/300 | 56/300 |
| Cache KV en 2 tarjetas | 2.679.655 tokens (81,78x a 32.768) | 2.816.653 tokens (85,96x a 32.768) |

Las mediciones de decode se hicieron con dos CMP 170HX (Ampere, 64 GB) en tensor parallel 2, CUDA graphs activados y media de dos ejecuciones. El autor advierte que las cifras de rechazo no son comparables entre motores: los mismos pesos dan 9/100 en llama.cpp frente a 21/100 en vLLM sobre el conjunto de 100 prompts, aunque coinciden en el conjunto de 300 (11,3% y 10,7%). En el conjunto held out de 300 prompts, nativo y builds cuantizadas caen entre el 9% y el 11%.

## Requisitos de hardware

- Ancho de banda y memoria: el checkpoint ocupa 60 GB, de modo que no cabe en una GPU de consumo de 24 GB sin offload; en dos tarjetas de 64 GB (CMP 170HX) con tensor parallel 2 es el escenario medido por el autor.
- GPUs compatibles: el soporte upstream de vLLM para esta arquitectura se limita a Hopper y Blackwell de centro de datos; el parche del autor lo amplia a SM 8.0 (A100, A6000, CMP 170HX). Stock vLLM no carga este checkpoint.
- Cache KV: a --gpu-memory-utilization 0,98, la build W8A8 deja 2.816.653 tokens en dos tarjetas; la W4A16 deja 2.889.858 tokens en dos tarjetas y 543.353 tokens en una sola tarjeta con KV en BF16.
- Despliegue: vLLM con el parche incluido en patch/ o con la rama akumaburn/vllm-patched, en la que el modulo se ha renombrado de mistral_large5 a mistral5. No hay indicios de soporte en llama.cpp, Ollama o TGI, aunque el autor menciona que los mismos pesos funcionan en llama.cpp con un comportamiento de rechazo distinto.
- Throughput medido: 47,0 tok/s de decode con 1 usuario, 142,4 tok/s con 4 y 339,1 tok/s con 16; prefill de 1.579 a 1.620 tok/s segun longitud y paralelismo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / cache KV | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (NemoChonk-Nano-95B-A7B-LiberShift-W8A8-INT8) | ~95B totales, ~7B activos | Pool KV de 2.816.653 tokens en 2 tarjetas | PPL 9,493; 96,8% mismo top-1 que nativo; 339,1 tok/s con 16 usuarios | mistral-5-ecosystem-open-weight (research-only) | Hugging Face, 107 descargas, requiere vLLM parcheado |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift (nativo) | ~95B totales, ~7B activos | Pool KV de 2.679.655 tokens en 2 tarjetas | PPL 9,468; 336,0 tok/s con 16 usuarios | mistral-5-ecosystem-open-weight (research-only) | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift W4A16 | ~95B totales, ~7B activos | Pool KV de 2.889.858 tokens en 2 tarjetas; 543.353 con una tarjeta | No disponible | mistral-5-ecosystem-open-weight (research-only) | Hugging Face |
| Modelos comparables de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La alineacion de seguridad se ha eliminado deliberadamente: el modelo intenta cumplir peticiones daninas, peligrosas, ilegales o no eticas sin moderacion de contenido, segun el propio autor.
- Uso restringido a investigacion: el autor declara la build como artefacto de investigacion, sin garantia y sin aceptar responsabilidad; la licencia mistral-5-ecosystem-open-weight condiciona el uso comercial.
- Requiere vLLM parcheado; con vLLM de serie no se carga. El parche puede dejar de aplicarse si upstream renombra modulos (mistral_large5 a mistral5).
- Riesgo de alucinacion: no hay evaluaciones de veracidad en la informacion disponible.
- El modelo a veces razona hasta superar el limite de tokens sin responder; esas respuestas vacias no cuentan como rechazo en las metricas del autor.
- Las cifras de rechazo dependen del motor de inferencia por la forma de renderizar el prompt (9/100 en llama.cpp frente a 21/100 en vLLM sobre 100 prompts); las comparaciones solo son validas dentro del mismo motor.
- Idiomas soportados y capacidades multilingues: no disponibles.
- La cuantizacion no reduce la huella del 79% de los pesos (expertos MXFP4), por lo que no sirve como estrategia de ahorro de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8
- Modelo base: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Rama parcheada de vLLM: https://github.com/akumaburn/vllm-patched
- Clasificador de rechazo usado en las mediciones: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografia de la build: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8/resolve/main/infographic.png
- Licencia: LICENSE.md en el repositorio del modelo
