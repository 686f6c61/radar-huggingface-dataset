# alinalabaz/microduck-tug-rating-v51

## Resumen

`microduck-tug-rating-v51` es una política de control para el simulador Microduck Arena (modalidad Tug of War), desarrollada por el usuario alinalabaz como entrada para el concurso [Microduck Arena](https://huggingface.co/spaces/pollen-robotics/microduck-arena). Se distribuye como un único archivo ONNX (61 observaciones de entrada, 14 acciones de salida) dentro de la librería `microduck`, con pipeline declarado `robotics`. No es un controlador para un robot real: la propia model card indica explícitamente que su uso es únicamente en simulación.

El modelo combina dos mecanismos: cinco "rating bouts" de lazo abierto que reproducen cintas de acciones previamente grabadas y optimizadas mediante búsqueda local, y una red neuronal afinada por refuerzo (siete ejecuciones consecutivas) que actúa en el resto de combates, incluidos los de copa. Su base es `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`.

Es relevante como ejemplo de optimización de políticas de control de bajo coste mediante remezclas colectivas y búsqueda local: el autor reporta una puntuación de 169,009584 cm, frente a los 169,009550 cm de su versión anterior y los 169,009559 cm del líder al construirlo (`DenRakEiw/microduck-git-pull-force-v17zi-169009`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política en formato ONNX; 61 entradas (observaciones), 14 salidas (acciones), cuatro capas según la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La política se empaqueta como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida. Para los cinco "rating bouts" el modelo funciona en lazo abierto: reconoce el inicio de un combate de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta de acciones correspondiente, indexada por la acción emitida en el paso anterior. Para cualquier otro combate, incluidos los de copa, actúa la red neuronal desde el primer paso, por lo que ninguna cinta llega a dispararse en un combate de copa (cuya semilla es aleatoria y secreta).

La red base proviene de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez parte de `DenRakEiw/microduck-songkran-duck-tug14` (revisión `b4d99d68`): de esta última proceden las capas ocultas y la escala de observación, mientras que rumezhak reajustó la última capa y la media del normalizador. Sobre ese punto de partida, alinalabaz ejecutó siete pases de fine-tuning por refuerzo contra el campo de la copa; este modelo corresponde al séptimo. El ajuste movió las cuatro capas ligeramente (ningún peso en más de 0,09) y dejó intacto el normalizador de observaciones. No se informa del número de tokens ni de composición de dataset porque no se trata de un modelo de lenguaje.

Las cintas de rating proceden de versiones publicadas por terceros (`DenRakEiw/microduck-git-pull-force-v17zh-169009`, `jrubiosainz/microduck-tug-r169-7bcb0965`, `jrubiosainz/microduck-tug-r134-d7d8e28d`, `jrubiosainz/microduck-tug-r79-c0ff0158`) y se refinaron con búsqueda local, con ganancias registradas de entre 0,00000 y 0,00047 cm.

## Capacidades

- Control de política para el simulador Microduck Arena en la modalidad Tug of War.
- Reconocimiento de combates de rating a partir de la pose inicial y reproducción exacta de la cinta de acciones asociada.
- Ejecución de la red afinada de cuatro capas en combates de copa y cualquier otro combate no asociado a una cinta.
- Salida de 14 acciones a partir de 61 observaciones en un único paso de inferencia ONNX.
- Capacidad de combinarse con búsqueda local para refinar cintas de acciones existentes.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: es una política de control numérica.

## Casos de uso

- Competición en Microduck Arena: el modelo es directamente una entrada válida para la modalidad Tug of War de la arena; se despliega como archivo ONNX y compite contra otras políticas con semillas aleatorias en los combates de copa.
- Investigación en optimización de políticas por refuerzo: sirve como caso reproducible de fine-tuning iterativo de una red de cuatro capas frente a un campo de oponentes, documentado con siete pases sucesivos y cambios acotados por peso.
- Evaluación de búsqueda local sobre cintas de acciones: las cinco cintas y sus ganancias (de 0,00000 a 0,00047 cm) permiten medir el retorno marginal de optimizar trayectorias de lazo abierto en un entorno de simulación determinista por semilla.
- Estudio de remezclas colectivas: el modelo documenta la cadena de procedencia de cada componente (quién grabó cada cinta, quién reajustó cada capa) y permite analizar cómo se acumula mejora entre autores sobre una misma base.
- Banco de pruebas para entornos de inferencia ONNX en simulación robótica: con 61 entradas y 14 salidas, la red es adecuada para validar latencias de inferencia de bajo coste dentro de bucles de simulación.
- Docencia y divulgación sobre control por aprendizaje: ejemplo compacto de separación entre política neuronal (combate de copa) y política memorizada (combate de rating), útil para ilustrar el sobreajuste a semillas conocidas.
- Comparación de políticas de tracción: el autor reporta puntuaciones por semilla (169,06990; 169,12687; 168,82381; 169,46933; 168,55801 cm) que permiten comparar esta entrada con las de otros participantes.

## Benchmarks y rendimiento

| Combate de rating | Puntuacion (cm) | Fuente de la cinta | Ganancia de busqueda local (cm) |
|---|---|---|---|
| Semilla 1 | 169,06990 | `DenRakEiw/microduck-git-pull-force-v17zh-169009@b6329752` (169,06943 cm) | +0,00047 |
| Semilla 2 | 169,12687 | `jrubiosainz/microduck-tug-r169-7bcb0965@3b848eee` (169,12687 cm) | +0,00000 |
| Semilla 3 | 168,82381 | `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0` (168,82381 cm) | +0,00000 |
| Semilla 4 | 169,46933 | `DenRakEiw/microduck-git-pull-force-v17zh-169009@b6329752` (169,46933 cm) | +0,00000 |
| Semilla 5 | 168,55801 | `jrubiosainz/microduck-tug-r79-c0ff0158@9dbd36d5` (168,55797 cm) | +0,00004 |

Puntuación global declarada: 169,009584 cm. Comparación indicada en la model card: `tug-rating-v50` del mismo autor (169,009550 cm) y `DenRakEiw/microduck-git-pull-force-v17zi-169009` (169,009559 cm). No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni son aplicables a una política de control.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo declara un tamaño de 0,0 GB y la política se distribuye como un único archivo ONNX de 61 entradas y 14 salidas y cuatro capas, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponibles; una red de este tamaño puede ejecutarse en CPU sin necesidad de GPU. El sufijo `rocm` aparece en algunos modelos base, lo que sugiere ejecuciones previas en entornos AMD ROCm.
- Cabe en cualquier GPU de consumo, por tamaño, aunque no se aportan cifras de consumo concretas.
- Opciones de despliegue: inferencia mediante el runtime ONNX con la librería `microduck`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion (cm) | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v51 | Politica de control ONNX | 169,009584 | ONNX | no disponible | Hugging Face |
| alinalabaz/tug-rating-v50 (mismo autor) | Politica de control ONNX | 169,009550 | ONNX | no disponible | Hugging Face (referencia en la model card) |
| DenRakEiw/microduck-git-pull-force-v17zi-169009 | Politica de control ONNX | 169,009559 | ONNX | no disponible | Hugging Face (referencia en la model card) |
| rumezhak/microduck-tug-cup7-tug14-search-own | Politica base (punto de partida) | no disponible | ONNX | no disponible | Hugging Face (revision `916771bd`) |
| DenRakEiw/microduck-songkran-duck-tug14 | Politica base de la anterior | no disponible | ONNX | no disponible | Hugging Face (revision `b4d99d68`) |

Otras entradas citadas como base en las etiquetas del modelo: `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002` a `v17zh-169009`, `jrubiosainz/microduck-tug-rating-h-27147739`, `r25-2066e92b` y las series `tug-r26` a `tug-r169`.

## Limitaciones y advertencias

- Solo está destinado a simulación: la model card afirma explícitamente que no es un controlador para un robot real.
- La licencia no está indicada en la información disponible, lo que impide confirmar condiciones de uso comercial o redistribución.
- En los combates de rating el comportamiento es memorístico (cintas de lazo abierto): la generalización fuera de las semillas conocidas no está avalada por esos registros.
- En los combates de copa, con semilla aleatoria y secreta, la política que actúa es la red afinada; no se publican métricas de rendimiento específicas para esos combates al margen de la puntuación global.
- El tamaño del repo figura como 0,0 GB y las descargas y "likes" son 0, por lo que no hay evidencia de uso en producción ni de validación independiente.
- La arquitectura de cuatro capas está descrita en texto de la model card sin fichas de capa, número de parámetros ni dimensiones de las capas ocultas; no hay datos de cuantización ni de tolerancia numérica.
- Los cambios de la red respecto a su punto de partida son pequeños (ningún peso en más de 0,09), por lo que la ganancia sobre la base puede ser marginal.
- Al ser un modelo de fecha 2026-12-27, creado y actualizado con segundos de diferencia, no existe historial de estabilidad ni de reproducibilidad documentado al margen de las revisiones citadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v51
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de la anterior: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Cintas de rating citadas: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zh-169009 , https://huggingface.co/jrubiosainz/microduck-tug-r169-7bcb0965 , https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d , https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158
- Leader de referencia al construir la entrada: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zi-169009
