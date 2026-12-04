# bofang1227/Pi05-LIBERO-SFT

## Resumen

Pi05-LIBERO-SFT es un checkpoint de ajuste fino supervisado (behavior cloning) del modelo de politica robotica generalista π0.5 de OpenPI, entrenado especificamente sobre el conjunto de datos LIBERO. Lo publica el usuario bofang1227 como parte del proyecto LoopEngine, cuyo articulo describe un marco de auto-mejora recursiva de politicas roboticas a partir de rollouts de despliegue. Este checkpoint concreto corresponde al estado del modelo tras 5.000 actualizaciones del optimizador y no al resultado final del pipeline de LoopEngine.

El modelo parte de la inicializacion `pi05_base` de OpenPI y realiza un ajuste fino de todos los parametros en JAX. La arquitectura es π0.5, compuesta por un backbone Gemma de 2B parametros y un experto de accion Gemma de 300M, con dtype bfloat16. El entrenamiento cubre las 40 tareas de LIBERO, con 1.693 episodios y 273.465 frames a 10 Hz, y consumio 6 GPU NVIDIA A100 de 80 GB con FSDP.

Su relevancia es acotada: se trata de un checkpoint de investigacion publicado para reproducibilidad del articulo LoopEngine, no de un modelo de proposito general. No incluye informacion de licencia, idiomas ni benchmarks en la model card, y el repositorio pesa 44,7 GB en formato de checkpoint Orbax. Resulta util para quienes trabajen en manipulacion robotica con imitacion y quieran partir de un estado intermedio del entrenamiento sobre LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (transformer con backbone Gemma 2B y experto de accion Gemma 300M) |
| Parametros totales | no disponible (backbone 2B + experto de accion 300M segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (maximo de tokens de entrada 200 en entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint Orbax (parametros en `5000/params/`, estado de entrenamiento en `5000/train_state/`) |

## Arquitectura y entrenamiento

El modelo es una politica visuomotora π0.5 con backbone Gemma de 2B parametros y un experto de accion Gemma de 300M, en bfloat16. La inicializacion es el checkpoint `pi05_base` de OpenPI y el ajuste fino es de parametros completos en JAX. Las observaciones incluyen un prompt de instruccion proveniente de los metadatos del dataset, con entrada de estado discreto deshabilitada y longitud maxima de 200 tokens. El horizonte de accion es 10, con dimension de accion del modelo rellenada hasta 32; el loader usa las acciones del dataset con la transformacion delta extra deshabilitada.

Los datos son `physical-intelligence/libero`, que cubre las 40 tareas con 1.693 episodios y 273.465 frames a 10 Hz. El entrenamiento se ejecuto en 6 GPU NVIDIA A100 80GB SXM4 con FSDP, batch global de 96 (16 por GPU) y 2 workers de carga de datos. Se realizaron 5.000 actualizaciones del optimizador con AdamW (β₁ = 0.9, β₂ = 0.95, ε = 1e−8, weight decay 1e−10, clipping de norma de gradiente a 1.0). El learning rate usa 10.000 pasos de warmup hasta 5e−5 con un schedule coseno de horizonte 1.000.000 pasos y tasa final 5e−5, por lo que este checkpoint queda dentro del warmup. Se aplico EMA con decaimiento 0.999 y semilla aleatoria 7.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones en lenguaje natural, en el dominio de las 40 tareas de LIBERO.
- Ejecucion de politicas de manipulacion entrenadas por imitacion (behavior cloning) sobre demostraciones.
- Condicionamiento por prompt de instruccion proveniente de los metadatos del dataset.
- Prediccion de secuencias de acciones con horizonte 10 y dimension de accion 32.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues, vision general, audio ni modo de pensamiento.
- No se documentan capacidades de generacion de texto, codigo ni matematicas fuera del contexto de la politica robotica.

## Casos de uso

- Reproduccion de resultados de LoopEngine: cargar el checkpoint `5000/` junto con `norm_stats.json` para replicar el estado intermedio del entrenamiento descrito en el articulo y comparar con las cifras publicadas.
- Punto de partida para ajuste fino en LIBERO: usar este checkpoint como inicializacion en lugar de `pi05_base` para experimentos de imitacion sobre las 40 tareas, aprovechando que ya ha visto 5.000 actualizaciones del dataset.
- Evaluacion de politicas de manipulacion: desplegar el modelo en el entorno LIBERO para medir tasas de exito por tarea y analizar el efecto del warmup incompleto en el rendimiento.
- Investigacion en behavior cloning: estudiar como evoluciona la politica con el numero de actualizaciones comparando este checkpoint con estados posteriores del mismo run.
- Base para pipelines de auto-mejora: integrar el checkpoint en el bucle de LoopEngine para generar rollouts de despliegue y alimentar la siguiente iteracion de entrenamiento.
- Analisis de configuracion de entrenamiento: reutilizar la receta (FSDP en 6 A100, batch 96, AdamW con esos hiperparametros) como referencia para reproducir el setup en otros datasets roboticos.
- Docencia y experimentacion en robotica con IA: emplear el checkpoint como ejemplo concreto de politica visuomotora π0.5 ajustada sobre un benchmark estandar de manipulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito en LIBERO ni comparaciones numericas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso 6 GPU A100 de 80 GB con FSDP, lo que sugiere que la inferencia en bfloat16 requiere una GPU con memoria considerable, aunque el checkpoint no documenta el minimo.
- GPU recomendadas: NVIDIA A100 80GB (SXM4), la misma familia usada en entrenamiento; no se documentan pruebas en otras GPU.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: el checkpoint esta en formato Orbax para JAX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a una politica robotica de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi05-LIBERO-SFT | Gemma 2B + experto 300M | no disponible (200 tokens max. en entrenamiento) | SFT sobre LIBERO, 5.000 updates | no disponible | Hugging Face, checkpoint Orbax |
| OpenPI `pi05_base` | Gemma 2B + experto 300M | no disponible | Preentrenamiento base de OpenPI | no disponible | OpenPI (referencia de inicializacion) |
| Otros checkpoints LoopEngine | no disponible | no disponible | Distintos estados del pipeline | no disponible | no disponible |

La comparativa se limita a la inicializacion declarada en la model card, ya que no se proporcionan datos de otros modelos de la misma categoria ni resultados numericos que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Checkpoint intermedio: el learning rate se encuentra dentro del warmup de 10.000 pasos, por lo que el modelo no ha completado el schedule de entrenamiento y su rendimiento puede ser inferior al de un checkpoint final.
- Dominio restringido: entrenado exclusivamente sobre las 40 tareas de LIBERO; no se documenta generalizacion a otros entornos, robots o tareas.
- Sin datos de evaluacion: la model card no reporta tasas de exito ni benchmarks, por lo que no es posible valorar su calidad de forma objetiva.
- Licencia no especificada: no se indica licencia, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no documentados: no se especifica que idiomas soportan los prompts de instruccion.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al tratarse de una politica robotica, el fallo se manifiesta como acciones incorrectas o inseguras en el entorno fisico.
- Formato de pesos especifico: el checkpoint Orbax requiere el ecosistema JAX y las utilidades de OpenPI; no es directamente cargable en frameworks de inferencia de texto convencionales.
- Sin garantias de produccion: es un artefacto de investigacion publicado para reproducibilidad, sin documentacion de robustez, seguridad ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bofang1227/Pi05-LIBERO-SFT
- Paper LoopEngine: https://arxiv.org/abs/2612.06147
- Pagina del proyecto: https://bofangjia.github.io/LoopEngine/
- Codigo: https://github.com/BofangJia/LoopEngine
- Dataset LIBERO: `physical-intelligence/libero` (referenciado en la model card)
