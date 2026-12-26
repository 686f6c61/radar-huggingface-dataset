# DenRakEiw/microduck-git-pull-force-v17c-169006

## Resumen

`microduck-git-pull-force-v17c-169006` es una política de control por aprendizaje por refuerzo para el robot bípedo de código abierto microduck de Pollen Robotics, publicada por el usuario DenRakEiw en Hugging Face. El modelo no es un modelo de lenguaje: es una política perpetua que gestiona las articulaciones del robot con una observación de 61 dimensiones y 14 acciones a 50 Hz, empaquetada en un único archivo `policy.onnx` con el normalizador de observaciones integrado.

El artefacto combina dos componentes en el mismo archivo: una red de "Cup" (Tug of War) entrenada por auto-juego y promediada a partir de checkpoints propios, y cinco tiras de acciones fijas para los combates de clasificación, procedentes de distintas variantes del ecosistema microduck (incluyendo `jrubiosainz/microduck-tug-r30-1c749083`, `alinalabaz/microduck-tug-rating-v25` y `jrubiosainz/microduck-tug-r26-ef18844f`, entre otros). El resultado declarado es una distancia de 169,00631 cm en el combate de referencia.

Es relevante porque muestra el patrón de publicación de políticas RL pequeñas para robótica de bajo coste: checkpoints derivados por fine-tuning y remezcla de tiras de acciones entre autores, con despliegue directo mediante `robotctl policy load`. Conviene señalar que la propia model card indica explícitamente que es solo para simulación y no para un robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política RL exportada a ONNX) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica; ventana de observación de 61 dimensiones a 50 Hz |
| Tipos de cuantización | No disponible (ONNX sin cuantizar declarada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), con normalizador integrado; `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red (capas, número de parámetros ni tipo de policy network). Lo que sí se documenta es el procedimiento: el repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y el artefacto se exportó desde una copia de trabajo con cambios sin confirmar. La red de la Copa se entrenó mediante auto-juego y posteriormente se promediaron checkpoints propios de iteraciones anteriores (v16, v17 y v17b).

La segunda mitad del archivo son cinco tiras de acciones fijas correspondientes a los combates de clasificación, cada una con su distancia registrada: semillas 1 y 2 (169,05606 cm y 169,12675 cm) proceden de `git-pull-force-v17b-169006`, que partía de `alinalabaz/microduck-tug-rating-v25`; la semilla 3 (168,82380 cm) es idéntica a la de `tug-rating-v25`; la semilla 5 (168,55704 cm) es el combate de `jrubiosainz/microduck-tug-r30-1c749083` sin modificar; y la semilla 4 (169,46791 cm) parte de ese mismo r30 (169,46785 cm) y se mejoró mediante búsqueda local propia. Las tiras se fueron refinando de forma sucesiva por jrubiosainz, alinalabaz y DenRakEiw sobre linajes anteriores (tug-rating-v20 a v24, tug-r26-ef18844f, tug-r27-8ad6477d, tug-cup8-a66-g66-centre y tug-cup7-rocm-2c9884b2/5a2c67fd). No se reutiliza ninguna red neuronal de esas entradas.

## Capacidades

- Control articulado del robot microduck: 61 dimensiones de observación y 14 acciones a 50 Hz, con política perpetua que se ejecuta hasta recibir orden de parada.
- Gestión de un patrón de marcha (gait) cargado en una ranura de política del demonio del robot.
- Ejecución de una política de "Cup" (Tug of War) entrenada mediante auto-juego, activa en todos los combates de Copa.
- Reproducción determinista de cinco combates de clasificación mediante tiras de acciones fijas incluidas en el mismo archivo.
- Normalización de observaciones integrada en el ONNX: se alimentan observaciones en bruto sin preprocesado adicional.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa de políticas de Tug of War en simulación: sirve como referencia de 169,00631 cm para medir si una política nueva mejora el linaje r25/r30 antes de llevarla a un torneo.
- Reproducción de resultados de investigación: al incorporar las tiras exactas de cinco combates y sus distancias, permite verificar de forma reproducible los números publicados por otros autores del ecosistema microduck.
- Punto de partida para fine-tuning adicional: su procedencia desde `microduck-tug-r30-1c749083` con mejoras de búsqueda local lo convierte en base razonable para nuevas rondas de optimización o auto-juego.
- Pruebas de integración del demonio `robotctl`: el comando `robotctl policy load` permite validar el flujo completo de carga de política, ranura y manifiesto en el esquema 2 sin necesidad de entrenar nada.
- Estudio de marchas perpetuas en simulación: la política corre de forma indefinida a 50 Hz, lo que facilita experimentos sobre deriva, estabilidad y consumo de recursos del bucle de control.
- Análisis de remezclas de políticas: el archivo documenta la trazabilidad completa de cada tira de acciones, útil para estudiar cómo se propaga una mejora entre variantes de distintos autores.
- Prototipado de controladores de bajo presupuesto: al ser ONNX de tamaño mínimo (repo de 0,0 GB), se puede ejecutar en hardware muy limitado para experimentar con el bucle de observación-acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la distancia del combate: 169,00631 cm como resultado del ensamblado, con 169,05606 cm (semilla 1), 169,12675 cm (semilla 2), 168,82380 cm (semilla 3), 169,46791 cm (semilla 4) y 168,55704 cm (semilla 5).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único `policy.onnx` de política RL pequeña.
- GPU recomendadas: no disponibles; el modelo no documenta requisitos de aceleración. La carga se realiza vía `robotctl` en el robot o en el entorno de simulación.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño reducido del ONNX, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17c-169006` sobre el demonio de microduck; ejecución de `policy.onnx` mediante runtime ONNX en simulación. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; el bucle de control opera a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Origen | Distancia / resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17c-169006 | Política RL (ONNX) + tiras fijas | Fine-tune y remezcla de `jrubiosainz/microduck-tug-r30-1c749083` | 169,00631 cm | No disponible | Hugging Face, 0 descargas |
| jrubiosainz/microduck-tug-r30-1c749083 | Política RL | Base del modelo actual | 168,55704 cm en la semilla 5 | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v25 | Política RL / rating | Origen de las semillas 1, 2 y 3 del linaje v17b | Tira de la semilla 3 a 168,82380 cm | No disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17b-169006 | Política RL + tiras fijas | Iteración previa del mismo autor | Semillas 1 y 2 a 169,05606 cm y 169,12675 cm | No disponible | Hugging Face |

No hay datos publicados de arquitectura, número de parámetros ni contexto para ninguno de los comparables, por lo que la comparación se limita a la métrica de distancia y a la procedencia.

## Limitaciones y advertencias

- La model card advierte de forma explícita que el modelo es solo para simulación y no debe usarse en un robot real.
- Licencia no disponible: no se puede confirmar el permiso de uso comercial ni la obligación de atribución; conviene contactar con el autor antes de integrarlo en producción.
- El artefacto se exportó desde un checkout con cambios sin confirmar, por lo que la reproducibilidad exacta del entrenamiento no está garantizada.
- La mitad de las tiras de acciones procede de otros autores y de entradas anteriores; el autor indica que, si algún autor objetase, se abra una discusión. Existe un riesgo de disputa de atribución en el linaje.
- El tamaño del repositorio es de 0,0 GB: no hay verificación pública de la integridad de los pesos más allá del propio archivo ONNX.
- El modelo no tiene capacidades de lenguaje, visión ni razonamiento simbólico; cualquier expectativa en ese sentido es incorrecta.
- Los valores de distancia (169,00631 cm) son métricas de un simulador concreto y no son transferibles a otros entornos ni a hardware físico.
- El modelo tiene 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17c-169006
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r30-1c749083
- Repositorio del proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL directa proporcionada)
- Referencias del linaje: `alinalabaz/microduck-tug-rating-v25`, `DenRakEiw/microduck-git-pull-force-v17b-169006`, `jrubiosainz/microduck-tug-r26-ef18844f`, `jrubiosainz/microduck-tug-r27-8ad6477d`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio de microduck (sin URL directa proporcionada)
