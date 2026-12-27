# DenRakEiw/microduck-git-pull-force-v17zf-169007

## Resumen

`microduck-git-pull-force-v17zf-169007` es una política de control por refuerzo (reinforcement learning) para el robot bípedo de bajo coste microduck de Pollen Robotics, publicada por el usuario DenRakEiw en formato ONNX y con librería `microduck`. No es un modelo de lenguaje: se trata de un controlador de locomoción de tipo "perpetual policy" que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para cargarse en un slot de política del robot mediante `robotctl`.

El modelo es un finetune/remix del checkpoint `jrubiosainz/microduck-tug-r153-5b274b23`, una de las muchas variantes de la familia "Tug of War" (tug) que distintos autores están optimizando de forma iterativa sobre el simulador de microduck. Según la model card, combina dos componentes en un mismo archivo: una red "cup" entrenada por self-play que juega todos los asaltos de copa, y cinco "rating bouts" implementados como cintas de acciones fijas (action tapes) derivadas de búsquedas locales sobre versiones previas de otros autores (jrubiosainz, alinalabaz) y del propio autor.

Su relevancia es acotada y muy específica: documenta una cadena de linaje de checkpoints de RL aplicada a un robot educativo de código abierto, y sirve como ejemplo de competición colaborativa entre autores sobre un mismo entorno de simulación. La model card indica explícitamente que es solo para simulación y no para un robot real. El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y la licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL exportada a ONNX; la model card no describe capas ni tipo de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantizacion | no disponible (pesos en ONNX; normalizador de observación integrado en `policy.onnx`) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red neuronal. Lo que sí se especifica es la interfaz del controlador: observación de 61 dimensiones, 14 acciones y frecuencia de control de 50 Hz, con una política de ejecución perpetua ("runs until told otherwise"). El normalizador de observaciones está embebido en `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto, sin preprocesado adicional.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El componente "cup" se entrenó por self-play y se promedió a partir de checkpoints propios. Las cinco cintas de rating (semillas 1 a 5, con valores de 169,05901 cm, 169,12681 cm, 168,82381 cm, 169,46930 cm y 168,55799 cm) provienen de búsqueda local propia o de bouts heredados sin cambios de otros autores. No se emplea ninguna red de las entradas previas referenciadas, solo sus cintas de acciones. La model card no informa del número de pasos de entrenamiento, tokens, composición de datos ni uso de RLHF/DPO (no aplica en este dominio).

## Capacidades

- Control de locomoción bípeda mediante intervención directa sobre los actuadores: 14 acciones a 50 Hz a partir de 61 observaciones.
- Política perpetua: mantiene la marcha indefinidamente hasta que se recibe una orden de parada o cambio de política.
- Disputa de asaltos de "Tug of War" en simulación mediante la red "cup" entrenada por self-play.
- Ejecución de cinco bouts de rating deterministas mediante cintas de acciones fijas integradas en el archivo.
- Inserción en el firmware del robot como slot de política (`robotctl policy load`).
- No soporta tool calling, function calling, agentes, capacidades multilingües, visión, audio ni generación de texto.

## Casos de uso

- Evaluación comparativa de políticas de locomoción en el simulador de microduck: la política puede cargarse en un slot y enfrentarse a los bouts de referencia para reproducir los valores en centímetros indicados en la model card.
- Reproducción de experimentos de self-play: sirve como checkpoint base para continuar búsquedas locales sobre la red "cup" o sobre las cintas de rating.
- Docencia e investigación en RL aplicado a robótica: al ser un entorno de bajo coste y código abierto, permite estudiar el efecto de mejoras incrementales entre generaciones de checkpoints.
- Benchmarking de la cadena de linaje "Tug of War": útil para auditar qué autor introdujo cada mejora y con qué magnitud (del orden de centésimas de centímetro entre variantes).
- Integración en pipelines de exportación ONNX: el `manifest.json` con esquema 2 y el normalizador embebido permiten validar el formato de políticas del daemon de microduck.
- Simulación de competiciones colaborativas multi-autor: las cintas de acciones fijas se pueden reutilizar como oponentes deterministas en torneos simulados.
- No es adecuado para despliegue en un robot físico: la propia model card advierte que es solo para simulación.

## Benchmarks y rendimiento

La model card no presenta métricas de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.), que no aplican a este dominio. Los únicos valores numéricos publicados son las distancias en centímetros de los cinco bouts de rating, derivados del entorno de simulación de Tug of War:

| Semilla | Origen del bout | Distancia (cm) |
|---|---|---|
| 1 | Remix de alinalabaz/microduck-tug-rating-v47 | 169,05901 |
| 2 | Git-pull-force-v17v-169007 | 169,12681 |
| 3 | jrubiosainz/microduck-tug-r134-d7d8e28d | 168,82381 |
| 4 | Finetune de jrubiosainz/microduck-tug-r153-5b274b23 | 169,46930 |
| 5 | alinalabaz/microduck-tug-rating-v45 | 168,55799 |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la política es de tamaño reducido (apta para CPU).
- GPU recomendadas: no disponible. Para un robot microduck, la inferencia se realiza a bordo con la política cargada por el daemon de `robotctl`, por lo que se asume hardware embebido; la model card no especifica el objetivo de ejecución.
- Compatibilidad con GPU de consumo: no disponible; probablemente irrelevante dado el tamaño del archivo.
- Opciones de despliegue: runtime de política de microduck vía `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zf-169007`, con el archivo `policy.onnx` y el `manifest.json` de esquema 2. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia y throughput: no disponibles; el control opera a 50 Hz, lo que fija un presupuesto de 20 ms por paso como requisito del entorno.

## Comparativa con modelos similares

| Modelo | Relación | Contexto / interfaz | Distancia de referencia | Licencia |
|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17zf-169007` | Este modelo | 61 obs / 14 acciones / 50 Hz | 168,56–169,47 cm (5 bouts) | no disponible |
| `jrubiosainz/microduck-tug-r153-5b274b23` | Modelo base | 61 obs / 14 acciones / 50 Hz | 169,46929 cm (semilla 4) | no disponible |
| `alinalabaz/microduck-tug-rating-v47` | Fuente de la semilla 1 | 61 obs / 14 acciones / 50 Hz | 169,05892 cm | no disponible |
| `alinalabaz/microduck-tug-rating-v45` | Fuente de la semilla 5 | 61 obs / 14 acciones / 50 Hz | 168,55867 cm | no disponible |

Todas las variantes comparten la misma interfaz de política del ecosistema microduck y la misma familia de tareas de competición. Las diferencias entre checkpoints son del orden de centésimas de centímetro, lo que refleja búsquedas locales incrementales más que cambios arquitectónicos.

## Limitaciones y advertencias

- Solo apto para simulación: la model card indica explícitamente que no debe usarse en un robot real.
- Licencia no declarada: no se especifican términos de uso comercial ni de redistribución; conviene consultar al autor antes de reutilizar el artefacto.
- Linaje complejo y dependiente de terceros: el modelo remezcla cintas de acciones de alinalabaz, jrubiosainz y GinDuck; la model card invita a abrir una discusión si algún autor presenta objeciones, lo que señala un posible riesgo legal no resuelto.
- Exportado desde un checkout con cambios sin confirmar, según la propia model card: la reproducibilidad exacta del entrenamiento no está garantizada.
- Metadatos incompletos: sin arquitectura, sin número de parámetros, sin licencia, sin idioma (incluso cuando el campo idiomas no tiene sentido en una política de RL).
- Adopción nula en el momento de la consulta (0 descargas, 0 likes), lo que limita la validación externa.
- Posible sobreajuste a las cintas de rating específicas del simulador: las métricas reportadas son distancias de bouts concretos y no generalizan necesariamente a variaciones del entorno.
- No sustituye a un controlador clásico de locomoción en tareas fuera de las condiciones de simulación descritas; no hay evidencia de robustez ante perturbaciones externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zf-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r153-5b274b23
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Referencia de manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
- Fuentes citadas en la model card: alinalabaz/microduck-tug-rating-v47, alinalabaz/microduck-tug-rating-v45, alinalabaz/microduck-tug-rating-v43, alinalabaz/microduck-tug-rating-v42, alinalabaz/microduck-tug-rating-v41, alinalabaz/microduck-tug-rating-v38, alinalabaz/microduck-tug-rating-v23, jrubiosainz/microduck-tug-r134-d7d8e28d, jrubiosainz/microduck-tug-r121-e6a4763f, jrubiosainz/microduck-tug-r84-b7ac35e2, jrubiosainz/microduck-tug-r79-c0ff0158, jrubiosainz/microduck-tug-r49-0963c7b2, jrubiosainz/microduck-tug-r45-ae0ff665, jrubiosainz/microduck-tug-r36-3bc3b22a, jrubiosainz/microduck-tug-r26-ef18844f, jrubiosainz/microduck-tug-r27-8ad6477d, jrubiosainz/microduck-tug-r30-1c749083, jrubiosainz/microduck-tug-r31-42efc183, jrubiosainz/microduck-tug-r32-ee4ff315, jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd, jrubiosainz's tug-cup8-a66-g66-centre (todas accesibles bajo https://huggingface.co/)
