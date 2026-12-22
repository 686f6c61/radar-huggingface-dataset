# glory-hyeok/mg-select-pi0-fast-robocasa-base

## Resumen

`glory-hyeok/mg-select-pi0-fast-robocasa-base` es un checkpoint de un modelo vision-language-action (VLA) para robótica, obtenido mediante ajuste fino de pi0-FAST sobre un subconjunto de RoboCasa con 24 tareas atómicas y 100 demostraciones por tarea. Lo publica el autor `glory-hyeok` como material de soporte del artículo "MG-Select: Verifier-free Test-Time Sampling for Vision-Language-Action Models" (ICLR 2026), que propone una estrategia de muestreo en tiempo de inferencia sin verificador externo para mejorar el éxito de las políticas VLA.

El modelo se distribuye con la librería `openpi` y el pipeline `robotics`, con un tamaño de repositorio de 10,9 GB. Su relevancia radica en que sirve como referencia reproducible para evaluar técnicas de test-time sampling en manipulación robótica, aunque el propio autor advierte que este checkpoint no es el que respalda las tablas del artículo, por lo que sus resultados pueden diferir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0-FAST (derivada de PaliGemma) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto general) |
| Licencia | Gemma Terms of Use (derivado de Gemma) |
| Formato de pesos | `params/` (pesos EMA escritos por el script de entrenamiento); assets JSON de normalización y vocabulario de acciones |

## Arquitectura y entrenamiento

El modelo es un ajuste fino estándar de pi0-FAST, una arquitectura VLA que combina un backbone de visión-lenguaje derivado de PaliGemma con una cabeza de predicción de acciones discretizadas mediante tokens FAST. El entrenamiento se realizó con la configuración `pi0_fast_robocasa_100demos` del código liberado, partiendo de `pi0_fast_base` y deteniéndose en el paso 4999. Los datos provienen del conjunto `lerobot_robocasa/robocasa_kitchen_24tasks_100demos`, construido con el script `examples/robocasa/make_robocasa_subset.py`, que cubre 24 tareas atómicas de cocina con 100 demostraciones cada una. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

Una innovación técnica destacable es el uso de un vocabulario de 1487 tokens de acción FAST (los que aparecen en el conjunto RoboCasa de 300 demostraciones), sobre el que MG-Select calcula puntuaciones de confianza para seleccionar muestras en tiempo de inferencia. El modelo se acompaña de estadísticas de normalización (`assets/robocasa_100demos/norm_stats.json`) y del vocabulario de acciones (`assets/robocasa_300demos/action_vocab.json`).

## Capacidades

- Generación de acciones robóticas discretizadas a partir de observaciones visuales y de lenguaje (visión-lenguaje-acción).
- Ejecución de tareas de manipulación en entornos de cocina simulados (RoboCasa v0.2 con robosuite).
- Soporte de decodificación greedy y de muestreo MG-Select (best-of-N con temperatura 0,5 y referencia textual a temperatura 4,0).
- Integración con el ecosistema `openpi` mediante `scripts/serve_policy.py`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni razonamiento textual fuera del bucle de control robótico.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de políticas VLA en simulación: el modelo sirve como política base para reproducir los experimentos de MG-Select en RoboCasa v0.2, permitiendo comparar decodificación greedy frente a muestreo best-of-N con el mismo checkpoint.
- Investigación en test-time sampling: al ser un checkpoint reproducible con configuración y datos públicos, se puede usar para estudiar cómo el muestreo en inferencia afecta la tasa de éxito en tareas de manipulación sin necesidad de entrenar desde cero.
- Desarrollo de pipelines de robótica en `openpi`: el script `serve_policy.py` permite desplegar la política como servidor y conectarla a un cliente de benchmark, útil para integrar el modelo en flujos de evaluación automatizados.
- Benchmarking de manipulación en cocina: las 24 tareas atómicas con 100 demostraciones permiten medir el rendimiento en tareas de pick-and-place y tareas generales bajo texturas generativas y semilla de entorno fija.
- Punto de partida para ajuste fino adicional: al estar construido sobre `pi0_fast_base`, puede reentrenarse con el código liberado para otras configuraciones de datos o escalas de demostraciones (por ejemplo, 300 demostraciones).
- Reproducibilidad académica: sirve para verificar los resultados del artículo y como referencia para comparar variantes (existe la variante `mg-select-pi0-fast-robocasa-joint`).

## Benchmarks y rendimiento

| Metodo | Tasa de exito (%) |
|---|---|
| Greedy decoding | 16,5 / 42,1 |
| MG-Select (N=4) | 23,2 / 44,0 |

Datos del checkpoint: 24 tareas x 50 episodios, texturas generativas, semilla de entorno 7; la tasa de éxito se reporta como tareas de pick-and-place / todas las tareas; MG-Select promediado sobre tres semillas de política. Simulador: RoboCasa v0.2 con robosuite `3cacd1d` + `232ce7d`. El autor advierte que este checkpoint no es el que respalda las tablas del artículo, por lo que los resultados pueden diferir de los publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 10,9 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `openpi` mediante `scripts/serve_policy.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mg-select-pi0-fast-robocasa-base | no disponible | no disponible | Greedy 16,5/42,1; MG-Select 23,2/44,0 | Gemma Terms of Use | Hugging Face, openpi |
| mg-select-pi0-fast-robocasa-joint | no disponible | no disponible | no disponible | Gemma Terms of Use | Hugging Face |
| pi0-FAST base | no disponible | no disponible | no disponible | Gemma Terms of Use | openpi |

No se dispone de datos comparativos adicionales frente a otras políticas VLA (por ejemplo, OpenVLA o RT-2) en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no es el que respalda las tablas del artículo; los resultados pueden diferir de los publicados.
- Riesgo de sobreajuste al conjunto de 24 tareas y 100 demostraciones por tarea; la generalización a otras tareas o entornos no está documentada.
- El rendimiento reportado es bajo en términos absolutos (16,5 % en pick-and-place con decodificación greedy), lo que limita su uso directo en producción.
- Licencia Gemma Terms of Use: restricciones de uso comercial sujetas a los términos de Google; el código asociado es Apache-2.0, pero los pesos son un derivado de Gemma.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio robótico.
- Requiere assets adicionales (`norm_stats.json` y `action_vocab.json`) copiados a `assets/` para que MG-Select funcione correctamente.
- Dependencia de versiones concretas del simulador (RoboCasa v0.2 con robosuite `3cacd1d` + `232ce7d`) para reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-robocasa-base
- Variante joint: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-robocasa-joint
- Paper: https://arxiv.org/abs/2510.05681
- Código: https://github.com/suhyeok-jang/MG-Select
- Project page: https://suhyeok-jang.github.io/MG-Select/
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- OpenReview: https://openreview.net/forum?id=UD4Rw8MOEK
