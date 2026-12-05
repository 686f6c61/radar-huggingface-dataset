# aretaic/Qwen4-35B-A3B-19GiB-GGUF

## Resumen

Qwen4-35B-A3B-19GiB-GGUF es una cuantizacion GGUF de precision mixta por tensor del modelo Qwen4-35B-A3B, publicada por el usuario aretaic bajo el identificador `w3c_t2_1900_zero_iq2_bal`. El objetivo declarado es comprimir el modelo base hasta un tamano estrictamente inferior a 19,00 GiB (18,9906 GiB, 2,892 bits por peso) sin emplear ningun tensor MoE enrutado activo en 2 bits y sin caidas automaticas a 4 bits. El modelo base es la cuantizacion `Q8_0` publicada por unsloth (`unsloth/Qwen4-35B-A3B-GGUF`), de la que se parte como profesor.

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 56.376.690.560 parametros totales, que incluyen una tabla de embeddings por capa tipo Engram de 20,48B parametros (`per_layer_token_embd.weight`, forma `[128, 160003584]`). La nomenclatura "35B-A3B" sugiere 35B parametros efectivos y 3B activos, aunque esta informacion no se detalla en la model card. La cuantizacion esta disenada especificamente para encajar en equipos con menos de 20 GiB de memoria grafica o GTT compartida, como el AMD Ryzen AI MAX+ 395 (Strix Halo) con 62 GiB de RAM y Radeon 8060S con 32 GiB de GTT.

La relevancia de esta ficha reside en su metodologia: un plan de tipos por tensor (`--tensor-type-file`) con 550 tensores asignados explicitamente, cero discrepancias de tipo y un imatrix propio calculado sobre WikiText-2, GSM8K y `decision_v2`. El autor reporta mejoras de hasta +6,90 pp en MMLU frente al `Q4_K_M` original con un 43,4% menos de tamano, aunque estos datos provienen exclusivamente de la model card y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con embeddings por capa tipo Engram y componentes SSM e hyper-connections segun la model card |
| Parametros totales | 56.376.690.560 (incluye 20,48B de la tabla PLE Engram) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto por tensor: Q8_0/F32/BF16 en la columna vertebral (spine), Q5_K en `output.weight`, Q4_K, IQ4_XS, IQ3_S, IQ3_XXS en expertos MoE, Q1_0 en PLE Engram y tensores `blk.40` no usados |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (un unico archivo `w3c_t2_1900_zero_iq2_bal.gguf` de 20.390.980.640 bytes) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un transformer MoE con una tabla de embeddings por capa Engram (`per_layer_token_embd.weight`) de 20,48B parametros y forma `[128, 160003584]`, ademas de componentes SSM, hyper-connections y proyecciones PLE. El modelo incluye 912 tensores en el profesor `Q8_0`, de los cuales 882 estan activos y 30 corresponden a tensores MTP/draft de `blk.40` no utilizados. No se detalla en la informacion proporcionada el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que estos datos deben considerarse no disponibles.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion en cinco pasos. Primero, se calcula un imatrix propio (`imatrix_worked.gguf`) sobre 120 fragmentos de WikiText-2 train, GSM8K train y `decision_v2` train, sin solapamiento de 8-gramas con los conjuntos de evaluacion. Segundo, se comprime la tabla PLE a `Q1_0` (2,682 GiB frente a 5,365 GiB de `Q2_0`), liberando 10,43 GiB, y se degradan los tres tensores `blk.40.ffn_*_exps` no usados a `Q1_0`, liberando otros 0,70 GiB. Tercero, se mantiene una columna vertebral de 2,25 GiB en `Q8_0`/F32/BF16 para los 761 tensores no MoE y no PLE, y se sube `output.weight` a `Q5_K`. Cuarto, se explota la asimetria de `ffn_down_exps` (66% del KL de MoE con 33% de los bytes) degradando 34 expertos down a `IQ4_XS` y recolectando `blk.14` gate/up para financiar la subida de los 12 tensores `IQ2_*` a `IQ3_XXS`. Quinto, se aplica una puerta estricta en ambos dominios (WikiText-2 y razonamiento) sobre un conjunto de confirmacion no visto (`confirm_full/`: 45 fragmentos WT2, 23.131 tokens; 37 fragmentos de razonamiento, 19.287 tokens).

El resultado final son 120 tensores MoE enrutados activos distribuidos en 4 `Q4_K`, 36 `IQ4_XS`, 38 `IQ3_S` y 42 `IQ3_XXS`, con cero tensores en 2 bits y cero caidas automaticas a 4 bits en las 550 asignaciones explicitas del plan.

## Capacidades

- Generacion de texto conversacional: la model card etiqueta el modelo como `conversational` y compatible con endpoints.
- Razonamiento: se evalua con un conjunto de confirmacion de razonamiento (37 fragmentos, 19.287 tokens) y se reporta KL de razonamiento.
- Generacion de codigo: se evalua con HumanEval (N=164) y se reporta 89,63% de pass@1 segun el autor.
- Matematicas: el imatrix se calcula sobre GSM8K train, lo que sugiere capacidades matematicas presentes en el modelo base, aunque no se reportan resultados de GSM8K en la model card.
- Conocimiento general: se evalua con MMLU expandido (N=1.000, 57 asignaturas) y TriviaQA.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: modo de razonamiento evaluado (Rsn KL), decodificacion compatible con `llama-server` y `--jinja` para plantillas de chat.

## Casos de uso

- Despliegue en equipos con memoria unificada limitada: el modelo cabe en 18,99 GiB, por lo que puede ejecutarse en un AMD Ryzen AI MAX+ 395 con 62 GiB de RAM y 32 GiB de GTT Vulkan, o en GPUs consumer de 24 GB con margen para el contexto. Es adecuado cuando no se dispone de 33 GiB para un `Q4_K_M` convencional.
- Asistente conversacional local: la etiqueta `conversational` y la compatibilidad con `llama-server --jinja` permiten montar un chatbot multi-turno en local con `--cache-prompt` para reutilizar el prefijo de conversacion.
- Generacion de codigo en estaciones de trabajo: con HumanEval reportado en 89,63%, puede integrarse en editores o pipelines de revision de codigo en entornos donde no se quiere enviar codigo a la nube.
- Razonamiento y resolucion de problemas matematicos: el imatrix incluye GSM8K train y se evalua KL de razonamiento, lo que lo hace util para tareas de cadena de pensamiento en local.
- Evaluacion de cuantizaciones y experimentacion con llama.cpp: el repositorio incluye el plan `--tensor-type-file` y el imatrix, lo que permite reproducir la cuantizacion y comparar estrategias de precision mixta.
- Sustitucion de `Q4_K_M` en produccion con restricciones de VRAM: el autor reporta +6,90 pp en MMLU frente a `Q4_K_M` con un 43,4% menos de tamano, lo que lo hace candidato para entornos con presupuesto de memoria ajustado.
- Procesamiento por lotes en CPU/GPU hibrida: con `pp512` de 1.268,33 tok/s en Strix Halo Vulkan, es viable para preprocesamiento de prompts largos en lote antes de la generacion.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | `w3c_t2_1900_zero_iq2_bal` | Referencia |
|---|---:|---:|
| Tamano de archivo | 18,991 GiB (2,892 bpw) | `Q4_K_M` stock: 33,535 GiB (-43,4%) |
| Tensores MoE activos en 2 bits | 0 / 120 | Baseline DP previo: 12 |
| MMLU expandido (N=1.000, 57 asignaturas) | 71,20% | `Q4_K_M` stock: 64,30% (+6,90 pp) |
| HumanEval (N=164) | 89,63% | `Q4_K_M` stock: 90,24%; `LAMQ2-B`: 85,98% |
| KL de confirmacion WT2 | 0,2169 | `LAMQ2-B`: -14,08%; `UD-IQ1_S`: -33,6% |
| KL de confirmacion Razonamiento | 0,2402 | `LAMQ2-B`: -10,28%; `UD-IQ1_S`: -17,6% |
| MMLU (N=200) vs control uniforme MoE `PLE=Q1_0` | 70,0% | Control sin split 18,969 GiB: 62,0% (+8,00 pp); `IQ3_S` uniforme 18,436 GiB: 63,0% (+7,00 pp) |
| Routed JevBench v1.2 (`off->low`, τ=0,75) | 94,81% (ECE 0,0199) | `Q4_K_M` stock: 93,94%; sin routing: 84,42% |
| Throughput Strix Halo Vulkan | 54,16 tok/s (`tg128`); 1.268,33 tok/s (`pp512`) | Pico 21,00 GiB GTT, 6,86 GiB RSS, 0,0 GiB swap |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GiB para los pesos, mas overhead de contexto y cache KV. El autor reporta un pico de 21,00 GiB de GTT en Strix Halo con `--fit-target 2048`.
- GPU recomendadas: AMD Radeon 8060S (Strix Halo, 32 GiB GTT) segun las pruebas del autor; GPUs con 24 GB o mas (RTX 4090, RTX 3090, A10G) deberian poder alojar los pesos, aunque no se reportan pruebas en estas.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con contexto moderado; en tarjetas de 16 GB no cabe sin offloading a RAM.
- Opciones de despliegue: `llama.cpp` (probado con `llama-server` build b12974, commit `72a780e6a`), con flags `--lazy-mode auto`, `--cache-ram 0`, `--fit-target 2048`, `--cache-prompt`, `--jinja`, `-fa on`. Compatible con endpoints. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: 54,16 tok/s en generacion (`tg128`) y 1.268,33 tok/s en prefill (`pp512`) sobre Strix Halo con Vulkan.

## Comparativa con modelos similares

| Modelo | Tamano | Parametros | Contexto | MMLU | HumanEval | Licencia |
|---|---:|---|---:|---:|---:|---|
| `w3c_t2_1900_zero_iq2_bal` (esta ficha) | 18,991 GiB | 56,38B totales | no disponible | 71,20% (N=1.000) | 89,63% | no disponible |
| `Q4_K_M` stock de Qwen4-35B-A3B | 33,535 GiB | 56,38B totales | no disponible | 64,30% (N=1.000) | 90,24% | no disponible |
| `LAMQ2-B` (baseline DP previo, 19 GiB) | 19,010 GiB | 56,38B totales | no disponible | no disponible | 85,98% | no disponible |
| `UD-IQ1_S` de Unsloth | 19,811 GiB | 56,38B totales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente; deben tratarse como datos no auditados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su calidad.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial. Es imprescindible verificar la licencia del modelo base `unsloth/Qwen4-35B-A3B-GGUF` antes de cualquier uso en produccion.
- Los idiomas soportados no estan disponibles; no se puede garantizar un rendimiento multilingue sin evaluacion propia.
- La longitud de contexto no esta disponible; el autor usa `--fit-target 2048` en sus pruebas, lo que sugiere que el contexto efectivo puede verse limitado por la memoria disponible.
- La cuantizacion degrada la tabla PLE Engram a `Q1_0` y los expertos down a `IQ4_XS`, lo que puede introducir perdida de calidad en dominios no cubiertos por el imatrix (WikiText-2, GSM8K y `decision_v2`).
- Riesgo de alucinacion y sesgos: no se reportan evaluaciones de sesgo ni de fidelidad factual; al ser una cuantizacion agresiva, el riesgo de alucinacion puede ser mayor que en el modelo `Q8_0`.
- El rendimiento reportado depende de `llama.cpp` build b12974 y de hardware Strix Halo con Vulkan; en otras configuraciones el throughput puede diferir significativamente.
- No se dispone de informacion sobre tool calling, agentes o modo thinking, por lo que no se debe asumir su soporte sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aretaic/Qwen4-35B-A3B-19GiB-GGUF
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision concreta del profesor: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937
- Writeup tecnico del autor: https://makoserve.com/research/qwen4-19gib
