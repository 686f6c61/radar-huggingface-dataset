# kingjones777/Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF

## Resumen

Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCmFP4 del modelo Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity, un modelo de generacion de texto de aproximadamente 26.896 millones de parametros (26,9B) derivado de la familia Qwen3.6. La publica el usuario kingjones777 con licencia Apache 2.0 y esta optimizada para Super Roc, un motor de inferencia local para chips AMD Strix Halo (Ryzen AI Max+ 395, gfx1151).

Su relevancia radica en que demuestra que un modelo de ~27B puede ejecutarse en hardware AMD de consumo con memoria unificada de 128 GB, manteniendo una precision de 4,48 bits por peso y una perplejidad de 6,47 sobre un documento tecnico en ingles de 11K tokens (frente a 6,40 del Q4_K_M estandar). El contexto configurado alcanza los 131.072 tokens y la generacion medida llega a 16,11 tok/s en p1k y 49,06 tok/s en p8k, con procesamiento de prompt a 534,5 tok/s.

El repositorio ocupa 15,1 GB y contiene un unico archivo GGUF de 15.056.229.888 bytes listo para servir con endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.6; pesos almacenados con capas feed-forward, atencion y recurrentes) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (cargado en la medicion del autor); perplejidad medida con contexto 4096 |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso), Q6_K, Q8_0 y FP32 en normas y escalas; media 4,48 bits por peso |
| Idiomas soportados | no disponible (la model card no lista idiomas; la perplejidad se midio en un documento en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico) |

## Arquitectura y entrenamiento

No hay informacion detallada en la ficha proporcionada sobre la arquitectura interna (tipo de transformer, atencion, innovaciones de entrenamiento), composicion del dataset, numero de tokens de entrenamiento ni si se empleo RLHF o DPO. El modelo card solo menciona que, dentro del archivo GGUF, las capas feed-forward, de atencion y recurrentes se almacenan en ROCmFP4 (12,92 GB a 4,25 bits/peso), el head de salida y el embedding de entrada en Q6_K (2,09 GB a 6,56 bits/peso), y algunas capas recurrentes en Q8_0 (25 MB) y FP32 (11 MB).

Como innovacion tecnica destaca el uso de ROCmFP4, un formato de 4 bits disenado para GPU AMD que emplea una escala cada 32 pesos, y la cuantizacion imatrix del archivo (sufijo FAST-imatrix). Tambien se indica soporte de "thinking mode" mediante la etiqueta de razonamiento (etiquetas think), desactivable por defecto en el comando de ejemplo y activable por peticion con chat_template_kwargs.enable_thinking.

## Capacidades

- Generacion de texto conversacional con contexto de hasta 131.072 tokens.
- Modo de razonamiento interno (thinking) activable por peticion mediante etiquetas think.
- Soporte de tool calling / function calling: la model card reporta 7 de 8 llamadas correctas en modo required y 7 de 8 en modo auto.
- Capacidad de generacion de codigo (medicion especifica para generacion de codigo a 13,8 tok/s).
- Multiples turnos con cache de prompt: en el turno 2 se reutilizaron 6.961 de 6.985 tokens del prompt.
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).
- Extensibilidad con motor Super Roc (servidor local compatible con endpoints).

## Casos de uso

- Inferencia local en PC de escritorio con chip Strix Halo: el modelo corre en Ryzen AI Max+ 395 con 128 GB de memoria unificada, sirviendo un endpoint HTTP local con contexto de 131.072 tokens sin necesidad de GPU dedicada.
- Asistente de codigo en entorno local: soporta generacion de codigo a 13,8 tok/s y tool calling, por lo que puede quedar integrado en editores o flujos de CI local donde no se quieran enviar prompts a la nube.
- Agentes conversacionales multi-paso: el soporte de tool calling (7/8 en prueba del autor) y el modo thinking permiten construir agentes con razonamiento intermedio en el mismo dispositivo.
- Analisis de documentos tecnicos largos: la ventana de 131.072 tokens y el buen rendimiento en prompt processing (534,5 tok/s a p1k) permiten ingerir especificaciones, codigo o papers extensos en una sola pasada.
- Servidor local compatible con OpenAI en Lemonade: el modelo se puede descargar y ejecutar con `lemonade pull`/`lemonade chat`, lo que facilita exponerlo a clientes que hablan la API de endpoints compatibles.
- Evaluacion de cuantizaciones en AMD ROCm: al ser una cuantizacion ROCmFP4, es util como referencia de calidad (perplejidad 6,47 frente a 6,40 del Q4_K_M) para investigacion en tecnicas de cuantizacion para gfx1151.
- Prototipado de asistentes privados con razonamiento: la posibilidad de activar thinking solo en peticiones complejas (mediante `chat_template_kwargs.enable_thinking`) permite equilibrar coste y precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de inferencia y perplejidad:

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad (doc. tecnico en ingles, 11K tokens, ctx 4096) | 6,47 | Stock Q4_K_M del mismo modelo: 6,40 |
| Bits por peso medios | 4,48 | Archivo 15,05 GB |
| Tamano total del archivo | 15.056.229.888 bytes | Q4_0-ROCmFP4-FAST-imatrix |
| Tiempo de carga | 5 s | Strix Halo, Super Roc 0.20.0 |
| Prompt tok/s (p1k) | 534,5 | Ryzen AI Max+ 395, 128 GB |
| Prompt tok/s (p8k) | 516,5 | — |
| Generacion tok/s (p1k) | 16,11 | — |
| Generacion tok/s (p8k) | 49,06 | — |
| Generacion de codigo tok/s | 13,8 | Media de 2 prompts |
| Tool calls (required / auto) | 7/8 / 7/8 | — |
| Cache de prompt turno 2 | 6961 / 6985 tokens | — |
| Contexto cargado | 131.072 tokens | — |

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF de 15,05 GB requiere al menos ~15 GB de memoria de GPU o memoria unificada; en Strix Halo se carga en el chip con 128 GB de memoria unificada.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151) con 128 GB es el entorno medido. Build de vista previa tambien soportada en RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), aunque sin velocidades publicadas.
- GPUs de consumo: no se han publicado mediciones en GPUs dedicadas de consumo (por ejemplo RTX 4090); el modelo se ha optimizado para GPU AMD con memoria unificada. Si toda la GPU no puede alojar el modelo, se indica que se puede mantener parte de las capas en memoria del sistema a menor velocidad.
- Despliegue: Super Roc (motor para Strix Halo), con comando de ejemplo `superroc serve --host 127.0.0.1 --port 8080 llm --model ... --context 131072 -t 0 --presence-penalty 0 --prompt-lookup --think off`. Tambien se describe integracion via Lemonade (`lemonade pull` / `lemonade chat`). No se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y rendimiento: 16,11 tok/s de generacion en p1k y 49,06 tok/s en p8k, 534,5 tok/s de prompt en p1k, 5 s de carga; una peticion cada vez. No se publican datos de decodificacion especulativa (drafter: off).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perplejidad (mismo doc.) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF (este) | 26,9B | 131.072 tokens | ROCmFP4 + Q6_K/Q8_0 | 6,47 | Apache 2.0 | HF, Super Roc, Lemonade |
| Stock Q4_K_M del mismo modelo (Bioaligned) | 26,9B | no disponible | GGUF Q4_K_M | 6,40 | Apache 2.0 | HF |
| Modelo base Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity | 26,9B | no disponible | pesos completos (safetensors, presumible) | no disponible | no disponible en la ficha | HF |

No se han encontrado en la informacion proporcionada modelos de la misma categoria (mismo tamano y misma optimizacion AMD) para comparar mas alla del propio base. En cuanto a otras familias Qwen3.6 de ~27B, no se dispone de datos de la ficha para construir una comparativa fiabil.

## Limitaciones y advertencias

- El modelo GGUF esta pensado para Super Roc (Strix Halo / gfx1151). El soporte en RDNA 3 y RDNA 4 es de vista previa y sin velocidades publicadas.
- La perplejidad empeora ligeramente respecto al Q4_K_M estandar (6,47 frente a 6,40), por lo que la cuantizacion ROCmFP4 prioriza velocidad y formato AMD sobre precision pura.
- La cuantizacion es agresiva (4,25 bits/peso en la mayoria de capas): esperable mayor deriva en tareas de razonamiento largo, codigo complejo o idiomas distintos del ingles.
- No se documentan idiomas soportados en la ficha; se recomienda validar en castellano antes de usarlo en produccion.
- La model card no detalla sesgos, datos de entrenamiento ni evaluaciones de seguridad; riesgo de alucinacion no cuantificado.
- Las metricas de rendimiento proceden de un autor y una sola configuracion (Ryzen AI Max+ 395, 128 GB, una peticion a la vez); no son comparables con entornos multi-usuario ni GPUs dedicadas.
- Las etiquetas think sugieren un modo de razonamiento interno; en produccion conviene desactivarlo por defecto (como en el ejemplo) y activarlo por peticion para no aumentar latencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Bioaligned y del formato ROCmFP4/ROCmFPX (los creditos mencionan trabajo de terceros y llama.cpp/ggml bajo MIT).
- Los tool calls son 7/8 en las pruebas del autor: no es 100% fiable y requiere validacion y reintentos en agentes.

## Enlaces

- Modelo GGUF: https://huggingface.co/kingjones777/Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencia para reportar pruebas en otras GPU: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
