# dntletmesolome/futoji_ssd

## Resumen

futoji_ssd v6 es un adaptador LoRA de estilo para el modelo de generacion de imagenes SSD-1B de Segmind, un transformer de difusion de aproximadamente 1.300 millones de parametros. Lo desarrolla el usuario dntletmesolome y su proposito es transferir un estilo grafico concreto —conocido como futoji (contorno grueso)— caracterizado por lineas negras muy marcadas, areas de color plano, una paleta viva y limitada, y un acabado tipo poster. El adaptador se aplica sobre el UNet del modelo base y no modifica el text encoder.

La relevancia de esta ficha es acotada: se trata de un LoRA de nicho, sin descargas ni interacciones registradas en el momento de la consulta, entrenado sobre un dataset muy pequeno (48 imagenes) y orientado a un unico estilo visual. No obstante, resulta un ejemplo util de adaptacion eficiente de un modelo compacto de difusion mediante LoRA de rango 64, con un peso de fichero de unos 173 MB que se puede cargar sobre el modelo base sin reentrenar.

La version v6 se entrena a 1024 px en lugar de 512 px, lo que segun el autor refuerza notablemente la transferencia de estilo respecto a versiones anteriores. El modelo solo declara soporte de idioma ingles y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de un modelo de difusion text-to-image (SSD-1B) |
| Parametros totales | No disponible (el adaptador pesa 173.359.456 bytes; el modelo base SSD-1B tiene ~1.300 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en fp16/safetensors; el modelo base admite las cuantizaciones habituales de difusion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`futoji_ssd_v6.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado exclusivamente al UNet del modelo base segmind/SSD-1B, un transformer de difusion compacto de aproximadamente 1.300 millones de parametros. El entrenamiento se realizo a 1024 px sobre un dataset de 48 imagenes, con batch efectivo de 2 y precision fp16. La release publicada corresponde al checkpoint del paso 500. No se especifica en la informacion disponible el numero total de pasos, la tasa de aprendizaje ni la composicion detallada del dataset.

La innovacion principal respecto a versiones previas es el cambio de resolucion de entrenamiento: pasar de 512 px a 1024 px produjo, segun el autor, una transferencia de estilo mucho mas marcada. El adaptador incorpora una palabra de activacion (`futoji_ssd1b`) y se recomienda aplicarlo con un peso de 0,7, ya que a peso 1,0 se rompe aproximadamente la mitad de las composiciones de prueba, mientras que a 0,7 se mantiene la composicion en 7 de 8 celdas de test. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un LoRA de estilo.

## Capacidades

- Generacion de imagenes text-to-image en estilo futoji (contorno grueso, color plano, paleta viva y acabado grafico tipo poster).
- Transferencia de estilo sobre el modelo base SSD-1B mediante la palabra de activacion `futoji_ssd1b`.
- Generacion a resolucion de 1024 x 1024, con ajustes recomendados de 25 pasos y CFG 9.
- Combinacion con etiquetas de estilo complementarias como `radical shape language`, `deliberate imperfection` y `color blocking`.
- Control de intensidad del estilo mediante el peso del LoRA (recomendado 0,7; maximo 1,0).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision de entrada, audio ni modo thinking: es exclusivamente un adaptador de generacion de imagenes.

## Casos de uso

- Ilustracion de portadas y carteles: el estilo de contorno grueso y color plano encaja en disenos tipo poster, y el LoRA se aplicaria con peso 0,7 y 25 pasos para obtener composiciones legibles y muy estilizadas.
- Creacion de avatares e iconos de perfil: la paleta viva y las formas planas producen imagenes reconocibles a tamano pequeno, utiles para comunidades o productos con identidad grafica marcada.
- Prototipado de direccion de arte: un estudio puede generar rapidamente variaciones de un concepto visual en este estilo antes de encargar la ilustracion final, aprovechando que el modelo base es compacto.
- Contenido para redes sociales y merchandising: generacion de ilustraciones cuadradas a 1024 px listas para publicacion o impresion en formatos promocionales.
- Exploracion creativa y experimentacion con LoRA: sirve como caso de estudio de adaptacion de estilo sobre modelos de difusion pequenos, con un adaptador de 173 MB facil de cargar y sustituir.
- Generacion de fondos y elementos graficos: aunque el autor advierte que a pesos altos los fondos pueden volverse formas abstractas, ese comportamiento puede explotarse deliberadamente para fondos decorativos.
- Educacion y demostraciones: util para mostrar en talleres como un LoRA de bajo rango modifica el estilo de un modelo base sin reentrenarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una evaluacion cualitativa interna: a peso 1,0 se rompieron aproximadamente la mitad de las composiciones de prueba, mientras que a peso 0,7 se mantuvo la composicion en 7 de 8 celdas de test.

## Requisitos de hardware

- El adaptador en si ocupa unos 173 MB, por lo que su carga anade un coste de memoria minimo sobre el modelo base.
- El requisito real lo marca SSD-1B (~1.300 millones de parametros). En fp16 se estima en torno a 3-4 GB de VRAM para los pesos del modelo, mas el overhead de activaciones y del text encoder; no se dispone de cifras oficiales en la informacion proporcionada.
- Cabe en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3060 de 12 GB en adelante); en tarjetas de 8 GB puede requerir fp16 con atencion eficiente o cuantizacion del modelo base. Estas estimaciones son orientativas y no estan confirmadas por el autor.
- GPU profesionales como A100 o H100 permiten inferencia holgada y mayor throughput, aunque para un modelo de este tamano no son imprescindibles.
- Opciones de despliegue: el ecosistema de difusion habitual (Diffusers de Hugging Face, ComfyUI, Automatic1111/Forge) admite la carga de LoRA en safetensors sobre SSD-1B; no se documentan integraciones especificas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| futoji_ssd v6 | LoRA de estilo sobre SSD-1B | Adaptador ~173 MB; base ~1,3B | 1024 x 1024 | Apache 2.0 | Hugging Face (0 descargas) |
| segmind/SSD-1B | Modelo base text-to-image | ~1,3B | Resolucion de entrenamiento no confirmada en esta ficha | Apache 2.0 | Hugging Face |
| SDXL | Modelo base text-to-image | ~2,6B (UNet) | 1024 x 1024 | OpenRAIL++ | Hugging Face |
| SD 1.5 | Modelo base text-to-image | ~0,86B | 512 x 512 | CreativeML OpenRAIL-M | Hugging Face |

La comparacion con otros LoRA de estilo concretos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (48 imagenes), lo que puede limitar la generalizacion del estilo a composiciones o tematicas no vistas.
- Migracion de color documentada por el autor: en algunos casos el color de una prenda puede desplazarse a otro elemento, o aparecer parches magenta en el pelo, independientemente del peso usado.
- A pesos altos los fondos pueden convertirse en formas abstractas, lo que reduce el control sobre la escena.
- A peso 1,0 se rompe aproximadamente la mitad de las composiciones de prueba; se recomienda 0,7.
- Soporte unicamente de ingles; las indicaciones en otros idiomas pueden degradar el resultado.
- Riesgo de alucinacion visual y de resultados inconsistentes inherente a los modelos de difusion; no hay evaluacion cuantitativa publicada.
- No se documentan sesgos especificos, pero al derivar de SSD-1B hereda los sesgos del modelo base y de su dataset.
- Licencia Apache 2.0, que permite uso comercial, pero al ser obra derivada de SSD-1B conviene conservar la atribucion a Segmind indicada por el autor.
- Modelo de nicho con cero descargas y cero interacciones: no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/dntletmesolome/futoji_ssd
- Modelo base SSD-1B: https://huggingface.co/segmind/SSD-1B
