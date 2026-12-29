# Beer-Gut-Boomer/Qwen3.5-27B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-27B-Pascal-sm61-GGUF es una cuantizacion comunitaria del modelo base Qwen/Qwen3.5-27B, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto Pascal Factory. El objetivo de la ficha no es crear un modelo nuevo, sino adaptar los pesos originales para que funcionen en GPUs NVIDIA con arquitectura Pascal (compute capability 6.1, `sm_61`), que carecen de soporte nativo para BF16 y F16 y dependen de instrucciones `dp4a` para acelerar la inferencia cuantizada.

El repositorio incluye dos variantes GGUF v3: una en Q4_K_M (16,72 GiB) y otra en Q8_0 (27,05 GiB), generadas mediante una pipeline de cuantizacion en FP64 con matrices de importancia (I-Matrix) y ajuste de adaptadores QDoRA a 250 pasos, fusionado en FP64 y requantizado en una sola pasada para `sm_61`. Es relevante ahora porque permite ejecutar un modelo de 27.320.697.856 parametros en hardware Pascal que de otro modo quedaria excluido, si bien el propio autor advierte de que se trata de una version de prueba comunitaria sin bateria de benchmarks completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GGUF v3, arquitectura interna `qwen35` |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0; en disco: Q4_K, Q4_1, Q6_K y Q8_0, mas normas y routers en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3.5-27B, del que no se publican detalles de entrenamiento en la informacion disponible. Los metadatos internos del GGUF identifican la arquitectura como `qwen35`, con 770 tensores auditados (`n=770`) y cero incidencias (`issues=0`). No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion del repositorio esta en la pipeline de cuantizacion, que el autor clasifica por niveles. Esta ficha corresponde al Tier-3: calibracion con I-Matrix acumulada en FP64, ajuste de adaptadores QDoRA durante 250 pasos, fusion en FP64 sobre CUDA y requantizacion en una sola pasada para formato lineal `sm_61`. Los tensores resultantes evitan BF16, F16, F64, Q3_K, Q5_K y cualquier variante IQ, de modo que todo el grafo de computo sea compatible con instrucciones `dp4a` de Pascal.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints de inferencia, segun la etiqueta `endpoints_compatible`.
- Razonamiento, codigo, matematicas y tool calling: no disponible en la informacion proporcionada; el autor pide a la comunidad ejecutar GSM8K, ARC-C, MMLU-Pro y HumanEval, lo que sugiere capacidad esperada pero no verificada.
- Capacidades multilingues: no disponible.
- Modo thinking y otras capacidades especiales del modelo base: no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU Pascal: el modelo permite ejecutar un LLM de 27.000 millones de parametros en tarjetas como GTX 1080 Ti o Tesla P40 que no soportan BF16, usando la variante Q4_K_M de 16,72 GiB.
- Servidores de inferencia con acoplamiento de memoria: la variante Q8_0 de 27,05 GiB es adecuada para maquinas con 32 GB o mas de VRAM en GPUs Pascal, manteniendo mayor fidelidad numerica.
- Entorno de investigacion con llama.cpp: al publicarse como GGUF v3, el modelo se carga directamente en llama.cpp y herramientas compatibles, lo que facilita experimentacion rapida sin recompilar kernels.
- Validacion comunitaria de cuantizacion: el autor enmarca el repositorio como release de prueba; los casos de uso incluyen reproducir su auditoria (`sha256sum -c SHA256SUMS.txt`) y reportar resultados de GSM8K, ARC-C, MMLU-Pro y HumanEval.
- Sustitucion en pipelines de inferencia que consumen endpoints compatibles, aprovechando la etiqueta `endpoints_compatible` para integracion con clientes tipo API.
- Pruebas de cuantizacion sensibles a la importancia de activaciones: el uso de I-Matrix en FP64 y QDoRA sirve como caso de estudio para evaluar metodos de requantizacion en modelos de gran tamano.
- Auditoria de compatibilidad de arquitectura: los ficheros `.audit.json` permiten verificar que no existan formatos no soportados en `sm_61` antes de un despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que la bateria `N=200` no se ha ejecutado sobre estos pesos y solicita a la comunidad resultados de GSM8K, ARC-C, MMLU-Pro y HumanEval.

## Requisitos de hardware

- VRAM estimada: 16,72 GiB para Q4_K_M y 27,05 GiB para Q8_0, segun los tamanos declarados en el repositorio.
- GPU objetivo: NVIDIA Pascal `sm_61`, con soporte para instrucciones `dp4a`. No se documentan requisitos para A100, H100 ni RTX 4090.
- Tarjetas consumer compatibles: modelos Pascal como GTX 1080 Ti (11 GB) no alcanzan los 16,72 GiB de Q4_K_M; se requiere uma de mayor VRAM o repartir la carga en memoria del sistema. No se especifican otros modelos.
- Despliegue: llama.cpp y Ollama (el autor indica que ambos reconocen el formato GGUF), ademas de clientes compatibles con endpoints. No se detalla soporte para vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-27B-Pascal-sm61-GGUF (esta ficha) | 27.320.697.856 | no disponible | GGUF v3 | Apache 2.0 | Requantizado para `sm_61` con FP64 I-Matrix y QDoRA; sin benchmarks publicados |
| Qwen/Qwen3.5-27B (modelo base) | 27.320.697.856 | no disponible | no disponible | Apache 2.0 | Fuente original del repositorio; no adaptado a Pascal |
| Otras cuantizaciones GGUF de Qwen3.5-27B | no disponible | no disponible | GGUF | depende del publicador | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Version de prueba: el autor indica que es una release comunitaria previa a la ejecucion de la bateria `N=200`; no hay garantia de rendimiento medido.
- Sin benchmarks: no existen resultados publicados de MMLU-Pro, GSM8K, ARC-C ni HumanEval para estos pesos.
- Restriccion de hardware: el modelo solo esta verificado para `sm_61`; su comportamiento en otras arquitecturas (Ampere, Hopper, Ada) no esta documentado y la requantizacion puede degradarla fuera de Pascal.
- Contexto y multilingue: no disponibles; no se debe asumir con base en el modelo base sin verificacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al tratarse de una requantizacion de 4 y 8 bits, la degradacion respecto al original no esta medida.
- Licencia: Apache 2.0 heredada del modelo base; se recomienda revisar las condiciones del modelo Qwen3.5-27B original antes de su uso comercial.
- Nomenclatura: los ficheros `Q4_K_M` incluyen en realidad tensores Q4_K, Q4_1, Q6_K y Q8_0 sin Q5_K; la etiqueta se mantiene solo por compatibilidad con las herramientas.
- Sin datos de idiomas: no se puede confirmar el soporte de castellano fuera del comportamiento esperado del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-27B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Coleccion Pascal Factory: https://huggingface.co/Beer-Gut-Boomer/pascal-sm-61-tuned-llm-and-engine-suite-6b201cb3437f5c528d392120
- Guia visual de arquitectura `sm_61`: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
