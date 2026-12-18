# MF180/ptcg-ai-battle-challenge

## Resumen

`MF180/ptcg-ai-battle-challenge` es un repositorio de agente de IA para el juego de cartas coleccionables Pokémon (PTCG) desarrollado por el usuario MF180 para la competición de Kaggle "The Pokémon Company - PTCG AI Battle Challenge Playground". No es un modelo de lenguaje con pesos entrenados, sino un paquete de código que implementa un agente heurístico táctico, un parser de estado, un arnés de evaluación local Best-of-Three (Bo3) y un empaquetador de envíos para Kaggle.

El agente opera sobre el motor nativo `cabt` incluido en `kaggle-environments`, en partidas Bo3 con observabilidad parcial (mano y cartas de premio del rival ocultas) y estocasticidad (robos, lanzamientos de moneda). La versión v0.2, denominada "card-aware heuristic", aplica reglas contextuales sobre los enums del motor (`SelectType`, `SelectContext`, `OptionType`, `AreaType`) para secuenciar entrenadores, ataques y cambios de estadio.

Su relevancia actual radica en que sirve como línea base reproducible y modular para iterar en la competición de Kaggle y como banco de pruebas de ingeniería de agentes multi-paso en entornos parcialmente observables. No se dispone de parámetros, contexto ni licencia declarada en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente heurístico basado en reglas (no es una red neuronal; no hay pesos entrenados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código Python y un `deck.csv` de 60 cartas) |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo neuronal. La política de decisión reside en `ptcg_ai/heuristic_agent.py` (`TacticalHeuristicAgent`), que implementa reglas tácticas conscientes del contexto sobre todos los enums del motor `cabt`: `SelectType`, `SelectContext`, `OptionType` y `AreaType`. Incluye guardas contra bucles de habilidades por turno y seguimiento en línea del daño de ataque durante la serie Bo3.

El parser de estado (`ptcg_ai/state.py`) convierte `obs["current"]` en vistas tipadas `PlayerBoard` y `PokemonSnapshot`, gestionando huecos de preparación boca abajo, ratios de HP, energías y banderas de turno. El repositorio incluye además un arnés de evaluación local Bo1/Bo3 (`scripts/run_arena.py`) que alterna asientos primero/segundo contra los baselines `random` y `first`, y un empaquetador (`scripts/package_submission.py`) que genera `submission.tar.gz` con `main.py`, `deck.csv` y `ptcg_ai/` a nivel raíz y ejecuta una prueba de humo dentro de `cabt`.

Según la hoja de ruta declarada, está previsto integrar el catálogo de cartas (`EN_Card_Data_R2_full.csv`), optimizar el mazo de 60 cartas y añadir búsqueda con MCTS sobre conjuntos de información y aprendizaje de política (clonación de comportamiento y ajuste fino con RL) a partir de los conjuntos de réplicas JSON diarios de Kaggle. Ninguno de estos elementos está implementado en la versión descrita.

## Capacidades

- Toma de decisiones autónoma en partidas de Pokémon TCG sobre el motor `cabt` con observabilidad parcial y estocasticidad.
- Política heurística consciente de cartas: evita cambios innecesarios del estadio *Surfing Beach* cuando el atacante activo está listo, secuencia entrenadores de preparación/búsqueda antes de refrescos de mano con *Lillie's Determination* y elige entre *Frost Barrier* (200 de daño garantizado) y *Hammer-lanche* según el HP del rival y las cartas restantes del mazo.
- Guardas contra bucles de habilidades por turno y seguimiento en línea del daño de ataque en series Bo3.
- Parseo estructurado de observaciones en vistas tipadas de tablero, Pokémon, energías y banderas de turno.
- Evaluación local Bo1/Bo3 con métricas de tasa de victoria, empates, errores/timeouts, número de turnos y latencia por paso.
- Resumen de réplicas (`ptcg_ai/replay.py`) con resultados, estados y estadísticas de pasos de las trazas de episodios de `kaggle-environments`.
- Empaquetado y prueba de humo automática del envío a Kaggle (`submission.tar.gz`).
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, capacidades de agente multi-paso fuera del juego ni multilingüismo más allá del inglés.

## Casos de uso

- Línea base para la competición de Kaggle: el agente `main.py` puede enviarse directamente como `submission.tar.gz` y compararse contra otras políticas en el entorno oficial `cabt`, gracias a que el empaquetador valida una partida Bo1 completa desde el archivo extraído.
- Evaluación reproducible de políticas de juego: `scripts/run_arena.py` permite medir tasa de victoria, turnos medios y latencia por paso contra los baselines `random` y `first` alternando asientos, lo que facilita comparar iteraciones de la heurística con métricas homogéneas.
- Investigación en agentes en entornos parcialmente observables: el parser `state.py` expone vistas tipadas del tablero que sirven de punto de partida para implementar MCTS sobre conjuntos de información o clonación de comportamiento sobre las réplicas JSON diarias de Kaggle.
- Ingeniería de agentes multi-paso: las guardas contra bucles de habilidades y el seguimiento de daño en Bo3 ofrecen un ejemplo concreto de control de estado a lo largo de turnos y partidas, reutilizable como patrón en otros entornos de `kaggle-environments`.
- Análisis de réplicas y depuración: `ptcg_ai/replay.py` extrae resultados, estados y estadísticas de pasos de las trazas de episodios, útil para diagnosticar derrotas y errores/timeouts en series largas.
- Optimización de mazos: el arnés local permite enfrentar mazos personalizados de 60 cartas (sustituyendo `deck.csv`) contra los baselines para medir el impacto de cambios en la lista antes de enviarlos a Kaggle.
- Integración en pipelines de CI: los tests (`tests/test_agent.py` y `tests/test_cabt_integration.py`) cubren parseo de estado, guardas de bucle, límites de acción y partidas Bo1/Bo3 de extremo a extremo, lo que permite validar cambios de la heurística con `pytest` antes de empaquetar.

## Benchmarks y rendimiento

Resultados medidos localmente por el autor en el motor `cabt` v2 (`bo=3`, 10 partidas por oponente alternando asientos, mazo inicial por defecto de 60 cartas):

| Version | Opponent | Format | Matches | W-L-D | Win Rate | Errors | Avg Turns | Mean Latency |
|---|---|---|---|---|---|---|---|---|
| v0.1 generic heuristic | `random` | BO3 | 10 | 8-2-0 | 80.0% | 0 | 19.8 | 9.070 ms/step |
| v0.1 generic heuristic | `first` | BO3 | 10 | 5-5-0 | 50.0% | 0 | 18.0 | 9.819 ms/step |
| v0.2 card-aware heuristic | `random` | BO3 | 10 | 10-0-0 | 100.0% | 0 | 8.1 | 4.522 ms/step |
| v0.2 card-aware heuristic | `first` | BO3 | 10 | 9-1-0 | 90.0% | 0 | 12.6 | 5.714 ms/step |

Las mejoras de v0.2 frente a v0.1 se atribuyen a la prevención de cambios innecesarios de *Surfing Beach*, la secuenciación de entrenadores de preparación/búsqueda antes de *Lillie's Determination* y la elección entre *Frost Barrier* y *Hammer-lanche* según el HP del rival y las cartas restantes del mazo. No hay otros benchmarks (MMLU, HumanEval, GSM8K u equivalentes) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el agente es código Python con reglas, sin pesos de red neuronal.
- GPU recomendadas: no se requiere GPU; el motor `cabt` y el agente se ejecutan en CPU.
- Cabe en cualquier equipo: el entorno se instala con Python 3.12 mediante `uv` (`numpy`, `pytest`, `kaggle`, `six` y `kaggle-environments --no-deps`), sin dependencias pesadas como `jax`, `gymnax` o `transformers`.
- Opciones de despliegue: ejecución local con `python scripts/run_arena.py --games 10 --bo 3 --opponents random first` y envío a Kaggle mediante `submission.tar.gz` generado por `scripts/package_submission.py`.
- Latencia y throughput: 4.522 ms/paso (v0.2 contra `random`) y 5.714 ms/paso (v0.2 contra `first`), con 8.1 y 12.6 turnos medios respectivamente en series Bo3 de 10 partidas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los únicos puntos de referencia son los baselines internos del propio arnés (`random` y `first`), frente a los cuales el agente v0.2 obtiene un 100.0% y un 90.0% de victorias respectivamente en Bo3.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MF180/ptcg-ai-battle-challenge (v0.2) | no aplica (heurístico) | no disponible | 100.0% vs `random`, 90.0% vs `first` (Bo3, 10 partidas) | no disponible | Hugging Face |
| Baseline `random` (cabt) | no aplica | no disponible | 0.0% vs v0.2 (Bo3, 10 partidas) | no disponible | incluido en `kaggle-environments` |
| Baseline `first` (cabt) | no aplica | no disponible | 10.0% vs v0.2 (Bo3, 10 partidas) | no disponible | incluido en `kaggle-environments` |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal: no tiene parámetros, pesos, cuantizaciones ni ventana de contexto; cualquier expectativa de inferencia tipo LLM es inaplicable.
- Licencia no declarada en la información disponible; no puede asumirse uso comercial sin consultar al autor.
- El agente es una heurística basada en reglas, no una política aprendida; su rendimiento está acotado por las reglas codificadas y no generaliza automáticamente a mazos o reglas distintas.
- Los benchmarks publicados son locales, con solo 10 partidas por oponente, mazo inicial por defecto y frente a baselines `random` y `first`; la varianza estadística es alta y no hay resultados contra oponentes más fuertes.
- La integración del catálogo de cartas (`EN_Card_Data_R2_full.csv`) está en la hoja de ruta y no implementada, por lo que el agente no dispone de HP, costes de ataque, costes de retirada ni efectos de entrenadores mapeados por ID de carta.
- La optimización de mazos y el aprendizaje de política (MCTS, clonación de comportamiento, RL) figuran como trabajo futuro, no como funcionalidad disponible.
- El único idioma declarado es inglés; no hay soporte multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni mantenimiento continuado.
- Depende del motor nativo `cabt` (`cg.dll` / `libcg.so`) empaquetado en `kaggle-environments`; la instalación con `--no-deps` es necesaria para evitar dependencias pesadas, lo que puede requerir gestión manual de versiones.

## Enlaces

- Hugging Face: https://huggingface.co/MF180/ptcg-ai-battle-challenge
- Competición de Kaggle: https://www.kaggle.com/competitions/the-pokemon-company-ptcg-ai-battle-challenge-playground
