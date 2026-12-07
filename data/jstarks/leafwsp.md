# jstarks/LeafWSP

## Resumen

LeafWSP es un modelo transformer "looped" de peso programado (Looped Weight-Space Programmed) desarrollado por el usuario jstarks, inspirado en la propuesta LoopedWSP de MBZUAI-Oryx. No es un modelo de lenguaje generativo al uso: es un coprocesador algorítmico determinista de tamano extremadamente reducido (105.229 parametros densos, de los cuales solo 2.607 son no nulos, un 97,52% de esparsidad) que implementa ocho operaciones exactas de razonamiento algorítmico y enrutamiento dentro de un unico bloque transformer compartido de 4 capas con `d_model = 91`, iterado hasta convergencia sin ningun entrenamiento por gradiente.

El modelo se distribuye en tres variantes de ejecucion: una version NumPy en CPU (fichero `leaf_wsp.npz` de 22,79 KB, 0 MB de VRAM), una version PyTorch en `float64` para GPU (0,805 MB de pesos, 214 MB de allocacion) y una version con CUDA Graphs (21 grafos capturados, 214,205 MB). Las tres variantes producen paridad exacta segun las suites de test del autor (12/12 suites con mas de 315 casos aleatorizados y 10/10 suites con mas de 900 casos adversariales, incluida una auditoria anti-trampa de puesta a cero de pesos).

Su relevancia actual radica en que ofrece una alternativa de coste casi nulo (0,200 ms por llamada corta en CPU) para tareas que los LLM generativos resuelven de forma probabilistica y con riesgo de alucinacion: validacion y reparacion de JSON, evaluacion de politicas booleanas con precedencia, aritmetica de cuotas, planificacion topologica de DAGs, resolucion de cadenas de estado, agregacion filtrada sobre tablas, paridad XOR y enrutamiento de herramientas. Se expone mediante un servidor local compatible con la API de OpenAI y como plugin MCP para flujos de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped con programacion en espacio de pesos (LoopedWSP); bloque compartido de 4 capas, `d_model = 91` |
| Parametros totales | 105.229 (densos); 2.607 no nulos (97,52% esparsidad) |
| Parametros activos | No aplica (no es MoE); el bloque compartido se reutiliza iterativamente |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos en `float64` (NumPy y PyTorch) |
| Idiomas soportados | No disponible (el modelo opera sobre estructuras y operadores, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (variantes torch64 y cuda_graph) y `.npz` (variante NumPy) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bloque compartido de cuatro capas que se itera hasta convergencia. La capa L0 contiene atencion con punteros `PTR_A` y `PTR_B`, una operacion `GLOBAL_POOL` y un MLP con ReLU; la capa L1 contiene `PTR_A`, `PTR_B`, una operacion `GROUP_EXTREMUM` y un MLP con ReLU; las capas L2 y L3 son solo MLP. El flujo residual tiene `d_model = 91`. El reparto de pesos no nulos por capa es: L0 con 1.002, L1 con 562, L2 con 344 y L3 con 618, sumando 2.526 en el bloque central y 2.607 contando embeddings y readout.

No hay entrenamiento por gradiente: los pesos se compilan analiticamente para implementar las ocho operaciones de forma exacta (de ahi la etiqueta "zero-training" y "weight-space programming"). El autor verifica la correccion con dos suites de test (12/12 y 10/10) que cubren mas de 1.200 casos entre aleatorizados y adversariales, con paridad exacta entre los tres backends y una auditoria que comprueba que poner a cero los pesos rompe el comportamiento esperado. La innovacion principal es el empaquetado de ocho algoritmos dispares en un unico bloque reutilizado, con backend opcional de CUDA Graphs para reducir el overhead de lanzamiento en secuencias largas.

## Capacidades

- Validacion de JSON de profundidad arbitraria (corchetes, cadenas, escapes), identificacion exacta del indice de desajuste y reparacion automatica de JSON truncado (`json_stack`).
- Evaluacion de politicas booleanas con precedencia correcta (`NOT > AND > XOR > OR`), parentesis y enlaces de variables (`policy_bool`).
- Evaluacion aritmetica y de cuotas asociativa por la izquierda (`+`, `-`, unario `-`, `min`, `max`, parentesis, flotantes) (`arith_expr`).
- Planificacion topologica de DAG en olas paralelas, deteccion de ciclos y bloqueos, y distancias de camino mas corto ponderadas (`dag_schedule`).
- Resolucion de cadenas de asignaciones y referencias `$ref` fuera de orden, con deteccion de ciclos y variables indefinidas (`state_chain`).
- Agregacion exacta sobre tablas filtradas (`count`, `sum`, `max`, `argmax`, `min`, `argmin`) con predicados `key`, `lo`, `hi` (`kv_query`).
- Paridad XOR sobre flujos de bits y diff exacto de secuencias (`diff_count`, `first_diff_index`) (`parity_diff`).
- Enrutamiento hoja-vs-API con puertas de veto duras y seleccion dinamica de funciones OpenAI `tools=[...]` (`route_gate`).
- Exposicion como servidor local compatible con la API de OpenAI y como plugin MCP para flujos de agentes.
- No soporta generacion de lenguaje natural, vision, audio ni razonamiento abierto; su ambito es estrictamente algoritmico y determinista.

## Casos de uso

- Reparacion de JSON en pipelines de agentes: cuando un LLM genera una respuesta truncada o mal formada, `json_stack` detecta el indice exacto del error y repara la estructura en menos de 1,2 s incluso con cadenas de unos 512 caracteres en GPU, evitando reintentos costosos contra el modelo grande.
- Validacion de politicas de acceso y feature flags: `policy_bool` evalua expresiones booleanas con precedencia correcta y variables enlazadas de forma determinista, adecuado para puertas de autorizacion donde una alucinacion del LLM seria inaceptable.
- Calculo de cuotas y facturacion: `arith_expr` resuelve expresiones aritmeticas con `min`, `max` y flotantes de forma exacta, util para validar importes calculados por un agente antes de ejecutar una accion financiera.
- Orquestacion de workflows con dependencias: `dag_schedule` calcula olas de ejecucion paralela, detecta ciclos y bloqueos y estima distancias ponderadas, lo que permite planificar pipelines de tareas sin depender de un planificador probabilistico.
- Resolucion de configuraciones con referencias cruzadas: `state_chain` resuelve asignaciones y `$ref` fuera de orden y detecta ciclos o variables indefinidas, apropiado para validar ficheros de configuracion generados por un LLM antes de aplicarlos.
- Analisis de tablas y logs: `kv_query` ejecuta agregaciones filtradas exactas sobre filas (hasta 512 filas en 971,9 ms en GPU `torch64`), util para responder consultas de negocio sin recurrir a un motor SQL.
- Enrutamiento de herramientas en agentes: `route_gate` decide si una peticion se resuelve en la hoja local o se escala a una API externa, con puertas de veto duras y seleccion dinamica del esquema `tools` de OpenAI, reduciendo llamadas a modelos grandes.
- Verificacion de integridad y diff: `parity_diff` calcula paridad XOR y el primer indice de diferencia entre secuencias, aplicable a comprobaciones de integridad y comparacion de respuestas.

## Benchmarks y rendimiento

Resultados medidos por el autor en CPU (NumPy) frente a GPU RTX 4070 Ti en `torch64` y `cuda_graph`:

| Regimen | Tarea | CPU (NumPy) | VRAM (torch64) | VRAM (cuda_graph) | Mejor mejora |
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

No hay benchmarks comparativos con modelos de lenguaje publicados en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 0 MB en la variante NumPy (CPU); 0,805 MB de pesos y 214 MB de allocacion en `torch64`; 214,205 MB con 21 grafos capturados en `cuda_graph`.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA y `float64`; el autor mide sobre RTX 4070 Ti.
- Cabe en cualquier GPU consumer NVIDIA; tambien funciona integramente en CPU con NumPy sin GPU.
- Opciones de despliegue: servidor local propio compatible con la API de OpenAI (`python -m leaf_wsp.server --backend numpy|torch64|cuda_graph`), plugin MCP (`antigravity_plugin/` con `mcp_config.json` y variable `LEAF_BACKEND`), ejecucion directa de los tests. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,200 ms por llamada corta en CPU; hasta 48.066 rps en `route_gate` con batch de 256 en GPU `torch64`; 14,6x de mejora en GPU frente a CPU para secuencias de unos 512 elementos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeafWSP (jstarks) | 105.229 (2.607 no nulos) | No disponible | LoopedWSP determinista, 8 operaciones exactas | MIT | Hugging Face |
| LoopedWSP (MBZUAI-Oryx) | No disponible | No disponible | Looped weight-space programming, referencia inspiradora | No disponible | No disponible |
| LLM generativo de proposito general | Miles de millones | Decenas de miles de tokens | Generacion probabilistica | Variable | Amplia |

No se dispone de datos de rendimiento de LoopedWSP de MBZUAI-Oryx en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa directa. Frente a un LLM generativo, LeafWSP no compite en generacion de lenguaje: compite en exactitud determinista y coste por operacion en tareas acotadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona en lenguaje natural y no soporta vision, audio ni dialogo abierto.
- Ambito funcional cerrado a las ocho operaciones implementadas; cualquier tarea fuera de ese conjunto requiere otro modelo.
- La longitud de contexto no esta documentada; los benchmarks sugieren entradas de hasta unos 512 elementos por llamada.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez fuera de las suites del autor.
- El riesgo de alucinacion es practicamente nulo en las operaciones cubiertas por la paridad exacta, pero el enrutamiento (`route_gate`) puede equivocarse si las puertas de veto no estan bien configuradas.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantias y con un unico autor; conviene auditar los tests antes de usarlo en produccion.
- El rendimiento en CPU se degrada drasticamente con secuencias largas (hasta 15,6 s para `json_stack` de ~512 caracteres), por lo que en produccion con entradas largas es necesario el backend GPU.
- Las cifras de benchmarks proceden del propio autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/LeafWSP
- Referencia LoopedWSP (MBZUAI-Oryx): https://mbzuai-oryx.github.io/LoopedWSP/
- Repositorio de tests incluido en el repo: `tests/test_leaf_wsp.py` y `tests/test_extensive.py`
- Plugin MCP incluido en el repo: `antigravity_plugin/`
- Servidor compatible OpenAI incluido en el repo: `python -m leaf_wsp.server`
