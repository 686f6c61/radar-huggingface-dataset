# FastFlowLM/Qwen4-35B-A3B-lowmem-NPU2

## Resumen

Qwen4-35B-A3B-lowmem-NPU2 es un empaquetado del modelo Qwen4-35B-A3B de Qwen (Alibaba) realizado por FastFlowLM para ejecutarse en PCs con memoria limitada sobre la NPU AMD XDNA 2 (Ryzen AI 300 y Ryzen AI MAX). Se trata de un modelo MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, que combina 256 expertos enrutados (8 activos por token) mas un experto compartido. La particularidad de este paquete es que los expertos enrutados se ejecutan en CPU desde archivos mapeados en memoria con cuantizacion de 2-3 bits, mientras que el resto de tensores (atencion, proyecciones Gated DeltaNet, expertos compartidos, lm_head) se ejecuta en la NPU en Q8_0.

El modelo resuelve el problema de ejecutar un MoE de 35B en equipos donde no caben los 22,2 GB que la NPU necesita fijar en el paquete completo `Qwen4-35B-A3B-NPU2`. Este paquete reduce la memoria fijada por la NPU a 4,0 GB y el tamano de descarga de 45,0 GB a 38,4 GB, a cambio de una perdida de fidelidad respecto a BF16 (KLD de 1,31 frente a 0,37) y de un prefill mas lento (414 frente a 1180 tokens/s en prompt de 2K). Es relevante porque permite inferencia local de un modelo de razonamiento con contexto de 128K y tool calling en hardware de consumo con NPU AMD, un nicho hasta ahora sin soporte practico.

El paquete usa formato propietario `q4nx` de FLM, no es cargable por otros runtimes, requiere FLM >= v1.0.16 y una CPU con AVX-512 VNNI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Gated DeltaNet y hyper-connection mixers; vision tower incluido |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B por token (256 expertos enrutados, 8 activos + 1 compartido) |
| Longitud de contexto | 128K tokens (por defecto) |
| Tipos de cuantizacion | Expertos: mezcla IQ3_S, IQ2_S, IQ2_XXS, IQ3_XXS, IQ2_XS, IQ1_M (3,25 bits/peso de media); atencion/Gated DeltaNet/shared expert/lm_head: Q8_0; embeddings: Q5_K; n-gram embedding: Q8_0; vision tower: BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (formato propietario de FLM); n-gram embedding en GGUF (`Qwen4-35B-A3B-engram-Q8_0.gguf_file`) |
| Tamano del repo | 38,4 GB |
| Memoria fijada por NPU | 4,0 GB |
| Requisitos de hardware | CPU con AVX-512 VNNI (Ryzen AI 300 / Ryzen AI MAX), NPU AMD XDNA 2 |
| Runtime | FLM >= v1.0.16 (`flm run qwen4-lowmem:35b-a3b` / `flm serve`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido, lo que da ~3B parametros activos sobre 35B totales. Incluye proyecciones Gated DeltaNet, hyper-connection mixers y una torre de vision, lo que le permite aceptar imagen y texto como entrada y producir texto como salida. El paquete `lowmem-NPU2` no reentrena el modelo: los expertos enrutados se toman byte a byte del GGUF GSQ-RCO IQ3_XXS de ISTA-DASLab (revision `44ffdcf`, Apache 2.0), que elige el formato de cada tensor para minimizar la perdida a su tamano, y el resto de tensores proviene de `Qwen4-35B-A3B-NPU2`.

La innovacion tecnica del empaquetado es la division de ejecucion: la NPU XDNA 2 ejecuta atencion, proyecciones Gated DeltaNet, mixers, experto compartido y lm_head en Q8_0 (4,0 GB fijados), mientras que los expertos enrutados se ejecutan en CPU desde archivos mapeados en memoria que el sistema operativo puede descartar bajo presion, con un promedio de 3,25 bits por peso. El n-gram embedding (21,8 GB en Q8_0) se lee de disco por token y no se carga en memoria. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables: `off`, `low`, `high` (por defecto) y `xhigh`.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, torre de vision en BF16).
- Tool calling / function calling (etiqueta `tool-calling` en el repo).
- Conversacion multi-turno (etiqueta `conversational`).
- Contexto de 128K tokens, con cache de prefijo para prompts largos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de codigo y matematicas: el modelo base Qwen4-35B-A3B las soporta segun la evaluacion de KLD sobre prompts de chat, matematicas, codigo e imagen, pero no se detallan tareas concretas.
- Sin soporte de audio ni de agentes multi-paso documentado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatil o mini-PC con Ryzen AI 300: el modelo gestiona conversaciones multi-turno con contexto de hasta 128K tokens y niveles de esfuerzo de razonamiento ajustables, ejecutandose integramente en NPU + CPU sin GPU dedicada.
- Analisis de documentos largos en local: con 128K de contexto y cache de prefijo, se pueden procesar contratos, informes o codebases completos; un prompt de 32K empieza a responder en ~82 s y un prompt de 126K en ~7,5 min (v1.0.16), con decode sostenido de ~14 tokens/s.
- Descripcion y analisis de imagenes: la torre de vision en BF16 permite entrada image-text-to-text para tareas de captioning, extraccion de informacion de capturas o documentos escaneados en local.
- Automatizacion con tool calling: el soporte de function calling permite integrar el modelo en flujos que consultan APIs o ejecutan acciones, con el modelo expuesto via `flm serve` como servidor compatible.
- Prototipado de agentes en equipos sin GPU: para desarrolladores que quieren probar razonamiento multi-paso y llamadas a herramientas en hardware de consumo, el paquete lowmem permite arrancar con 4 GB fijados por la NPU y el resto paginado desde disco.
- Generacion de codigo asistida en IDE local: con razonamiento en nivel `high` o `xhigh` y tool calling, el modelo puede servir como backend de un asistente de codigo en un portatil Ryzen AI MAX sin depender de la nube.
- Evaluacion de modelos MoE cuantizados: el paquete sirve como referencia practica de hasta donde llega la cuantizacion de 3,25 bits/peso en expertos, con datos publicados de KLD frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad respecto a BF16 (KLD de la distribucion top-20 del primer token de respuesta, 47 prompts de chat, matematicas, codigo e imagen, greedy) y de velocidad:

| Paquete | Expertos | `model.q4nx` | KLD |
|---|---:|---:|---:|
| `Qwen4-35B-A3B-NPU2` | Q4_K | 22,2 GB | 0,37 |
| **Este paquete** | GSQ-RCO IQ3_XXS mix | 15,7 GB | 0,88 (1,31 con el motor v1.0.17) |
| No publicado | Q3 everywhere | 18,1 GB | 0,89 |
| No publicado | GSQ-RCO IQ2_S mix | 13,6 GB | 1,12 |

Velocidad con FLM v1.0.17, modo de energia Performance, media de 3 ejecuciones:

| Contexto | 1K | 2K | 4K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|---:|---:|
| Prefill Linux (tokens/s) | 389 | 414 | 398 | 391 | 385 | 377 |
| Prefill Windows (tokens/s) | 246 | 254 | 240 | 233 | 228 | 220 |
| Decode Linux (tokens/s) | 15,1 | 15,1 | 15,1 | 14,6 | 14,4 | 14,2 |
| Decode Windows (tokens/s) | 12,4 | 12,1 | 11,7 | 11,5 | 11,5 | 11,2 |

Comparado con `Qwen4-35B-A3B-NPU2` en el mismo sistema (Ryzen AI MAX+ PRO 395, Linux): prefill de 2K de 414 frente a 1180 tokens/s y decode de 15,1 frente a 14,8 tokens/s. En arranque en frio, la primera respuesta corta tarda 1,2 s y decodifica a ~11 tokens/s mientras se leen paginas de disco; con cache caliente, 0,3 s y 14 tokens/s. Tras un prompt de 2K el proceso retiene ~8,3 GB no descartables (4,0 GB fijados por la NPU + 4,3 GB de trabajo) mas ~13,5 GB de cache de archivo.

## Requisitos de hardware

- Memoria fijada por la NPU: 4,0 GB. Memoria de trabajo del proceso tras prompt de 2K: ~8,3 GB no descartables, mas cache de archivo (~13,5 GB) para expertos y filas de n-gram tocadas.
- CPU obligatoria con AVX-512 VNNI: todos los Ryzen AI 300 y Ryzen AI MAX. No funciona en otras CPU.
- NPU obligatoria: AMD XDNA 2 (Ryzen AI 300 / Ryzen AI MAX).
- GPU dedicada: no se usa; el paquete esta disenado para NPU + CPU.
- Sistemas de referencia: Linux con Ryzen AI MAX+ PRO 395 (Strix Halo, 16 nucleos, 128 GB) y Windows con Ryzen AI MAX+ 395.
- Despliegue: exclusivamente via FastFlowLM (FLM >= v1.0.16), con `flm run qwen4-lowmem:35b-a3b` o `flm serve qwen4-lowmem:35b-a3b`. No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato `q4nx`.
- Latencia: prefill de 377-414 tokens/s (Linux) y 220-254 tokens/s (Windows) segun contexto; decode de 14,2-15,1 tokens/s (Linux) y 11,2-12,4 tokens/s (Windows).
- Primer arranque: ~5 s de carga; primera respuesta en 1,2 s con cache vacia y 0,3 s con cache caliente.
- Con limite de memoria de 24 GB: prefill de 345/311 tokens/s (1K/2K) y decode de 14,3 tokens/s (1K).
- El decode usa todos los nucleos de CPU para los expertos, por lo que otra carga intensa en la maquina lo ralentiza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-lowmem-NPU2 (este) | 35B totales, ~3B activos | 128K | `q4nx` / FLM | Apache 2.0 | 4,0 GB fijados en NPU, expertos 2-3 bit en CPU, KLD 1,31, prefill 414 tokens/s (2K) |
| Qwen4-35B-A3B-NPU2 | 35B totales, ~3B activos | 128K | `q4nx` / FLM | Apache 2.0 | 22,2 GB fijados en NPU, expertos Q4_K, KLD 0,37, prefill 1180 tokens/s (2K), descarga 45,0 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | 128K | safetensors / BF16 | Apache 2.0 | Referencia de fidelidad; requiere hardware con memoria suficiente para BF16 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | 128K | GGUF / llama.cpp | Apache 2.0 | Fuente de los expertos cuantizados de este paquete; ejecutable en CPU/GPU via llama.cpp |

No se dispone de comparativas con otros modelos de la misma categoria fuera del ecosistema Qwen4 en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario `q4nx`: no es cargable por vLLM, llama.cpp, Ollama ni TGI; solo funciona con FLM >= v1.0.16.
- Requiere CPU con AVX-512 VNNI y NPU AMD XDNA 2; no hay soporte para GPU dedicada ni para CPU sin esas instrucciones.
- Perdida de fidelidad notable frente a BF16: KLD de 1,31 con el motor v1.0.17 (0,88 con el build de medicion), frente a 0,37 del paquete `NPU2`. Los expertos de 3 bits son mas sensibles al redondeo.
- Prefill mucho mas lento que el paquete completo: 414 frente a 1180 tokens/s en 2K, y ~7,5 minutos para un prompt de 126K tokens.
- El decode usa todos los nucleos de CPU para los expertos; otra carga intensa en la maquina degrada el rendimiento.
- Si los expertos no caben en memoria, el sistema los pagina desde disco y la velocidad cae; en arranque en frio el decode baja a ~11 tokens/s.
- Alucinacion: riesgo no cuantificado en la informacion disponible; aplican las limitaciones del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue mas alla de lo que indique la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el paquete depende de FLM y del hardware AMD especifico, lo que condiciona el despliegue en produccion.
- El paquete esta orientado a PCs con poca memoria; en maquinas donde caben los 22,2 GB del paquete `NPU2`, este empaquetado es inferior en fidelidad y prefill.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-lowmem-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete completo para NPU: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- GGUF fuente de los expertos: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
