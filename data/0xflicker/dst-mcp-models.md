# 0xflicker/dst-mcp-models

## Resumen

`dst-mcp-models` es una colección de checkpoints de PyTorch publicados por 0xFlicker para el proyecto `dst-mcp`, un sistema de automatización local vía MCP (Model Context Protocol) orientado a *Don't Starve Together*. El repositorio no contiene un único modelo generativo, sino varias familias especializadas y ligeras: dos U-Net de segmentación semántica (`MapUNet`, 512×512) para exploración con niebla de guerra en superficie y cuevas, dos variantes destiladas `MobileUNet-64` cuantizadas para compilar a Lua puro, y políticas de refuerzo (PPO) para combate en tiempo real.

Los datos de la model card indican un enfoque de despliegue extremadamente restringido en recursos: los `MobileUNet-64` tienen unos 103,4–103,7 k parámetros (`434,5 KiB` y `433,3 KiB` en disco), y las políticas de combate general rondan los 271 k parámetros del actor (`1,13 MiB`). La arquitectura de combate es un `self_attn_gru` con `d_model=64`, `hidden_dim=192`, `obs_dim=965`, 43 especies y 61 acciones (17 de movimiento y 44 de verbo). La relevancia actual radica en que demuestra inferencia de RL en un motor de juego real con memoria y latencia mínimas: la model card reporta paridad exacta de `argmax` de 100/100 y `0,000000 KB/step` de asignaciones de GC dentro de la VM Lua 5.1.4 de DST.

El repositorio ocupa 0,2 GB, no declara licencia ni idiomas, acumula 82 descargas y 0 likes, y fue creado el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de segmentacion semantica (familias `map_unet` y `MobileUNet-64`); GRU con autoatencion (`self_attn_gru`) y GRU densa `HardGRU-256` (familia `combat_rl`) |
| Parametros totales | Variable por checkpoint: `MobileUNet-64` de superficie 103.699; `MobileUNet-64` de cuevas 103.430; actor de combate general 271.311; especialista Ancient Guardian 388 k (actor) + 516 k (critico) |
| Parametros activos | No aplica: no son modelos MoE |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el estado se modela con memoria recurrente y rasgos egocentricos de dimension 965) |
| Tipos de cuantizacion | Entrenamiento con cuantizacion simulada `fake_int8=True`, exportable a bundles de Lua puro |
| Idiomas soportados | No disponible (salidas de segmentacion de mapa y acciones de juego, no lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (`weights_only=True`), mas manifiestos JSON con checksums SHA-256 |

## Arquitectura y entrenamiento

La familia `map_unet` emplea U-Net de segmentacion semantica operando sobre mapas de 512×512 en relación 1:1. Hay dos maestros (`surface_unet.pt`, epoch 69, 17 biomas y 26 puntos de interes; `caves_unet.pt`, epoch 70, 18 biomas y 20 puntos de interes) de 37,3 MiB cada uno, y dos destilados `MobileUNet-64` entrenados con QAT y `fake_int8` que compilan a Lua puro. La familia `combat_rl` se entrena con PPO y usa exclusivamente rasgos egocentricos observables por el cliente, sin fuga de vida, tiempos de recarga ni RNG del servidor, y con la compensacion de lag desactivada. Los modelos generales se dividen por fragmento nativo del juego (superficie y cuevas) en arquitecturas `self_attn_gru` de 271.311 parametros con `num_species=43`, `move_actions=17` y `verb_actions=44`, y una frecuencia de control de 15 Hz (la model card menciona `~4,4 ms/step` con `N=3` en Lua 5.1.4). El especialista Ancient Guardian es una `HardGRU-256` densa con QAT que reporta 388 k parametros de actor y 516 k de critico.

La model card reporta verificacion de exportacion a Lua con paridad exacta de `argmax` de 100/100 y consumo de GC de 0,000000 KB por paso sobre DST Build 768999. No se especifican volumenes de datos de entrenamiento, numero de pasos de PPO ni composicion cerrada de los conjuntos de datos, por lo que esos detalles deben considerarse no disponibles.

## Capacidades

- Segmentacion semantica de mapas de *Don't Starve Together* (biomas y puntos de interes) para superficies y cuevas a 512×512.
- Exploracion bajo niebla de guerra mediante la familia `map_unet`, con versiones destiladas `MobileUNet-64` pensadas para ejecutarse dentro del motor del juego.
- Politicas de combate en tiempo real a 15 Hz con observaciones egocentricas de dimension 965 y 61 acciones discretas.
- Cobertura de 43 especies en las politicas generales, incluyendo Marotter, abejas asesinas, Depth Worms, Slurtles, Bunnymen, sombras de ruinas y relojes mecanicos danados.
- Recuperacion de linterna en cuevas y ruinas con oscuridad permanente (hasta un 93 % de exito tras limpiar la zona, segun la model card).
- Gestion de equipamiento y objetos con efectos especificos: Walking Cane y Lazy Explorer (1,25×), Magiluminescence (1,20×), aislamiento electrico y `PICKUP_LANTERN`.
- Especializacion contra el Ancient Guardian con una `HardGRU-256` entrenada sobre sets de ruinas diversos.
- Integracion con MCP para automatizacion local, con exportacion a Lua puro sin servidores externos.
- Sin soporte documentado de lenguaje natural, tool calling general, vision fuera del mapa ni capacidades multilingues.

## Casos de uso

- Automatizacion de exploracion de mundo: la familia `MapUNet` analiza capturas o mapas del cliente para localizar biomas y puntos de interes a 512×512, lo que permite guiar rutas y despejar la niebla de guerra de forma autonoma en partidas largas.
- Ejecucion embebida dentro del mod: los `MobileUNet-64` (unos 103 k parametros, 434,5 KiB) se compilan a Lua puro y corren dentro de la VM del propio juego, lo que elimina la necesidad de un proceso externo y reduce el coste de memoria a un nivel apto para clientes con requisitos modestos.
- Bot de combate en superficie: `combat_surface_r8_v15.pt` gestiona duelos, grupos, oleadas y manadas con 83,78 % en `CORE53` y 78,40 % en `ALL56` sobre el conjunto bloqueado, por lo que es adecuado como base para automatizacion de farmeo con entre 9 y 11 victorias en pruebas en vivo sobre el build 768999.
- Asistencia en cuevas y ruinas: `combat_caves_r8_v15.pt` alcanza 85,07 % en `ALL42` y un 98,4 % en grupos, util para rondas de ruinas donde la gestion de linternas y la recuperacion tras limpiar son criticas.
- Demo o benchmark de RL en entornos reales: por su tamano menor a 4 MiB y su exportacion a Lua con paridad de argmax verificada, sirve como referencia reproducible para comparar politicas de RL en un motor comercial sin la complejidad de infraestructura de un LLM.
- Pipelines de investigacion en segmentacion semantica de mapas de juego: los dos maestros U-Net con etiquetas taxonomicas y hashes documentados permiten entrenar o destilar nuevas variantes sobre un esquema de 17–18 biomas y 20–26 POIs.
- Agentes locales con MCP: al estar empaquetados como repositorio de checkpoints con manifiestos de checksums y un `config.json` de catalogo, pueden cargarse desde un orquestador MCP local para pruebas de integracion y reproduccion de partidas.

## Benchmarks y rendimiento

La model card incluye metricas propias sobre conjuntos bloqueados (`test.bin`, 15 Hz, latencias de 100±25 ms, `fake_int8`):

| Modelo | Metrica | Resultado |
|---|---|---|
| `combat_surface_r8_v15.pt` | `CORE53` (n=1.060) | 83,78 % (4,25 h) |
| `combat_surface_r8_v15.pt` | `ALL56` (n=1.060) | 78,40 % (4,55 h, D=10,1 %) |
| `combat_surface_r8_v15.pt` | `Standoff` | 32/32 |
| `combat_caves_r8_v15.pt` | `ALL42` (n=864) | 85,07 % (4,38 h, D=8,9 %, TO=6,0 %) |
| `combat_caves_r8_v15.pt` | `Standoff` | 32/32 |
| `combat_caves_r8_v15.pt` | Recuperacion de linterna tras limpiar | 93 % (637/682) |
| `combat_caves_r8_v15.pt` | Grupos | 98,4 % (0 % D) |
| `combat_caves_r8_v15.pt` | Singles | 94,9 % |
| `combat_caves_r8_v15.pt` | `bunnyman_pack` | 86,5 % |
| `combat_caves_r8_v15.pt` | Escape | 76,9 % (0 % D) |
| `combat_caves_r8_v15.pt` | Ruinas | 82,4 % |
| `MobileUNet-64` (superficie) | Paridad de exportacion y GC | 100/100 argmax exacto, 0,000000 KB/step |
| Exportacion Lua (combate) | Latencia | ~4,4 ms/step con N=3 en Lua 5.1.4 |

En pruebas en vivo con Steam DST Build 768999 y Adapter 0.27.0 con compensacion de lag desactivada, la politica de superficie obtuvo 9/11 victorias (9/9 fuera de `beefalo_pair[axe]`), incluida una victoria de 4 h contra `beefalo_pair[hambat]` y un split+solo contra Beefalo con hacha (140 HP), sin errores en `client_log`.

No se han publicado resultados de benchmarks publicos comparables (estilo MMLU, HumanEval o GSM8K) en la informacion disponible, porque el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia de cualquier familia individual. Los checkpoints van de 433,3 KiB (`MobileUNet-64` de cuevas) a 37,3 MiB (`MapUNet` maestro) y 3,46–3,97 MiB en los especialistas de combate; puede ejecutarse en CPU sin problemas.
- GPU recomendadas: no disponible (no se indican); por tamaños y formatos, cualquier GPU consumer reciente es ampliamente suficiente, y en la practica el destino es la CPU o el propio motor Lua del juego.
- Cabida en GPU consumer: si, sin reservas; incluso modelos integrados en portatiles y Raspberry Pi en CPU deberian manejar los destilados.
- Opciones de despliegue: carga directa con PyTorch (`weights_only=True`), exportacion a Lua puro para el mod `dst-mcp` y uso vía el controlador MCP local; no se documentan binarios GGUF ni soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: ~4,4 ms/step con N=3 en Lua 5.1.4; paridad exacta de argmax de 100/100 y GC de 0,000000 KB/step. No se reportan cifras para vLLM u otros motores.

## Comparativa con modelos similares

| Modelo | Parametros (actor) | Contexto/observacion | Rendimiento propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dst-mcp-models` (este repo) | 103 k (`MobileUNet-64`) / 271 k (`self_attn_gru`) / 388 k (`HardGRU-256`) | Mapa 512×512; obs. de 965 rasgos; 15 Hz | 78,40 % y 85,07 % en conjuntos bloqueados; 9/11 victorias en vivo | No disponible | Hugging Face y repo GitHub |
| Politica RL de codigo abierto para juegos (categoria) | No disponible | No disponible | No disponible | No disponible | No disponible |
| U-Net de segmentacion generica (categoria) | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay sustituto equivalente en el ecosistema abierto para *Don't Starve Together* con desplegabilidad en Lua puro; la categoría general de politicas RL para juegos incluye numerosos modelos con arquitecturas y datos muy distintos, por lo que no procede una comparativa numerica.

## Limitaciones y advertencias

- Licencia no declarada en Hugging Face ni en la model card: no se puede garantizar uso comercial ni redistribucion sin contactar al autor.
- Modelos de proposito muy especifico: no resuelven tareas de lenguaje natural, razonamiento general ni vision fuera del mapa del juego.
- Dependencia fuerte de la version del motor: los resultados y la paridad se validan contra DST Build 768999; cambios de parches, semantica de simulacion (`SIM_SEMANTICS_REV`) o del mod pueden invalidar los behavior y los hashes de observacion.
- Riesgo de alucinacion no aplica en el sentido habitual, pero existe riesgo de comportamiento no previsto en escenarios no cubiertos: el conjunto de superficie cubre 56 escenarios y el de cuevas 42, sin garantia fuera de ellos.
- Desequilibrio por escenario: `escape` en superficie es del 50 % en tests bloqueados, y las metricas en vivo son limitadas (9/11 en un entorno y sin pruebas multitudinarias en cuevas).
- Rendimiento en vivo dependiente de la compensacion de lag desactivada y con latencias asumidas de 100±25 ms: por debajo o por encima pueden degradarse los resultados.
- Los modelos generales estan divididos por fragmento, por lo que hay que seleccionar la variante correcta segun superficie o cuevas; usar la equivocada es un fallo silencioso probable.
- Repositorio con 82 descargas y 0 likes: sin validacion externa de la comunidad; conviene reproducir los manifiestos SHA-256 y la paridad de argmax antes de desplegar.
- No se ha documentado composicion del dataset de entrenamiento ni evaluacion de sesgos, lo que reduce la trazabilidad tecnica.

## Enlaces

- [Hugging Face: 0xflicker/dst-mcp-models](https://huggingface.co/0xflicker/dst-mcp-models)
- [Repositorio GitHub: 0xFlicker/dst-mcp](https://github.com/0xFlicker/dst-mcp)
- [Manifiesto `map_unet`](https://huggingface.co/0xflicker/dst-mcp-models/blob/main/map_unet/manifest.json)
- [Manifiesto `combat_rl`](https://huggingface.co/0xflicker/dst-mcp-models/blob/main/combat_rl/manifest.json)
- [Catalogo raiz `config.json`](https://huggingface.co/0xflicker/dst-mcp-models/blob/main/config.json)
- [Demo de la especialista Ancient Guardian (GIF)](media/ag-rl-r11-win.gif)
