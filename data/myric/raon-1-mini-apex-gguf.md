# Myric/Raon-1-mini-APEX-GGUF

## Resumen

Raon-1-mini APEX GGUF es una cuantizacion comunitaria del modelo KRAFTON/Raon-1-mini, un modelo de lenguaje de arquitectura mixta con 28.783.231.402 parametros totales y aproximadamente 4.300 millones de parametros activos por token, lo que lo situa en la categoria de modelos MoE de gran tamano pero bajo coste de inferencia. El modelo base lo desarrolla KRAFTON y esta publicado bajo licencia Apache 2.0. Esta version concreta la mantiene el usuario Myric y su aportacion principal es una receta de cuantizacion APEX con calibracion imatrix orientada a chat, codigo, razonamiento y tool calling.

La relevancia de esta ficha esta en que el GGUF preserva los tensores de control de esfuerzo de razonamiento (`ffn_effort_steer` y las claves `raon1.reasoning_effort.*`) que el llama.cpp upstream no implementa, por lo que requiere el fork oficial de KRAFTON. Ademas incluye un drafter especulativo DFlash2 empaquetado en el mismo repositorio, lo que permite acelerar la decodificacion en escenarios codiciosos.

El modelo base combina 18 capas de Raon Delta Attention con 7 capas de MLA sobre un total de 25 capas, con una ventana de contexto nativa de 131.072 tokens que en esta publicacion se declara operable hasta 262.144. El repositorio ocupa 19,7 GB y acumula 442 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 18 capas Raon Delta Attention y 7 capas MLA (25 capas totales), Mixture of Experts |
| Parametros totales | 28.783.231.402 |
| Parametros activos | Aproximadamente 4.300 millones |
| Longitud de contexto | 131.072 tokens nativos; hasta 262.144 en esta publicacion |
| Tipos de cuantizacion | IQ4_XS en expertos enrutados, Q6_K en atencion y token_embd, Q8_0/Q5_0 en ffn_down_exps, F32/BF16 en routers, norms y mHC; drafter en Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer con atencion hibrida: 18 capas usan Raon Delta Attention y 7 capas usan Multi-head Latent Attention (MLA), sumando 25 capas. La componente de expertos sigue un esquema Mixture of Experts con aproximadamente 4.300 millones de parametros activos sobre 28.800 millones totales, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incluye tensores de control de esfuerzo de razonamiento (`ffn_effort_steer`) que permiten modular el nivel de razonamiento en tiempo de inferencia, una capacidad que no existe en llama.cpp upstream y que obliga a usar el fork `krafton-ai/llama.cpp` en la rama `raon-1-mini`.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Respecto a esta cuantizacion, la receta parte de pesos MXFP8 convertidos a BF16 mediante llama.cpp upstream (commit `15fcfc735`, PR #32176), aplica IQ4_XS a todos los expertos enrutados tras confirmar por ablacion que IQ3 anade aproximadamente +1 punto de perplejidad, mantiene la asignacion oficial en `ffn_down_exps` (Q8_0 en el borde y Q5_0 en la zona media, el tensor mas sensible) y reinyecta los tensores de steering byte a byte desde el GGUF oficial. La imatrix se genero con una mezcla de chat, codigo, razonamiento y tool calling (`calibration_datav3`), 105 fragmentos y contexto de 512.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo, gracias a la ventana nativa de 131.072 tokens ampliable a 262.144.
- Razonamiento con esfuerzo configurable mediante los tensores `ffn_effort_steer` y las claves `raon1.reasoning_effort.*`; el autor reporta el uso de un nivel "high" en la suite agentica de 42 tareas.
- Tool calling y function calling, segun la mezcla de calibracion imatrix empleada (chat, codigo, razonamiento, tool calling).
- Razonamiento agentico multi-paso: la suite de evaluacion del autor cubre tareas generales, dificiles, frontier y tier4a.
- Generacion de codigo, incluida en la mezcla de calibracion y en la evaluacion agentica.
- Decodificacion especulativa mediante el drafter DFlash2 incluido, con incremento de throughput en decodificacion codiciosa.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistentes conversacionales de contexto largo: con 131.072 tokens nativos y hasta 262.144 en esta publicacion, el modelo puede mantener conversaciones con historiales extensos o documentos completos sin truncar, usando cache KV cuantizada (`--cache-type-k q8_0 --cache-type-v q8_0`) para controlar el consumo de RAM.
- Agentes autonomos con tool calling: la mezcla de calibracion incluye tool calling y la suite de 42 tareas agenticas del autor cubre escenarios generales, dificiles, frontier y tier4a, lo que lo hace adecuado para pipelines de agentes que encadenan llamadas a funciones.
- Generacion de codigo en produccion: el modelo base y la receta de cuantizacion estan calibrados con codigo; el GGUF puede servirse en el fork de KRAFTON y conectarse a pipelines de CI/CD para revision o generacion de parches.
- Razonamiento con coste controlado: los tensores de steering permiten ajustar el esfuerzo de razonamiento por peticion, de modo que tareas simples no consuman tokens de pensamiento innecesarios. El autor reporta 66 minutos de wall-clock en la suite de 42 tareas frente a 166 minutos del Q4_K_M oficial, atribuido a un menor numero de tokens de razonamiento.
- Despliegue en hardware de gama alta con un solo flujo: el archivo principal ocupa 18,0 GiB y alcanza aproximadamente 58 t/s en tg128 en un GB10, lo que permite servir un asistente interactivo en una unica GPU o nodo compacto.
- Evaluacion y benchmarking de cuantizaciones: al incluir el drafter y una procedencia imatrix documentada, sirve como referencia reproducible para comparar perplejidad y rendimiento agentico frente al Q4_K_M y Q5_K_M oficiales.
- Decodificacion de baja latencia en modo codicioso: con temperatura 0 el drafter DFlash2 aporta un +23% de throughput (55,9 a 69,0 t/s), util en tareas de extraccion, clasificacion o generacion determinista.

## Benchmarks y rendimiento

Perplejidad medida en GB10, contexto 2048, wikitext-2 test, con ±0,065 de margen:

| Modelo | PPL |
|---|---|
| BF16 | 8,070 |
| Q4_K_M oficial | 8,134 |
| Q5_K_M oficial | 8,049 |
| Este APEX | 8,179 |

Suite agentica de 42 tareas (temperatura 1,0, top_p 0,95, top_k 20, razonamiento high, fork de KRAFTON):

| Modelo | General | Hard | Frontier | Tier4a | Total |
|---|---|---|---|---|---|
| Q4_K_M oficial | 25/25 | 5/5 | 9/9 | 3/3 | 42/42 |
| Este APEX | 25/25 | 5/5 | 9/9 | 3/3 | 42/42 |

Throughput en tg128, un solo flujo: APEX aproximadamente 58 t/s frente a aproximadamente 57 t/s del Q4_K_M oficial. El drafter DFlash2 aporta un +23% a temperatura 0 (55,9 a 69,0 t/s) y es practicamente neutro a temperatura 1,0. Tiempo de pared de la suite completa: aproximadamente 66 minutos para APEX frente a aproximadamente 166 minutos para el oficial.

## Requisitos de hardware

- VRAM estimada: el archivo principal pesa 18,0 GiB; con cache KV en q8_0 y contexto moderado conviene reservar al menos 20-22 GB de memoria. El drafter anade 0,38 GiB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o GB10. En GPUs consumer de 24 GB (RTX 4090, RTX 3090) el modelo no cabe completo con contexto largo; requeriria offload parcial a CPU o reducir el contexto.
- Cabe en consumer GPU: solo en configuraciones con 24 GB o mas y contexto reducido, o mediante offload parcial. No cabe en GPUs de 16 GB o menos sin cuantizacion adicional.
- Opciones de despliegue: exclusivamente el fork `krafton-ai/llama.cpp` en la rama `raon-1-mini`, porque upstream no implementa los tensores `ffn_effort_steer` ni las claves `raon1.reasoning_effort.*`. No se menciona soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: aproximadamente 58 t/s en tg128 en GB10 con un solo flujo; aproximadamente 69 t/s con drafter a temperatura 0 y contexto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (wikitext-2) | Suite 42 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Raon-1-mini APEX (este) | 28,8B totales / 4,3B activos | 131k nativo, 262k en esta publicacion | 8,179 | 42/42 | Apache 2.0 | GGUF en HF |
| Raon-1-mini Q4_K_M oficial | 28,8B totales / 4,3B activos | 131k nativo | 8,134 | 42/42 | Apache 2.0 | GGUF oficial |
| Raon-1-mini Q5_K_M oficial | 28,8B totales / 4,3B activos | 131k nativo | 8,049 | No disponible | Apache 2.0 | GGUF oficial |
| Raon-1-mini BF16 | 28,8B totales / 4,3B activos | 131k nativo | 8,070 | No disponible | Apache 2.0 | Pesos completos |

La comparativa con modelos de otros desarrolladores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor reconoce explicitamente que esta cuantizacion busca paridad, no mejora: el Q4_K_M y el Q5_K_M oficiales ya estan muy bien ajustados y APEX los iguala, con una perplejidad ligeramente peor que ambos (8,179 frente a 8,134 y 8,049).
- Requiere un fork especifico de llama.cpp; no funciona con upstream, lo que complica el mantenimiento y la integracion con tooling estandar.
- El contexto de 262.144 funciona pero el consumo de RAM y KV depende del tipo de cache; se recomienda cuantizar la cache K y V en q8_0.
- El drafter DFlash2 solo aporta ganancia en decodificacion codiciosa o casi codiciosa; a temperatura 1,0 es practicamente neutro.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion del modelo base.
- No se detallan los datos de entrenamiento del modelo base (tokens, composicion, alineamiento), lo que limita la evaluacion de riesgos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base KRAFTON/Raon-1-mini antes de desplegar en produccion.
- La evaluacion agentica la realiza el propio autor de la cuantizacion; no hay validacion independiente de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Myric/Raon-1-mini-APEX-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp requerido: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- PR de llama.cpp upstream citado: PR #32176 (commit `15fcfc735`)
