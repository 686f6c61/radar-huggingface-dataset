# IKLv7/koikoi-ai

## Resumen

koikoi-ai es un conjunto de agentes de refuerzo para Hanafuda Koi-Koi, un juego de cartas japonés de información imperfecta. Lo desarrolla IKLv7 y se distribuye como tres ficheros `.npz` que contienen los pesos de tres políticas entrenadas mediante PPO (Proximal Policy Optimization) con self-play: un Transformer (`ppo-v1-strong`), una MLP (`ppo-v1-medium`) y otra MLP más débil (`ppo-v1-weak`).

El modelo no es un LLM: es un agente de decisión que recibe una observación de 315 floats (`float32[315]`, `OBS_VERSION = 1`) y emite logits sobre 50 acciones más un valor. Su relevancia radica en que demuestra cómo un Transformer pequeño puede superar a políticas heurísticas (greedy) en un juego de información imperfecta, con inferencia en NumPy puro sin necesidad de PyTorch ni GPU.

Los agentes están pensados para ser usados como oponentes dentro del paquete `koikoi-ai` 1.0.0. La licencia es MIT y los ficheros `ppo-v1-*` se declaran inmutables: las mejoras futuras se publicarán con nuevos nombres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`ppo-v1-strong`) y MLP (`ppo-v1-medium`, `ppo-v1-weak`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada fija de 315 floats por paso) |
| Tipos de cuantizacion | no disponible (pesos en `.npz` de NumPy, sin cuantización declarada) |
| Idiomas soportados | en, ja (documentación y metadatos; el agente no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy) |

## Arquitectura y entrenamiento

El entrenamiento se realizó con PPO en régimen de self-play sobre el entorno `koikoi-ai`, bajo las reglas por defecto (`RuleConfig()`). Cada fichero guarda en su metadata (`meta`) los ajustes de entrenamiento, aunque la model card no detalla hiperparámetros, número de pasos ni tamaño de los datasets de self-play. La observación es un vector `float32[315]` y la salida son 50 logits de acción más un valor escalar, lo que sitúa al agente en el espacio de políticas sobre acciones discretas.

La innovación técnica destacable no está en la arquitectura sino en el protocolo de evaluación: 4.000 partidas de 12 rondas por pareja, con asientos alternados y semillas 0–3999, midiendo tasa de victoria (empates a ½) y diferencia media de puntos por partida. Además, se entrenaron dos "exploiters" (un Transformer y una MLP) durante una hora contra `ppo-v1-strong` exclusivamente, y ninguno logró superarlo, lo que sugiere cierta robustez frente a explotación dirigida.

## Capacidades

- Decisión sobre 50 acciones discretas en Hanafuda Koi-Koi a partir de una observación de 315 floats.
- Política determinista por defecto (acción más probable); muestreo estocástico opcional con `load_agent(name, temperature=1.0, seed=0)`.
- Estimación de valor (value head) además de logits de acción.
- Inferencia en NumPy puro, sin dependencias de PyTorch ni GPU.
- Soporte de dos variantes de arquitectura (Transformer y MLP) y tres niveles de fuerza (`strong`, `medium`, `weak`).
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Oponente integrado en el paquete `koikoi-ai`: se carga con `load_agent("ppo-v1-strong")` y se usa directamente en `KoiKoiGame`, sin infraestructura adicional.
- Evaluación de políticas heurísticas: usar `ppo-v1-strong` como referencia para medir cuánto mejora (o empeora) una nueva heurística frente a greedy y random.
- Entrenamiento de nuevos agentes: servir como oponente fijo durante el self-play o el entrenamiento de un exploiter, gracias a su API determinista y reproducible con semilla.
- Investigación en información imperfecta: entorno controlado y reproducible (semillas 0–3999) para estudiar estrategias de Koi-Koi y comparar arquitecturas Transformer vs MLP.
- Prototipado de interfaces de juego: al ser inferencia NumPy pura, puede embeberse en aplicaciones ligeras o notebooks sin GPU.
- Tests de regresión de reglas: al avisar cuando se usan reglas distintas a `RuleConfig()`, sirve para detectar configuraciones de juego inconsistentes en pipelines de validación.

## Benchmarks y rendimiento

Resultados declarados en la model card (4.000 partidas de 12 rondas por pareja, asientos alternados, semillas 0–3999; tasa de victoria desde el lado del modelo, empates a ½; entre paréntesis, diferencia media de puntos por partida):

| Modelo | Arquitectura | vs greedy | vs random |
|---|---|---|---|
| `ppo-v1-strong.npz` | Transformer | 76,1 % (+26,7 pts) | 99,5 % (+116,8 pts) |
| `ppo-v1-medium.npz` | MLP | 49,2 % (+0,2 pts) | 96,9 % (+82,6 pts) |
| `ppo-v1-weak.npz` | MLP | 25,1 % (−19,6 pts) | 89,7 % (+54,7 pts) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros agentes de Koi-Koi o bajo reglas distintas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la inferencia es en CPU con NumPy y no requiere GPU.
- GPU recomendadas: ninguna; el autor indica explícitamente que no se necesita GPU ni PyTorch.
- Cabe en cualquier equipo con Python y NumPy instalado, incluidos portátiles y entornos sin acelerador.
- Opciones de despliegue: paquete `koikoi-ai` 1.0.0 vía `pip install git+https://github.com/IK-Lv7/koikoi-ai@v1.0.0`, o descarga directa del `.npz` con `huggingface_hub.hf_hub_download` y carga con `load_agent(path)`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes de Koi-Koi ni referencias comparables de la misma categoría. Como referencia interna, el propio conjunto ofrece tres niveles de fuerza:

| Modelo | Arquitectura | vs greedy | vs random |
|---|---|---|---|
| `ppo-v1-strong` | Transformer | 76,1 % (+26,7 pts) | 99,5 % (+116,8 pts) |
| `ppo-v1-medium` | MLP | 49,2 % (+0,2 pts) | 96,9 % (+82,6 pts) |
| `ppo-v1-weak` | MLP | 25,1 % (−19,6 pts) | 89,7 % (+54,7 pts) |

## Limitaciones y advertencias

- Solo funciona bajo las reglas por defecto (`RuleConfig()`); usarlo con otras reglas emite una advertencia y los resultados no están garantizados.
- La observación está ligada a `OBS_VERSION = 1` y a un vector de 315 floats; cambios en el entorno invalidan los pesos.
- Por defecto la política es determinista (acción más probable); para variabilidad hay que pasar `temperature` y `seed` explícitamente.
- Los ficheros `ppo-v1-*` no se actualizarán; las mejoras se publicarán con nuevos nombres, por lo que conviene fijar la revisión (`revision="v1.0.0"`) al descargar.
- El repositorio ocupa 0,0 GB según Hugging Face y no se detalla el número de parámetros ni los hiperparámetros de entrenamiento; la reproducibilidad del entrenamiento no está documentada en la model card.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingües más allá de la documentación en inglés y japonés.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera del protocolo de evaluación descrito.

## Enlaces

- Hugging Face: https://huggingface.co/IKLv7/koikoi-ai
- Repositorio del paquete: https://github.com/IK-Lv7/koikoi-ai
- Versión fijada del paquete: https://github.com/IK-Lv7/koikoi-ai@v1.0.0
