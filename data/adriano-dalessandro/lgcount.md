# adriano-dalessandro/lgcount

## Resumen

LGCount es un adaptador LoRA para el modelo de difusion de imagenes `black-forest-labs/flux-3-image-klein-base`, desarrollado por Adriano D'Alessandro, Ali Mahdavi-Amiri y Ghassan Hamarneh. Su proposito es resolver una tarea concreta de vision por computador: el conteo de objetos en imagenes en regimen zero-shot, es decir, sin necesidad de reentrenar ni disponer de ejemplos etiquetados de la categoria objetivo. En lugar de usar un detector clasico o un regresor de densidad, LGCount emplea guiado por layout (layout-guided diffusion) para aprovechar el conocimiento visual ya presente en el modelo de difusion subyacente.

El modelo se distribuye como un unico fichero de pesos LoRA (`lgcount_e5c.safetensors`) de aproximadamente 0,7 GB, por lo que no es un modelo autonomo: requiere cargar el modelo base FLUX.3 Image Klein y aplicar el adaptador encima. La relevancia actual radica en que el conteo zero-shot es util en escenarios donde no existen datasets etiquetados para la categoria a contar (agricultura, control de calidad industrial, analisis de microscopia), y este enfoque reutiliza un modelo generativo grande en lugar de entrenar un detector especifico.

La informacion publicada es escasa: la model card se limita a enlazar el paper, el repositorio de codigo y una demo en Hugging Face Spaces, sin detallar hiperparametros de entrenamiento, datos utilizados ni resultados numericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de difusion de imagenes (base: FLUX.3 Image Klein) |
| Parametros totales | No disponible (el repo pesa 0,7 GB; corresponde al adaptador LoRA, no al modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero `lgcount_e5c.safetensors`) |

## Arquitectura y entrenamiento

LGCount es un adaptador LoRA entrenado sobre `black-forest-labs/flux-3-image-klein-base`, un modelo de difusion de imagenes. La innovacion propuesta es el "layout-guided diffusion": en lugar de predecir directamente un mapa de densidad o un numero, el metodo guia el proceso de difusion mediante informacion de layout para que el modelo base genere o evalue representaciones coherentes con la distribucion espacial de los objetos a contar. El conteo se obtiene de forma zero-shot, sin ajuste especifico por categoria.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el rango y alpha del LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de refuerzo o preferencia. Tampoco se detalla en la model card ninguna innovacion adicional como decodificacion especulativa o atencion lineal. El identificador `e5c` en el nombre del fichero sugiere una configuracion experimental concreta, pero su significado no esta documentado en la informacion disponible.

## Capacidades

- Conteo de objetos en imagenes en regimen zero-shot, sin ejemplos etiquetados de la categoria objetivo.
- Conteo guiado por layout: utiliza la estructura espacial de la escena para guiar el proceso de difusion.
- Reutilizacion del conocimiento visual del modelo de difusion base FLUX.3 Image Klein.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue (es un modelo de vision).
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.
- Capacidad de vision: si, orientada especificamente a la tarea de conteo.

## Casos de uso

- Conteo de cultivos o frutos en imagenes aereas de agricultura: el modelo permite estimar el numero de plantas o frutos por parcela sin entrenar un detector especifico para cada cultivo, gracias al regimen zero-shot.
- Control de calidad industrial: contar piezas, defectos o componentes en imagenes de linea de produccion cuando no existe un dataset etiquetado para esa pieza concreta.
- Analisis de microscopia: contar celulas u organismos en imagenes cientificas, donde las categorias cambian con frecuencia y etiquetar es costoso.
- Aforo y conteo de personas en espacios controlados: estimar el numero de individuos en una escena a partir de una imagen fija, sin necesidad de reentrenamiento.
- Inventario visual en comercio y logistica: contar articulos en estanterias o contenedores en fotografias, aprovechando que el modelo no requiere ejemplos de la categoria.
- Investigacion en vision por computador: servir como linea base reproducible para experimentos de conteo zero-shot, con codigo y paper publicados.
- Demo interactiva: la demo en Hugging Face Spaces permite probar el conteo sobre imagenes subidas por el usuario sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de resultados (FSC-147, MAE, RMSE u otras metricas habituales en conteo de objetos) ni comparaciones numericas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador LoRA ocupa 0,7 GB, pero la inferencia requiere cargar el modelo base FLUX.3 Image Klein, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un modelo de difusion de imagenes, se espera que requiera GPU con VRAM suficiente para el modelo base, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de difusion, el despliegue tipico seria via diffusers, pero no se confirma en la informacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de conteo zero-shot (como metodos basados en deteccion o regresion de densidad).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al heredar el conocimiento del modelo base FLUX.3 Image Klein, es previsible que arrastre sesgos de sus datos de entrenamiento, pero no se documenta.
- Riesgo de alucinacion: no cuantificado. En tareas de conteo, el modelo podria producir estimaciones incorrectas en escenas densas u objetos ocluidos; no se aportan tasas de error.
- Limitaciones de contexto o idioma: no disponible. Es un modelo de vision, por lo que la limitacion relevante seria la resolucion de imagen soportada, que no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base FLUX.3 Image Klein tiene su propia licencia que debe verificarse por separado antes de uso en produccion.
- Caveat importante: el repositorio solo contiene el adaptador LoRA; es imprescindible cargar el modelo base para poder ejecutarlo. La ausencia de benchmarks publicados y de documentacion de entrenamiento limita la evaluacion rigurosa en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adriano-dalessandro/lgcount
- Paper: https://arxiv.org/abs/2611.33344
- Codigo: https://github.com/adrian-dalessandro/LGCount
- Demo: https://huggingface.co/spaces/adriano-dalessandro/lgcount
- Modelo base: black-forest-labs/flux-3-image-klein-base
