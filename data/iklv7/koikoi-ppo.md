# IKLv7/koikoi-ppo

## Resumen

`koikoi-ppo` es un conjunto de tres agentes de refuerzo (un Transformer y dos MLP) entrenados con PPO y self-play para jugar a Koi-Koi, una variante del juego de cartas japonesas Hanafuda con informacion imperfecta. Lo desarrolla IKLv7 como parte del proyecto `koikoi-ai` y se publica en Hugging Face bajo licencia MIT, con pesos en formato NumPy (`.npz`) y sin dependencia de PyTorch ni de GPU para la inferencia.

El modelo resuelve el problema de disponer de oponentes con niveles de dificultad calibrados (strong, medium, weak) para el entorno `koikoi-ai`, de modo que desarrolladores e investigadores puedan evaluar agentes propios contra rivales deterministas y reproducibles. Su relevancia es acotada: no es un modelo de lenguaje, sino una politica de juego especializada en un dominio cerrado, con observacion de 315 floats y 50 acciones discretas.

La arquitectura es una red neuronal pequena (Transformer en la variante strong, MLP en medium y weak) que recibe la observacion `float32[315]` y emite logits sobre 50 acciones mas un valor escalar. El repo ocupa 0.0 GB y no se han publicado parametros totales ni longitud de contexto, porque no aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (strong) y MLP (medium, weak) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (observacion fija de 315 floats) |
| Tipos de cuantizacion | no disponible (pesos NumPy float, sin cuantizacion documentada) |
| Idiomas soportados | no aplica (agente de juego; la model card esta en en y ja) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy) |

## Arquitectura y entrenamiento

Los agentes se entrenaron con PPO y self-play sobre el entorno `koikoi-ai` con la configuracion por defecto (`RuleConfig()`). La variante `ppo-v1-strong` usa un Transformer; `ppo-v1-medium` y `ppo-v1-weak` usan perceptrones multicapa. La entrada es la observacion del entorno `float32[315]` con `OBS_VERSION = 1`; la salida son logits para 50 acciones y un valor escalar de estado. La inferencia se ejecuta integramente en NumPy, sin PyTorch ni aceleracion GPU.

Los ajustes de entrenamiento se almacenan en la metadata (`meta`) de cada archivo `.npz`. No se han publicado el numero de tokens, la composicion del dataset ni el numero de pasos de entrenamiento. Como prueba de robustez, el autor indica que entreno dos explotadores (un Transformer y un MLP) durante una hora contra `strong` exclusivamente y ninguno logro superarlo, lo que sugiere una politica razonablemente estable frente a ataques dirigidos.

## Capacidades

- Juego de Koi-Koi con informacion imperfecta: seleccion de acciones sobre 50 posibles a partir de una observacion de 315 floats.
- Tres niveles de dificultad calibrados: strong (Transformer), medium (MLP) y weak (MLP).
- Politica determinista por defecto (argmax de logits); muestreo estocastico opcional con `load_agent(name, temperature=1.0, seed=0)`.
- Inferencia en CPU con NumPy puro, sin dependencias de deep learning.
- Reproducibilidad: semillas de partida y seats alternos documentados en la evaluacion.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Evaluacion de agentes propios en Koi-Koi: usar `ppo-v1-strong` como rival de referencia en benchmarks de investigacion sobre informacion imperfecta, con partidas reproducibles por semilla.
- Entrenamiento de nuevos agentes por self-play: emplear los tres niveles como curriculum (weak, medium, strong) para medir progreso intermedio antes de enfrentarse a `strong`.
- Desarrollo de interfaces de juego: integrar los agentes como oponentes en una aplicacion de Koi-Koi en Python, dado que la inferencia solo requiere NumPy.
- Docencia y divulgacion de RL: ilustrar PPO y self-play en un dominio cerrado, con pesos pequenos y codigo de carga minimo.
- Pruebas de regresion en el entorno `koikoi-ai`: fijar resultados esperados contra `ppo-v1-*` para detectar cambios en reglas o en la implementacion del juego.
- Investigacion sobre explotabilidad: reproducir el experimento del autor entrenando explotadores contra `strong` y comprobar si se mantiene la resistencia observada.
- Demos y torneos locales: organizar enfrentamientos entre agentes comunitarios usando los tres niveles como baseline.

## Benchmarks y rendimiento

Resultados publicados en la model card (4.000 partidas de 12 rondas por par, asientos alternos, semillas 0-3.999; tasa de victoria desde el lado del modelo, empates cuentan 0,5; entre parentesis, diferencia media de puntos por partida):

| Modelo | Arquitectura | vs greedy | vs random |
|---|---|---|---|
| `ppo-v1-strong.npz` | Transformer | 76,1% (+26,7 pts) | 99,5% (+116,8 pts) |
| `ppo-v1-medium.npz` | MLP | 49,2% (+0,2 pts) | 96,9% (+82,6 pts) |
| `ppo-v1-weak.npz` | MLP | 25,1% (−19,6 pts) | 89,7% (+54,7 pts) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros agentes de Koi-Koi de terceros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; la inferencia usa NumPy en CPU.
- GPU recomendadas: ninguna; no se requiere GPU.
- Cabe en cualquier CPU consumer; el cuello de botella sera la logica del entorno, no la red.
- Opciones de despliegue: paquete `koikoi-ai` (instalacion via `pip install git+https://github.com/IK-Lv7/koikoi-ai@v1.0.0`) o carga directa de los `.npz` con `huggingface_hub.hf_hub_download`.
- Latencia y throughput: no disponibles; al ser redes pequenas en NumPy se espera latencia muy baja por accion, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. Los agentes de Koi-Koi con PPO y self-play son poco frecuentes en Hugging Face y el autor no cita alternativas. Como referencia cualitativa dentro del mismo repo, la comparativa interna entre `strong`, `medium` y `weak` se recoge en la seccion de benchmarks.

## Limitaciones y advertencias

- Dominio muy restringido: solo juega a Koi-Koi bajo las reglas por defecto de `koikoi-ai`; usar otras reglas emite una advertencia y puede degradar el rendimiento.
- Determinismo por defecto: sin `temperature > 0`, el agente repite siempre la misma accion ante la misma observacion, lo que puede explotarse en partidas repetidas.
- Sin datos de sesgo ni de alucinacion porque no es un modelo de lenguaje; el riesgo equivalente es la explotabilidad de la politica, mitigada parcialmente por el experimento de explotadores del autor.
- No se han publicado parametros totales, arquitectura detallada ni hiperparametros de entrenamiento fuera de la metadata `meta` de cada `.npz`.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no hay restricciones adicionales documentadas.
- Los archivos `ppo-v1-*` no cambiaran segun el autor; las mejoras se publicaran con nuevos nombres, por lo que conviene fijar la revision (`v1.0.0`) en produccion.
- El repo aparece con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy baja y ausencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/IKLv7/koikoi-ppo
- Repositorio del proyecto: https://github.com/IK-Lv7/koikoi-ai
- Version fijada del paquete: https://github.com/IK-Lv7/koikoi-ai@v1.0.0
