# MF180/ptcg-ai-battle-challenge

## Resumen

MF180/ptcg-ai-battle-challenge es un repositorio de agente de IA para el juego de cartas coleccionables Pokémon (PTCG), desarrollado por el usuario MF180 para la competición "The Pokémon Company - PTCG AI Battle Challenge Playground" alojada en Kaggle. No se trata de un modelo de lenguaje con pesos entrenados, sino de un paquete de código (agente heurístico, parser de estado, arnés de evaluación local y empaquetador de envíos) que se ejecuta sobre el motor nativo `cabt` incluido en la librería `kaggle-environments`.

El agente implementa una política heurística táctica consciente del contexto que opera sobre todos los enums del motor `cabt` (`SelectType`, `SelectContext`, `OptionType`, `AreaType`), con protecciones contra bucles de habilidad por turno y seguimiento en línea del daño de ataque en partidas al mejor de tres (Bo3). El repositorio incluye además herramientas de ingeniería: un parser de observaciones tipadas, una arena local Bo1/Bo3, un empaquetador de `submission.tar.gz` y un resumidor de repeticiones.

Es relevante ahora porque la competición de Kaggle está activa y este repositorio ofrece una base modular limpia para iterar tanto en la competición como en la evaluación de ingeniería de agentes de IA. No hay pesos de red neuronal publicados: el "modelo" es el agente heurístico y el código que lo rodea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente heurístico táctico (no red neuronal) sobre motor `cabt` de `kaggle-environments` |
| Parametros totales | no disponible (no es un modelo con pesos entrenados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código Python y un `deck.csv` de 60 cartas) |

## Arquitectura y entrenamiento

El agente no emplea aprendizaje automático con pesos entrenados. Se trata de una política heurística determinista implementada en `ptcg_ai/heuristic_agent.py` que toma decisiones consultando el estado parseado del tablero (`ptcg_ai/state.py`) y los enums del motor `cabt`. El parser convierte `obs["current"]` en vistas tipadas `PlayerBoard` / `PokemonSnapshot`, gestionando huecos de preparación boca abajo, ratios de HP, energías y banderas de turno.

El repositorio incluye un arnés de evaluación local (`scripts/run_arena.py`) que alterna asientos primero/segundo contra baselines `random` y `first`, midiendo tasa de victoria, empates, errores/timeouts, número de turnos y latencia por paso. El empaquetador (`scripts/package_submission.py`) construye `submission.tar.gz` con `main.py`, `deck.csv` y `ptcg_ai/` en la raíz, y lo prueba con un smoke test dentro de `cabt`. La hoja de ruta menciona futuras incorporaciones de MCTS con conjuntos de información, clonación de comportamiento y ajuste fino por RL a partir de los datasets de repeticiones JSON diarios de Kaggle, pero no hay evidencia de que estén implementados. No se documenta ningún proceso de entrenamiento con tokens, RLHF ni DPO.

## Capacidades

- Juego autónomo del PTCG en partidas Bo3 bajo observabilidad parcial (mano y cartas premio del oponente ocultas) y estocasticidad (robos, lanzamientos de moneda).
- Política heurística consciente del contexto sobre todos los enums del motor `cabt` (`SelectType`, `SelectContext`, `OptionType`, `AreaType`).
- Protecciones contra bucles de habilidad por turno.
- Seguimiento en línea del daño de ataque durante partidas Bo3.
- Parser de observaciones tipadas con manejo de huecos de preparación boca abajo, ratios de HP, energías y banderas de turno.
- Arena local Bo1/Bo3 con alternancia de asientos y métricas de tasa de victoria, empates, errores/timeouts, turnos y latencia por paso.
- Empaquetado y smoke test de envíos a Kaggle.
- Resumen de repeticiones y extracción de métricas de trazas de episodios de `kaggle-environments`.
- No soporta tool calling, function calling, agentes multi-paso genéricos ni capacidades multilingües más allá del inglés.

## Casos de uso

- Competición en Kaggle: el repositorio está diseñado para enviar un agente funcional a la competición "The Pokémon Company - PTCG AI Battle Challenge Playground" mediante `submission.tar.gz`; el empaquetador verifica un combate BO1 completo desde el archivo extraído antes de enviar.
- Evaluación de ingeniería de agentes: la arena local (`scripts/run_arena.py`) permite medir tasas de victoria, empates, errores y latencia por paso contra baselines `random` y `first`, útil como banco de pruebas reproducible para comparar políticas.
- Desarrollo de políticas heurísticas: el agente base sirve como punto de partida para iterar sobre reglas tácticas (por ejemplo, ajustar la secuencia ATTACH → ABILITY → ATTACK) y medir el impacto en la tasa de victoria con la arena local.
- Investigación en juegos con información imperfecta: la infraestructura de parseo de estado y repeticiones facilita experimentar con MCTS con conjuntos de información o evaluación por rollouts, tal como plantea la hoja de ruta.
- Aprendizaje por imitación y RL: el resumidor de repeticiones y el formato de trazas de `kaggle-environments` permiten extraer datos para clonación de comportamiento o ajuste fino por RL a partir de los datasets de repeticiones de Kaggle.
- Optimización de mazos: la arena Bo3 permite comparar mazos personalizados de 60 cartas frente al mazo inicial por defecto, midiendo diferencias de rendimiento de forma controlada.
- Docencia y prototipado: el repositorio es un ejemplo compacto de agente para un entorno de juego con observabilidad parcial, útil para demostrar parseo de estado, guardas de bucle y empaquetado de envíos.

## Benchmarks y rendimiento

Resultados del baseline medidos localmente en el motor `cabt` v2 (`bo=3`, 10 partidas por oponente alternando asientos, mazo inicial por defecto de 60 cartas):

| Oponente | Formato | Partidas | V-D-E | Tasa de victoria | Errores | Turnos medios | Latencia media (paso de entorno) |
|---|---|---|---|---|---|---|---|
| `random` | BO3 | 10 | 8-2-0 | 80,0% | 0 | 19,8 | 9,070 ms/paso |
| `first` | BO3 | 10 | 5-5-0 | 50,0% | 0 | 18,0 | 9,819 ms/paso |

El autor señala que `first` juega la primera acción legal del menú preordenado de `cabt` (que secuencia de forma natural ATTACH → ABILITY → ATTACK en el mazo inicial), lo que lo convierte en un baseline codicioso sorprendentemente fuerte cuando ambos agentes usan el mismo mazo. No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla.

## Requisitos de hardware

- No se requiere GPU: el agente es código Python heurístico ejecutado sobre el motor nativo `cabt` (binario `cg.dll` / `libcg.so` incluido en `kaggle-environments`).
- Entorno de referencia: Python 3.12 con `uv`, `numpy`, `pytest`, `kaggle`, `six` y `kaggle-environments` instalado con `--no-deps` para mantener el entorno ligero.
- VRAM estimada: no aplica (no hay inferencia de red neuronal).
- GPU recomendadas: no aplica.
- ¿Cabe en GPU de consumo? No aplica; se ejecuta en CPU.
- Opciones de despliegue: ejecución local vía `python scripts/run_arena.py` y envío a Kaggle vía `submission.tar.gz`; no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 9,070 ms/paso contra `random` y 9,819 ms/paso contra `first` en el motor `cabt` v2, medidos localmente. Throughput no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes o repositorios comparables para la misma competición, y este repositorio no es un modelo de lenguaje con el que comparar parámetros, contexto o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal entrenada: es un agente heurístico con reglas codificadas manualmente; no generaliza por aprendizaje.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de reutilizarlo en producción.
- Idiomas: solo inglés; la documentación y el código están en inglés.
- El baseline se ha evaluado con solo 10 partidas por oponente, lo que da una muestra pequeña y una incertidumbre estadística alta en las tasas de victoria.
- Depende del motor nativo `cabt` incluido en `kaggle-environments`; cambios de versión del motor o de los enums pueden romper el agente.
- El mazo por defecto es el inicial de 60 cartas; el rendimiento con mazos personalizados no está caracterizado.
- La hoja de ruta (MCTS, clonación de comportamiento, RL) no está implementada según la información disponible; no debe asumirse que exista aprendizaje por refuerzo real.
- Riesgo de alucinación: no aplica al no ser un modelo generativo, pero el agente puede tomar decisiones subóptimas o quedar en bucles si las guardas no cubren todos los casos del motor.
- Restricciones de la competición: los datos de cartas (`EN_Card_Data_R2_full.csv`) deben mantenerse locales y fuera de git según las reglas de Kaggle.

## Enlaces

- Hugging Face: https://huggingface.co/MF180/ptcg-ai-battle-challenge
- Competición de Kaggle: https://www.kaggle.com/competitions/the-pokemon-company-ptcg-ai-battle-challenge-playground
- Librería `kaggle-environments`: no disponible en la información proporcionada (se menciona como dependencia, sin URL)
- Paper, blog, repositorio o demo adicionales: no disponible
