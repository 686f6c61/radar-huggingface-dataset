# HYHero/sgeai-1213-gr00t-n17-extract-phase450

## Resumen

HYHero/sgeai-1213-gr00t-n17-extract-phase450 es un checkpoint de tipo vision-language-action (VLA) derivado de la familia NVIDIA GR00T N1.7 (3B parametros) y del modelo base HYHero/sgeai-1213-gr00t-n17-parts-v4. Lo desarrolla el usuario HYHero y se publica en el Hub el 26 de diciembre de 2026. El modelo esta orientado a una tarea concreta de robotica: la extraccion de piezas antiguas ("old part extraction") en el proyecto piloto Galbot, con tres instrucciones condicionadas por fase y una frecuencia de operacion de 50 Hz.

El checkpoint parte de la arquitectura Gr00tN1d7 construida sobre NVIDIA Cosmos y ha sido ajustado durante 450 actualizaciones desde la iteracion Parts 99k. El repositorio ocupa 9,5 GB e incluye los pesos en safetensors con 3.144.016.000 parametros totales. La model card indica que se han incluido la trazabilidad del entrenamiento y los errores de accion medidos sobre datos retenidos (held-out), mientras que el exito en bucle cerrado (closed-loop) se mide de forma independiente.

Es relevante porque documenta un pipeline de post-entrenamiento de un VLA fundacional de 3B para una manipulacion industrial muy especifica (extraccion por fases a 50 Hz), con informacion de procedencia y metricas de error de accion. La licencia es la NVIDIA Open Model License, con restricciones de uso comercial que conviene revisar. No consta pipeline publicado en el Hub ni idiomas declarados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (NVIDIA GR00T N1.7, construida sobre NVIDIA Cosmos) |
| Parametros totales | 3.144.016.000 (3,14B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponibles en los metadatos |
| Licencia | NVIDIA Open Model License (campo Hub: other) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,5 GB |
| Frecuencia de control | 50 Hz |
| Modelo base | HYHero/sgeai-1213-gr00t-n17-parts-v4 |
| Actualizaciones de ajuste | 450 |

## Arquitectura y entrenamiento

El modelo se basa en Gr00tN1d7, la variante de NVIDIA GR00T N1.7 que a su vez se apoya en NVIDIA Cosmos. Se trata de un modelo vision-language-action de 3,14B parametros de nivel fundacional para robotica, disenado para absorber observaciones visuales, instrucciones en lenguaje y estado del robot y emitir acciones de control. La model card no detalla la composicion de capas, el mecanismo de fusion multimodal ni la configuracion de atencion, por lo que esos aspectos quedan como no disponibles.

El proceso de entrenamiento parte del checkpoint HYHero/sgeai-1213-gr00t-n17-parts-v4 (referido en la model card como "Parts 99k") y aplica 450 actualizaciones de ajuste especificas para el piloto Galbot de extraccion de piezas antiguas. Las instrucciones estan condicionadas por fase (tres fases) y el control se ejecuta a 50 Hz. La model card menciona que se incluyen la trazabilidad del entrenamiento y los errores de accion sobre datos retenidos (held-out), pero no se aportan en el texto disponibles el numero de episodios, la composicion del dataset ni si se empleo RLHF o DPO; estos datos figuran como no disponibles en la informacion proporcionada. El exito en bucle cerrado se evalua por separado, sin que aparezcan sus resultados en la ficha disponible.

## Capacidades

- Generacion de acciones de manipulacion robotica condicionadas por fase (tres instrucciones de fase para la extraccion de piezas antiguas).
- Control a 50 Hz, adecuado para tareas de manipulacion industrial que requieren lazos de control de baja latencia.
- Interpretacion de instrucciones en lenguaje natural combinadas con observaciones visuales (naturaleza VLA heredada de GR00T N1.7 y NVIDIA Cosmos).
- Capacidad de ejecucion en bucle abierto y metrica de error de accion sobre datos held-out segun la model card.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades multilingues concretas (idiomas no disponibles en los metadatos).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Extraccion automatizada de piezas en linea de produccion: el modelo ejecuta las tres fases de extraccion a 50 Hz, lo que permite integrarlo en celdas robotizadas donde el ciclo de control debe mantenerse estable y sincronizado con el actuador.
- Pilotaje industrial del proyecto Galbot: sirve como base para validar el flujo completo de condicionamiento por fases antes de desplegar la politica en celdas reales, aprovechando la trazabilidad del entrenamiento incluida en la model card.
- Analisis de fallos de politica: los errores de accion sobre datos retenidos permiten diagnosticar en que fase se concentran las desviaciones del modelo respecto a las trayectorias de referencia.
- Investigacion en post-entrenamiento de VLA: el checkpoint documenta 450 actualizaciones sobre Parts 99k, lo que lo convierte en una referencia reproducible para estudiar ajustes finos cortos sobre GR00T N1.7.
- Prototipado de politicas de manipulacion en simulacion: al ser un VLA de 3,14B, puede evaluarse en entornos simulados antes de trasladar la politica a hardware fisico.
- Desarrollo de benchmark interno de extraccion: la combinacion de metricas held-out y exito en bucle cerrado permite construir una evaluacion estandarizada de tareas de extraccion entre variantes de GR00T N1.7.
- Integracion en pipelines de robotica industrial con requisitos de frecuencia alta: la tasa de 50 Hz encaja con tareas de pick-and-place y extraccion donde el retardo de inferencia es critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que se han medido errores de accion sobre datos held-out y el exito en bucle cerrado de forma separada, pero no se proporcionan cifras ni tablas comparativas en los datos facilitados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,3 GB solo para pesos (3,14B x 2 bytes), mas overhead de activaciones y buffers; en la practica, entre 8 y 12 GB segun el framework y el tamano de lote.
- VRAM estimada en int8: aproximadamente 3,2 GB de pesos, con overhead adicional; no se dispone de checkpoints cuantizados publicados en el repo.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en servidor; tambien viable en GPUs consumer de gama alta.
- Compatibilidad con GPU consumer: si, en teoria cabe en RTX 3090, RTX 4090 y RTX 5090 en bf16, aunque el rendimiento a 50 Hz depende del framework y del preprocesado visual.
- Opciones de despliegue: no se documentan opciones especificas en la model card; al ser un VLA de robotica, el despliegue tipico seria mediante el repositorio de NVIDIA GR00T y su stack de inferencia, no necesariamente vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La unica referencia es la frecuencia de control objetivo de 50 Hz (20 ms por ciclo).

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia estructural, el modelo es un ajuste fino de HYHero/sgeai-1213-gr00t-n17-parts-v4, que a su vez deriva de la familia NVIDIA GR00T N1.7 (3B parametros) sobre NVIDIA Cosmos. No se conocen cifras de parametros, contexto ni rendimiento de esos modelos en los datos facilitados.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| sgeai-1213-gr00t-n17-extract-phase450 | 3,14B | no disponible | NVIDIA Open Model License | publicado |
| sgeai-1213-gr00t-n17-parts-v4 | no disponible | no disponible | no disponible | modelo base |
| NVIDIA GR00T N1.7 (familia) | no disponible | no disponible | NVIDIA Open Model License | referencia |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La model card no documenta analisis de sesgos.
- Riesgo de alucinacion: no se mide especificamente; al ser un VLA, el fallo relevante es el error de accion (mencionado como metrica held-out pero sin cifras publicadas), no la alucinacion textual.
- Limitaciones de contexto o idioma: los idiomas de lenguaje natural no estan declarados y el contexto no se especifica. El modelo esta especializado en una unica tarea (extraccion de piezas antiguas en tres fases), por lo que su generalizacion a otras tareas de manipulacion es reducida.
- Restricciones de licencia: NVIDIA Open Model License; es necesario revisar las clausulas de uso comercial, de redistribucion y de atribucion antes de desplegar en produccion. El campo de licencia del Hub aparece como "other", lo que es coherente con la licencia personalizada de NVIDIA.
- Caveat de produccion: el exito en bucle cerrado se mide de forma independiente y no se publican resultados en la ficha; no debe asumirse desempeno en entorno real sin validacion propia.
- El repositorio no tiene descargas ni likes registrados y el pipeline es no disponible, lo que sugiere que no existe una integracion estandar en el Hub.
- No hay checkpoints cuantizados publicados, por lo que el despliegue en GPUs con poca VRAM requeriria cuantizacion manual.

## Enlaces

- Hugging Face: https://huggingface.co/HYHero/sgeai-1213-gr00t-n17-extract-phase450
- Modelo base: https://huggingface.co/HYHero/sgeai-1213-gr00t-n17-parts-v4
- Licencia (NVIDIA): https://huggingface.co/nvidia/GR00T-N1.7-3B/blob/main/LICENSE
