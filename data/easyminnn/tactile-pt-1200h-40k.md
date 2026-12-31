# easyminnn/tactile-pt-1200h-40k

## Resumen

Tactile PT 1200h 40k es un conjunto de checkpoints intermedios de un entrenamiento de pre-entrenamiento táctil realizado por el autor easyminnn sobre la base del modelo Cosmos3-Nano, al que se ha añadido una torre táctil (tactile tower) y que opera sobre latentes UTT. El modelo resuelve la necesidad de disponer de representaciones multimodales que incorporen información de contacto físico (sensores táctiles) junto con el modelado generativo de Cosmos, orientado a robótica y manipulación.

El repositorio publica únicamente checkpoints intermedios del run de pre-entrenamiento en 8 GPU H200, con un total de 638,3 GB y formato de checkpoint distribuido de PyTorch (DCP). Se trata, por tanto, de material de investigación para reanudar o inspeccionar el entrenamiento, no de un modelo listo para producción. No se proporcionan datos sobre licencia propia, idiomas, pipeline ni tamaño de contexto en la información disponible.

La relevancia actual reside en que documenta una receta de pre-entrenamiento táctil a gran escala (1200 horas de datos, 40.000 pasos planificados, batch global 512) sobre una arquitectura generativa tipo Cosmos, lo que resulta útil para equipos que trabajan en modelos fundacionales de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3-Nano con torre táctil adicional (tactile tower), latentes UTT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha de HF; la model card indica que aplica la licencia del modelo base (OpenMDW-1.1) |
| Formato de pesos | PyTorch distributed checkpoint (DCP), 8 shards más fichero `.metadata` |

## Arquitectura y entrenamiento

El modelo parte de la inicialización Cosmos3-Nano y le añade una torre específica para modalidad táctil, trabajando sobre latentes UTT. No se detalla en la información disponible el número de capas, dimensión oculta, mecanismo de atención ni si la torre táctil es un encoder separado o un adaptador acoplado al backbone.

El entrenamiento se ejecutó en 8 GPU H200 con un batch global de 512, una tasa de aprendizaje máxima de 1,4e-5, 2.000 pasos de warmup y un plan de 40.000 pasos bajo el nombre de run `tactile-pt-1200h-t320-h200x8-bs512-40k`. Los checkpoints publicados corresponden a los pasos 10.000, 20.000, 25.000 y 26.000; los dos últimos incluyen optimizador, scheduler y estado del trainer, lo que permite reanudar el entrenamiento. El código de referencia es `jiminlx/cosmos-framework` en el commit `f1a5ad97b024cf31e782407cfcc616a2d3fdb862`, rama `tactile-pretrain-dev`, con pequeños cambios de lanzamiento no commiteados. No se indica si hubo RLHF, DPO u otras fases de alineación; al tratarse de un pre-entrenamiento intermedio, es esperable que no las haya.

## Capacidades

- Modelado de modalidad táctil mediante la torre añadida sobre latentes UTT.
- Capacidades generativas heredadas del backbone Cosmos3-Nano, sin detalle explícito en la información disponible.
- Reanudación de entrenamiento desde los checkpoints de los pasos 25.000 y 26.000, con optimizador, scheduler y trainer incluidos.
- Inspección de estados intermedios de pre-entrenamiento para estudios de convergencia y ablaciones.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Reanudar el pre-entrenamiento táctil: cargar `iter_000026000` en la carpeta `checkpoints/` del run junto a un `latest_checkpoint.txt` con ese identificador y lanzar la misma configuración (`config.yaml` incluida en el repo) en 8 GPU, lo que permite continuar desde el paso 26.000 sin reiniciar el entrenamiento.
- Investigación en representaciones táctiles: usar los checkpoints de los pasos 10.000, 20.000, 25.000 y 26.000 para comparar la evolución de las representaciones latentes UTT a lo largo del entrenamiento y medir el efecto de la torre táctil.
- Experimentos de ablación sobre la inicialización: al partir de Cosmos3-Nano, el checkpoint permite estudiar cómo cambia el comportamiento del backbone al añadir la modalidad táctil frente al modelo base sin entrenar.
- Desarrollo de modelos fundacionales para robótica: equipos que necesiten incorporar señales de contacto físico en políticas o modelos de manipulación pueden partir de esta receta de pre-entrenamiento de 1200 horas como referencia reproducible.
- Reproducción de recetas de entrenamiento distribuido: el run documenta hiperparámetros concretos (batch 512, LR 1,4e-5, 2.000 pasos de warmup, 8 GPU H200), útil para calibrar configuraciones equivalentes en clústeres propios.
- Auditoría de checkpoints intermedios: los checkpoints de los pasos 25.000 y 26.000 incluyen estado completo de optimizador y scheduler, lo que facilita analizar la dinámica de entrenamiento y la estabilidad del run.
- Base para fine-tuning posterior: aunque el repositorio no publica un modelo final, los checkpoints intermedios pueden servir como punto de partida para ajustes específicos en tareas táctiles una vez validada la convergencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El entrenamiento documentado se ejecutó en 8 GPU H200; no se indica el consumo de VRAM por GPU.
- El repositorio ocupa 638,3 GB en disco, repartido entre cuatro checkpoints en formato DCP con 8 shards cada uno más `.metadata`; el almacenamiento necesario para cargar un checkpoint completo debe contemplar el tamaño de los 8 shards.
- No se proporciona información sobre VRAM para inferencia, GPU recomendadas para inferencia ni si el modelo cabe en GPU de consumo.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI); el formato DCP de PyTorch distribuido no es directamente compatible con estos servidores sin conversión previa.
- No se conocen datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tactile PT 1200h 40k | no disponible | no disponible | no disponible en HF; aplica OpenMDW-1.1 del modelo base | Checkpoints intermedios en HF (638,3 GB) | Pre-entrenamiento táctil sobre Cosmos3-Nano con torre táctil |
| Cosmos3-Nano | no disponible | no disponible | OpenMDW-1.1 (según la model card) | no disponible en la información proporcionada | Modelo base empleado para la inicialización |
| Otros modelos táctiles comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre alternativas en la búsqueda realizada |

## Limitaciones y advertencias

- Son checkpoints intermedios (pasos 10.000 a 26.000 de un plan de 40.000), no un modelo final convergido; su comportamiento en tareas reales no está validado.
- El formato DCP de PyTorch distribuido requiere la infraestructura de Cosmos Framework para su carga; no es un formato estándar de inferencia.
- La licencia no figura en la ficha de Hugging Face; la model card remite a OpenMDW-1.1 del modelo base, por lo que conviene verificar las condiciones de uso comercial antes de cualquier despliegue.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para tareas de texto o conversacionales.
- No hay benchmarks publicados, por lo que no es posible comparar su rendimiento con alternativas.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible; al tratarse de un modelo multimodal de pre-entrenamiento, estos riesgos no están caracterizados.
- El código asociado incluye cambios de lanzamiento no commiteados, lo que puede dificultar la reproducción exacta del run.
- El tamaño del repositorio (638,3 GB) implica costes significativos de almacenamiento y ancho de banda para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/tactile-pt-1200h-40k
- Código de referencia: `jiminlx/cosmos-framework`, commit `f1a5ad97b024cf31e782407cfcc616a2d3fdb862`, rama `tactile-pretrain-dev` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
