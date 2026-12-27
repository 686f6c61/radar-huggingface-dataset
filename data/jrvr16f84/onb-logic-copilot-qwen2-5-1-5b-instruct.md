# jrvr16f84/onb-logic-copilot-qwen2.5-1.5b-instruct

## Resumen

ONB Logic Copilot es un "cartucho" neuro-simbolico distribuido a traves de la libreria open-neural-bus (ONB), construido sobre el modelo congelado Qwen/Qwen2.5-1.5B-Instruct. Lo desarrolla el usuario jrvr16f84 y su objetivo es resolver problemas de logica tipo ZebraLogic/Einstein (cuadriculas de logica con pistas) combinando decodificacion restringida a JSON por pista, un adaptador LoRA no fusionado y un solver determinista Z3 sobre aritmetica lineal entera (QF_LIA).

El paquete no es un modelo de pesos completos: es un bundle firmado con Ed25519 (ABI v1) que contiene el perfil del host, un sensor de intencion de tres estados (IDLE/UNCERTAIN/FIRE), el adaptador PEFT, el esquema canonico del AST de verificacion y la base SQLite de politicas. En la certificacion v7.1 sobre el conjunto completo allenai/ZebraLogicBench grid_mode (1.000 problemas) reporta 886/1000 resueltos (88,6 %) y un 98,28 % de pistas traducidas de forma exacta.

Es relevante porque muestra un patron reproducible para acoplar un modelo pequeno de 1.5B a un verificador simbolico determinista y a un decoder gramatical, obteniendo resultados muy superiores a los de la generacion directa (0/100 en la linea base Direct y 0/25 en CoT segun el propio autor), con un consumo de recursos muy bajo y sin modificar el host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (host Qwen2.5-1.5B-Instruct) con adaptador LoRA PEFT no fusionado |
| Parametros totales | 1.500 millones en el host; parametros del adaptador LoRA: no disponible (rango 16, alfa 32,0, capas 17..27, proyecciones q/v) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del host Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el bundle incluye host_profile.pt sin fusionar; no se declaran formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PEFT (adapters/logic_lora), mas artefactos propietarios ONB (.pt, .yaml, .json, .db) |

## Arquitectura y entrenamiento

El sistema se organiza como un plano de control con prioridad `SECURITY_OVERRIDE > PHASE_SCHEDULE (logic_copilot) > IDLE_PASSTHROUGH`. En estado IDLE o UNCERTAIN el backend permanece inactivo y los logits se devuelven intactos, con una deriva medida de 0,0 (`max_loss_diff=0.0`, `max_logits_abs_diff=0.0`, 0/500 falsos positivos). Un sensor de intencion de tres estados (IDLE/UNCERTAIN/FIRE) basado en `hidden_L16` y en el ultimo token de usuario decide si se activa la fase FIRE. El autor advierte de que dicho sensor esta marcado como `offline_surrogate=true` y `qwen_model_backed=false`.

En FIRE, cada pista se traduce a JSON restringido mediante XGrammar con un esquema dinamico de enumeracion de entidades por pista; Python adjunta el `cid` de forma determinista, lo que da una cobertura del 100 % de las pistas. Durante la decodificacion se aplica un LoRA Layer-L no fusionado (capas 17 a 27, proyecciones q/v), reutilizando la KV de prefill del host congelado. Despues, Z3 resuelve el CSP de dominio finito en QF_LIA bajo una envolvente de politicas SQLite de solo lectura (maximo 2 reparaciones, timeout del solver de 500 ms). El entrenamiento del adaptador y la composicion del dataset no se detallan; si se explicita que el repositorio excluye datos de entrenamiento, la clave privada de firma y caches.

## Capacidades

- Traduccion de pistas de logica en lenguaje natural a un AST JSON canonico, con esquema de verificacion definido por el bundle.
- Resolucion determinista de restricciones de dominio finito mediante Z3 (QF_LIA).
- Reparacion acotada por pista (hasta 2 saltos) sin regresiones sobre problemas ya resueltos.
- Decodificacion restringida por gramatica (XGrammar) y descriptor de herramienta `logic_solver`.
- Bloqueo previo de prompt injection y prompts inseguros mediante override de seguridad.
- Preservacion exacta del comportamiento del host cuando el copiloto esta inactivo (passthrough sin deriva de logits).
- Aplicacion opcional de un LoRA por capas unicamente en decodificacion, con un maximo de un adaptador activo concurrente.
- Soporte de operadores logicos: `adjacent`, `anywhere_left_of`, `anywhere_right_of`, `at_house_1_based`, `distance_eq`, `immediately_left_of`, `not_at_house_1_based` y `same_entity`.
- No se declaran capacidades de vision, audio ni generacion multilingue fuera de las que herede el host.

## Casos de uso

- Resolucion de cuadriculas de logica en produccion: el pipeline traduce cada pista a JSON restringido y resuelve el CSP con Z3, con un 88,6 % de acierto sobre 1.000 problemas completos, lo que lo hace adecuado para tareas de validacion de acertijos en lote.
- Generacion asistida de audiencias y horarios: las restricciones del dominio (adjacencia, distancia, posicion fija) se expresan como pistas ZebraLogic y se comprueban contra el solver antes de publicar el resultado.
- Enrutado de datos con requisitos normativos: un campo de "planificacion de turnos" o de "asignacion de aulas" se modela como CSP de dominio finito y la salida de Z3 se usa como fuente verificada, no como texto libre.
- Tests de consistencia de reglas de negocio: integrado en CI, el paquete puede comprobar que un conjunto de reglas es satisfacible o detectar configuraciones UNSAT con un timeout de 500 ms.
- Filtro previo de prompts en un asistente generalista: el sensor de intencion activa el copiloto solo cuando detecta pistas logicas; en caso contrario el host responde con su comportamiento original sin deriva de logits, lo que permite compartir la instancia.
- Evaluacion neuro-simbolica en investigacion: reproduccion del benchmark allenai/ZebraLogicBench grid_mode con reportes automaticos (eval/report.json y eval/sensor_report.json), util como referencia para comparar pipelines de prompting y tooling.
- Auditoria de seguridad de prompts: el override SECURITY_OVERRIDE corta prompt injection y pistas maliciosas antes de la traduccion o de invocar Z3, lo que permite auditar qué entradas se desviaron.

## Benchmarks y rendimiento

Resultados reportados por el autor en la certificacion v7.1 sobre allenai/ZebraLogicBench grid_mode:

| Metrica | Grid mode completo (1.000) | Subconjunto congelado (100) | Restantes (900) |
|---|---:|---:|---:|
| Problemas resueltos | 886 (88,6 %) | 92 (92,0 %) | 794 (88,2 %) |
| Pistas exactas | 10.209/10.388 (98,28 %) | 1.022/1.037 | 9.187/9.351 |

Taxonomia de fallos en el conjunto completo: 886 correctos, 54 sub-restringidos (`under_constrained`), 50 `unsat` y 10 solucion incorrecta (`wrong_solution`).

| Bucket de complejidad ((N!)^M) | N | Resueltos | Pistas exactas |
|---|---:|---:|---:|
| Pequeno | 320 | 311/320 (97,2 %) | 1.265/1.282 (98,67 %) |
| Mediano | 280 | 265/280 (94,6 %) | 2.424/2.443 (99,22 %) |
| Grande | 200 | 172/200 (86,0 %) | 2.578/2.619 (98,43 %) |
| X-Large | 200 | 138/200 (69,0 %) | 3.942/4.044 (97,48 %) |

| Operador | Total | Exactas finales |
|---|---:|---:|
| `adjacent` | 499 | 499/499 (100,00 %) |
| `anywhere_left_of` | 810 | 807/810 (99,63 %) |
| `anywhere_right_of` | 765 | 763/765 (99,74 %) |
| `at_house_1_based` | 1.217 | 1.217/1.217 (100,00 %) |
| `distance_eq` | 521 | 513/521 (98,46 %) |
| `immediately_left_of` | 1.043 | 1.033/1.043 (99,04 %) |
| `not_at_house_1_based` | 1.284 | 1.272/1.284 (99,07 %) |
| `same_entity` | 4.249 | 4.105/4.249 (96,61 %) |

Linea base del propio autor: 1.5B Direct 0/100 y CoT 0/25 en el split congelado. El autor indica que las comparativas publicadas del leaderboard de ZebraLogic corresponden a contextos con distinto tooling y prompting y no son directamente comparables.

## Requisitos de hardware

- VRAM estimada: el host de 1.500 millones de parametros en fp16 ocupa aproximadamente 3 GB de pesos; en bf16/fp16 cabe holgadamente en GPU de 8 GB, y en cuantizacion de 4 bits (si se aplica, no documentada en el bundle) cabria en torno a 1,5 GB. El adaptador LoRA (rango 16, capas 17..27) anade un sobrecoste pequeno (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el host en bf16; recomendables RTX 3090/4090 (24 GB) para ejecutar lotes y el solver en paralelo. No se requieren A100 ni H100.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 3080/4070 o superiores; tambien en CPU mediante llama.cpp/Ollama si se exporta el host a GGUF, aunque el adaptador LoRA y los artefactos .pt son especificos del runtime ONB.
- Opciones de despliegue: el bundle esta disenado para el runtime open-neural-bus (snapshot_download mas el ejemplo examples/logic_copilot/zebralogic100_eval). vLLM, TGI, llama.cpp u Ollama no estan soportados por el bundle (requieren conversion y no pueden aplicar los gate/sensor/LoRA del cartucho); para el host puro si son viables.
- Latencia y throughput reportados: media por caso 1.968,8 ms (p95 4.582,0 ms), backend medio 1.837,6 ms, reparacion media 251,5 ms. Batching inicial: 1.000 llamadas agrupadas y 10.388 pistas (media 10,39, maximo 29); reparacion: 261 llamadas y 537 filas de prompt.
- Suite de verificacion local: 691 tests pasados y 2 omitidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONB Logic Copilot (Qwen2.5-1.5B-Instruct) | 1.500 M + LoRA rango 16 | no disponible | 88,6 % en ZebraLogic grid mode (1.000), 98,28 % pistas exactas | Apache-2.0 | HF + github.com/jrvrc/open-neural-bus |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | no disponible | 0/100 directo y 0/25 CoT en la evaluacion del autor sobre el split congelado | Apache-2.0 | HF |
| ZebraLogic leaderboard (soluciones tooling-different) | no disponible | no disponible | no comparable segun el autor | no disponible | no disponible |

Nota: el propio autor senala que las comparaciones con el leaderboard publico no son equivalentes por diferencias de prompting y tooling.

## Limitaciones y advertencias

- Sesgo y alucinacion: el modelo es un orquestador que delega en Z3; las pistas mal traducidas pueden derivar en `under_constrained` (54 casos) o `wrong_solution` (10 casos). Aunque las pistas se validan por gramatica y arbol, no se elimina la posibilidad de una interpretacion distinta de la original.
- La deriva del solucionador aumenta en problemas grandes: cae del 97,2 % en bucket pequeno al 69,0 % en X-Large.
- El sensor de intencion es un sustituto offline (`offline_surrogate=true`, `qwen_model_backed=false`): no esta respaldado por el propio Qwen y su comportamiento fuera del conjunto de evaluacion no esta garantizado.
- El paquete no incluye datos de entrenamiento ni la clave de firma; el adaptador no se puede reproducir a partir del repo publico.
- Idiomas no declarados: no se documenta soporte multilingue, por lo que el comportamiento en castellano o en pistas no inglesas no esta verificado.
- Uso comercial: el bundle es Apache-2.0, pero el runtime open-neural-bus y la firma Ed25519 son especificos del proyecto; el despliegue fuera de ese runtime no mantiene las garantias (passthrough sin deriva, gate de seguridad, LoRA no fusionado).
- Restricciones de politica en produccion: solo una instancia activa concurrente (`max_concurrent_active=1`), maximo 2 reparaciones y 500 ms de solver; problemas que excedan esos limites pueden quedar sin resolver o responder UNSAT.
- La verificacion reportada se realizo en un entorno concreto (pytest/ABI/solver/sensor: 691 pasados, 2 omitidos); no hay evidencia independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrvr16f84/onb-logic-copilot-qwen2.5-1.5b-instruct
- Repositorio del proyecto: https://github.com/jrvrc/open-neural-bus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Benchmark citado: allenai/ZebraLogicBench (grid_mode); referencia adicional al leaderboard de ZebraLogic en la documentacion del proyecto.
