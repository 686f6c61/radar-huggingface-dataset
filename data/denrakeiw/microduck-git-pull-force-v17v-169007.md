# DenRakEiw/microduck-git-pull-force-v17v-169007

## Resumen

`microduck-git-pull-force-v17v-169007` es una política de control robótico en formato ONNX publicada por el usuario DenRakEiw para el robot Microduck de Pollen Robotics. No es un modelo de lenguaje, sino un controlador de locomoción entrenado por refuerzo que se carga en una ranura de política del demonio `robotctl` y ejecuta un patrón de marcha perpetuo a 50 Hz sobre observaciones de 61 dimensiones y 14 acciones.

El modelo es un finetune derivado de `jrubiosainz/microduck-tug-r84-b7ac35e2` y forma parte de una cadena larga de versiones colaborativas de "tug of war" entre varios autores (jrubiosainz, alinalabaz y DenRakEiw), donde cada iteración refina sutilmente las cintas de acciones de los duelos de rating. Según la propia model card, está destinado únicamente a simulación y no debe desplegarse en un robot real.

Su relevancia es acotada: es un artefacto de nicho dentro del ecosistema de aprendizaje por refuerzo para robótica de bajo coste, con 0 descargas y 0 likes, tamaño de repositorio de 0,0 GB y sin licencia declarada. Sirve como ejemplo del flujo de trabajo colaborativo de políticas Microduck y como pieza de una cadena de experimentos de búsqueda local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo en ONNX (arquitectura de red no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva perpetua, 61-D de observación y 14 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible (exportación ONNX; la normalización de observaciones está integrada en `policy.onnx`) |
| Idiomas soportados | no aplica (modelo robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La ficha no detalla la arquitectura interna de la red: se describe como una política perpetua para Microduck que recibe observaciones de 61 dimensiones y emite 14 acciones a una frecuencia de control de 50 Hz. El autor indica que la normalización de observaciones está horneada en el ONNX, de modo que se alimentan observaciones en bruto. La política se carga mediante `robotctl policy load` en una ranura de política del demonio.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde una copia con cambios sin confirmar. La model card mezcla dos componentes: una red de "copa" propia (red de Tug of War entrenada por auto-juego y promediada a partir de los puntos de control del autor) y cinco "bouts" de rating que son cintas de acciones fijas construidas por remezcla iterativa de trabajos previos de jrubiosainz, alinalabaz y DenRakEiw, refinadas con búsqueda local muy ligera sobre las cintas de versiones anteriores (v17m, v17g, v17u, v17r, v17q, v17o, v17j, entre otras). Según el autor, no se reutiliza ninguna red de esas entradas previas.

## Capacidades

- Control de locomoción robótica perpetua para el robot Microduck: ejecuta un patrón de marcha hasta recibir orden de parada.
- Inferencia en ONNX con observaciones en bruto de 61 dimensiones y 14 acciones a 50 Hz.
- Carga directa en el demonio `robotctl` mediante ranuras de política, con `manifest.json` conforme al esquema 2.
- Comportamiento de "Tug of War" simulado: incluye una red de copa entrenada por auto-juego y cinco cintas de acciones de rating fijas con centimetraje registrado (por ejemplo 169,05842 cm en el seed 1, 169,46836 cm en el seed 4 y 168,55797 cm en el seed 5).
- No ofrece generación de texto, visión, tool calling, capacidades multilingües ni razonamiento multi-paso: es exclusivamente una política de control motor.

## Casos de uso

- Simulación de duelos de Tug of War en el entorno Microduck: el modelo reproduce las cintas de rating y la red de copa para evaluar variantes de políticas sin hardware real.
- Banco de pruebas de búsqueda local de cintas de acción: permite comparar el centimetraje de las cinco cintas frente a las versiones fuente (v16 a v17u) y medir la mejora marginal de cada iteración.
- Investigación sobre entrenamiento por auto-juego en robótica de bajo coste: la red de copa promediada sobre puntos de control sirve como base para estudiar la estabilidad de políticas obtenidas por self-play.
- Registro de artefactos en una cadena de versiones colaborativas: el modelo documenta la procedencia de cada cinta y permite reproducir el linaje desde `alinalabaz/microduck-tug-rating-v20` hasta v40 y desde `jrubiosainz/microduck-tug-r26` hasta r84.
- Validación de integración con `robotctl`: sirve para comprobar la carga de `policy.onnx` y `manifest.json` en una ranura del demonio y verificar que la normalización integrada acepta observaciones en bruto.
- Referencia para políticas "perpetuas": demuestra el patrón de exportación de una política que se ejecuta de forma continua a 50 Hz sin condición de terminación, utilizable como plantilla de integración en pipelines de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. La única métrica reportada es el centimetraje de los cinco bouts de rating: seed 1 con 169,05842 cm, seed 2 con 169,12681 cm, seed 3 con 168,82380 cm, seed 4 con 169,46836 cm y seed 5 con 168,55797 cm. No hay latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se exporta en ONNX y el tamaño del repositorio es de 0,0 GB, lo que sugiere un peso mínimo, pero no se publican cifras de parámetros ni de memoria.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; dado el formato ONNX y el tamaño de repositorio, es plausible su ejecución en CPU o GPU de gama baja, pero no está confirmado.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17v-169007` en el demonio de Microduck; el modelo se distribuye como `policy.onnx` con `manifest.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles; la frecuencia de control objetivo es de 50 Hz, pero no se informa del tiempo de inferencia real.

## Comparativa con modelos similares

| Modelo | Relación | Formato | Métrica de rating | Licencia |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r84-b7ac35e2` | Modelo base del finetune | no disponible | seed 2: 169,12681 cm (mejorado muy ligeramente por búsqueda local) | no disponible |
| `DenRakEiw/microduck-git-pull-force-v17u-169007` | Versión previa del mismo autor | ONNX | seed 4: 169,46836 cm (punto de partida mejorado) | no disponible |
| `alinalabaz/microduck-tug-rating-v43` | Entrada colaborativa previa | no disponible | seed 5: 168,55795 cm (mejorado muy ligeramente) | no disponible |
| `pollen-robotics/microduck` | Ecosistema de destino | Política Microduck | no aplica | no disponible |

## Limitaciones y advertencias

- La model card advierte explícitamente: "Simulation only, not for a real robot". No debe cargarse en hardware físico.
- Licencia no disponible: no se aclara si el uso comercial está permitido; la cadena de modelos fuente tampoco declara licencias.
- La exportación se hizo desde una copia del repositorio con cambios sin confirmar, lo que compromete la reproducibilidad exacta del entrenamiento.
- El modelo incorpora cintas de acciones heredadas de terceros (jrubiosainz, alinalabaz) con permiso implícito y petición de abrir discusión si algún autor se opone; la situación de derechos no está cerrada.
- 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad ni de pruebas independientes.
- No hay datos de parámetros, arquitectura de red ni benchmarks, por lo que no es posible estimar coste de cómputo ni comparar rendimiento con alternativas.
- La procedencia de las cintas de rating es extremadamente enredada (docenas de iteraciones entre autores) y difícil de auditar; un error en una cinta solo se detectaría en simulación.
- Las mejoras declaradas por búsqueda local son "muy ligeras" según el propio autor, con diferencias de centésimas de centímetro, dentro del ruido esperable.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r84-b7ac35e2
- Repositorio del robot: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento (rama `denrakeiw-070`, commit `6c0b5d452`): https://github.com/pollen-robotics/microduck_rl
- Versión previa del mismo autor: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17u-169007
- Entrada previa colaborativa: https://huggingface.co/alinalabaz/microduck-tug-rating-v43
