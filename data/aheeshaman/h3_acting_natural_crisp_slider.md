# aheeshaman/H3_Acting_Natural_Crisp_Slider

## Resumen

H3_Acting_Natural_Crisp_Slider es un LoRA de tipo concept slider, bidireccional y ligero, desarrollado por el usuario aheeshaman para el modelo de generacion de video MiniMax H3 (familia Hailuo 3). Su funcion es controlar de forma continua la intensidad interpretativa de los personajes humanos, la naturalidad del lenguaje corporal y el ritmo de ejecucion de acciones, sin modificar el prompt, el estilo visual ni la identidad del personaje.

El ajuste se aplica sobre un unico modulo del refiner de tokens de texto de MiniMax H3, no sobre el backbone DiT de 50 capas, por lo que conserva la calidad de imagen, la iluminacion, el movimiento de camara y la consistencia del sujeto del modelo base. Se distribuye como un archivo safetensors de 9,63 MB en FP32 con rango 128, y se carga en ComfyUI como un LoRA de modelo estandar, sin parche de CLIP ni palabras de activacion.

Su relevancia practica esta en resolver el problema del "sobreactuado" (overacting) tipico de los modelos de generacion de video, que convierten prompts de accion sencillos en gestos teatrales rigidos. El slider permite desplazar el comportamiento entre un registro muy contenido y gradual (valores negativos) y una ejecucion directa y decidida (valores positivos) dentro de un rango recomendado de -15.0 a +15.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (concept slider) sobre MiniMax H3; edicion de una sola capa del token refiner mediante ridge regression en forma cerrada y SVD truncado (rango 128) |
| Parametros totales | no disponible (peso del LoRA: 9,63 MB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base es compatible con checkpoints INT8, FP8 y BF16 |
| Idiomas soportados | no disponibles de forma oficial; la model card indica que funciona con prompts en ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El slider no se entrena sobre un dataset de video. Segun la model card, se calcula mediante ridge regression en forma cerrada combinada con SVD truncado de rango 128, con un peso de 9,63 MB en FP32. La edicion se dirige exclusivamente a la capa `diffusion_model.token_refiner.blocks.1.mlp.fc2` del modelo MiniMax H3, dentro de la etapa de refinado de la condicion textual previa al backbone DiT de 50 capas. En la resolucion se incorporan restricciones de preservacion para el movimiento de camara, la iluminacion y la fisica no relacionada con la actuacion.

Al no tocar los pesos del backbone de difusion, el LoRA mantiene la calidad de imagen base, el tono, el movimiento de camara y la consistencia del sujeto, y presenta una simetria natural entre pesos negativos y positivos. La model card indica compatibilidad con las variantes del modelo base T2VA, FL2VA y Ref2VA, con LoRAs Turbo, con aceleracion VSA y con checkpoints cuantizados INT8, FP8 y BF16. No se informa de datos de entrenamiento, numero de pasos, dataset ni uso de RLHF o DPO.

## Capacidades

- Control continuo y bidireccional de la intensidad interpretativa de personajes humanos en generacion de video, en el rango -15.0 a +15.0.
- Reduccion del sobreactuado: con valores de -7 a -3 suaviza gestos exagerados y expresiones rigidas; de -15 a -8 produce lenguaje corporal contenido y una progresion emocional y fisica lenta.
- Refuerzo de la ejecucion: de +3 a +7 genera acciones mas deliberadas y directas; de +8 a +15 produce acciones nitidas, decisivas e inmediatas, sin titubeo.
- Valor 0 equivalente al comportamiento por defecto de MiniMax H3.
- Preservacion de identidad del personaje, estilo visual, iluminacion y movimiento de camara.
- Funcionamiento con prompts en ingles y en chino.
- Carga como LoRA de modelo estandar en ComfyUI (Load LoRA / LoraLoaderModelOnly), sin parche de CLIP ni trigger words.
- Compatibilidad con LoRAs de aceleracion Turbo y con aceleracion VSA del modelo base.
- No se describen capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Publicidad y piezas de marca: aplicar valores negativos suaves (-7 a -3) para que los actores generados mantengan una expresion contenida y creible en anuncios donde el gesto exagerado rompe la sensacion de realismo.
- Escenas conversacionales en series o cortos generados: usar el rango -15 a -8 en dialogos intimistas, donde el modelo base tiende a gestualizar de mas, para obtener transiciones emocionales graduales.
- Animatica y previsualizacion de escenas de accion: con valores de +8 a +15 obtener movimientos nitidos y sin titubeo en coreografias o respuestas fisicas inmediatas, adecuadas para previsualizar ritmo de montaje.
- Video marketing para redes sociales: con +3 a +7 conseguir gestos claros y directos en planos cortos de pocos segundos, donde la accion debe leerse de inmediato.
- Personajes consistentes en serie de clips: al no editar el backbone DiT, el LoRA permite variar el registro interpretativo entre planos manteniendo identidad, vestuario e iluminacion, util en flujos de produccion con multiples tomas.
- Integracion en pipelines ComfyUI: cargarlo como Model-only LoRA junto a LoRAs Turbo o checkpoints cuantizados permite construir grafos con control de interpretacion ajustable por plano sin tocar el prompt.
- Prototipado de direccion de actores: barrer valores entre -15 y +15 sobre un mismo prompt para comparar registros interpretativos antes de fijar el tratamiento de una escena.
- Flujos bilingues: al funcionar con prompts en ingles y chino, sirve en equipos o proyectos donde la redaccion de prompts se reparte entre ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el LoRA: no disponible de forma aislada; el propio archivo ocupa 9,63 MB en FP32 y se suma al modelo base MiniMax H3, por lo que el requisito dominante es el del backbone que soporte cada checkpoint (INT8, FP8 o BF16).
- GPU recomendadas: no disponible en la model card; el requisito vendra determinado por la variante del modelo base y su cuantizacion.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: ComfyUI como LoRA de modelo estandar (Load LoRA / LoraLoaderModelOnly), sin parche de CLIP; no se mencionan otros entornos de despliegue.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | H3_Acting_Natural_Crisp_Slider | LoRAs de concepto genericos sobre modelos de video | Ajuste por prompt o negativos |
|---|---|---|---|
| Tipo | Concept slider LoRA sobre MiniMax H3 | LoRAs de estilo o personaje | Ajuste manual de texto |
| Control | Continuo y bidireccional (-15 a +15) | Generalmente fijo por peso del LoRA | Discontinuo, dependiente del redactado |
| Parametros | 9,63 MB, rango 128, FP32 | no disponible | no aplica |
| Licencia | Apache 2.0 | variable | no aplica |
| Preservacion del backbone | Edita solo el token refiner; no toca el DiT de 50 capas | Habitualmente dependen de datos de video y pueden alterar estilo | No altera pesos |
| Disponibilidad | Repositorio de Hugging Face con 0 descargas y 0 likes en el momento de la consulta | variable | no aplica |

No se dispone de datos de benchmarks ni de modelos especificos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad; conviene evaluar el comportamiento antes de usarlo en produccion.
- Solo es aplicable a MiniMax H3: el peso edita una capa concreta del token refiner de ese modelo base y no es portable a otras arquitecturas de video.
- El rango recomendado es -15.0 a +15.0; fuera de ese intervalo el efecto no esta documentado.
- No se informa de sesgos conocidos ni de evaluacion cualitativa con metricas; el efecto se describe cualitativamente en la model card.
- Riesgo de alucinacion: no disponible para el LoRA; es una propiedad del modelo base.
- Idiomas: la model card solo menciona funcionamiento con prompts en ingles y chino; no se garantiza el comportamiento con prompts en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso del LoRA arrastra las condiciones de licencia del modelo base MiniMax H3, que no se detallan en la informacion proporcionada.
- Al ser una tecnica de edicion de pesos en forma cerrada y sin dataset de video, el control obtenido depende de la capa elegida; no se documentan pruebas de robustez ante distintos prompts, estilos o duraciones.
- No se proporcionan requisitos de hardware, latencias ni throughput especificos, por lo que la planificacion de recursos recae enteramente en la variante del modelo base utilizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aheeshaman/H3_Acting_Natural_Crisp_Slider
- No se han encontrado en la busqueda web otros enlaces (paper, blog, repositorio de codigo o demo) asociados a este modelo.
