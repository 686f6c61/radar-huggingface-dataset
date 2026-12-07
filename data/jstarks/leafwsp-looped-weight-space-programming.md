# jstarks/LeafWSP-Looped-Weight-Space-Programming

## Resumen

LeafWSP es un artefacto de investigacion publicado por el usuario jstarks en Hugging Face: un transformer "looped" (bloque compartido repetido iterativamente) de 4 capas y dimension de modelo `d_model = 91`, compilado de forma analitica sin entrenamiento por gradiente. No es un modelo de lenguaje generativo: es un coprocesador determinista que ejecuta ocho operaciones algoritmicas y de enrutamiento (validacion y reparacion de JSON, evaluacion de expresiones booleanas y aritmeticas, planificacion de DAG, resolucion de cadenas de estado, consultas sobre tablas clave-valor, paridad/diff y enrutamiento de herramientas) dentro de un unico bloque transformer compartido.

El modelo se inspira en el trabajo LoopedWSP de MBZUAI-Oryx sobre "Weight-Space Programming", una tecnica en la que los pesos se asignan de forma cerrada para que el forward pass implemente un algoritmo concreto, en lugar de aprenderlo por descenso de gradiente. El resultado es extremadamente compacto: 101.203 parametros densos, de los cuales solo 2.493 son distintos de cero (97,54 % de esparsidad), empaquetados en ficheros de 0,772 MB (safetensors) o 22,55 KB (numpy).

Su relevancia practica es acotada pero especifica: se ofrece como "leaf node" de latencia ultrabaja para agentes basados en API, con un servidor compatible con OpenAI y un plugin MCP, de modo que un agente pueda delegar tareas de validacion sintactica o aritmetica exacta a un proceso local en lugar de gastar tokens de un LLM grande. No sustituye a un LLM: complementa pipelines de agentes en tareas donde la exactitud es requisito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" con bloque compartido de 4 capas (L0: PTR_A, PTR_B, GLOBAL_POOL + MLP ReLU; L1: PTR_A, PTR_B, GROUP_EXTREMUM + MLP ReLU; L2 y L3: solo MLP), `d_model = 91` |
| Parametros totales | 101.203 (densos); 2.493 no nulos (97,54 % de esparsidad) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (soporta secuencias de al menos 512 tokens segun los benchmarks) |
| Tipos de cuantizacion | no disponible; se distribuye en `float64` (numpy) y `float64` (torch) |
| Idiomas soportados | no disponible (no es un modelo linguistico; opera sobre estructuras y expresiones) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 0,772 MB) y numpy `.npz` (`leaf_wsp.npz`, 22,55 KB) |

## Arquitectura y entrenamiento

El modelo es un transformer con un unico bloque compartido de 4 capas que se aplica iterativamente hasta convergencia, con `d_model = 91`. La innovacion central es el "Weight-Space Programming": los pesos se calculan de forma analitica para que el forward pass implemente directamente un algoritmo (punteros PTR_A/PTR_B, agregaciones GLOBAL_POOL y GROUP_EXTREMUM, y MLPs ReLU), sin ningun paso de entrenamiento por gradiente ("zero-training"). El bloque central contiene 2.412 pesos no nulos frente a 94.363 densos, y el total incluyendo embeddings y readout es de 2.493 no nulos de 101.203. La descomposicion por capa es L0: 998, L1: 562, L2: 344, L3: 508.

No se ha realizado RLHF, DPO ni preentrenamiento sobre corpus: el autor declara "zero gradient training" y "zero Python-side algorithmic solving". La verificacion consiste en 12 suites de test con mas de 315 casos aleatorizados que comprueban paridad exacta entre los backends `numpy`, `torch64` y `cuda_graph`, mas una auditoria "anti-cheat" que pone a cero pesos para confirmar que el computo reside realmente en el grafo. Se empaquetan tres variantes: numpy (CPU, `float64`), torch64 (GPU, eager) y cuda_graph (GPU, 21 grafos CUDA capturados).

## Capacidades

- Validacion de JSON y corchetes/strings/escapes a profundidad arbitraria, con indice exacto del primer desajuste y reparacion automatica de JSON truncado (`json_stack`).
- Evaluacion de politicas booleanas con precedencia correcta (`NOT > AND > XOR > OR`), parentesis y bindings de variables (`policy_bool`).
- Evaluacion aritmetica y de cuotas asociativa por la izquierda, con `+`, `-`, unario, `min`, `max`, parentesis y flotantes (`arith_expr`).
- Planificacion topologica de DAG en oleadas paralelas, deteccion de ciclos/interbloqueos y distancias ponderadas de camino minimo (`dag_schedule`).
- Resolucion de cadenas de variables/asignaciones/`$ref` fuera de orden, con deteccion de ciclos y variables no definidas (`state_chain`).
- Agregacion filtrada exacta sobre tablas clave-valor: `count`, `sum`, `max`, `argmax`, `min`, `argmin` con predicados `key`, `lo`, `hi` (`kv_query`).
- Paridad XOR de bitstreams y diff exacto de secuencias (`diff_count`, `first_diff_index`) (`parity_diff`).
- Enrutamiento hoja-vs-API con vetos duros y seleccion dinamica de funciones OpenAI `tools=[...]` (`route_gate`).
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions`, modelo `leaf-wsp-v1`).
- Plugin MCP para flujos Antigravity.
- No soporta generacion de texto libre, vision, audio ni razonamiento abierto.

## Casos de uso

- Validacion y reparacion de JSON en pipelines de agentes: antes de enviar la salida de un LLM a un servicio downstream, `json_stack` verifica la estructura y repara truncamientos con indice exacto del error, sin consumir tokens de un modelo grande.
- Evaluacion de feature flags y politicas de acceso: `policy_bool` permite evaluar expresiones booleanas con precedencia estricta y bindings, util para gates de despliegue o control de acceso determinista.
- Calculo de cuotas y facturacion: `arith_expr` resuelve expresiones aritmeticas con `min`/`max` y flotantes de forma exacta, apropiado para validar limites de consumo o tarificacion.
- Orquestacion de workflows: `dag_schedule` calcula oleadas topologicas paralelas y detecta ciclos, util para planificar jobs en un orquestador o validar dependencias antes de lanzar un pipeline.
- Enrutamiento de herramientas en agentes: `route_gate` decide si una peticion se resuelve localmente o se escala a una API externa, y selecciona la funcion `tools` adecuada, reduciendo llamadas costosas.
- Agregacion sobre tablas de metadatos: `kv_query` realiza `count`/`sum`/`argmax` filtrados por clave y rango, util para resumenes deterministas sobre catalogos o logs estructurados.
- Verificacion de integridad de datos: `parity_diff` detecta el primer indice de divergencia entre dos secuencias o calcula paridad XOR de bitstreams, aplicable a comparacion de versiones o checksums.
- Coprocesador MCP local: integrado como plugin en flujos Antigravity, delega estas operaciones al proceso local con 0 MB de VRAM en backend numpy.

## Benchmarks y rendimiento

Datos medidos por el autor en CPU (`numpy`) y RTX 4070 Ti (`torch64` y `cuda_graph`):

| Regimen | Tarea | CPU (numpy) | VRAM (torch64) | VRAM (cuda_graph) | Mejor speedup |
|---|---|---:|---:|---:|---:|
| Single corto (B=1) | `route_gate (prompt)` | 0,200 ms | 1,596 ms | 0,800 ms | CPU 4,0x vs CG |
| Single corto (B=1) | `dag_schedule (8 nodos)` | 2,020 ms | 11,064 ms | 4,035 ms | CPU 2,0x vs CG |
| Single corto (B=1) | `arith_expr (9 tokens)` | 3,409 ms | 21,753 ms | 7,780 ms | CPU 2,3x vs CG |
| Secuencia larga (N=512) | `kv_query (512 filas)` | 13.829,7 ms | 971,9 ms | 1.911,8 ms | GPU 14,2x |
| Secuencia larga (N~512) | `json_stack (~512 chars)` | 15.595,2 ms | 1.157,1 ms | 1.071,4 ms | GPU 14,6x |
| Secuencia larga (N=64) | `dag_schedule (64 nodos)` | 118,9 ms | 86,4 ms | 42,6 ms | GPU 2,8x |
| Batch (B=256) | `route_gate` | 5.016 rps | 48.066 rps | 37.948 rps | GPU 9,6x |
| Batch (B=256) | `dag_schedule` | 499 rps | 7.490 rps | 7.898 rps | GPU 15,8x |
| Batch (B=256) | `arith_expr` | 294 rps | 5.208 rps | 4.598 rps | GPU 17,7x |
| Batch (B=256) | `json_stack` | 50,5 rps | 844,1 rps | 476,9 rps | GPU 16,7x |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) porque el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM: 0 MB en backend numpy (CPU); 0,772 MB de pesos y 214 MB de asignacion en `torch64`; 214,205 MB en `cuda_graph` (21 grafos capturados).
- GPU: cualquier NVIDIA con soporte CUDA; el autor reporta mediciones en RTX 4070 Ti. No se especifican requisitos minimos de compute capability.
- Cabe en cualquier GPU consumer y en CPU sin aceleracion; el backend numpy no requiere GPU.
- Despliegue: servidor propio compatible con OpenAI (`python -m leaf_wsp.server --backend numpy|torch64|cuda_graph`), plugin MCP (`leaf_mcp.py`), y ejecucion directa via `tests/test_leaf_wsp.py`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 0,200 ms (route_gate en CPU, B=1) y 48.066 rps (route_gate, torch64, B=256); hasta 15.595 ms para json_stack de ~512 caracteres en CPU. Para secuencias largas el backend GPU es entre 14 y 15 veces mas rapido que CPU; para llamadas cortas el backend numpy es entre 2 y 4 veces mas rapido que cuda_graph.

## Comparativa con modelos similares

No hay modelos comparables directos en el ecosistema abierto: LeafWSP no es un LLM sino un coprocesador algoritmico determinista. Como referencia de categoria, se compara con alternativas funcionales:

| Criterio | LeafWSP | Validador JSON en Python (`json.loads`) | LLM pequeno (p. ej. 1-3B) |
|---|---|---|---|
| Parametros | 101.203 (2.493 no nulos) | 0 | miles de millones |
| Contexto | no disponible (>=512 tokens) | ilimitado (memoria) | 4K-128K |
| Exactitud | 100 % declarada en sus 8 operaciones | 100 % en JSON | probabilistica |
| Latencia B=1 | 0,2-3,4 ms (CPU) | microsegundos | decenas-cientos de ms |
| VRAM | 0-214 MB | 0 | GB |
| Licencia | MIT | PSF / MIT | variable |
| Disponibilidad | Hugging Face (repo jstarks) | estandar | amplia |

Frente a un LLM pequeno, LeafWSP gana en determinismo y coste, pero pierde en generalidad: solo cubre ocho operaciones fijas y no genera texto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no responde preguntas abiertas y no tiene capacidades de vision, audio ni razonamiento general.
- Cobertura funcional cerrada: solo las 8 operaciones documentadas; cualquier tarea fuera de ese conjunto requiere otro componente.
- Cero descargas y cero likes en el momento de la ficha, con fecha de creacion 2026-12-07: ecosistema de validacion externa inexistente.
- Los benchmarks son autoinformados por el autor en una unica GPU (RTX 4070 Ti); no hay replicacion independiente.
- El backend `cuda_graph` reserva 214 MB fijos para 21 grafos, lo que puede ser desproporcionado para usos esporadicos.
- La paridad exacta se declara sobre `float64`; no se documenta comportamiento en `float32` ni en cuantizacion, por lo que no hay garantia de exactitud fuera de la configuracion publicada.
- No se especifican sesgos linguisticos ni de otro tipo porque el modelo no procesa lenguaje natural; el riesgo de alucinacion es nulo por diseno en sus operaciones, pero un uso fuera de dominio puede producir salidas sin sentido.
- Licencia MIT permite uso comercial, pero la ausencia de mantenimiento, tests externos y comunidad es un riesgo de produccion.
- No hay informacion sobre longitud maxima de contexto garantizada, idiomas ni limites de entrada documentados.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/LeafWSP-Looped-Weight-Space-Programming
- Referencia LoopedWSP (MBZUAI-Oryx): https://mbzuai-oryx.github.io/LoopedWSP/
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales del autor.
