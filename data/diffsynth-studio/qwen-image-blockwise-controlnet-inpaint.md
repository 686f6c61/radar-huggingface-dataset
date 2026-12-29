# DiffSynth-Studio/Qwen-Image-Blockwise-ControlNet-Inpaint

## Resumen

Qwen-Image-Blockwise-ControlNet-Inpaint es un adaptador ControlNet de relleno de imagen (inpainting) desarrollado por DiffSynth-Studio sobre el modelo de difusion de imagenes Qwen-Image, de Qwen. Su funcion es permitir la regeneracion de regiones delimitadas por una mascara dentro de una imagen existente, manteniendo el resto de la composicion intacta, mediante un bloque de control inyectado en la red de difusion.

El modelo se ha entrenado con el marco de trabajo DiffSynth-Studio y con el conjunto de datos Qwen-Image-Self-Generated-Dataset, generado por el propio Qwen-Image. Es compatible con dos bases distintas: sobre Qwen-Image realiza inpainting puro y sobre Qwen-Image-Edit permite editar una region concreta de la imagen siguiendo una instruccion textual.

Su relevancia actual radica en que cubre la carencia de control estructural fino en la familia Qwen-Image: permite pipelines de edicion transparentes y reproducibles (mascara mas prompt) sin reentrenar el modelo base, con un unico fichero de pesos adapter de 2,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet (adapter "blockwise") sobre un modelo de difusion base Qwen-Image |
| Parametros totales | no disponible (repo de 2,3 GB; alcance de parametros sin verificar) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo documenta bfloat16) |
| Idiomas soportados | no disponible (las instrucciones del ejemplo de la card estan en ingles) |
| Licencia | other (licencia personalizada del autor, no estandar) |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

Se trata de un adaptador ControlNet con esquema "blockwise": en lugar de un ControlNet clasico con un unico bloque, el control se aplica por bloques a lo largo de la red de difusion, de forma que la mascara de inpainting y la imagen de control condicionan la generacion en varios puntos del proceso. El adaptador se acopla al transformer de difusion de Qwen-Image, junto con su text encoder y su VAE. No se detalla en la informacion disponible el numero de capas, el numero de parametros del adaptador ni la dimension de las caracteristicas.

El entrenamiento se ha realizado con DiffSynth-Studio y el dataset Qwen-Image-Self-Generated-Dataset. No se especifican numero de tokens, numero de imagenes, pasos de entrenamiento, resolucion de entrenamiento ni si hubo ajuste con RLHF o DPO (en un modelo de difusion de este tipo, no consta ningun proceso de alineacion). Si se indica que los datos de relleno se construyeron sobre regiones rectangulares (cajas), lo que condiciona la generalizacion a mascaras no rectangulares.

## Capacidades

- Relleno de imagen (inpainting) guiado por mascara: regeneracion de la region enmascarada segun un prompt textual.
- Edicion selectiva de zonas: en combinacion con Qwen-Image-Edit, edita una region concreta respetando el resto de la imagen, siguiendo una instruccion de edicion en el prompt.
- Control estructural por bloques (blockwise ControlNet): la condicion de control se aplica en varios bloques del transformer de difusion.
- Compatibilidad dual con dos modelos base (Qwen-Image y Qwen-Image-Edit) usando el mismo fichero de pesos.
- Inferencia determinista con semilla (`seed`) y control de pasos de muestreo (40 pasos en los ejemplos de la card).
- Resolucion de trabajo en los ejemplos: 1328 x 1328 pixeles.
- No soporta tool calling, agentes, ni generacion de codigo o matematicas: es un modelo de generacion y edicion de imagenes.

## Casos de uso

- Retoque de producto en e-commerce: eliminar un objeto de una fotografia (etiqueta, fondo, cable) mediante una mascara rectangular y un prompt que describa la zona deseada, sin rehacer el resto de la imagen.
- Edicion de retratos y fotografia: sustituir detalles concretos (gafas, vestuario, pelo) sobre una mascara acotada, aprovechando la variante con Qwen-Image-Edit para instrucciones en lenguaje natural.
- Eliminacion de marcas de agua o logos en material propio: inpainting de zonas rectangulares delimitadas por mascara, util en pipelines de limpieza de imagenes con derechos propios.
- Sector inmobiliario y arquitectura: relleno de mobiliario o decoracion en estancias a partir de una mascara sobre la zona vacia, manteniendo muros y perspectiva.
- Flujos creativos de storyboard y concept art: iterar sobre zonas concretas de una ilustracion sin regenerar la imagen completa, con semilla fija para reproducibilidad.
- Integracion en pipelines de generacion controlada: uso del adaptador como capa de control en herramientas basadas en DiffSynth-Studio para automatizar ediciones por lotes a partir de imagenes mas mascaras.
- Demostracion y evaluacion comparativa de ControlNet blockwise: el ejemplo de la card (barco en mar tormentoso, robot en jardin) sirve como caso de validacion visual para comparar variantes del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con exactitud; orientativamente, la carga de Qwen-Image (transformer, text encoder y VAE) junto con el adaptador de 2,3 GB exige memoria de GPU de clase alta, aunque la informacion proporcionada no confirma una cifra concreta.
- GPU recomendadas: no disponibles en la informacion. El ejemplo de la card usa `device="cuda"` y `torch_dtype=torch.bfloat16`, lo que implica GPU compatible con bfloat16.
- Cabeza en GPU de consumo: no disponible; el ejemplo usa 1328 x 1328 y 40 pasos, resolucion que en general no entra en GPU de consumo sin cuantizacion o offloading, pero no hay datos confirmados.
- Opciones de despliegue documentadas: DiffSynth-Studio (`QwenImagePipeline`, `ModelConfig`, `ControlNetInput`) instalado desde el repositorio de GitHub y pesos de ModelScope.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible alternativas equiparables de ControlNet de inpainting para Qwen-Image con las que comparar parametros, contexto, rendimiento, licencia y disponibilidad. Comparativa: no disponible.

| Modelo | Base | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-Blockwise-ControlNet-Inpaint | Qwen-Image / Qwen-Image-Edit | Adapter ControlNet | other | Hugging Face (DiffSynth-Studio) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La propia model card advierte de costuras o transiciones poco armonicas entre la region regenerada y la region no regenerada (bordes de la mascara).
- El entrenamiento se ha hecho con regiones rectangulares: la generalizacion a mascaras no rectangulares puede ser deficiente.
- Licencia "other" no estandar: no hay confirmacion de permisos de uso comercial, ni de restricciones derivadas del modelo base Qwen-Image/Edit; conviene revisar los terminos del autor y del base model antes de explotarlo.
- Riesgo de alucinacion visual: el prompt controla el contenido regenerado y puede introducir elementos no deseados dentro de la mascara; no hay garantia de consistencia semantica con el contexto.
- Sin datos sobre idiomas soportados para los prompts; los ejemplos estan en ingles.
- Ficha creada el 2026-12-29 con 0 descargas y 0 "likes": el modelo no tiene validacion de la comunidad; datos de pipeline no disponibles.
- No se documentan metodos de cuantizacion; solo se ha probado bfloat16 en las instrucciones.
- Es imprescindible cargar el modelo base (Qwen-Image o Qwen-Image-Edit) y el text encoder, tokenizer y VAE asociados: el adaptador no funciona de forma aislada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DiffSynth-Studio/Qwen-Image-Blockwise-ControlNet-Inpaint
- Modelo base Qwen-Image (ModelScope): https://www.modelscope.cn/models/Qwen/Qwen-Image
- Qwen-Image-Edit (ModelScope): https://www.modelscope.cn/models/Qwen/Qwen-Image-Edit
- Framework DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Dataset Qwen-Image-Self-Generated-Dataset: https://www.modelscope.cn/datasets/DiffSynth-Studio/Qwen-Image-Self-Generated-Dataset
