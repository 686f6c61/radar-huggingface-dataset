# bubskee/persona-geology-adapters

## Resumen

`bubskee/persona-geology-adapters` es una coleccion de adaptadores LoRA (PEFT) publicada por el usuario bubskee que reproduce y amplia los experimentos descritos en el articulo "Persona Geology: Underlying Structure in Character Training" de LessWrong. No es un modelo base, sino un conjunto de adaptadores de entrenamiento de personaje (character training) aplicados sobre cuatro tamanos de la familia Qwen3.5: 2B, 4B, 9B y 27B.

El repositorio se organiza como una "escalera de tamanos" (`runs/ladder-<size>-glm45air-<trait>-<loss>-<part>/`) con 4 tamanos × 4 rasgos de personalidad (`relaxed`, `high_strung`, `warm`, `cold`) × 2 variantes de funcion de perdida (`ref` y `noimit`), lo que da 96 carpetas. Cada combinacion se checkpointa de forma densa a lo largo del entrenamiento, de modo que el interes esta tanto en la trayectoria intermedia como en el resultado final.

El proyecto esta marcado explicitamente como trabajo en curso ("Work in progress"), con 0 descargas y 1 like en el momento de la consulta, y un tamano de repositorio de 2056,4 GB. Su relevancia es principalmente de investigacion: permite estudiar como emerge y se estabiliza un rasgo de personalidad a lo largo de las actualizaciones de DPO/SFT y comparar ese proceso entre distintos tamanos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos base Qwen3.5 (arquitectura del base: no disponible) |
| Parametros totales | No disponible (adaptadores; el tamano depende del modelo base: 2B, 4B, 9B o 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Modelos base | Qwen/Qwen3.5-2B, Qwen/Qwen3.5-4B, Qwen/Qwen3.5-9B, Qwen/Qwen3.5-27B |
| Rank LoRA (persona final) | 128 |
| Tamano del repositorio | 2056,4 GB |

## Arquitectura y entrenamiento

Los adaptadores se entrenan con PEFT/LoRA sobre cuatro revisiones fijadas de los modelos Qwen3.5 (2B, 4B, 9B y 27B), con hashes de revision explicitos en la model card. El pipeline tiene dos etapas: una `stage1` de DPO con checkpoints cada 5 actualizaciones desde `checkpoint-5` hasta `checkpoint-220`, y una `stage2` de SFT sobre transcripciones de introspeccion, con checkpoints cada 25 actualizaciones hasta `checkpoint-375` (cinco ejecuciones `noimit` terminan antes, entre 322 y 374). La persona final (`persona`) combina Stage 1 + 0,25 × Stage 2 con rank 128.

La variable `loss` distingue dos configuraciones: `ref` aplica DPO mas un termino de imitacion (`sft_weight` 0.1), mientras que `noimit` aplica solo DPO (`sft_weight` 0). El profesor (teacher) usado para generar los datos es GLM-4.5-Air. Los rasgos entrenados son `relaxed`, `high_strung`, `warm` y `cold`. Ademas de la escalera principal, el repositorio incluye ejecuciones anteriores: una primera pasada del pipeline con profesores `glm45air` y `deepseek-v41flash`, un control con pares repetidos (`better-repeat445`), un piloto en 9B, subconjuntos con semillas 1-2, reproducciones exactas del release original y comprobaciones de hardware (`a40`, `a100`, `rtx6000ada`, `smoke`).

Cada carpeta de etapa incluye un `manifest.json` con configuracion, hashes de datos y versiones; cada checkpoint incluye su `trainer_state.json`. Los adaptadores se guardan sin estado del optimizador, por lo que cargan para inferencia pero no permiten reanudar el entrenamiento.

## Capacidades

- Aplicacion de rasgos de personalidad controlados (`relaxed`, `high_strung`, `warm`, `cold`) sobre modelos Qwen3.5 mediante adaptadores LoRA intercambiables.
- Analisis de la trayectoria de entrenamiento: al estar checkpointados densamente, permiten inspeccionar el comportamiento intermedio del modelo en cada actualizacion.
- Comparacion entre tamanos de modelo (2B, 4B, 9B, 27B) bajo el mismo pipeline de entrenamiento de personaje.
- Comparacion entre funciones de perdida (`ref` con termino de imitacion frente a `noimit` solo DPO).
- Carga mediante `peft.PeftModel.from_pretrained` con `subfolder` para seleccionar una ejecucion o un checkpoint concreto.
- Capacidades de generacion, razonamiento, codigo o multilingues: no disponibles en la model card; dependen del modelo base Qwen3.5 sobre el que se aplica el adaptador.
- Soporte de tool calling, agentes o modos especiales: no disponible.

## Casos de uso

- Investigacion sobre formacion de personalidad en LLM: cargar distintos checkpoints de una misma ejecucion (`stage1/checkpoint-40`, `checkpoint-220`, `persona`) para medir como evoluciona un rasgo concreto a lo largo del entrenamiento y donde se estabiliza.
- Estudio de escalado de rasgos: aplicar el mismo adaptador de rasgo (`warm`, `cold`, etc.) sobre 2B, 4B, 9B y 27B y comparar la fuerza y consistencia del rasgo en cada tamano.
- Ablacion de funciones de perdida: comparar las variantes `ref` y `noimit` para evaluar el efecto del termino de imitacion (`sft_weight` 0.1) frente a DPO puro en la adquisicion del rasgo.
- Reproducibilidad de experimentos: el repositorio incluye reproducciones exactas del release original (`*-release-exact`, `relaxed-release-epoch-*`) y manifiestos con hashes de datos y versiones, util para replicar resultados del articulo de LessWrong.
- Control de calidad de checkpoints: usar los `trainer_state.json` y `manifest.json` para auditar configuracion, datos y estado de cada checkpoint antes de desplegarlo en una evaluacion.
- Experimentos de introspeccion: la `stage2` se entrena sobre transcripciones de introspeccion, por lo que los adaptadores de esa etapa sirven para estudiar el efecto de ese tipo de datos en el comportamiento del modelo.
- Evaluacion comparativa de profesores: las ejecuciones con `glm45air` y `deepseek-v41flash` permiten comparar como distintos profesores afectan al rasgo aprendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base elegido (2B, 4B, 9B o 27B) y de la cuantizacion aplicada al base.
- GPU recomendadas: no especificadas. El repositorio incluye ejecuciones etiquetadas por hardware (`a40`, `a100`, `rtx6000ada`, `smoke`), lo que indica que el pipeline se ha probado en A40, A100 y RTX 6000 Ada, aunque sin cifras de consumo.
- Encaje en GPU de consumo: no disponible; los adaptadores de 2B y 4B son los candidatos mas plausibles, pero no hay datos confirmados.
- Opciones de despliegue: carga mediante `peft` y `transformers` (`AutoModelForCausalLM` + `PeftModel.from_pretrained` con `subfolder`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 2056,4 GB, por lo que descargar el conjunto completo requiere un volumen de disco muy grande; conviene descargar solo las subcarpetas necesarias.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros adaptadores de personaje ni con otros modelos, y no se dispone de datos de rendimiento para establecer una comparativa fundamentada.

## Limitaciones y advertencias

- Proyecto marcado como "Work in progress": los nombres y contenidos pueden cambiar, por lo que no es adecuado como dependencia estable en produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar al autor antes de cualquier uso fuera de investigacion.
- Los adaptadores se guardan sin estado del optimizador: cargan para inferencia, pero no permiten reanudar el entrenamiento.
- Requieren el modelo base Qwen3.5 en una revision concreta (hashes fijados en la model card); usar otra revision puede degradar o invalidar el adaptador.
- El tamano del repositorio (2056,4 GB) hace inviable una descarga completa en entornos con almacenamiento limitado.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinacion ni evaluaciones de calidad; cualquier afirmacion sobre el comportamiento del adaptador debe validarse empiricamente.
- Los rasgos de personalidad entrenados (`relaxed`, `high_strung`, `warm`, `cold`) pueden introducir sesgos de estilo o de comportamiento no medidos; no se documentan evaluaciones de seguridad.
- El modelo base Qwen3.5 puede tener sus propias limitaciones de contexto, idioma y licencia que se heredan al aplicar el adaptador; no estan detalladas en esta model card.
- Con 0 descargas y 1 like, no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bubskee/persona-geology-adapters
- Articulo de referencia: https://www.lesswrong.com/posts/iErBZ5fomL4tyyHy6/persona-geology-underlying-structure-in-character-training
- Modelo base 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base 4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base 27B: https://huggingface.co/Qwen/Qwen3.5-27B
