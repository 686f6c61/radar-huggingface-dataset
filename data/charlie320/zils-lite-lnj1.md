# Charlie320/zils-lite-lnj1

## Resumen

zils-lite-lnj1 es un fine-tune de Qwen/Qwen3.5-0.8B publicado por el usuario Charlie320 en Hugging Face, concebido como "body" (cuerpo de pesos) para el pool de modelos tipo soup denominado d3-lite, asociado a la subnet 127 de Bittensor bajo el proyecto Zils. El modelo parte de la media aritmetica uniforme de dos cuerpos previos del soup del 14 de noviembre de 2026 (VadymPikulyk/zils-lite-dh2 y qhoenix/zils-lite-decision-avg-abc), sobre la que se aplica un unico entrenamiento LoRA de rango 64 que posteriormente se fusiona en los pesos base.

El modelo tiene 852.985.920 parametros en formato safetensors (BF16), lo que lo situa en la categoria sub-1B, y conserva la torre de vision del modelo padre segun la model card. Su proposito declarado es servir como modelo de decision dentro del ecosistema Zils, con pesos de lenguaje entrenados sobre un corpus de aproximadamente 109.000 filas compuesto por items de examen en formato de decision y decisiones tipadas.

Es relevante ahora por dos motivos: por un lado, ilustra el patron de entrenamiento colaborativo tipo soup que se esta extendiendo en subnets de Bittensor, donde varios autores aportan cuerpos de pesos que se promedian y refinan; por otro, su licencia Apache-2.0 y su tamano reducido lo hacen candidato a despliegue en hardware modesto, aunque la informacion publica sobre rendimiento es practicamente inexistente (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B); incluye torre de vision heredada del padre |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 1,7 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Metodo de ajuste | LoRA rango 64, lr 5e-5, ~1 epoca, fusionado en la media de pesos |
| Fecha de creacion | 2026-11-14 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 853 millones de parametros. Sobre esa base, el autor construye el punto de partida mediante un "model soup": la media uniforme de los pesos de VadymPikulyk/zils-lite-dh2 y qhoenix/zils-lite-decision-avg-abc, ambos Apache-2.0 y a su vez derivados de otros cuerpos del mismo ecosistema. Sobre esa media se ejecuta un unico entrenamiento LoRA de rango 64 con tasa de aprendizaje 5e-5 durante aproximadamente una epoca, que despues se fusiona en los pesos del start. La model card indica que los pesos de lenguaje estan entrenados y que la torre de vision procede del modelo padre.

Los datos de entrenamiento suman unas 109.000 filas con dos componentes. El primero son items de examen en formato de decision generados con la receta publica de autoria de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de datasets publicos: splits de entrenamiento para las familias de tareas conocidas y filas de pools publicos de tareas de nuevo dominio (ficheros de tareas BIG-bench y splits de validacion/test de otros datasets publicos, excluyendo las tareas BIG-bench usadas en los examenes semilla publicos). El segundo son 63.840 decisiones tipadas del split de entrenamiento de tasksource/tasksource-jev-typed-decisions, filtradas a filas con licencia de uso comercial, texto mayoritariamente ASCII y un maximo de 200 filas por dataset de origen (413 fuentes). La model card declara explicitamente que no se usaron items de examen del validador, ni items de examenes semilla publicos, ni datos de clientes. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en formato de decision: el modelo esta ajustado para producir decisiones tipadas y respuestas en formato de examen, que es el formato central de su corpus de entrenamiento.
- Vision: hereda la torre de vision del modelo padre Qwen/Qwen3.5-0.8B, aunque la model card no detalla el alcance ni la calidad de esta capacidad tras el fine-tune.
- Capacidades multilingues: no disponibles; la model card no declara idiomas y el corpus de decisiones tipadas se filtro a texto mayoritariamente ASCII.
- Tool calling / function calling: no disponible; no se documenta soporte explicito.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a tareas de decision de un solo paso segun la descripcion del pool.
- Modo thinking: no disponible; no se menciona en la informacion proporcionada.
- Capacidades especiales: el modelo se presenta como "decision-model" dentro del pool d3-lite de la subnet 127 de Bittensor, sin otras capacidades declaradas.

## Casos de uso

- Evaluacion de decisiones tipadas en pipelines de datos: el modelo puede clasificar y generar decisiones en el formato Zils, lo que permite integrarlo en flujos que necesiten etiquetado estructurado de filas de datasets publicos similares a los de entrenamiento.
- Prototipado de modelos de decision en sub-1B: con 853 millones de parametros y pesos BF16, sirve como punto de partida para experimentar con tecnicas de soup y LoRA en entornos con recursos limitados.
- Investigacion sobre model soups: el repositorio documenta de forma trazable la cadena de modelos base y el metodo de promediado, lo que lo convierte en un caso de estudio util para reproducir experimentos de merging de pesos.
- Despliegue en hardware de consumo: al ser un modelo sub-1B, puede ejecutarse en GPU consumer con cuantizacion, aunque el autor no publica versiones cuantizadas ni instrucciones de despliegue.
- Tareas de vision de proposito general: si la torre de vision se conserva funcional tras el fine-tune, podria usarse para tareas basicas de descripcion de imagenes, aunque esta capacidad no esta validada en la informacion disponible.
- Experimentacion con Bittensor subnet 127: el modelo esta pensado como cuerpo candidato para el pool d3-lite, por lo que su uso natural es la participacion en ese ecosistema de validacion y mineria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,9 GB de pesos; en 4 bits, alrededor de 0,5 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder ejecutar el modelo en BF16 con contexto corto; para mayor throughput, GPU de datacenter como A100 o H100 no aportan ventaja significativa dado el tamano.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se disponga de una implementacion compatible con la arquitectura Qwen3.5.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al no publicarse versiones GGUF, llama.cpp u Ollama requeririan conversion previa. vLLM o TGI dependerian de que la arquitectura Qwen3.5-0.8B este soportada en la version correspondiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-lnj1 | 852.985.920 | no disponible | apache-2.0 | Hugging Face, 0 descargas | Fine-tune de decision sobre soup de Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | no disponible en la informacion | Hugging Face | Modelo base del que deriva |
| VadymPikulyk/zils-lite-dh2 | no disponible | no disponible | apache-2.0 | Hugging Face | Cuerpo previo del soup, componente del start |
| qhoenix/zils-lite-decision-avg-abc | no disponible | no disponible | apache-2.0 | Hugging Face | Cuerpo previo del soup, componente del start |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de validacion publica: 0 descargas y 0 likes, sin benchmarks ni evaluaciones independientes; no hay evidencia de calidad fuera del corpus de entrenamiento.
- Riesgo de sobreajuste al formato de examen: el corpus esta compuesto casi exclusivamente por items de decision y decisiones tipadas, lo que puede degradar el rendimiento en generacion de texto abierto.
- Sesgos desconocidos: no se documenta analisis de sesgos; el filtrado a texto mayoritariamente ASCII en el componente de decisiones tipadas puede introducir un sesgo linguistico hacia el ingles.
- Riesgo de alucinacion: no evaluado; al ser un modelo pequeno y especializado, la generacion de hechos fuera de su dominio es especialmente propensa a errores.
- Limitaciones de idioma: no se declara soporte multilingue y el corpus de decisiones tipadas se filtro a ASCII, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: los pesos son Apache-2.0, pero la model card advierte que cada fila de tasksource/tasksource-jev-typed-decisions conserva la licencia de su dataset de origen; es necesario revisar los terminos de esas fuentes antes de reutilizar el modelo con fines comerciales.
- Dependencia de la arquitectura Qwen3.5: el despliegue requiere que la libreria de inferencia soporte esa arquitectura; no se publican versiones GGUF ni cuantizadas.
- Trazabilidad del soup: el modelo es el resultado de promediar pesos de terceros y de un LoRA posterior; los autores originales de los cuerpos base no participan necesariamente en este repositorio, lo que complica la atribucion y el soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charlie320/zils-lite-lnj1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuerpo previo del soup: https://huggingface.co/VadymPikulyk/zils-lite-dh2
- Cuerpo previo del soup: https://huggingface.co/qhoenix/zils-lite-decision-avg-abc
- Dataset de decisiones tipadas: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
