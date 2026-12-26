# iRyuXz/Wan-2.2-I2V-Footjob

## Resumen

Wan-2.2-I2V-Footjob es un LoRA de difusion publicado por el usuario iRyuXz sobre el modelo base lopi999/Wan2.2-I2V_General-NSFW-LoRA, orientado a la generacion de contenido de video a partir de imagen (image-to-video) con un motivo tematico concreto. El repositorio pesa 0,6 GB y se distribuye en formato diffusers con la plantilla de LoRA de difusion, lo que permite cargarlo sobre el modelo base mediante la libreria diffusers o en entornos que soporten adaptadores LoRA sobre Wan 2.2.

El modelo se activa con dos palabras disparadoras: `footjob` y `the woman's feet move up and down`. Este tipo de adaptadores se usa para especializar un modelo de difusion generico en un concepto visual o de movimiento especifico sin tener que reentrenar el modelo completo, reduciendo el coste de ajuste a un conjunto de pesos adicionales que se suman al modelo base en tiempo de inferencia.

Es relevante ahora porque Wan 2.2 es una de las familias abiertas de generacion de video de mayor difusion en la comunidad, y su ecosistema de LoRAs comunitarios crece rapidamente. Este repositorio, sin embargo, tiene 0 descargas y 0 likes en el momento de la consulta y no incluye informacion sobre licencia, idiomas ni datos de entrenamiento, por lo que debe tratarse como un adaptador experimental de procedencia y condiciones de uso no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion sobre modelo de generacion de video (base: Wan 2.2 I2V, segun el identificador del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | diffusers (adaptador LoRA, plantilla template:diffusion-lora) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) de difusion que se aplica sobre el modelo base lopi999/Wan2.2-I2V_General-NSFW-LoRA, el cual a su vez es un adaptador sobre Wan 2.2 en su variante image-to-video (I2V). La arquitectura subyacente es, por tanto, la de un modelo de difusion para video condicionado por imagen de entrada, aunque la informacion proporcionada no detalla la configuracion de atencion, el schedule de ruido ni el numero de bloques del transformer.

No se dispone de datos sobre el numero de tokens o muestras de entrenamiento, la composicion del dataset, el metodo de optimizacion ni si se aplicaron tecnicas de refuerzo o preferencia (RLHF/DPO). El unico dato de entrenamiento presente en la model card es el prompt de instancia: `footjob, the woman's feet move up and down`, junto con las dos palabras disparadoras que se recomienda usar durante la generacion.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) heredada del pipeline Wan 2.2 I2V sobre el que se aplica el adaptador.
- Especializacion en una tematica visual y de movimiento concreta mediante las palabras disparadoras `footjob` y `the woman's feet move up and down`.
- Composicion con LoRAs adicionales (el modelo base ya es un LoRA, por lo que el apilado depende del soporte del runtime).
- Carga estandar en diffusers mediante la plantilla de LoRA de difusion.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, audio ni vision de entrada mas alla de la imagen condicionante del pipeline I2V.

## Casos de uso

- Generacion de clips de video tematicos a partir de una imagen fija: el adaptador anade un motivo de movimiento concreto al pipeline image-to-video de Wan 2.2, permitiendo obtener animaciones coherentes con el prompt de instancia sin entrenar un modelo propio.
- Experimentacion con apilado de LoRAs: permite a desarrolladores probar la combinacion de dos adaptadores de difusion (el LoRA base NSFW general y este LoRA tematico) y evaluar la interaccion entre palabras disparadoras y control de movimiento.
- Investigacion sobre personalizacion de modelos de video de difusion abiertos: sirve como estudio de caso de ajuste de bajo rango en modelos I2V y de su comportamiento con prompts de instancia muy especificos.
- Prototipado de pipelines de generacion de video en local con diffusers: su tamano de repositorio (0,6 GB) lo hace manejable para pruebas en entornos de desarrollo que ya dispongan del modelo base.
- Evaluacion de riesgos de contenido y moderacion: el repositorio, marcado explicitamente como NSFW, puede usarse para estudiar el comportamiento de filtros y clasificadores sobre salidas de video generadas.
- Demostraciones de integracion de LoRAs en interfaces web o notebooks: al seguir la plantilla estandar de diffusers, se puede conectar a scripts de generacion por lotes sin adaptaciones especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0,6 GB en disco, pero la VRAM real depende del modelo base Wan 2.2 I2V y de la resolucion y duracion del video generado, datos no incluidos en la informacion proporcionada.
- GPU recomendadas: no disponible. Para la familia Wan 2.2 se suele necesitar memoria de gama profesional, pero la informacion proporcionada no especifica GPUs soportadas.
- Cabe en GPU de consumo: no disponible; no se indica en la model card.
- Opciones de despliegue: diffusers (libreria indicada en las etiquetas del repositorio). Otras opciones como ComfyUI, vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros LoRAs de la misma familia Wan 2.2 I2V, y no se dispone de cifras de comparacion de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Contenido explicito NSFW: tanto el nombre del repositorio como el modelo base (NSFW-LoRA) indican contenido sexual explicito, lo que condiciona su uso en entornos productivos o publicos.
- Licencia no disponible: no se declara licencia, por lo que no esta claro si el uso comercial esta permitido.
- Sin datos de entrenamiento ni de procedencia del dataset: no se puede evaluar la calidad, el sesgo ni la legitimidad de los datos usados para el ajuste.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de funcionamiento ni reportes de calidad.
- Depende de dos niveles de LoRA (adaptador sobre adaptador): la combinacion de pesos puede degradar la coherencia temporal o producir artefactos si no se ajustan los pesos de cada adaptador.
- Cobertura idiomatica no documentada, aunque las palabras disparadoras y los prompts de la model card estan en ingles.
- Riesgo de alucinacion y artefactos visuales propio de los modelos de difusion para video, especialmente en extremidades y movimientos repetitivos.
- No se documenta ningun mecanismo de seguridad ni filtrado de contenido en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iRyuXz/Wan-2.2-I2V-Footjob
- Modelo base: lopi999/Wan2.2-I2V_General-NSFW-LoRA (referenciado en el campo base_model; no se proporciona URL directa en la informacion disponible)
- Archivos del repositorio: https://huggingface.co/iRyuXz/Wan-2.2-I2V-Footjob/tree/main
