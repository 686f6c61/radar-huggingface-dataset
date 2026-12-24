# edededdy/DeepKedi-216M-A98M-Instruct

## Resumen

DeepKedi-216M-A98M-Instruct es la version ajustada por instrucciones y reforzada con GRPO del modelo base `edededdy/DeepKedi-216M-A98M-base`, desarrollado por el usuario edededdy dentro de la serie de investigacion DeepKedi. Se trata de un modelo de lenguaje de arquitectura tipo DeepSeek-V3, con Multi-Head Latent Attention (MLA) y Mixture-of-Experts (MoE), entrenado desde cero y con un total de 215,6 millones de parametros (97,6 millones activos, 76,6 millones activos sin embeddings).

El modelo esta pensado como artefacto educativo y de investigacion: demuestra de extremo a extremo chat con system prompts, trazas de razonamiento con etiquetas think y bucles de agentes con tool calling estructurado en JSON, todo ello entrenado integramente en local sobre una unica GPU integrada AMD Radeon 890M con ROCm. Su relevancia actual radica en que sirve como referencia reproducible y de bajo coste para estudiar SFT empaquetado y RL verificable con GRPO en hardware de consumo.

Se distribuye en safetensors (PyTorch, fp32) y en GGUF con arquitectura `deepseek2` en cuantizaciones F32, F16, Q8_0, Q5_0 y Q4_0, listo para `llama.cpp` y LM Studio. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Head Latent Attention (MLA) y Mixture-of-Experts (MoE) aux-free, estilo DeepSeek-V3 |
| Parametros totales | 215,6M (alcance del recuento sin verificar) |
| Parametros activos | 97,6M totales / 76,6M sin embeddings |
| Longitud de contexto | No disponible (el entrenamiento usa bloques empaquetados de 1.024 tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q5_0 y Q4_0 en GGUF; pesos PyTorch en fp32 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y GGUF (`deepseek2`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con Multi-Head Latent Attention (MLA) y una capa MoE sin aux-loss, con permutacion de RoPE de NeoX a interleaved en los tensores exportados a GGUF. El vocabulario es un BPE byte-level de 32K tokens con plantilla de chat Jinja propia. El preentrenamiento del modelo base consumio 7,30B de tokens entre preentrenamiento y annealing.

El postentrenamiento se ejecuto integramente en local sobre una Radeon 890M (15,4 GB de VRAM, ROCm en bf16). La etapa 3A consistio en SFT empaquetado multidominio con 20.000 conversaciones y 20,4M de tokens: 7.000 de smoltalk, 4.000 de tulu-3-sft-mixture, 4.000 de OpenCodeInstruct, 3.000 de hermes-function-calling-v1 y 2.000 trazas nativas con etiquetas think y tool_call. Se aplico mascara de perdida solo sobre turnos del asistente, bloques densos de 1.024 tokens, AdamW con lr 5e-5 en coseno hasta 2,5e-6, 686 pasos (2 epocas). La perdida de validacion bajo de 1,7487 (paso 50) a 1,6597 (paso 686, PPL 5,26) sin sobreajuste; el pico de VRAM fue de 6,8 GB y el tiempo total de 5,1 horas.

La etapa 3B aplico GRPO sin critico (ventajas normalizadas por grupo, sustituto recortado y penalizacion KL k3 de Schulman contra la referencia bf16 congelada) durante 24 pasos, con 256 prompts de entrenamiento y 32 de validacion sobre matematicas verificables y tool calling (`calculator`, `unit_convert`, `string_stats`). La recompensa maxima de 1,0 se repartia en +0,20 formato valido, +0,20 traza no vacia, +0,30 decision y esquema de herramienta correctos y +0,30 respuesta exacta verificable. Hiperparametros: P=2 prompts/paso, G=4 rollouts/prompt, lr 5e-6, kl_coef 0,10, temp 0,85, top_p 0,95; 5,4 minutos en Radeon 890M y KL final de 0,0246.

## Capacidades

- Generacion de texto conversacional con soporte de system prompts y turnos multirol.
- Trazas de razonamiento explicitas mediante etiquetas think.
- Tool calling y function calling estructurado en JSON con etiquetas tool_call y tool_response.
- Bucles de agente y razonamiento de varios pasos, validados por la etapa de GRPO.
- Resolucion de matematicas verificables y tareas de calculo simples (calculadora, conversion de unidades, estadisticas de cadenas).
- Capacidad de decidir cuando no usar herramientas (prompts explicitos sin herramienta).
- Multilingue: limitado a ingles; no se declaran otros idiomas.

## Casos de uso

- Investigacion academica sobre RL verificable: el modelo permite reproducir GRPO con recompensas comprobables (formato, decision de herramienta, respuesta exacta) en una GPU integrada, lo que lo hace util como banco de pruebas de bajo coste para estudiar estabilidad de KL y colapso de recompensa.
- Ensenanza de arquitecturas MLA y MoE: al ser un modelo de 216M entrenado desde cero con MLA y MoE aux-free, sirve para analisis comparativo de atencion y enrutamiento en cursos y talleres.
- Prototipado de agentes con tool calling: el modelo emite llamadas estructuradas en JSON que pueden integrarse en un bucle de agente ligero para validar esquemas y protocolos antes de escalar a modelos mayores.
- Generacion de codigo asistida en local: con 3.000 ejemplos de OpenCodeInstruct en el SFT, puede usarse para tareas sencillas de autocompletado y explicacion de codigo en entornos sin conexion o sin GPU dedicada.
- Chat con system prompts en dispositivos de bajo recurso: las cuantizaciones Q4_0 (117,1 MiB) y Q5_0 (142,8 MiB) lo hacen viable en moviles, Raspberry Pi o portatiles sin GPU mediante `llama.cpp`.
- Evaluacion de plantillas de chat y formatos especiales: la plantilla Jinja y las etiquetas think y tool_call permiten probar parseadores y validadores de formato antes de integrarlos en pipelines de produccion.
- Demostracion de entrenamiento desde cero en hardware de consumo: sirve para replicar metodologias de SFT empaquetado y GRPO sin presupuesto de nube.

## Benchmarks y rendimiento

Evaluacion de razonamiento y tool calling sobre 32 prompts de validacion con decodificacion greedy:

| Metrica | Pre-GRPO (SFT) | Post-GRPO (publicado) | Diferencia |
|---|---:|---:|---:|
| Recompensa media verificable | 0,819 | 0,850 | +0,031 |
| Validez de formato (think / tool_call) | 96,9% | 100,0% | +3,1% |
| Tasa de trazas de razonamiento | 96,9% | 100,0% | +3,1% |
| Precision en decision de herramienta | 100,0% | 100,0% | Sin cambios |
| Precision exacta de respuesta verificable | 43,8% | 50,0% | +6,2% |

Comparativa base frente a instruct en particiones oficiales (datos parciales):

| Benchmark | Base | Instruct | Notas |
|---|---:|---:|---|
| SciQ (test, 1.000, con pasaje) | 59,5% ± 1,6% (66,4% acc) | 57,6% ± 1,6% | El resto de resultados por debajo de este punto no esta disponible en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan desde 117,1 MiB (Q4_0) hasta 823,4 MiB (F32); con buffers de contexto de 1.024 tokens, la inferencia cabria en menos de 2 GB en todas las cuantizaciones.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM libre; el entrenamiento original se ejecuto en una AMD Radeon 890M (15,4 GB, pico de 6,8 GB en SFT).
- GPU de consumo: si, cabe en cualquier GPU integrada o discreta moderna, incluidas Radeon 890M, GTX 1650, RTX 3050 o inferiores; tambien en CPU.
- Opciones de despliegue: `llama.cpp` y LM Studio para GGUF; PyTorch para safetensors y reentrenamiento; vLLM, Ollama y TGI no estan verificados en la informacion proporcionada.
- Rendimiento: en la Radeon 890M se midio ~1.100 tokens/s durante el SFT (procesamiento por lotes); no hay datos de latencia en inferencia individual. El paso de GRPO completo consumio 5,4 minutos.

## Comparativa con modelos similares

No se han publicado resultados de comparacion frente a otros modelos en la informacion disponible. Como referencias estructurales:

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepKedi-216M-A98M-Instruct | 215,6M (97,6M activos) | MLA + MoE, DeepSeek-V3 style | No disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| SmolLM2-135M-Instruct (opcion de referencia) | 135M | Transformer denso | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (opcion de referencia) | 494M | Transformer denso | No disponible | Apache 2.0 | Hugging Face |

La comparativa de rendimiento concreto entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: el autor advierte explicitamente de que el modelo sigue alucinando hechos concretos y aritmetica mental; no debe usarse en contextos donde la exactitud importe.
- Precisión en respuestas exactas verificables: solo el 50,0% tras GRPO, lo que indica una fiabilidad baja incluso en tareas medidas.
- Sesgos: no hay analisis publicado de sesgos; el dataset SFT (smoltalk, tulu-3, OpenCodeInstruct, hermes) puede introducir sesgos de dominio.
- Idioma: exclusivamente ingles; el rendimiento en castellano u otros idiomas no esta caracterizado y probablemente sea malo.
- Contexto: la longitud de contexto efectiva no esta documentada; el entrenamiento empleo bloques de 1.024 tokens, por lo que contextos mayores podrian degradar la calidad.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo no esta afiliado a DeepSeek y el autor desaconseja su uso en aplicaciones criticas.
- Estado de parametros: el alcance del recuento de parametros en el repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Tamano de repo de 5,5 GB: puede requerir mas espacio en disco del que sugiere el numero de parametros, probablemente por historial y archivos redundantes.
- Caveat en produccion: es un artefacto de investigacion; carece de evaluaciones de seguridad, robustez frente a jailbreak y estabilidad de agentes en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edededdy/DeepKedi-216M-A98M-Instruct
- Modelo base: https://huggingface.co/edededdy/DeepKedi-216M-A98M-base
- Repositorio GitHub de la serie DeepKedi: https://github.com/EdmundMartin/DeepKedi
- Datasets usados: https://huggingface.co/datasets/HuggingFaceTB/smoltalk, https://huggingface.co/datasets/allenai/tulu-3-sft-mixture, https://huggingface.co/datasets/nvidia/OpenCodeInstruct, https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
