# gat45/Qwen3.8-27B-RCO300

## Resumen

Qwen3.8-27B-RCO300 es una cuantizacion GGUF experimental del checkpoint comunitario mrfakename/Qwen3.8-27B-abliterated, que a su vez deriva del modelo base Qwen/Qwen3.8-27B. El autor, identificado en Hugging Face como gat45, aplica una asignacion de precision mixta por tensor denominada RCO300, que combina distintos tipos GGML segun la familia de tensores en lugar de usar un unico esquema uniforme como Q3_K. El objetivo declarado es permitir inferencia local en una GPU de 12 GiB de VRAM manteniendo el error de cuantizacion bajo medicion explicita.

El modelo conserva la arquitectura hibrida del Qwen3.8-27B original: 64 bloques decodificadores, de los cuales 48 son bloques Gated DeltaNet y 16 son bloques de atencion completa, siguiendo un patron de 3 a 1. Cuenta con 27.320.697.856 parametros, 24 cabezas de consulta, 4 cabezas KV, dimension de cabeza 256 y una ventana de contexto que el modelo base anuncia hasta 262.144 tokens, aunque el autor advierte que esa cifra no garantiza que esta build cuantizada mantenga rendimiento o quepa en memoria a esa longitud.

La relevancia de esta publicacion es metodologica: el autor documenta un protocolo de evaluacion con corpus WikiText-2, referencia de logits Q8_0, 25.500 posiciones puntuadas y una funcion objetivo sensible a la cola (J = KLD media + 0,5 x CVaR99.9). No obstante, se trata de una build de investigacion experimental, no de un lanzamiento oficial de Qwen, y las cifras proceden del repositorio del propio proyecto, no de benchmarks independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bloques Gated DeltaNet y atencion completa (48 DeltaNet : 16 full-attention) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | hasta 262.144 tokens segun el modelo base; no garantizada en esta build cuantizada |
| Tipos de cuantizacion | GGUF con precision mixta por tensor RCO300, aproximadamente 3,071 BPW |
| Idiomas soportados | en, fr, zh (declarados en la model card) |
| Licencia | Apache-2.0 (declarada por el modelo fuente; verificar ficheros de licencia incluidos) |
| Formato de pesos | GGUF (runtime llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura registrada por el proyecto corresponde a un transformer hibrido con 64 bloques decodificadores. De ellos, 48 son bloques Gated DeltaNet (un mecanismo de estado recurrente con puerta) y 16 son bloques de atencion completa, intercalados en patron 3:1. El modelo tiene 24 cabezas de consulta, 4 cabezas KV y dimension de cabeza de 256, lo que da lugar a un esquema de atencion con comparticion de KV. El inventario GGUF incluye ademas un area MTP (multi-token prediction) separada en blk.64 con 15 tensores, y un total de 866 nombres de tensor crudos que el flujo de cuantizacion fusiona en 770 entradas (por ejemplo, attn_qkv + attn_gate y ssm_alpha + ssm_beta).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO en el modelo base. La model card no documenta el proceso de entrenamiento original de Qwen3.8-27B, solo la cadena de derivacion: Qwen3.8-27B, luego una ablacion direccional por mrfakename, y finalmente esta cuantizacion RCO300. La innovacion tecnica destacable es precisamente el esquema de cuantizacion: RCO300 asigna mas bits a familias seleccionadas de tensores FFN y reduce almacenamiento en otras, evaluandose con una metrica de cola (CVaR99.9) ademas de la KLD media. El protocolo exige partir del checkpoint BF16 y prohibe recuantizar desde un GGUF ya cuantizado, usando una importance matrix (imatrix_27b_fused.gguf) y referencia de logits Q8_0.

## Capacidades

- Generacion de texto: el modelo base es un modelo de lenguaje de 27B con decodificacion autoregresiva estandar.
- Razonamiento y matematicas: capacidades heredadas del Qwen3.8-27B base, sin validacion especifica en esta build.
- Generacion de codigo: presumiblemente soportada por el modelo base, no verificada en la model card de esta cuantizacion.
- Idiomas: ingles, frances y chino declarados explicitamente; el resto de idiomas no esta documentado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no validada para esta release; el autor advierte explicitamente de no asumir entrada de imagen ni un codificador visual funcional.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidad especial: prediccion multi-token (MTP) presente en el inventario de tensores, sin documentacion de uso en runtime.

## Casos de uso

- Inferencia local en GPU de consumo: el tamano de 10.001,90 MiB y el pico de VRAM de 11.215 MiB en la ejecucion con ngl=70 lo hacen viable en tarjetas de 12 GiB, lo que permite desplegar un modelo de 27B en hardware de gama alta de consumo.
- Experimentacion con cuantizacion: util para investigadores que quieran reproducir o comparar el esquema RCO300 frente a cuantizaciones uniformes, gracias al protocolo documentado con KLD, CVaR99.9 y acuerdo top-1.
- Prototipado de asistentes conversacionales multilingues: los idiomas declarados (en, fr, zh) permiten construir demos de chat en esos idiomas con llama.cpp en una sola GPU.
- Evaluacion de derivados abliterated: sirve como punto de partida para estudiar el efecto de la ablacion direccional combinada con cuantizacion agresiva en tareas de generacion abierta.
- Generacion de texto offline y privacidad: al ejecutarse localmente con llama.cpp, es adecuado para entornos sin conexion o con requisitos de confidencialidad de datos.
- Benchmarking de runtimes: la configuracion concreta (ngl, offload de token_embd, KV en memoria) permite medir latencia y throughput de llama.cpp con modelos hibridos DeltaNet en GPUs limitadas.
- Base para ajuste fino ligero: al ser un GGUF, no es directamente entrenable, pero el checkpoint fuente BF16 puede servir para LoRA antes de recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta metricas de fidelidad de cuantizacion medidas contra una referencia Q8_0 sobre WikiText-2, con 100 chunks, contexto 512, batch 2048, ngl=40, 25.500 posiciones puntuadas y llama.cpp b12803 con CUDA 12.4.

| Candidato | Tamano (MiB) | BPW | KLD media | CVaR99.9 | Acuerdo top-1 |
|---|---|---|---|---|---|
| R0 / U0 exact | 12.480 | 3,832 | 0,030864 | 1,265 | 92,5 % |
| A1 (K/V Q8) | 12.547 | 3,890 | 0,030799 | 1,310 | 92,6 % |
| RCO300 | 9.991–10.002 | 3,071 | 0,082541 | 2,847 | 87,59 % |
| M10.2 | 11.181 | 3,430 | 0,083819 | 3,143 | 87,4 % |
| P3 | 10.556 | 3,241 | 0,092143 | 3,217 | 86,77 % |
| U10 | 10.464 | 3,213 | 0,093133 | 3,081 | 86,88 % |
| RCO275 | 9.151 | 2,810 | 0,112762 | 3,590 | 85,26 % |
| RCO250 | 8.462 | 2,598 | 0,149018 | 4,104 | 83,26 % |
| alloc7g | 7.176 | 2,200 | 0,478255 | 8,046 | 70,5 % |

Segun el autor, RCO300 ocupa el cuarto puesto en el objetivo sensible a la cola sobre 15 candidatos, y no es la opcion de mayor fidelidad: R0/U0 y A1 presentan menor KLD media y mejor cola.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 11.215 MiB en la ejecucion reportada con ngl=70, incluyendo buffers y KV (1.611,96 MiB de overhead). Margen declarado de 663,4 MiB bajo un presupuesto de 11,6 GiB.
- Peso de los tensores en CUDA: 9.603,04 MiB; token_embd mapeado en CPU: 388,38 MiB. No se logra residencia completa en GPU de todos los pesos.
- GPU recomendadas: tarjetas con al menos 12 GiB de VRAM. Una RTX 4090 (24 GiB) o A100/H100 ofrecerian margen amplio y permitirian contextos mayores o mayor numero de capas en GPU.
- GPU de consumo: si cabe en tarjetas de 12 GiB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080), aunque con el token_embd en CPU y margen ajustado.
- Opciones de despliegue: llama.cpp (runtime usado en la campana, build b12803 con CUDA 12.4). No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-RCO300 | 27,3B | hasta 262.144 (base) | GGUF RCO300, 3,071 BPW | Apache-2.0 (declarada) | Hugging Face, 0 descargas |
| mrfakename/Qwen3.8-27B-abliterated | 27,3B | hasta 262.144 (base) | BF16 / otros | Apache-2.0 | Hugging Face (modelo fuente) |
| R0 / U0 exact (misma campana) | 27,3B | idem | 3,832 BPW | segun fuente | referencia interna del proyecto |
| A1 (K/V Q8, misma campana) | 27,3B | idem | 3,890 BPW | segun fuente | referencia interna del proyecto |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Build experimental: el propio autor la califica como research build; las cifras proceden de su repositorio y no de benchmarks independientes.
- No es un lanzamiento oficial de Qwen ni un modelo preentrenado nuevo; es un derivado cuantizado de un derivado abliterated.
- Vision no validada: no asumir entrada de imagen ni codificador visual funcional.
- Contexto largo no garantizado: los 262.144 tokens son del modelo base; esta build solo se ha probado en contextos cortos y el contexto largo puede no caber en VRAM.
- Residencia parcial en GPU: 388,38 MiB de token_embd quedan mapeados en CPU, por lo que no hay residencia completa en GPU de todos los pesos.
- Fidelidad inferior a otras opciones: RCO300 tiene mayor KLD media (0,082541) y peor cola (CVaR99.9 de 2,847) que R0/U0 y A1.
- Riesgo de alucinacion: inherente a los modelos de lenguaje del linaje Qwen; no cuantificado en esta build.
- Sesgos: no documentados; la ablacion direccional puede alterar el comportamiento del modelo de formas no caracterizadas.
- Licencia: Apache-2.0 declarada por el modelo fuente, pero el autor pide verificar la revision exacta y los ficheros de licencia incluidos en los artefactos.
- Idiomas limitados: solo en, fr y zh declarados; el rendimiento en castellano no esta documentado.
- Repositorio de referencia privado: los scripts y registros experimentales (gat45/27b) pueden no ser accesibles publicamente, lo que dificulta la reproduccion.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gat45/Qwen3.8-27B-RCO300
- Modelo fuente (abliterated): https://huggingface.co/mrfakename/Qwen3.8-27B-abliterated
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio experimental del autor (privado en el momento de redactar la model card): https://huggingface.co/gat45/27b
