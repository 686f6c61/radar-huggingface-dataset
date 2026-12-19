# David2100/SpatialLadder-Qwen-Checkpoints

## Resumen

SpatialLadder-Qwen-Checkpoints es un repositorio de exportaciones de checkpoints intermedios y finales de una familia de modelos Qwen ajustados para razonamiento espacial (spatial reasoning) bajo el proyecto SpatialLadder. Lo publica el usuario David2100 y no es un modelo autonomo: la raiz del repositorio actua como indice y cada carpeta contiene un export independiente organizado por modelo, etapa de entrenamiento y checkpoint. El pipeline de entrenamiento documentado sigue cuatro fases secuenciales: grounding SFT, spatial SFT, cold-start SFT y GRPO (optimizacion de politica con recompensas grupales), con un total de 371, 400, 79 y 300 pasos finales respectivamente.

La familia cubre varios modelos base de la linea Qwen: Qwen2.5-VL-3B-Instruct, Qwen3-VL-2B-Instruct, Qwen3-VL-4B-Instruct, Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-4B. El repositorio ocupa 8,9 GB y esta etiquetado con los idiomas ingles, safetensors y las etiquetas spatial-reasoning y spatialladder. Su relevancia es acotada pero tecnica: permite inspeccionar la evolucion del ajuste por etapas, algo poco habitual en publicaciones de modelos, aunque no se acompana de model card completa, licencia declarada ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos base Qwen de la familia VL y Qwen3.5; arquitectura concreta no documentada en la model card) |
| Parametros totales | no disponible (los modelos base oscilan entre 0,8B y 4B segun la tabla de checkpoints) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los modelos; solo indica que se parte de modelos Qwen (Qwen2.5-VL-3B-Instruct, Qwen3-VL-2B-Instruct, Qwen3-VL-4B-Instruct, Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-4B) y que se aplica un ajuste especifico para razonamiento espacial. Los modelos con sufijo VL incorporan capacidad de vision-lenguaje, lo que encaja con tareas de grounding y razonamiento sobre imagenes.

El entrenamiento se organiza en cuatro etapas documentadas en la tabla de checkpoints: grounding SFT (ajuste supervisado para localizacion o grounding), spatial SFT (ajuste supervisado especifico de razonamiento espacial), cold-start SFT (ajuste de arranque en frio, tipico de pipelines de RL) y GRPO (optimizacion de politica con recompensas grupales, un metodo de RL sin critic). Los pasos finales declarados son 371, 400, 79 y 300 respectivamente. Los exports excluyen estados de optimizador y de recuperacion de entrenamiento, por lo que solo contienen pesos inferibles. El checkpoint 400 de la etapa spatial de Qwen2.5-VL-3B se almacena unicamente como final. No se especifican volumen de tokens, composicion del dataset ni detalles de las recompensas usadas en GRPO.

## Capacidades

- Razonamiento espacial y grounding: el objetivo declarado del proyecto es el ajuste para tareas espaciales, presumiblemente localizacion y relaciones espaciales en imagenes para los modelos VL.
- Capacidades heredadas de los modelos base Qwen: generacion de texto, razonamiento, codigo y matematicas segun el modelo base subyacente; no se documentan capacidades especificas adicionales.
- Vision-lenguaje en los modelos con sufijo VL (Qwen2.5-VL-3B-Instruct, Qwen3-VL-2B-Instruct, Qwen3-VL-4B-Instruct); los modelos Qwen3.5 no llevan sufijo VL en la tabla.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (GRPO sugiere entrenamiento orientado a razonamiento, pero no se documenta).
- Capacidades multilingues: solo ingles declarado.
- Modo de pensamiento (thinking mode), audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigacion sobre pipelines de RL para razonamiento espacial: el repositorio permite comparar checkpoints intermedios de las etapas grounding, spatial, cold-start y GRPO para analizar como evoluciona la capacidad espacial con cada fase.
- Localizacion de objetos en imagenes (grounding): los modelos VL ajustados en la etapa grounding pueden emplearse para tareas de deteccion referida por lenguaje, evaluando el checkpoint final frente a los intermedios.
- Analisis de relaciones espaciales en escenas: la etapa spatial SFT esta orientada a preguntas del tipo "que hay a la izquierda de", "cuantos objetos hay encima de", utiles en robotica o analisis de imagenes.
- Reproduccion de experimentos de ajuste: al incluir checkpoints por paso (cada 50 pasos en grounding y GRPO, cada 10 en cold-start), sirve para estudiar curvas de aprendizaje y estabilidad del entrenamiento.
- Prototipado en entornos con recursos limitados: los modelos de 0,8B a 4B parametros permiten experimentar en GPU de consumo, aunque no se publican requisitos oficiales.
- Evaluacion comparativa de bases Qwen: el repositorio expone el mismo pipeline aplicado a seis modelos base distintos, lo que facilita comparar el efecto del ajuste espacial segun tamano y generacion del modelo.
- Base para fine-tuning posterior: los checkpoints finales pueden servir como punto de partida para tareas espaciales especificas del dominio, siempre que se verifique la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa por tamano de los modelos base, un modelo de 0,8B en FP16 requiere aproximadamente 1,6 GB de pesos, uno de 2B unos 4 GB, uno de 3B unos 6 GB y uno de 4B unos 8 GB, a lo que hay que sumar el overhead de contexto y, en los modelos VL, el procesador de vision.
- GPU recomendadas: no disponibles. Por tamano, los modelos de 0,8B a 4B caben en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) en FP16 o cuantizados; no se documenta soporte para A100 o H100 mas alla de lo que permita el modelo base.
- Cabe en consumer GPU: previsiblemente si para todos los modelos de la familia, segun el calculo anterior; no confirmado por el autor.
- Opciones de despliegue: no documentadas. Al ser modelos Qwen con pesos safetensors, son compatibles en principio con vLLM, TGI o transformers, y con llama.cpp/Ollama si se generan versiones GGUF, pero el repositorio no incluye conversiones ni instrucciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpatialLadder-Qwen-Checkpoints (Qwen3-VL-4B) | ~4B | no disponible | Razonamiento espacial via SFT + GRPO | no disponible | Hugging Face, repo de checkpoints |
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | Vision-lenguaje general | no disponible en esta ficha | Hugging Face |
| Qwen2.5-VL-3B-Instruct (base) | ~3B | no disponible | Vision-lenguaje general | no disponible en esta ficha | Hugging Face |
| Qwen3.5-2B (base) | ~2B | no disponible | Lenguaje general | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos base de los que derivan los checkpoints, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de terceros en la informacion proporcionada. No se identifican alternativas especificas de razonamiento espacial comparables en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: la raiz es un indice y cada carpeta contiene un export independiente; hay que descargar la carpeta concreta del checkpoint deseado.
- La model card advierte de que la lista de checkpoints es un plan previsto y que la disponibilidad real debe comprobarse en la pestana Files; algunos checkpoints pueden no estar subidos.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base Qwen correspondiente.
- Solo ingles declarado; el rendimiento en castellano no esta documentado.
- No hay resultados de benchmarks, por lo que no es posible validar la mejora del ajuste espacial frente a los modelos base.
- Los exports excluyen estados de optimizador y de recuperacion, por lo que no sirven para reanudar el entrenamiento, solo para inferencia o evaluacion.
- Riesgo de alucinacion y sesgos: no documentados por el autor; deben asumirse los del modelo base subyacente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- La fecha de creacion indicada (2026-12-19) es posterior a la fecha habitual de publicacion de estos modelos; conviene verificar la procedencia y autenticidad del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/David2100/SpatialLadder-Qwen-Checkpoints
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
