# int3/zeroberry

## Resumen

Zeroberry (`v1.0` / `NWL23`) es un sistema de inteligencia artificial para el juego de tablero tipo Scrabble desarrollado por el usuario int3 y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo entrenado estrictamente desde cero mediante self-play y aprendizaje por refuerzo, sin tablas de evaluación KLV2, sin heurísticas estáticas de equity y sin características estratégicas diseñadas a mano. El sistema se compone de seis checkpoints de redes neuronales en PyTorch que cubren tres roles: una red de propuesta (`Q`-network), un evaluador de estados posteriores (`AS`-network) con ensemble de tres miembros, y una red de creencia sobre el atril del oponente (`belief`).

El modelo está especializado en el lexicón inglés `NWL23` y resuelve el problema de la toma de decisiones en juegos de tablero con información imperfecta, donde el jugador no conoce las fichas del oponente. Su relevancia radica en que demuestra que es posible alcanzar un rendimiento competitivo frente a bots clásicos como `HastyBot` o `MacondoZig` sin utilizar conocimiento previo del dominio, lo que lo convierte en una referencia metodológica para investigación en RL y self-play aplicado a juegos de tablero.

La arquitectura es de tipo transformer ligero con redes de 4 y 10 capas y dimensiones de 192 y 256, con un footprint total de pesos de 130,75 MB. El repositorio ocupa 0,1 GB y no incluye el lexicón `NWL23.kwg`, que está protegido por derechos de autor de NASPA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ligero (redes `ZeroBerryQNet` de 4 capas con `d=192` y `ZeroBerryASNet` de 10 capas con `d=256`); red de creencia con mezcla DP multiset `M=4` |
| Parametros totales | 21.818.164 (suma de los seis checkpoints: 1.785.088 + 3 x 7.152.823 + 3.789.519 + 1.785.088) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (pesos en PyTorch `.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | Ingles (lexicon `NWL23`); no disponible para otros idiomas |
| Licencia | MIT (pesos y codigo Python; `csrc/` en el repositorio de GitHub enlaza con MAGPIE bajo GPL-3.0) |
| Formato de pesos | PyTorch (`.pt`) y ficheros JSON de calibracion y manifiesto |

## Arquitectura y entrenamiento

Zeroberry se compone de varias redes neuronales especializadas que cooperan en la toma de decisiones. La red de propuesta `Q` (`ZeroBerryQNet`, 4 capas, `d=192`, 1.785.088 parametros) genera candidatos de jugada. El evaluador de estados posteriores `AS` (`ZeroBerryASNet`, 10 capas, `d=256`, 7.152.823 parametros) se despliega como ensemble de tres miembros (`a`, `b`, `c`) para reducir varianza en la evaluacion. La red de creencia (`M=4` DP multiset mixture, 3.789.519 parametros) modela la distribucion sobre las fichas del atril del oponente, y va acompanada de un observador contrafactual `Q` de 1.785.088 parametros. El fichero `tau-calibration.json` contiene la calibracion `tau(b)` obtenida por split-half en self-play, con valores `[0.0098, 0.0176, 0.0341, 0.0861]`.

El entrenamiento se realizo integramente mediante self-play con aprendizaje por refuerzo, sin tablas KLV2, sin heuristica estatica de equity y sin caracteristicas estrategicas artesanales. Los checkpoints provienen de distintas generaciones y rondas de entrenamiento (Rung 7, generaciones 10, 11 y 12), lo que indica un proceso iterativo de mejora. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, ya que no se trata de un modelo de lenguaje. Las innovaciones destacables son el uso de un evaluador en ensemble, la red de creencia sobre informacion oculta y el modo de busqueda completo con belief, que combina busqueda y modelado del oponente.

## Capacidades

- Generacion de jugadas de Scrabble sobre el lexicón `NWL23` (ingles) mediante redes de propuesta y evaluacion.
- Evaluacion de estados de tablero con el ensemble `AS` de tres miembros.
- Modelado de la incertidumbre sobre el atril del oponente mediante la red de creencia (`M=4` DP multiset mixture).
- Modo de busqueda completo con belief (`Full Search + Belief`), que integra busqueda y creencia para seleccionar jugadas.
- Modo single-pass (`Q + AS ens3 + TTA` y `Q + AS-a + TTA`) sin busqueda, para inferencia de baja latencia.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues; es un sistema especifico de juego de tablero.

## Casos de uso

- Investigacion en self-play y RL: el modelo sirve como referencia reproducible para estudiar como el self-play sin priors alcanza rendimiento competitivo en juegos de informacion imperfecta, gracias a su codigo abierto y sus checkpoints publicados.
- Evaluacion de bots de Scrabble: los checkpoints pueden enfrentarse a bots clasicos como `MacondoZig` o `HastyBot` para medir win rate y spread en condiciones controladas, usando los seeds pareados del benchmark.
- Desarrollo de motores de juego con informacion oculta: la red de creencia y el observador contrafactual son utiles para investigar modelado de oponentes en juegos de cartas o tablero con informacion privada.
- Inferencia de baja latencia en produccion: el modo single-pass (`Q + AS-a + TTA`) alcanza 36,9 juegos/s en una H100 frente a `HastyBot`, adecuado para servicios que necesitan respuestas rapidas sin busqueda.
- Entrenamiento de agentes mediante self-play: el codigo y los checkpoints permiten continuar el entrenamiento o adaptar la metodologia a otros lexicones o variantes del juego.
- Benchmarking de hardware: los modos de busqueda completo y single-pass permiten medir latencia y throughput en distintas GPU (H100, A100, consumer) para comparar configuraciones de despliegue.

## Benchmarks y rendimiento

| Modo | Oponente | Pares (partidas) | Win rate | Spread | Latencia media / p50 |
|---|---|---:|---:|---:|---:|
| Full Search + Belief (`v1.0`) | `MacondoZig v1.0.2 bestbot-infer` (infer=200, trunc=0/68.486) | 4.096 (8.192) | 51,61% ± 0,83% (+3,78σ, p=0,00015) | +1,65 ± 1,42 (+2,28σ) | 16,9 s / 8,2 s (vs 40,9 s / 41,6 s) |
| Single-Pass (`Q + AS ens3 + TTA`, sin busqueda) | `macondo-tf` (9,6M, zero EG) | 4.000 (8.000) | 51,69% ± 0,83% (+3,98σ) | +3,87 ± 1,46 (+5,19σ) | 54,6 ms / 43,1 ms (vs 77,8 / 58,0 ms) |
| Single-Pass Primary (`Q + AS-a + TTA`, sin busqueda) | `HastyBot` (KLV2) | 10.000 (20.000) | 58,27% ± 0,55% | +13,48 ± 0,96 | 36,9 juegos/s (1x H100) |
| Single-Pass Primary (`Q + AS-a + TTA`, sin busqueda) | `Greedy` | 10.000 (20.000) | 73,37% ± 0,54% | +52,72 ± 1,02 | 48,5 juegos/s (1x H100) |

Todas las evaluaciones usan seeds pareados sobre `TEST_SEED = 42` estrictamente held-out, con lexicón `NWL23` y sin priors KLV2 ni estaticos.

## Requisitos de hardware

- VRAM estimada para inferencia: el footprint total de pesos es de 130,75 MB; en precision completa y con overhead de activaciones, cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM.
- GPU recomendadas: H100 para los benchmarks publicados (36,9 juegos/s en single-pass frente a `HastyBot`); A100 o RTX 4090 son suficientes para inferencia y entrenamiento ligero.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, 4070, 4090) dado el tamano reducido de los checkpoints.
- Opciones de despliegue: el codigo es Python/PyTorch y se descarga via `scripts/download_weights.py --revision v1.0` desde el repositorio de GitHub; no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: en single-pass, 54,6 ms de media (p50 43,1 ms) frente a `macondo-tf` y 36,9 juegos/s en una H100 frente a `HastyBot`; en busqueda completa, 16,9 s de media (p50 8,2 s) frente a `MacondoZig`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeroberry `v1.0` | 21,8M (total, seis checkpoints) | No disponible | 51,61% vs `MacondoZig`; 58,27% vs `HastyBot`; 73,37% vs `Greedy` | MIT (pesos y codigo; `csrc/` GPL-3.0) | Hugging Face y GitHub |
| `MacondoZig v1.0.2 bestbot-infer` | No disponible | No disponible | Oponente de referencia en el benchmark | No disponible | No disponible en la informacion |
| `macondo-tf` | 9,6M | No disponible | Oponente en single-pass (51,69% para Zeroberry) | No disponible | No disponible en la informacion |
| `HastyBot` | No disponible | No disponible | Oponente clasico con KLV2 (58,27% para Zeroberry) | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- El lexicón `NWL23.kwg` esta protegido por derechos de autor de NASPA y no se incluye en el repositorio; sin el, el modelo no puede ejecutarse sobre el lexicón para el que fue entrenado.
- El modelo solo esta entrenado para ingles (`NWL23`); no soporta otros idiomas ni otros lexicones sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni soporta tool calling, agentes o vision.
- El modo de busqueda completa tiene latencia alta (16,9 s de media, p50 8,2 s), lo que limita su uso en escenarios de tiempo real.
- El rendimiento frente a `MacondoZig` es ajustado (51,61% ± 0,83%, spread +1,65), por lo que la ventaja es estadisticamente significativa pero pequena.
- La licencia MIT cubre pesos y codigo Python, pero `csrc/` en el repositorio de GitHub enlaza con MAGPIE bajo GPL-3.0, lo que puede afectar a la distribucion de binarios derivados.
- No se dispone de informacion sobre sesgos, alucinacion ni comportamiento fuera de la distribucion de entrenamiento; al ser un sistema de juego, el riesgo de alucinacion se traduce en jugadas suboptimas o invalidas.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/int3/zeroberry
- GitHub: https://github.com/int3/zeroberry
- README de GitHub: https://github.com/int3/zeroberry#readme
- Descarga de pesos: `scripts/download_weights.py --revision v1.0` (en el repositorio de GitHub)
