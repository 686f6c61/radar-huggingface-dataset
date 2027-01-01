# draganjankovic1975/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-NVFP4-QAT

## Resumen

Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-NVFP4-QAT es una cuantizacion NVFP4 (W4A4) con FP8 KV cache, entrenada mediante Scale-QAT (quantization-aware training) con NVIDIA ModelOpt, de la variante abliterated de un modelo Qwen3.8 de 27B orientada a codigo y razonamiento agentico. La publica el usuario independiente draganjankovic1975 en Hugging Face, y deriva de `huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated`, a su vez una version sin censura de un checkpoint SFT/RLOO con Multi-Token Prediction.

El problema que aborda es la perdida de calidad tipica de la cuantizacion a 4 bits en modelos de rango 27B: en lugar de un simple post-training quantization (PTQ), se aplico un bucle de QAT con escalas aprendidas sobre 22.000 tareas filtradas de `nvidia/OpenCodeInstruct` con pruebas unitarias en verde. El autor reporta una reduccion de la perdida en test de 0,265642 a 0,158151 (-40,5%) y preserva la torre de vision (27 bloques ViT, 348 tensores BF16) y las capas MTP.

Es relevante ahora por su empaquetado para hardware Blackwell: 400 pesos NVFP4 empaquetados en 3 shards safetensors (~20,59 GB), verificado en vLLM `0.33.0rc1` con backend `modelopt_fp4`, con ventana declarada de 1.048.576 tokens mediante YaRN RoPE y soporte multimodal imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bimodal (lenguaje + torre de vision ViT) con Multi-Token Prediction y etiquetas think de razonamiento; base qwen3_5 |
| Parametros totales | Ficha de 27B en el nombre del checkpoint; recuento exacto no verificado (el autor indica 1.520.435.200 parametros de escala entrenables y 1.199 claves de pesos) |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 1.048.576 tokens con YaRN RoPE (base nativa 262.144); salida maxima recomendada 524.288 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) con FP8 KV cache, escalas aprendidas (LSQ) y QAT; pesos de vision y MTP en BF16 |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, ~20,59 GB; repo de 20,6 GB), backend `modelopt_fp4` en vLLM |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3.8-27B original, con una torre de vision de 27 bloques ViT en BF16, capas de Multi-Token Prediction y un modo de razonamiento "EfficientThink" con etiquetas think. Del total de 1.199 claves de pesos, 348 corresponden a la torre de vision y a MTP, y 400 son proyecciones de lenguaje empaquetadas en NVFP4. La cuantizacion se aplica en modalidad W4A4 sobre activaciones y pesos, con un cache KV en FP8.

El proceso de entrenamiento lo describe el autor como una cadena de tres fases: inicializacion por MSE con barrido de escalas FP8 sobre 512 muestras de calibracion; QAT con escalas aprendidas usando la receta `general/qad/nvfp4_lsq-mse_init-fp8_kv` de NVIDIA ModelOpt 0.48 (commit `09a14b9ae89522363ffca9b0ac2245cbbb073fdd`); y congelacion de los pesos BF16 manteniendo entrenables los bloques de escala (1.520.435.200 parametros). La fase de QAT se ejecuto sobre 22.000 tareas de `nvidia/OpenCodeInstruct` filtradas por ejecucion correcta de pruebas unitarias (`average_test_score=1`), en una estacion NVIDIA GB10 Grace Blackwell DGX Spark.

Segun la model card, la perdida en el conjunto de test de 64 ejemplos bajo de 0,265642 (MSE inicial mas barrido de escalas FP8) a 0,158151 tras el Scale-QAT, y la perdida de validacion paso de 0,241453 a 0,136581 en el mejor paso (paso 100). Ademas se indica una evaluacion de humo completa con vLLM `0.33.0rc1` sobre CUDA 13.4 usando el backend nativo `modelopt_fp4`.

## Capacidades

- Generacion de texto y razonamiento multi-fase con etiquetas think, activables mediante el parametro `reasoning_effort` en nivel `xhigh`.
- Generacion de codigo y tareas agenticas orientadas a repositorios, con presupuesto de salida de hasta 524.288 tokens.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), gracias a la torre ViT conservada en BF16.
- Soporte de tool calling y agentes: los tags del repositorio incluyen `agentic`, y la ficha original lo presenta como modelo de codigo agentico (no se detalla el esquema de llamada a herramientas).
- Contexto largo de 1M tokens con YaRN RoPE, adecuado para analisis de repositorios completos.
- Multi-Token Prediction (MTP) para decodificacion acelerada (las capas MTP se mantienen en BF16).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "abliterated"/uncensored: se ha reducido deliberadamente la tendencia a rechazar peticiones.

## Casos de uso

- Revision de repositorios completos: con 1M tokens de contexto y 512k de salida, el modelo puede cargar un arbol de codigo extenso y producir un informe de refactorizacion o un parche completo en una sola pasada, evitando fragmentar el contexto en ventanas pequenas.
- Asistentes de programacion en IDE con razonamiento: el modo `reasoning_effort=xhigh` y las etiquetas think permiten trazar decisiones de diseno multi-paso antes de emitir codigo, util para depuracion de fallos dificiles de reproducir.
- Pipelines de CI/CD con pruebas unitarias: el checkpoint se entreno sobre tareas de `OpenCodeInstruct` filtradas por ejecucion de pruebas, por lo que encaja en generacion de tests y correccion iterativa de fallos dentro de un bucle automatizado de integracion.
- Agentes autonomos de edicion de codigo: los tags `agentic` y el soporte de tool calling habilitan bucles de planificacion, edicion de ficheros y ejecucion de comandos, con MTP para reducir la latencia en turnos largos.
- Despliegue en infraestructura Blackwell: el formato NVFP4 con backend `modelopt_fp4` en vLLM esta pensado para GPUs Blackwell (el autor lo verifico en GB10), lo que permite servir un modelo de 27B en una estacion de trabajo con un unico nodo.
- Analisis de capturas y diagramas tecnicos junto a codigo: al conservar la torre ViT, el modelo puede recibir una imagen de una interfaz o un diagrama de arquitectura y generar el codigo correspondiente o explicarlo.
- Entornos de investigacion sin filtros de contenido: la variante abliterated permite explorar respuestas a peticiones que los modelos alineados rechazan, con las advertencias legales y de seguridad del caso.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares. Los unicos datos numericos de rendimiento son de la propia cuantizacion:

| Metrica | Antes del Scale-QAT | Despues del Scale-QAT |
|---|---|---|
| Perdida en test (64 ejemplos) | 0,265642 | 0,158151 (-40,5%) |
| Perdida de validacion | 0,241453 | 0,136581 (mejor paso 100) |

Estos valores no son comparables con benchmarks estandar de capacidades. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 20,6 GB en safetensors NVFP4; el autor indica un tamano de pesos empaquetados de ~20,59 GB en 3 shards. La VRAM de inferencia no se declara y no debe inferirse del recuento de parametros.
- GPU recomendadas: NVIDIA Blackwell con soporte NVFP4 (el autor lo verifico en GB10 Grace Blackwell DGX Spark). El backend `modelopt_fp4` de vLLM `0.33.0rc1` con CUDA 13.4 es la unica via de despliegue verificada.
- Compatibilidad con GPUs consumer: no disponible. El formato NVFP4 requiere hardware Blackwell; en GPUs sin soporte nativo habria que descomprimir o re-cuantizar, algo no documentado.
- Opciones de despliegue: vLLM con backend `modelopt_fp4` (verificado). No se mencionan versados GGUF, llama.cpp ni Ollama.
- Tonelada no disponible. El autor recomienda `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `repetition_penalty=1.0` y `max_tokens=524.288`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (NVFP4-QAT) | 27B nominales | 1.048.576 | NVFP4 W4A4, KV FP8, safetensors | Apache 2.0 | Modelo abliterated con torre ViT y MTP en BF16 |
| huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated | 27B nominales | No disponible en la informacion proporcionada | BF16 (base de la cuantizacion) | Apache 2.0 | Version original sin cuantizar; misma arquitectura |
| nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2 | 27B nominales | No disponible | No disponible | No disponible | Checkpoint SFT/RLOO del que deriva la variante abliterated |

No hay datos de benchmarks publicados que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo "abliterated": se ha eliminado o reducido la alineacion de seguridad, por lo que puede producir contenido que otros modelos rechazan; debe aplicarse filtrado externo en produccion.
- Riesgo de alucinacion no medido: no hay benchmarks de fidelidad ni de codigo ejecutable en la ficha.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- El contexto de 1M tokens depende de YaRN RoPE sobre una base nativa de 262.144; el comportamiento real a ese limite no esta validado.
- La calidad de la cuantizacion se evaluo con perdida sobre 64 ejemplos y validacion, no con benchmarks de tareas; la degradacion en codigo y vision puede no reflejarse en esas metricas.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint original y la variante abliterated heredan la misma licencia segun los metadatos; conviene verificar la cadena de licencias de los modelos base antes de explotarlo.
- La model card contiene llamadas a donaciones y peticiones de apoyo (Ko-fi), sin que consten auditorias independientes del proceso de QAT.
- El despliegue verificado exige vLLM con CUDA 13.4 y hardware Blackwell; en otras configuraciones no hay garantia de funcionamiento.
- La model card pide preservar las etiquetas think del razonamiento; los clientes que las recorten pueden obtener respuestas truncadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/draganjankovic1975/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-NVFP4-QAT
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated
- Checkpoint SFT/RLOO de origen: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Dataset de QAT: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Repositorio del autor (mencionado en la model card): https://huggingface.co/KatterMobile/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-NVFP4-QAT
- Articulo citado en los tags: https://arxiv.org/abs/2504.04030
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
