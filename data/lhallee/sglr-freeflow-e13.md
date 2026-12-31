# lhallee/sglr-freeflow-e13

## Resumen

SGLR-FreeFlow Flagship E=13 (`step_9000`) es un checkpoint de investigacion publicado por el usuario lhallee en Hugging Face. Se trata de un razonador latente de profundidad variable y condicionado por estado que enruta un unico estado latente compartido a traves de un pool heterogeneo de 13 expertos sobre un lienzo unificado de 30 x 30 (vocabulario de 28 tokens). El modelo no genera texto libre: resuelve puzles estructurados (Sudoku-Extreme, laberintos, Buscaminas y Hazard-Maze) mediante programas de expertos y profundidades especificos por instancia.

El checkpoint tiene 46,1 M de parametros (392,4 MiB) e incluye un router por fuente que inspecciona el estado latente en cada salto para seleccionar el siguiente experto, junto con un terminador compartido que emite un riesgo de parada calibrado (`halt_threshold=0.98`, modo `survival`). Su relevancia actual es metodologica: documenta especializacion emergente de expertos sin enrutado por ID de tarea y ofrece intervenciones causales cerradas (ablacion de expertos, permutacion de orden, transferencia de profundidad) que cuantifican el papel del enrutado.

La licencia es MIT y el repo pesa 0,4 GB. El checkpoint esta orientado a experimentacion en PyTorch, no a despliegue en produccion: la propia model card reconoce que el terminador congelado provoca truncamiento de trayectorias tras el paso 9.000 y que el modelo queda por detras de la linea base E=6 en varias tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Razona­dor latente de profundidad variable con pool heterogeneo de 13 expertos (MoE de enrutado dinamico condicionado por estado) |
| Parametros totales | 46.103.426 (46,1 M) |
| Parametros activos | No disponible (se activa un experto por salto mediante router) |
| Longitud de contexto | Secuencia de 900 tokens (lienzo 30 x 30), `puzzle_emb_len=16`, `vocab_size=28` |
| Tipos de cuantizacion | No disponible (checkpoint en punto flotante PyTorch; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Ingles (etiqueta `en`; el modelo opera sobre tokens de puzle, no texto natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`flagship_e13.pt`, dict de inferencia con claves `config`, `model`, `ema_shadow`, `router_target`, `step`) |

## Arquitectura y entrenamiento

El modelo usa un estado latente compartido de anchura `d=512` sobre un lienzo unificado de 30 x 30 (`seq_len=900`). El pool de 13 expertos suma 35,53 M de parametros y se compone de seis familias especializadas con dos variantes compactas cada una (22,95 M en total): `mlp_t` (inter 512 y 768), `attention` (4 y 8 cabezas), `conv2d` (kernel 3 y 5), `dilated_conv2d` (dilataciones `[1,2,4]` y `[1,3,6]`), `axial_mlp_box` (32/16/32 y 96/48/96) y `axial_attn` (4x32 y 8x32). A estas se suma un featurizador de alta dimension `channel_mlp` con `hidden_inter=8192` y `gated_bridge_v2` (12,59 M). El router por fuente tiene `router_width=256` y `router_depth=2` (9,08 M), y el terminador compartido, `halt_width=512`, `halt_depth=2` y `halt_source_dim=64` (1,45 M).

El entrenamiento llega al paso 9.000 con un terminator en modo `survival` y un umbral de parada de 0,98 calibrado sobre `mixed_4task_validation` disjunta. Durante la fase F se congelo el terminador junto al router con `sample_halts=False`, a partir del paso 7.200. La model card documenta un fenomeno de especializacion emergente sin enrutado duro por ID de tarea: Maze converge a `AxialAtt-10` y `DilConv-6/7`, Minesweeper a `Att-3`, `DilConv-6` y `AxialBox-8/9`, Hazard-Maze combina ambos subconjuntos, y Sudoku emplea una mezcla amplia de 12 expertos con uso ligero de `channel_mlp` (0,5 % de traza tras el annealing de `beta_u` de 0,05 a 0,0).

## Capacidades

- Resolucion de puzles estructurados sobre representacion de rejilla 30 x 30: Sudoku-Extreme, variantes de laberinto, Buscaminas y Hazard-Maze.
- Razonamiento latente multi-salto con profundidad adaptativa por instancia (media de 20,9 a 119,1 saltos segun tarea).
- Enrutado dinamico por estado: el router selecciona el siguiente experto en cada salto y el terminador emite una probabilidad de parada.
- Programas de experto especificos por instancia, sin necesidad de identificador de tarea.
- Capacidad de traza interpretable: el espacio companion expone el recorrido de expertos y saltos.
- No soporta generacion de texto libre, tool calling, function calling, agentes conversacionales ni capacidades multilingues; el vocabulario se limita a 28 tokens de puzle.
- Sin capacidades de vision, audio ni modo de razonamiento explicito tipo cadenas de pensamiento textuales.

## Casos de uso

- Investigacion en razonamiento latente: sirve como banco de pruebas para estudiar enrutado dinamico y profundidad adaptativa, con intervenciones causales publicadas (ablacion, permutacion de orden, transferencia de profundidad) que permiten aislar el efecto de cada componente.
- Analisis de especializacion emergente de expertos: el checkpoint permite reproducir la emergencia de subconjuntos de expertos por tarea y salto, util para evaluar tecnicas de regularizacion de enrutado (annealing de `beta_u`, enrutado sin ID de tarea).
- Benchmark de puzles como proxy de razonamiento: su evaluacion sellada propia sirve para comparar tecnicas de modelos de estado latente frente a la linea base E=6 en rango `h=128`.
- Calibracion de terminadores de parada adaptativa: el sesgo de calibracion documentado (wECE 0,243 a `h=128` y 0,091 a `h=672`) lo convierte en un caso de prueba para metodos de calibracion de riesgo de parada.
- Exploracion interactiva de trazas: mediante el Space `lhallee/sglr-freeflow-trace-lab` se puede inspeccionar el programa de expertos elegido para cada puzle, util para docencia o diagnostico de modelos de enrutado.
- Prototipado de razonadores de dominio estricto de bajo coste: con 46,1 M de parametros se puede ejecutar en un portatil para experimentos de investigacion sobre representaciones latentes en puzles, aunque no para cargas de produccion.

## Benchmarks y rendimiento

Evaluacion sellada oficial: 425.786 puzles, `h=128`, `tau=0.98` en modo `survival`.

| Tarea / Split | Puzles | Exact Acc | Cell Acc | Saltos medios | p50 / p90 saltos |
|---|---:|---:|---:|---:|---|
| Sudoku-Extreme | 422.786 | 2,20 % | 68,84 % | 119,1 | 123 / 128 |
| Maze-Hard | 1.000 | 41,60 % | 98,36 % | 20,9 | 19 / 30 |
| Minesweeper | 1.000 | 83,10 % | 99,95 % | 21,9 | 22 / 25 |
| Hazard-Maze | 1.000 | 37,60 % | 97,25 % | 36,0 | 29 / 64 |
| Stratified Maze Val | 1.000 | 22,80 % | 96,17 % | 47,8 | 27 / 128 |

Intervenciones causales de enrutado (subconjunto sellado, `learned` exacto 32,19 %):

| Intervencion | Exact Acc | Delta (pp) |
|---|---:|---:|
| Learned | 32,19 % | 0,00 |
| Order-Shuffled | 16,48 % | -15,70 |
| Task-Swapped | 13,20 % | -18,99 |
| Expert Ablation (`dilated_conv2d [1,2,4] -> [1,3,6]`) | 12,19 % | -20,00 |
| Within-Task Swap (vs 33,47 % learned) | 33,22 % | -0,25 |
| Depth Transfer | 30,94 % | -1,25 |

Metricas adicionales: indice de dependencia del estado (SDI) 0,216 sobre 73.981 pares; error maximos de calibracion por fuente (wECE) 0,243 a `h=128` (0,091 a `h=672` en `mixed_4task_test_fast`); correlacion de Spearman profundidad-dificultad de 0,269 (Sudoku), -0,753 (Maze), 0,725 (Buscaminas) y 0,159 (Hazard-Maze).

No hay datos de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4 GB en FP32 (392,4 MiB de checkpoint); menos de 0,2 GB en FP16/BF16, mas la activacion del estado latente 900 x 512 (aproximadamente 1,8 MB por muestra en FP32).
- GPU recomendadas: cualquier GPU con 1 GB o mas de memoria; no requiere A100 ni H100.
- Cabe en GPU consumer y tambien en CPU: el cuello de botella es el enrutado secuencial de hasta 128 saltos por puzle, no la memoria.
- Opciones de despliegue: la model card solo documenta carga en PyTorch con `weights_only=True`, copia de `ema_shadow` sobre parametros de experto y `router_target` sobre `model.inner.router`, construyendo `FreeFlowModel(cfg)` con `compile_experts=False`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, porque el modelo no usa una interfaz de chat sino un bucle de razonamiento latente.
- Latencia y throughput: no disponibles en la informacion proporcionada. La media de 119,1 saltos en Sudoku sugiere coste secuencial alto por instancia.

## Comparativa con modelos similares

La model card solo compara con la linea base previa `E=6` del mismo proyecto.

| Modelo | Parametros | Autoridad | Sudoku h=128 | Maze h=128 | Hazard-Maze h=128 | Minesweeper (survival) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---:|---|---|
| SGLR-FreeFlow E=13 `step_9000` | 46,1 M | lhallee | 2,20 % | 41,6 % | 37,6 % | 83,10 % | MIT | Hugging Face |
| SGLR-FreeFlow E=6 (linea base) | No disponible | lhallee | 6,7 % | 63,0 % | 62,4 % | 42-54 % | No disponible | No disponible |

No se dispone de modelos comparables de la misma categoria (razonadores latentes sobre puzles con enrutado dinamico) en la informacion proporcionada. Los resultados del propio modelo frente a la linea base E=6 son mixtos: mejora Minesweeper, empeora Sudoku, Maze y Hazard-Maze, con explicacion documentada en la model card.

## Limitaciones y advertencias

- Truncamiento de trayectorias: el terminador se congelo en el paso 7.200 y provoca que se corten trayectorias de Maze y Hazard-Maze tras el paso 9.000; eso explica la correlacion invertida de Spearman profundidad-dificultad en Maze (-0,753) frente a Sudoku (0,269).
- Sudoku sigue aprendiendo despues del paso 9.000: alcanzo 17,9 % exacto sin truncamiento en el paso 16.000, por lo que el checkpoint elegido no es el mejor en esa tarea a h=128.
- Falsa sensacion de competencia: la celula exacta (68,84 % en Sudoku) es alta mientras la solucion completa (2,20 %) es muy baja; util para analisis, insuficiente para resolver puzles de forma fiable.
- Calibracion pobre del terminador por fuente (wECE 0,243 a h=128); las garantias de parada solo se acercan a niveles utilizables a h=672 (0,091).
- Restricciones de dominio: no es un modelo de lenguaje; no responde preguntas, no traduce, no soporta tool calling ni agentes. Su vocabulario es de 28 tokens de puzle.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no esta pensado para produccion y carece de proceso de despliegue maduro.
- Reproducibilidad: exige manipular manualmente `ema_shadow`, `router_target` y `compile_experts=False`; no hay pipeline de carga estandar en `transformers` (`pipeline: no disponible`).
- Idiomas: solo ingles en metadatos, sin capacidades multilingues reales dado que no se usa texto natural.
- Ausencia de benchmarks estandarizados y de la comunidad: 0 descargas y 0 likes en la informacion disponible, sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhallee/sglr-freeflow-e13
- Space companion de trazas: https://huggingface.co/spaces/lhallee/sglr-freeflow-trace-lab
- Script de carga y explorador de trazas mencionado en la model card: `sglr_space_loader.py` (incluido en el Space anterior)
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
