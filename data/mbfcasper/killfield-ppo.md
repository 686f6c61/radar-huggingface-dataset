# mbfcasper/killfield-ppo

## Resumen

Killfield T1.0 es una red neuronal de politica y valor de aproximadamente 115 millones de parametros entrenada con PPO (Proximal Policy Optimization) para jugar a Killfield, un duelo de tanques 1v1 en navegador con laberintos de hasta 12 x 10 celdas, balas que rebotan en las paredes y una decision por fotograma a 25 FPS sobre 18 botones. El modelo lo desarrolla el autor de GitHub mbfcasper y se distribuye como espejo del repositorio `mbfcasper/killfield-ppo`, con todos los checkpoints de la linea (R0.0 a T1.0), los registros de entrenamiento y el codigo fuente completo de simulacion, entrenamiento, exportacion y bot.

Su relevancia radica en que es un caso reproducible y autocontenido de entrenamiento de RL a gran escala para un juego concreto: 34,67 mil millones de decisiones de entrenamiento, simulacion batcheada en PyTorch con kernels CUDA y una liga de instantaneas de politicas anteriores como oponentes. Ademas, el proyecto incluye un pipeline de exportacion a bfloat16 e int8 y un bot en C/WebAssembly capaz de ejecutar la red directamente en el navegador, lo que lo convierte en una referencia practica para llevar politicas PPO a produccion en entornos web.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingues. Es un agente de control para un entorno de juego especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y valor (policy and value network) implementada en PyTorch, preset `root` de `src/tnet.py`; no se especifica si es transformer, MLP u otra familia |
| Parametros totales | Aproximadamente 115 millones (114,9 millones de pesos matriciales segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; observa el estado del juego por fotograma) |
| Tipos de cuantizacion | bfloat16 (bot bf16, matrices grandes en bf16) e int8 con las cinco matrices mas sensibles en bfloat16 (94,7 millones de pesos matriciales en int8) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | GPL-2.0 (el motor Killfield es MIT, segun `THIRD_PARTY.md`) |
| Formato de pesos | Checkpoint PyTorch `.pt` (922 MB), `kfnet.bin` para el bot WebAssembly (231 MB en bf16, 136 MB en int8bf16), zips de bot con `kfbot.wasm`, `kfnet.json` y `bot.mjs` |

## Arquitectura y entrenamiento

La red es una policy and value network que lee las observaciones construidas por `src/tfeat2.py` a partir de la simulacion de `src/tsim.py` y devuelve logits sobre los 18 botones, un valor y cabezas de resultado. El contrato de observaciones esta documentado en `src/tobs.py` e incluye caracteristicas como predicciones exactas de balas y tablas de esquiva y disparo. El entrenamiento se realizo con PPO en `src/tppo2.py`, con una liga de instantaneas de politicas anteriores como oponentes, rangos asincronos multi-GPU y arranques desde estados trampa. La simulacion del motor Killfield esta batcheada en PyTorch con kernels CUDA (`src/tkern.py`).

T1.0 acumula 34,67 mil millones de decisiones de entrenamiento, con un checkpoint de 922 MB que contiene los pesos de politica sin procesar y los pesos EMA (los EMA son T1.0; la politica sin procesar es la red que se estaba entrenando en ese momento). El proyecto incluye seis guardados intermedios del run (de 29,62B a 34,42B decisiones) y una version anterior de bot bf16 del hito 33,64B cuyo checkpoint no se conservo. No se detalla la composicion del dataset (al ser RL puro contra simulacion, no hay dataset de texto) ni si hubo tecnicas adicionales como RLHF o DPO, que no aplican a este dominio.

## Capacidades

- Control de agente en el juego Killfield: selecciona uno de 18 botones (mover o girar, con o sin disparar) a 25 decisiones por segundo.
- Prediccion de valor y cabezas de resultado para la politica PPO.
- Esquiva y disparo basados en predicciones exactas de balas y tablas de esquiva y disparo incluidas en las observaciones.
- Ejecucion en navegador mediante WebAssembly (`kfbot.wasm`, `kfbot.mjs`) y en Node (`scripts/play_wasm.mjs`).
- Exportacion a bf16 e int8 con `src/kfexport.py` para reducir el tamano y acelerar la inferencia en CPU lenta.
- Evaluacion contra otros checkpoints en la simulacion de entrenamiento (`src/teval.py`).
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Bot jugador en navegador: el modelo se ejecuta con `kfbot.wasm` y `kfnet.bin` dentro de la pagina del juego, tomando una decision por fotograma a 25 FPS sin servidor, gracias a la exportacion a bf16 o int8.
- Entrenamiento continuado de la linea: partir del checkpoint T1.0 y reanudar PPO con `src/tppo2.py` para mejorar la politica o adaptarla a variantes del juego, usando la liga de instantaneas como oponentes.
- Evaluacion de politicas en lote: usar `src/teval.py` con mazas generadas por `dump_engine.mjs` para enfrentar T1.0 contra otros checkpoints en miles de rondas y obtener metricas de victoria.
- Investigacion en RL multi-agente: el codigo de simulacion batcheada con kernels CUDA y la liga de instantaneas sirven como base para experimentos de self-play y curricula con estados trampa.
- Benchmarking de exportacion y cuantizacion: comparar el bot bf16 (231 MB) frente al int8bf16 (136 MB) en CPUs lentas para medir latencia y paridad de comportamiento con las pruebas de `tests/`.
- Integracion en pipelines de evaluacion automatizada: el script `scripts/play_wasm.mjs` permite enfrentar bots exportados en Node como parte de pruebas de regresion antes de publicar una nueva version.
- Demostracion educativa de PPO: el repositorio incluye el entrenador, los registros (`logs/T1.0-log.jsonl`) y las instrucciones de adaptacion (`ADAPTING.md`) para explicar un ciclo completo de RL a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existen resultados por version en `models/README.md` y que `src/teval.py` produce resultados de enfrentamientos, pero no se proporcionan cifras concretas de win rate, recompensa ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint PyTorch ocupa 922 MB en disco; el bot bf16 pesa 231 MB y el int8bf16 136 MB, lo que sugiere que la inferencia del bot cabe en memoria de sistema o GPU modesta, pero no se da una cifra de VRAM.
- GPU recomendadas: la model card indica que las caracteristicas son lentas en CPU y recomienda usar GPU para la evaluacion (`--device cuda` en `src/teval.py`). No se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no se confirma explicitamente; el tamano de los pesos (231 MB en bf16) es compatible con GPUs consumer, pero no hay dato oficial.
- Opciones de despliegue: inferencia en navegador via WebAssembly (`kfbot.wasm`), en Node (`bot.mjs`, `scripts/play_wasm.mjs`), y en PyTorch con `src/tppo2.py` y `src/teval.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica que el bot int8 es mas rapido en CPU lenta y que las caracteristicas son lentas en CPU.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (agentes PPO para juegos 1v1 en navegador) en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo juega a Killfield; no es un modelo de lenguaje ni un agente general.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero la politica puede tomar decisiones suboptimas o explotar comportamientos del simulador; no se documentan tasas de fallo.
- Limitaciones de contexto o idioma: no aplica; no hay contexto textual ni soporte de idiomas.
- Restricciones de licencia: GPL-2.0 para el proyecto; el motor Killfield es MIT segun `THIRD_PARTY.md`. El uso comercial esta sujeto a las obligaciones de la GPL-2.0 (copyleft), lo que debe revisarse antes de integrarlo en productos propietarios.
- Carga insegura de checkpoints: la model card advierte que `weights_only=False` desempaqueta el archivo y recomienda cargar solo copias cuyo SHA-256 coincida con la tabla publicada.
- Compatibilidad de contratos: las versiones R leen un contrato de observaciones anterior y requieren una conversion previa (`ADAPTING.md`, seccion 1).
- Los zips de bot incluidos en las releases se construyeron desde un commit anterior del codigo fuente, no desde el estado actual del repositorio.
- El checkpoint del hito 33,64B no se conservo; solo existe su bot bf16.
- El repositorio en Hugging Face es un espejo del de GitHub; conviene verificar la sincronizacion y los hashes antes de usar los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/mbfcasper/killfield-ppo
- Repositorio GitHub: https://github.com/mbfcasper/killfield-ppo
- Release T1.0: https://github.com/mbfcasper/killfield-ppo/releases/tag/T1.0
- Release league-inputs: https://github.com/mbfcasper/killfield-ppo/releases/tag/league-inputs
- Motor Killfield: https://github.com/Cichlider/killfield
