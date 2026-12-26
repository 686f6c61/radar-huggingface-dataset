# jrubiosainz/microduck-tug-r26-ef18844f

## Resumen

`microduck-tug-r26-ef18844f` es una política neuronal en formato ONNX para la modalidad Tug of War de la Microduck Arena, un entorno de simulación de robótica (pipeline `robotics`) impulsado por Pollen Robotics y simulado con MuJoCo. El modelo lo publica el usuario jrubiosainz y no es un controlador para un robot real: su único ámbito de uso es la simulación dentro de la Arena.

Se trata de un "remix" de búsqueda sobre políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit). La política resultante fusiona pesos de 16 modelos base mediante `base_model_relation: merge` y añade una búsqueda propia que modifica únicamente las últimas acciones de cada combate, conservando intactas las 26 primeras. Su relevancia es acotada: sirve como referencia de ingeniería de fusión de pesos y búsqueda sobre políticas de control de robots simulados, no como modelo de lenguaje.

No hay información sobre arquitectura de red, número de parámetros, longitud de contexto ni idiomas: la ficha técnica del repositorio solo documenta resultados de combate y procedencia de los pesos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para control robótico; red neuronal no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se documenta como MoE) |
| Longitud de contexto | no disponible (entorno episódico de control; 26 acciones iniciales fijas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (los pesos merges provienen de fuentes sin licencia declarada; alexhegit declara Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red. El repositorio la identifica como una política neuronal para la tarea Tug of War de Microduck Arena, empaquetada en ONNX y ejecutable con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1. El SHA-256 de la política es `ef18844fdef49e84e07478d6623e3e121ff21eac54c82d8b762d9a1e06299f58`.

El entrenamiento o construcción de la política consistió en una fusión de 16 modelos base (marcada como `merge` en las etiquetas) procedentes de distintos autores, y en una búsqueda posterior que, partiendo del mejor resultado publicado para cada semilla, modifica unas pocas acciones cerca del final de cada combate y acepta el cambio si la puntuación en el código de la Arena mejora. Las 26 primeras acciones de cada combate no se tocan. Todos los combates de copa (cup) los juega la red del modelo `microduck-tug-cup8-a66-g66-centre`, fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez construido sobre `songkran-duck-tug14` de DenRakEiw.

No se documenta ningún proceso de entrenamiento supervisado, RLHF, DPO ni datos de entrenamiento en número de tokens, composición o dominio.

## Capacidades

- Control de política en simulación MuJoCo para la modalidad Tug of War de Microduck Arena.
- Fusión de pesos (`merge`) de 16 modelos base procedentes de varios autores.
- Reproducibilidad verificada: dos procesos independientes en Linux x86_64 sobre el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza (archivo `x86-replay-receipt.json`).
- Búsqueda local sobre acciones finales de combate con validación en el propio código de la Arena.
- No es un controlador para un robot real; no se documenta tool calling, agentes, multilingüismo, visión, audio ni generación de texto.

## Casos de uso

- Participación en Microduck Arena Tug of War: la política se ejecuta sobre el simulador oficial para competir en la modalidad de combate, aprovechando la fusión de pesos y la búsqueda local documentada.
- Reproducción y auditoría de resultados: el SHA-256 y `x86-replay-receipt.json` permiten verificar que la puntuación obtenida es reproducible en el runner oficial.
- Investigación en fusión de políticas: sirve como ejemplo trabajado de cómo combinar pesos de varios autores con `base_model_relation: merge` y evaluar si la combinación mejora la puntuación.
- Búsqueda de acciones terminales en simuladores: el método de modificar solo las últimas acciones y validar en el simulador puede adaptarse a otros entornos MuJoCo con métricas deterministas.
- Benchmarking comparativo de políticas de control: las puntuaciones por semilla (seed) permiten comparar frente a políticas de otros participantes sobre las mismas condiciones iniciales.
- Entrenamiento de futuras políticas por arranque en caliente: partir de una política fusionada de 16 modelos reduce el coste de búsqueda frente a entrenar desde cero en el mismo entorno.

## Benchmarks y rendimiento

Resultados documentados en la model card (medidos en centímetros, un combate por semilla):

| Semilla | Distancia (cm) | Punto de partida | Mejora de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,05407 | `git-pull-force-v17-169005` de DenRakEiw (169,05403) | 0,000048 |
| Seed 2 | 169,12669 | `tug-cup8-a66-g66-centre` de jrubiosainz (169,12659) | 0,000095 |
| Seed 3 | 168,82380 | `tug-rating-v23` de alinalabaz (168,82331) | 0,000483 |
| Seed 4 | 169,46701 | `tug-cup8-a66-g66-centre` de jrubiosainz (169,46693) | 0,000077 |
| Seed 5 | 168,55682 | `tug-cup8` de alinalabaz (168,55677) | 0,000048 |

Media: **169,005677 cm**. No hay resultados de benchmarks estándar de IA (MMLU, HumanEval, GSM8K ni similares) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no disponible; el tamaño del repositorio es 0,0 GB y la política se ejecuta en ONNX Runtime, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1, tal como se usó en el runner 5 de la Arena (Linux x86_64). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el repositorio solo informa de que dos procesos independientes reprodujeron los mismos resultados y trazas.

## Comparativa con modelos similares

| Política | Puntuación de referencia | Origen | Licencia |
|---|---|---|---|
| tug-r26-ef18844f (este modelo) | Media 169,005677 cm | Fusión de 16 pesos + búsqueda propia | No disponible |
| `git-pull-force-v17-169005` (DenRakEiw) | 169,05403 cm en seed 1 | Origen de la semilla 1 | No declarada |
| `tug-rating-v23` (alinalabaz) | 168,82331 cm en seed 3 | Origen de la semilla 3 | No declarada |
| `tug-cup8-a66-g66-centre` (jrubiosainz) | 169,12659 cm en seed 2 y 169,46693 cm en seed 4 | Origen de las semillas 2 y 4 | No declarada |

Los autores de los pesos base son alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit; alexhegit declara Apache-2.0 y el resto no declara licencia.

## Limitaciones y advertencias

- Política exclusivamente de simulación: no es un controlador válido para un robot físico.
- Las mejoras de la búsqueda son marginales (entre 0,000048 y 0,000483 cm) y se concentran en las últimas acciones de cada combate.
- La fusión combina pesos de autores que no han declarado licencia, salvo alexhegit (Apache-2.0). El autor indica que no se ha relicenciado nada y que no se consultó a los autores previos.
- Solo se publican cinco resultados de semilla; el comportamiento fuera de esas condiciones no está documentado.
- No se documentan sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje, pero tampoco hay información sobre robustez ante variaciones del entorno.
- La ausencia de licencia explícita en el propio repositorio impide asumir libertad de uso comercial sin consultar a los autores.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r26-ef18844f
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`
- Modelo base `DenRakEiw/microduck-git-pull-force-v17-169005`
- Modelo base `alinalabaz/microduck-tug-rating-v23`
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`
- Modelo base `alexhegit/microduck-tug-rocm` (Apache-2.0)
