# huiwon/vwam_robodojo_c1_hist2_view_joint_c3init_fmax04_full_b64_60k

## Resumen

vwam_robodojo_c1_hist2_view_joint_c3init_fmax04_full_b64_60k es un modelo de accion-mundo (world-action model) para robotica desarrollado por el usuario huiwon, publicado en Hugging Face bajo el pipeline de robotics. Se trata de un ActionDiT (Diffusion Transformer para acciones) construido sobre una arquitectura DeepStack derivada de Qwen3-VL, que combina un backbone de video de difusion con un cabezal de acciones que consume caracteristicas multimodales a varios niveles de profundidad. El modelo se entrena sobre el dataset RoboDojo siguiendo el esquema de entrenamiento de noviembre de 2026.

El modelo resuelve el problema de generar acciones roboticas condicionadas por observaciones visuales e instrucciones textuales, integrando un backbone de video diffusion como encoder en lugar de un simple extractor de caracteristicas. La innovacion principal es que las salidas de las capas 6, 11, 16 y 21 del backbone de video se inyectan como filas de contexto dentro del ActionDiT, de forma que las filas de accion atienden a representaciones visuales de multiples niveles de abstraccion. Esto permite un control mas fino sobre el horizonte de accion y la historia temporal.

El checkpoint publicado corresponde a la iteracion 60.000 de entrenamiento, realizado sobre 4 GPU H200 con batch global de 64. El repositorio ocupa 95,6 GB e incluye los pesos en formato torch DistributedCheckpoint (no safetensors ni GGUF), junto con el estado del scheduler y del trainer. La licencia es "other", sin especificacion de terminos comerciales en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ActionDiT (Diffusion Transformer) con backbone de video Qwen3-VL DeepStack y merger por nivel |
| Parametros totales | no disponible (el merger suma 83,9M; total no publicado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se mencionan 160 tokens de filas de contexto para las dos latentes ruidosas del horizonte de accion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | torch DistributedCheckpoint (4 ranks); carpetas model/ (net + net_ema), scheduler/, trainer/ |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de video de difusion (hasta la capa 21, configurado como encoder segun el esquema DeepStack de Qwen3-VL) con un ActionDiT de 30 bloques. Las filas de contexto se construyen a partir de la salida de la capa 21 en las posiciones de la backbone, y las salidas de las capas 6, 11 y 16 se suman a esas filas tras los bloques 0, 1 y 2 respectivamente. Las filas de contexto solo atienden entre si, y las filas de accion del bloque j leen las claves y valores que ese bloque genera a partir de ellas, con las K/V de texto de la capa j de la backbone como en la version de release. Los niveles estan desconectados, de modo que la perdida de accion no retropropaga al backbone.

Sobre la receta de release se anaden tres cambios: dos latentes de historia limpia delante del clip (History 2); autodestilacion de FRED en su forma de dos pasadas solo sobre la capa 21 (el nivel desde el que arrancan las filas de contexto); y filas de contexto de las dos latentes ruidosas unicamente del horizonte de accion (160 tokens, sin filas de latentes de historia ni de condicionamiento, con `deepstack_skip_latents: 3`). El merger es un patch merger de Qwen3-VL por nivel (LayerNorm, Linear, GELU, Linear; sin token merge) con 83,9M de parametros. El entrenamiento se realizo en 4 GPU H200 con batch global de 64 (16 clips por rank) durante 60.000 iteraciones. No se especifican el numero total de tokens de entrenamiento ni la composicion del dataset mas alla de RoboDojo.

## Capacidades

- Generacion de acciones roboticas condicionadas por observaciones visuales e instrucciones textuales, mediante difusion sobre el ActionDiT.
- Modelado de mundo: el backbone de video de difusion permite representar la dinamica visual del entorno.
- Integracion multimodal de multiples niveles de abstraccion visual gracias a las inyecciones DeepStack en las capas 6, 11, 16 y 21.
- Manejo de historia temporal: dos latentes de historia limpia delante del clip permiten condicionar sobre estados previos.
- Condicionamiento por horizonte de accion: las filas de contexto de las dos latentes ruidosas del horizonte de accion (160 tokens) guian la generacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio especial: no disponible.

## Casos de uso

- Manipulacion robotica guiada por vision: el modelo genera secuencias de acciones a partir de observaciones visuales y una instruccion, usando el backbone de video para representar el estado del entorno y el ActionDiT para producir la accion. Es adecuado porque integra multiples niveles visuales en la generacion de acciones.
- Control de brazos roboticos con historia temporal: las dos latentes de historia limpia permiten condicionar la accion sobre los estados previos del clip, lo que resulta util en tareas que requieren continuidad como ensamblaje o apilado.
- Politicas de imitacion en entornos simulados (RoboDojo): el modelo se entreno sobre RoboDojo, por lo que es directamente aplicable a tareas de ese benchmark para evaluacion y comparacion con otras politicas.
- Investigacion en world-action models: sirve como base para estudiar la inyeccion DeepStack de caracteristicas visuales en un Diffusion Transformer de acciones, con niveles desconectados que permiten analizar la contribucion de cada capa.
- Generacion de video predictivo condicionado por accion: al incluir un backbone de video de difusion, puede emplearse para predecir la evolucion visual del entorno dada una secuencia de acciones, util en planificacion.
- Evaluacion de recetas de entrenamiento: el checkpoint permite reproducir el esquema de noviembre de 2026 y comparar variantes (History 2, FRED, skip latents) en tareas de robotica.
- Fine-tuning sobre dominios roboticos especificos: al publicarse el checkpoint final con scheduler y trainer, es posible reanudar el entrenamiento o adaptarlo a nuevos datasets apuntando el launcher al arbol `checkpoints/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 95,6 GB e incluye net y net_ema, scheduler y trainer; el peso de inferencia es una fraccion de ese total pero no se especifica.
- GPU recomendadas: el entrenamiento se realizo en 4 GPU H200; para inferencia no se indica configuracion minima.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: el autor indica servir el modelo como `release_2026_11_fred_robodojo.yaml` con `C3_VIDEO_THEN_ACTION=2:10` y las dos latentes de historia del cliente, usando el codigo de la rama `huiwon/20261120`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere consultar al autor antes de desplegar.
- El checkpoint publicado es solo el final (`iter_000060000/`) en formato torch DistributedCheckpoint de 4 ranks; no incluye el estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.
- El modelo esta especializado en robotica y RoboDojo; no se documentan capacidades de texto general, codigo ni matematicas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma.
- El contexto se describe en terminos de tokens de latentes (160 tokens para el horizonte de accion), no como una ventana de contexto textual convencional.
- La evaluacion requiere el codigo de la rama `huiwon/20261120` y la configuracion de servicio indicada; no es un modelo plug-and-play con pipelines estandar.
- Al estar entrenado sobre un unico dataset (RoboDojo), la generalizacion a otros entornos roboticos no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_view_joint_c3init_fmax04_full_b64_60k
- Configuracion de entrenamiento citada: `vwam/configs/deepstack_fred_robodojo.yaml` (rama `huiwon/20261120`)
- Configuracion de servicio citada: `release_2026_11_fred_robodojo.yaml`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
