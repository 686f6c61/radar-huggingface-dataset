# chakibmed/areobot

## Resumen

areobot es un conjunto de pesos de red neuronal para bots de ajedrez de mesa (concretamente, para una implementación del juego de mesa de terraformación de Marte) entrenados mediante self-play sobre el motor de juego open source `terraforming-mars`. Lo desarrolla el usuario chakibmed como proyecto no oficial y sin vinculación con los titulares de la marca. No es un modelo de lenguaje: es una red de política y valor (policy/value network) que decide acciones legales en el juego, exportada en formato ONNX para ejecutarse con `onnxruntime-web` (WASM) dentro del servidor de juego.

El repositorio incluye tres checkpoints: `v4-ppo-i8` (nivel Hard), `v3-ppo-pilot-i6` (nivel Medium) y `v2-ppo-val` (Medium heredado). Los modelos cubren los 12 tableros, partidas de 2 a 5 jugadores, con y sin draft, y las expansiones Corporate Era, Prelude, Prelude 2, Venus Next, Colonies, Turmoil y Promo. El tamaño del repo es de 0,0 GB y los archivos ONNX pesan entre 5,6 MB y 6,3 MB, lo que permite ejecución en navegador o en Node.js sin GPU.

Su relevancia radica en que demuestra un pipeline completo de entrenamiento por refuerzo (imitación inicial, destilación y PPO con self-play en una liga de 9 oponentes) para un juego de mesa complejo, con métricas de fuerza medidas en partidas de self-play y latencias de decisión del orden de 3 ms por movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política y valor con cross-attention por carta y por loseta (v4 incluye geometría de tablero a 2 saltos, features de awards/endgame y 172 features por carta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX y safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica: modelo de decisión sobre acciones de juego) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`model.onnx`) y safetensors (`model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

areobot no es un transformer de lenguaje, sino una red neuronal de política y valor específica del juego. La versión `v4-ppo-i8` (Hard) emplea cross-attention por carta y por loseta, codifica geometría de tablero a 2 saltos, features de awards y endgame, y 172 features por carta. La versión `v3-ppo-pilot-i6` (Medium) usa cross-attention por carta con 172 features por carta. La versión `v2-ppo-val` (Medium heredado) es un checkpoint PPO anterior con 88 features por carta.

El entrenamiento se realizó exclusivamente por self-play contra el motor de juego en memoria, sin registros de partidas humanas. La evolución fue: `v2` partió de imitación de un bot heurístico escrito a mano; `v3` destiló a `v2`; `v4` se inicializó por transferencia de pesos desde `v3-ppo-pilot-i6` (ampliando las proyecciones global, de jugador, de awards y de elección, y añadiendo cross-attention `board_mem` por loseta) y se entrenó durante 11.200 partidas PPO en una liga de 9 oponentes que incluía un TR-rusher determinista, un heurístico constructor de motor, `v2-ppo-full`, `v3-ppo-pilot-i6` y checkpoints anteriores. Cada carpeta incluye `cards.json`, la tabla de features de cartas que indexan los ids del modelo; un modelo solo funciona con su propia tabla.

## Capacidades

- Toma de decisiones en el juego de terraformación de Marte: selección de acciones legales, elección de cartas, colocación de losetas y gestión de recursos.
- Política y función de valor entrenadas por PPO con self-play.
- Cobertura de los 12 tableros, 2 a 5 jugadores, con y sin draft.
- Soporte de las expansiones Corporate Era, Prelude, Prelude 2, Venus Next, Colonies, Turmoil y Promo.
- Ejecución en `onnxruntime-web` (WASM) dentro del servidor de juego, sin GPU.
- No dispone de generación de texto, razonamiento simbólico general, visión, audio, tool calling ni capacidades multilingües: es un modelo de decisión específico de dominio.

## Casos de uso

- Bots de nivel Medium y Hard en el servidor de juego: se carga `v4-ppo-i8` con `TMBOT_MODEL=ml/models/v4-ppo-i8` y opcionalmente `v3-ppo-pilot-i6` con `TMBOT_MODEL_MEDIUM`, y el servidor los usa como asientos de bot en partidas multijugador.
- Evaluación de estrategias humanas: al cubrir los 12 tableros y las expansiones, permite enfrentar a jugadores humanos contra un oponente consistente en configuraciones muy diversas (2 a 5 jugadores, con y sin draft).
- Investigación en RL para juegos de mesa: el pipeline (`ml/`) y el protocolo (`ml/NOTEBOOK.md`) sirven como referencia reproducible para entrenar agentes por self-play en juegos con espacios de acciones grandes y estado parcialmente observable.
- Despliegue en navegador o entornos sin GPU: los ONNX de 5,6 a 6,3 MB se ejecutan con WASM en Node.js o navegador, con latencias de decisión de 2,77 a 3,38 ms.
- Generación de datos de self-play: el modelo puede usarse para producir partidas de entrenamiento o para evaluar checkpoints intermedios frente a una liga de oponentes.
- Integración en contenedores: el repositorio describe una imagen Docker para levantar el servidor con los bots ya configurados, útil para pruebas automatizadas de reglas y balance.

## Benchmarks y rendimiento

Las métricas publicadas son de self-play; la fuerza contra jugadores humanos no se ha medido.

| Enfrentamiento | Partidas | Resultado |
|---|---|---|
| `v4-ppo-i8` vs `v3-ppo-pilot-i6` (Medium) | 1.536 de 1.536 (0 abandonadas), seeds 13.000.000+ | +6,50 ± 1,00 puntos de win rate sobre la paridad 1/N (z = +6,48; IC 95% [+4,53, +8,46]); 8/8 celdas por encima de la paridad (draft +6,37 ± 1,46; sin draft +6,62 ± 1,37; 4p draft 34,4% vs 25,0% paridad, z = +3,09) |
| `v4-ppo-i8` vs `v2-ppo-full` | 768 de 768 (0 abandonadas), seeds 12.100.000+ | +8,88 ± 1,60 puntos sobre la paridad (z = +5,54; 8/8 celdas por encima) |
| `v4-ppo-i8` vs bot heurístico integrado (2p draft) | 120 (0 abandonadas) | 88,3% (+24,3 VP) en Amazonis Planitia; 83,3% (+22,8 VP) en los 12 tableros |

Rendimiento de inferencia (`v4-ppo-i8`): 3,38 ms por decisión (p50 3,23 ms, p95 4,42 ms, carga en frío 215,2 ms) en Node.js monohilo con `onnxruntime-web` WASM sobre Apple Silicon M5. `v3-ppo-pilot-i6`: 2,77 ms por decisión.

## Requisitos de hardware

- VRAM estimada: no aplica; los modelos pesan entre 5,6 MB y 6,3 MB en ONNX y se ejecutan en CPU vía WASM.
- GPU recomendadas: ninguna; el despliegue previsto es CPU (Node.js `onnxruntime-web` WASM).
- Cabe en cualquier equipo consumer, incluidos navegadores y Apple Silicon M5 (referencia de latencia medida).
- Opciones de despliegue: servidor del repositorio `chakib-belgaid/terraforming-mars` (rama `areobot`), ejecución con `onnxruntime-web` en Node.js o navegador, o imagen Docker descrita en el README del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,38 ms por decisión en `v4-ppo-i8` y 2,77 ms en `v3-ppo-pilot-i6` (p50 3,23 ms, p95 4,42 ms, carga en frío 215,2 ms) en Node.js monohilo WASM sobre M5.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `v4-ppo-i8` (areobot Hard) | Red policy/value PPO para juego de mesa | no disponible (ONNX 6,3 MB) | no aplica | +6,50 ± 1,00 pts sobre paridad vs Medium; 83,3% vs heurístico | GPL-3.0 | Hugging Face + repo GitHub |
| `v3-ppo-pilot-i6` (areobot Medium) | Red policy/value PPO | no disponible (ONNX 6,2 MB) | no aplica | Nivel Medium; 2,77 ms/decisión | GPL-3.0 | Hugging Face + repo GitHub |
| `v2-ppo-val` (areobot Medium heredado) | Red policy/value PPO | no disponible (ONNX 5,6 MB) | no aplica | Inferior a `v4` (+8,88 ± 1,60 pts sobre paridad) | GPL-3.0 | Hugging Face + repo GitHub |
| Bot heurístico integrado | Heurístico escrito a mano | no aplica | no aplica | 83,3% de derrota frente a `v4-ppo-i8` en 12 tableros | GPL-3.0 (motor) | Repo GitHub |
| MarsBot Automa oficial | Bot oficial del juego | no disponible | no aplica | No comparable (no hay datos) | Propietaria | No disponible |

No se dispone de datos de otros modelos de RL para este juego con los que comparar.

## Limitaciones y advertencias

- Proyecto no oficial y sin afiliación con FryxGames, Asmodee Digital, Stronghold Games, Steam, `tfmbot.com` ni MarsBot Automa; los archivos no contienen texto de reglas ni arte, solo pesos y nombres de cartas con estadísticas numéricas del motor open source.
- La fuerza contra jugadores humanos no se ha medido; todas las métricas son de self-play.
- Licencia GPL-3.0: cualquier uso o redistribución debe cumplir sus obligaciones de copyleft.
- Los modelos requieren el codificador de observaciones del servidor de juego; no son utilizables de forma autónoma sin el repositorio.
- Cada modelo solo funciona con su propia tabla `cards.json`; mezclar tablas produce resultados inválidos.
- Al ser un modelo de dominio específico, no ofrece generación de texto, razonamiento general, visión, audio ni capacidades multilingües.
- Alucinación: no aplica en el sentido de LLM, pero el modelo puede elegir acciones subóptimas o ilegales si el codificador de observaciones cambia; no se documentan sesgos sociales.
- No se documentan cuantizaciones ni requisitos de VRAM; el despliegue previsto es CPU/WASM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chakibmed/areobot
- Código y servidor (rama `areobot`): https://github.com/chakib-belgaid/terraforming-mars/tree/areobot
- Pipeline de entrenamiento: https://github.com/chakib-belgaid/terraforming-mars/tree/areobot/ml
- Protocolo de evaluación: https://github.com/chakib-belgaid/terraforming-mars/blob/areobot/ml/NOTEBOOK.md
- Licencia de modelos: https://github.com/chakib-belgaid/terraforming-mars/blob/areobot/ml/LICENSE-MODELS
- Dataset de partidas de self-play: https://huggingface.co/datasets/chakibmed/areobot-selfplay-games
- Motor open source de referencia: https://github.com/terraforming-mars/terraforming-mars
- README del repositorio: https://github.com/chakib-belgaid/terraforming-mars/tree/areobot#readme
