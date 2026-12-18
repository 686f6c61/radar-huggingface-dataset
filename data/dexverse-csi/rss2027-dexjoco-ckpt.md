# Dexverse-CSI/rss2027-dexjoco-ckpt

## Resumen

`Dexverse-CSI/rss2027-dexjoco-ckpt` es un repositorio de checkpoints de investigacion publicado por el usuario Dexverse-CSI, asociado a un conjunto de experimentos denominado RSS2027 cross-dex. No se trata de un modelo de lenguaje generativo al uso, sino de una coleccion de 25 checkpoints finales (sin estado del optimizador) de politicas de robotica de tipo vision-language-action (VLA), almacenados en formato LeRobot y derivados de la familia SmolVLA.

El repositorio agrupa dos bloques: 13 ejecuciones propias bajo la ruta `ours/dexjoco-affordance-guided/` y 12 ejecuciones de comparacion bajo `comparison/dexjoco-smolvla/`. Los nombres de las ejecuciones indican variantes de backbone o configuracion (smolvla-joint, smolvla-xlvla, smolvla-f, smolvla-eh, smolvla-ms18d8), regimenes de ajuste fino (base, base-ft, base-ft-all, aff, aff-ft) y entrenamientos de 20 000 pasos con tamano de lote 128 (`b128-s20k`).

Es relevante ahora porque documenta una linea de trabajo reciente (noviembre-diciembre de 2026) sobre manipulacion bimanual o cross-dex guiada por affordances, un area activa en robotica aprendida. El repositorio ocupa 22,7 GB y no incluye model card con hiperparametros, licencia ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA), familia SmolVLA, formato LeRobot |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

Los checkpoints corresponden a politicas VLA de la familia SmolVLA, que combinan un backbone de vision-lenguaje con un modulo de accion para control robotico. El repositorio no detalla la arquitectura interna, el numero de parametros ni la composicion exacta de las capas. Los nombres de las ejecuciones sugieren variantes de backbone o configuracion (`smolvla-joint`, `smolvla-xlvla`, `smolvla-f`, `smolvla-eh`, `smolvla-ms18d8`) y distintos esquemas de ajuste fino (`base`, `base-ft`, `base-ft-all`, `aff`, `aff-ft`), donde `aff` apunta a un componente de affordance y `ft-all` a ajuste fino completo.

Todos los entrenamientos indican 20 000 pasos con tamano de lote 128 (`b128-s20k`). Las ejecuciones propias se etiquetan con `bw2`, mientras que las de comparacion se etiquetan con `a100`, lo que sugiere dos entornos de computo distintos. No se documenta el numero de tokens, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Los checkpoints se guardan como estado final sin optimizador, lo que reduce el tamano pero impide reanudar el entrenamiento.

## Capacidades

- Generacion de acciones de robot a partir de observaciones visuales y, presumiblemente, instrucciones en lenguaje natural, dado el caracter VLA de la familia SmolVLA.
- Manipulacion bimanual o cross-dex, segun indica el nombre del conjunto de experimentos (cross-dex).
- Variantes guiadas por affordances (`aff`, `aff-ft`) frente a variantes base.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible.
- Capacidades multilingues: no disponible.
- Otras capacidades especiales (vision, audio, etc.): solo vision como entrada de politica; no se documentan otras.

## Casos de uso

- Investigacion en manipulacion bimanual: los checkpoints permiten reproducir o comparar variantes de politica VLA en tareas cross-dex, dado que el repositorio incluye tanto ejecuciones propias como de comparacion.
- Evaluacion de ajuste fino guiado por affordances: las variantes `aff` y `aff-ft` frente a `base` y `base-ft` permiten medir el efecto de la senal de affordance en el rendimiento de la politica.
- Comparativa de backbones VLA: las variantes `joint`, `xlvla`, `f`, `eh` y `ms18d8` permiten contrastar configuraciones de backbone bajo el mismo regimen de entrenamiento (b128-s20k).
- Punto de partida para ajuste fino adicional: al ser checkpoints finales en formato LeRobot, pueden cargarse como inicializacion para nuevos entrenamientos, aunque sin estado del optimizador.
- Reproduccion de experimentos: las rutas completas con marca temporal (`20261128-100241`, etc.) permiten rastrear cada ejecucion y replicar condiciones.
- Integracion en pipelines de robotica con LeRobot: los pesos en formato LeRobot son directamente consumibles por el ecosistema de la libreria para inferencia en robot real o simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 22,7 GB en total, pero repartido entre 25 checkpoints, por lo que el tamano por checkpoint no se indica.
- GPU recomendadas: no disponible. Las ejecuciones de comparacion se etiquetan con `a100`, lo que sugiere que el entrenamiento se realizo en A100.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: formato LeRobot, consumible mediante la libreria LeRobot; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rss2027-dexjoco-ckpt | no disponible | no disponible | no disponible | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (familia base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas VLA (p. ej. OpenVLA, pi0) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin confirmacion del autor.
- Ausencia de model card detallada: no se documentan hiperparametros, dataset, metricas ni procedimiento de evaluacion.
- Checkpoints sin estado del optimizador: no es posible reanudar el entrenamiento desde estos ficheros.
- 25 checkpoints en un unico repositorio de 22,7 GB: el uso requiere seleccionar la subcarpeta concreta; no hay un checkpoint "principal" identificado.
- Riesgo de sobreajuste o resultados no reproducibles: al no publicarse metricas, no puede verificarse el rendimiento de cada variante.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica de forma directa a una politica VLA, pero no se documenta el comportamiento en entornos fuera de distribucion.
- Limitaciones de contexto o idioma: no disponible.
- Caveat de produccion: al ser checkpoints de investigacion sin validacion publicada, no se recomienda su despliegue en produccion sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/rss2027-dexjoco-ckpt
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
