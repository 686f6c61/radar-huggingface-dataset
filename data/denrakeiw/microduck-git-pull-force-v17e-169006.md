# DenRakEiw/microduck-git-pull-force-v17e-169006

## Resumen
Modelo de política robótica (`pipeline: robotics`) para el robot caminante MicroDuck de Pollen Robotics, publicado en Hugging Face por el usuario DenRakEiw como `microduck-git-pull-force-v17e-169006`. Se trata de un modelo de aprendizaje por refuerzo (RL) importado a formato ONNX (`policy.onnx`) con un `manifest.json` conforme al esquema 2 del manifiesto de políticas de MicroDuck. La política es de tipo "perpetua": ejecuta una marcha o gait hasta que se le indica lo contrario, y espera observaciones de 61 dimensiones y produce 14 acciones a 50 Hz.

No es un modelo de lenguaje: sus tags lo clasifican como `microduck`, `onnx`, `robotics` y `reinforcement-learning`, y su modelo base es `alinalabaz/microduck-tug-rating-v27`, del que es un finetune/remix. Según la model card, está pensado solo para simulación ("Simulation only, not for a real robot"). El paquete combina dos componentes: una red de "cup" entrenada por self-play y un conjunto de cinco "rating bouts" fijos (tapes de acción) procedentes de una cadena de colaboraciones previas (alinalabaz, jrubiosainz, GinDuck). El modelo declara una puntuación de referencia de 169,00658 cm, que da nombre a la versión.

El repo tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 26 de diciembre de 2026. La ficha resulta relevante porque documenta un ejemplo de entrenamiento colaborativo y de remezcla de políticas RL en el ecosistema open source de robótica de bajo coste (MicroDuck), con un flujo de exportación a ONNX y despliegue vía `robotctl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (RL) para control robótico; red de cup entrenada por self-play más cinco "rating bouts" de tapes de acción fijas; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; política estado→acción con observación de 61 dimensiones y 14 acciones a 50 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento
La model card describe el artefacto como un combinado con dos partes dentro de un mismo archivo: (1) una red de "cup network", de autoría propia, entrenada mediante self-play y promediada a partir de checkpoints propios, usada en todos los "cup bouts"; y (2) cinco "rating bouts" que son tapes de acción fijas, remezcladas de trabajos previos de la comunidad. La descripción no detalla la topología neural (capas, activaciones, tamaño de red), pero sí establece la interfaz operativa: entrada de observación de 61 dimensiones con normalizador incrustado en el ONNX (por tanto, se deben alimentar observaciones en bruto) y salida de 14 acciones a 50 Hz.

El entrenamiento de la red de cup proviene del repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. En cuanto a los bouts fijos, la card indica que las semillas 1 y 5 (169,05676 y 168,55764 cm) parten de los bouts de `alinalabaz/microduck-tug-rating-v27` (169,05675 y 168,55749 cm) y se mejoraron mediante búsqueda local; la semilla 4 (169,46796 cm) es el bout de esa entrada v27 sin cambios; la semilla 2 (169,12675 cm) procede de `DenRakEiw/microduck-git-pull-force-v17c-169006`; y la semilla 3 (168,82380 cm) coincide con la de `alinalabaz/microduck-tug-rating-v25`. La card atribuye la mejora de las cintas de forma alternada a jrubiosainz, alinalabaz y DenRakEiw, y traza ancestros hasta `alinalabaz/tug-rating-v20` a `v26`, `jrubiosainz/microduck-tug-r26-ef18844f`, `r27-8ad6477d`, `tug-cup8-a66-g66-centre`, `tug-cup7-rocm-2c9884b2` y `tug-cup7-rocm-5a2c67fd`. La card declara que no se usa ninguna red de esas entradas anteriores.

## Capacidades
- Ejecución de una marcha (gait) perpetua: la política se carga en un slot de política y se ejecuta hasta que se le indique lo contrario.
- Bucle de control a 50 Hz con observación de 61 dimensiones y acción de 14 dimensiones, apta para el robot MicroDuck.
- Interpretación de observaciones en bruto: el normalizador va incrustado en `policy.onnx`.
- Despliegue gestionado mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17e-169006`.
- Componente de juego competitivo (Tug of War / "cup") mediante red entrenada por self-play.
- Reproducción determinista de cinco bouts de rating fijos optimizados por búsqueda local comunitaria.
- Formato ONNX portable con manifiesto versionado (esquema 2).
- No dispone de capacidades de generación de texto, visión, audio ni tool calling; no es un modelo de lenguaje.

## Casos de uso
- Validación de políticas en simulación: cargar el modelo en un entorno simulado para reproducir los cinco rating bouts y medir distancias (168,82 a 169,47 cm) antes de invertir tiempo en entrenamiento propio.
- Línea base para entrenamiento RL: usar la red de cup entrenada por self-play como punto de partida o referencia en experimentos sobre `pollen-robotics/microduck_rl`, dado que es un finetune de `alinalabaz/microduck-tug-rating-v27`.
- Evaluación de marchas (gaits) en el robot MicroDuck: ejecutar la política perpetua con `robotctl policy load` en un slot para observar el comportamiento de la marcha a 50 Hz sobre el hardware, asumiendo que la card restringe su uso a simulación.
- Reproducción de resultados de la comunidad: el inventario de seeds y tapes permite auditar qué parte del rendimiento proviene de cada versión previa (v17c, v27, v25, r30) y repetir los bouts.
- Investigación en aprendizaje multiagente y remezcla de políticas: emplear el modelo como caso de estudio de cómo cadenas de autores combinan una red propia con tapes ajenas optimizadas por búsqueda local.
- Pipeline de control robótico de bajo coste: integrar el ONNX en un bucle de control de 50 Hz con normalización incrustada, útil para prototipos de robótica educativa con Placo/Pollen y el robot MicroDuck.
- Benchmarking de acciones tape frente a redes neuronales: comparar la parte tape fija con la red de cup en los mismos bouts para cuantificar la contribución de cada componente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K, etc.), por tratarse de una política robótica. La única métrica reportada en la model card son las distancias de los cinco "rating bouts" de la política:

| Componente | Valor |
|---|---|
| Resultado global (nombre de la versión) | 169,00658 cm |
| Semilla 1 | 169,05676 cm (mejorada por búsqueda local sobre v27: 169,05675 cm) |
| Semilla 2 | 169,12675 cm (de git-pull-force-v17c-169006) |
| Semilla 3 | 168,82380 cm (igual a alinalabaz/microduck-tug-rating-v25) |
| Semilla 4 | 169,46796 cm (sin cambios respecto a v27) |
| Semilla 5 | 168,55764 cm (mejorada sobre v27: 168,55749 cm) |

No hay datos de latencia, throughput, MMLU u otras métricas de tarea porque el modelo no corresponde a esa categoría.

## Requisitos de hardware
- No se especifican requisitos de VRAM en la model card; el tamaño del repo es 0,0 GB y solo se indica `policy.onnx` con `manifest.json`.
- Al ser una política de observación de 61 dimensiones y acción de 14 a 50 Hz, la inferencia esperada es de baja carga, ejecutable en CPU; la card no proporciona cifras de consumo ni de GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el formato ONNX, previsiblemente puede ejecutarse en runtime de ONNX sobre CPU y GPU convencionales, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: `robotctl` (comando `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17e-169006`) y runtime ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; el único dato temporal es la frecuencia de control de 50 Hz.
- Restricción importante de la card: "Simulation only, not for a real robot".

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad | Métrica / notas |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17e-169006 | Política RL perpetua (61 obs, 14 act, 50 Hz) | alinalabaz/microduck-tug-rating-v27 | no disponible | Hugging Face (0 descargas, 0 likes) | 169,00658 cm; seed 4 igual a v27 |
| alinalabaz/microduck-tug-rating-v27 | Política RL / rating bouts | cadena v20–v26, jrubiosainz r26/r27 | no disponible | Hugging Face | 169,05675 y 168,55749 cm en seeds 1 y 5; 169,46796 cm en seed 4 |
| DenRakEiw/microduck-git-pull-force-v17c-169006 | Política RL / rating bouts | cadena anterior | no disponible | Hugging Face | 169,12675 cm en seed 2 |
| alinalabaz/microduck-tug-rating-v25 | Política RL / rating bouts | cadena anterior | no disponible | Hugging Face | 168,82380 cm en seed 3 |

Las cuatro entradas comparten categoría (políticas RL para MicroDuck de los repositorios de alinalabaz, jrubiosainz y DenRakEiw) y se relacionan por remezcla de bouts. La cantidad de parámetros y la longitud de contexto no aplican o no están disponibles en ninguna de ellas. No se dispone de datos de modelos comparables fuera de esa familia.

## Limitaciones y advertencias
- La model card indica explícitamente "Simulation only, not for a real robot": no se debe cargar en un robot físico sin validación adicional.
- Licencia no disponible: el uso comercial no está autorizado de forma expresa; conviene tratar el artefacto como no redistribuible hasta que el autor publique condiciones.
- Autoría y atribución controvertida: la card reconoce que el modelo es un remix de trabajo de terceros (alinalabaz, jrubiosainz, GinDuck) e incluye una petición de que los autores abran una discusión si tienen objeciones, lo que introduce riesgo de disputa de propiedad y de trazabilidad de uso.
- Procedencia incompleta del entrenamiento: el export ONNX proviene de un checkout con cambios sin confirmar del repo `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`; la reproducibilidad del entrenamiento no está garantizada.
- Las tapes de acción fijas (seeds 1 a 5) son optimizadas por búsqueda local sobre condiciones concretas de los bouts; pueden sobreajustar a esos escenarios y no generalizar a otras tareas.
- No hay información sobre sesgos, alucinación ni idiomas, porque no es un modelo de lenguaje.
- No se ha publicado arquitectura ni número de parámetros; el rendimiento en tiempo real y la robustez a perturbaciones no están caracterizados.
- Las métricas reportadas son distancias de bouts y no resultados de evaluación estándar; no hay tests independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17e-169006
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v27
- Repositorio del robot MicroDuck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL (referenciado en la card): `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (no se incluye URL directa en la información proporcionada)
- Documentación del manifiesto de políticas MicroDuck: `docs/policy-manifest.md` en el repositorio del daemon (no se incluye URL directa en la información proporcionada)
- Entradas citadas: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17c-169006 , https://huggingface.co/alinalabaz/microduck-tug-rating-v25 , https://huggingface.co/jrubiosainz/microduck-tug-r30-1c749083 (enlaces construidos a partir de los identificadores mencionados en la model card)
