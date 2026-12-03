# flintglass/Inkling-2-Mini-PrismAgent-GGUF

## Resumen

Inkling-2-Mini-PrismAgent es un ajuste fino del modelo Thinking Machines Inkling-2-Mini, un transformer MoE con arquitectura de bucles (looped transformer) de 26,4 mil millones de parametros, 128 expertos con 8 activos y una ventana de contexto nativa de 1 millon de tokens. El ajuste lo desarrolla el usuario flintglass y aplica un entrenamiento GRPO puramente on-policy con cuatro verificadores (4-Verifier Pure On-Policy GRPO) orientado a tareas de ejecucion: llamada de herramientas, generacion de JSON conforme a esquema, SQL y codigo.

La version aqui documentada es la cuantizacion GGUF del modelo ajustado, publicada junto con un proyector de vision en BF16 (`mmproj`) que habilita la entrada multimodal imagen-texto. El objetivo declarado es reducir la verbosidad del modelo base (entre un 58 % y un 67 % menos de tokens de salida) manteniendo o mejorando la precision en tareas estructuradas, lo que se traduce en una inferencia local aproximadamente 2,5 veces mas rapida.

Resulta relevante porque combina tres elementos poco habituales en un mismo paquete: contexto de 1M tokens, vision nativa y un ajuste especifico para agentes con salidas estructuradas, todo bajo licencia Apache 2.0 y en formato ejecutable en hardware de consumo mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped transformer), vision nativa |
| Parametros totales | 26.070.385.152 (~26,4B) |
| Parametros activos | 8 de 128 expertos (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 1.000.000 tokens (nativa); ejemplos de despliegue con `--ctx-size 32768` |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; proyector de vision en BF16 |
| Idiomas soportados | Ingles y multilingue (lista completa de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas `mmproj` GGUF BF16 para vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 128 expertos y 8 activos por token, organizado en una arquitectura de bucles (`inkling2_loop`) que reutiliza bloques de forma iterativa. Incorpora vision nativa mediante un proyector multimodal independiente y soporta una ventana de contexto de 1 millon de tokens. El ajuste PrismAgent se entrena con GRPO puramente on-policy y cuatro verificadores, sobre el dataset `flintglass/PrismAgent-RLVR-Dataset`, con el objetivo de reforzar la conformidad estructural (JSON, SQL, codigo) y reducir la longitud de las respuestas.

La cuantizacion GGUF se distribuye en tres niveles (Q4_K_M de 17,48 GB, Q6_K de 23,49 GB y Q8_0 de 27,82 GB) mas un `mmproj` BF16 de 0,64 GB. La model card indica que la evaluacion se realizo sobre 4.775 tareas de ejecucion estrictamente reservadas (held-out). No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento general, con modo de esfuerzo de razonamiento configurable (`reasoning_effort`).
- Llamada de funciones y herramientas (tool calling / function calling) nativa, con plantilla de chat compatible via `--jinja`.
- Salidas estructuradas conformes a JSON Schema (97,00 % en JSONSchemaBench).
- Generacion de codigo (89,63 % en HumanEval+) y consultas SQL (80,10 % en SQLite).
- Razonamiento agente multi-paso y encadenamiento de herramientas (BFCL v3 Live).
- Vision nativa: entrada de imagen y texto combinados mediante el proyector `mmproj`.
- Capacidades multilingues (ingles y otros idiomas; lista exacta no disponible).
- Modo conciso: reduccion del 58 %-67 % de tokens de salida respecto al modelo base.

## Casos de uso

- Agentes de automatizacion con tool calling: el modelo puede encadenar llamadas a funciones y APIs en varios pasos gracias a su soporte nativo de function calling y a la ventana de contexto de 1M tokens, adecuado para flujos con historial largo.
- Generacion de JSON conforme a esquema en produccion: con un 97 % en JSONSchemaBench, es apropiado para extraccion de datos estructurados a partir de texto o imagenes (por ejemplo, digitalizacion de facturas con el proyector de vision).
- Asistente de codigo en pipelines de CI/CD: su rendimiento en HumanEval+ y su capacidad de tool calling permiten integrarlo en revisiones automatizadas, generacion de tests o correccion de parches.
- Generacion y validacion de SQL: con un 80,10 % en SQLite, puede traducir preguntas en lenguaje natural a consultas y validarlas antes de ejecutarlas contra una base de datos.
- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener conversaciones multi-turno con contexto extenso y documentacion adjunta sin truncar.
- Procesamiento de documentos con imagen y texto: el `mmproj` habilita tareas de extraccion de informacion de capturas, formularios o diagramas combinados con instrucciones textuales.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M (17,48 GB) cabe en GPUs de 24 GB o en Apple Silicon de 32 GB, lo que permite prototipado y uso en entornos sin GPU de datacenter.

## Benchmarks y rendimiento

| Benchmark | Resultado | Diferencia vs. base |
|---|---|---|
| Overall (4.775 tareas held-out) | 84,59 % | +4,15 pts |
| JSONSchemaBench | 97,00 % | +9,40 pts |
| HumanEval+ | 89,63 % | +6,09 pts |
| SQLite | 80,10 % | +2,60 pts |
| BFCL v3 Live (micro) | 74,74 % | +1,88 pts |
| BFCL v3 Live (macro) | no disponible | +4,64 pts |
| Tokens de salida | -58 % a -67 % | reduccion |
| Velocidad de inferencia local | ~2,5x mas rapida | respecto al base |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~17,48 GB; Q6_K ~23,49 GB; Q8_0 ~27,82 GB. El `mmproj` anade 0,64 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q6_K; A100 40/80 GB o H100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, Q4_K_M en 24 GB de VRAM o en Apple Silicon con 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (build b12720 o superior, con soporte `inkling2_loop` y `--jinja`) y `llama-server` con endpoint compatible con OpenAI. Otros motores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: la model card indica una inferencia local aproximadamente 2,5 veces mas rapida que el modelo base, aunque no se aportan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismAgent (este) | ~26,4B MoE (8/128 activos) | 1M | Si (mmproj) | Apache 2.0 | Ajuste GRPO para agentes y salidas estructuradas |
| Inkling-2-Mini (base) | ~26,4B MoE | 1M | Si | no disponible | Modelo original de Thinking Machines |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion disponible |

No se dispone de datos de benchmarks de terceros que permitan una comparacion cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El ajuste esta orientado a tareas de ejecucion (JSON, SQL, codigo, tool calling); su rendimiento en tareas generativas abiertas o creativas no se documenta.
- La reduccion agresiva de tokens de salida (58 %-67 %) puede omitir matices o explicaciones que el usuario espere; conviene ajustar `reasoning_effort` segun el caso.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en contextos muy largos donde la informacion relevante queda diluida.
- La lista completa de idiomas soportados no esta disponible; el entrenamiento declarado se centra en ingles y multilingue sin detalle.
- Requiere una version reciente de llama.cpp (b12720+) con soporte `inkling2_loop`; versiones anteriores no cargaran el modelo correctamente.
- El endpoint local solo es compatible con OpenAI si se activa `--jinja`; sin esa opcion, el tool calling y la plantilla de razonamiento no funcionan.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento y las condiciones del modelo base.
- El rendimiento en benchmarks corresponde a tareas held-out del autor; no hay validacion independiente en la informacion disponible.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismAgent-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Inkling-2-Mini-PrismAgent
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
