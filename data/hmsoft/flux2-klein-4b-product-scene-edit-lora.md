# HMSOFT/flux2-klein-4b-product-scene-edit-lora

## Resumen

`HMSOFT/flux2-klein-4b-product-scene-edit-lora` es un adaptador LoRA de rango 32 para el modelo base `black-forest-labs/FLUX.2-klein-base-4B` (4.000 millones de parametros, licencia Apache-2.0), orientado a edicion de imagenes por referencia. Su tarea concreta: tomar como referencia la foto de un producto sobre fondo blanco y generar el mismo producto integrado en una escena de estilo de vida (sala, escritorio, cocina, exterior o sostenido por una persona), preservando color, material, textura, logo impreso y forma.

El adaptador se entrena con 1.366 pares imagen-referencia/imagen-escena construidos automaticamente a partir del dataset Amazon Berkeley Objects (ABO), con filtrado mediante CLIP y CLIPSeg. No usa palabra de activacion (trigger word): el prompt sigue una plantilla fija con marcadores `<product>` y `<scene>`.

Su relevancia practica es doble: por un lado, cubre un caso de uso muy demandado en comercio electronico (generacion de imagenes lifestyle a partir de catalogos de producto); por otro, la propia model card documenta una evaluacion negativa honesta que muestra que el LoRA solo produce una mejora medible sobre el modelo base, no sobre la variante destilada de 4 pasos, lo que resulta util para fijar expectativas de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion FLUX.2 klein; rango 32 |
| Parametros totales | No disponible para el LoRA; el modelo base FLUX.2-klein-base-4B tiene 4.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | No disponible para el LoRA; la evaluacion del autor usa el base en Q4_0 GGUF |
| Idiomas soportados | No disponibles (el prompt de entrenamiento esta en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible explicitamente; tamano del repositorio 0,1 GB, compatible con el ecosistema de difusion (safetensors/GGUF segun el runtime) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 entrenado con `ostris/ai-toolkit` en modo de entrenamiento con imagen de control (control image training), sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Hiperparametros declarados: learning rate 1e-4, optimizador adamw8bit, resolucion de entrenamiento 512 px, batch size 1, precision fp32 sobre una GPU Kaggle T4. Se ejecutaron 1.750 pasos (objetivo inicial 2.000, interrumpido por el limite de 11 horas de la sesion de Kaggle), a unos 22,5 segundos por paso. El archivo publicado corresponde al checkpoint del paso 1.750.

El conjunto de datos consta de 1.366 pares generados automaticamente desde imagenes de listados de Amazon Berkeley Objects: cada par empareja una foto de producto sobre fondo blanco (referencia) con una foto lifestyle del mismo listado (objetivo). Se excluyeron ropa, calzado, fundas de movil y comestibles. La clasificacion de tipos de imagen se hizo con CLIP y solo se conservaron pares en los que CLIPSeg localizaba el producto en la escena y la similitud CLIP entre referencia y escena era al menos 0,6. El prompt de entrenamiento no emplea trigger word y sigue la plantilla: "Place the exact same `<product>` from the reference image `<scene>`, realistic lifestyle product photo. Keep its exact color, material, texture, printed logo and shape."

## Capacidades

- Edicion de imagenes por referencia: traslada un producto de una foto de fondo blanco a una escena lifestyle manteniendo color, material, textura, logo impreso y forma.
- Generacion de escenas variadas: interior luminoso, escritorio de oficina, cocina, exterior en patio o jardin, producto sostenido en la mano.
- Preservacion de identidad del producto: el objetivo declarado del entrenamiento es la consistencia de atributos visuales del objeto entre referencia y salida.
- Integracion con pipelines de difusion FLUX.2: funciona como adaptador sobre el modelo base, sin necesidad de palabra de activacion.
- Soporte de prompt en ingles mediante plantilla fija con marcadores de producto y escena.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision de entrada adicional ni capacidades de audio: es un adaptador de generacion de imagen.

## Casos de uso

- Generacion de imagenes lifestyle para catalogos de e-commerce: a partir de la foto de fondo blanco de un producto se obtiene una escena de uso realista para fichas de producto, reduciendo la necesidad de sesiones fotograficas. Es adecuado porque el LoRA se entreno especificamente con pares de listados de ABO.
- Enriquecimiento de fichas de marketplace: generar variantes en sala, escritorio y exterior para un mismo SKU, manteniendo la coherencia visual del articulo entre imagenes.
- Prototipado rapido de creatividades publicitarias: producir bocetos de anuncios con el producto en contexto antes de invertir en fotografia profesional.
- Pruebas A/B de escenarios de uso: comparar el rendimiento de un mismo producto presentado en cocina, escritorio o exterior para decidir el contexto de campana.
- Automatizacion de contenido para redes sociales: generar imagenes de producto en escenas cotidianas a partir del catalogo existente, con revision humana previa a publicacion.
- Validacion de pipelines de edicion por referencia: usar el adaptador como caso de prueba para evaluar la consistencia de color y forma en flujos de difusion con imagen de control.
- Generacion de variantes para merchandising y mockups: integrar el producto en escenas sostenidas por una persona o en superficies de exterior para maquetas comerciales.

## Benchmarks y rendimiento

La model card publica una evaluacion cuantitativa propia. La metrica es la distancia de tono/croma (Lab ab, mediana dentro de la mascara del producto) entre el producto generado y la referencia sobre fondo blanco; menor es mejor. Se probaron 5 productos no vistos en entrenamiento (vaso negro, termo de acero gris, botella translucida ahumada, mochila roja, silla de comedor azul) con 2 escenas x 4 semillas, inferencia local con el modelo destilado `FLUX.2-klein-4B` Q4_0 (stable-diffusion.cpp), 4 pasos, 1024 px, mismas semillas con y sin LoRA.

| Producto | Sin LoRA | Paso 1000 | Paso 1750 | Paso 1750 mejor / peor |
|---|---|---|---|---|
| Vaso negro | 4,9 | 4,4 | 4,5 | 5 / 1 |
| Termo de acero gris | 4,3 | 5,7 | 4,4 | 2 / 5 |
| Botella ahumada | 6,2 | 4,6 | 4,2 | 6 / 2 |
| Mochila roja | 10,4 | 14,5 | 14,2 | 1 / 7 |
| Silla azul | 7,5 | 6,3 | 6,3 | 6 / 1 |
| Todos (39 pares) | 6,73 | 7,14 (p=0,40) | 6,79 (p=0,90) | |

La prueba de permutacion de signos emparejada indica que la diferencia no es significativa sobre el modelo destilado. El seguimiento con el modelo base en el que se entreno el LoRA (Q4_0, 512 px, 50 pasos, CFG 4, ajustes de entrenamiento) muestra:

| Configuracion de inferencia | Sin LoRA | Con LoRA | p |
|---|---|---|---|
| Base `FLUX.2-klein-base-4B` Q4_0, 512 px, 50 pasos, CFG 4 | 7,98 | 4,75 | 0,025 |
| Destilado `FLUX.2-klein-4B` Q4_0, 512 px, 4 pasos | 6,57 | 5,87 | 0,21 |
| Destilado `FLUX.2-klein-4B` Q4_0, 1024 px, 4 pasos | 6,73 | 6,79 | 0,90 |

Conclusion declarada por el autor: usar el LoRA con el modelo base; el efecto no se transfiere de forma apreciable al modelo destilado de 4 pasos, y el factor principal es el desajuste base/destilado, no la resolucion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) por tratarse de un adaptador de generacion de imagen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el LoRA; depende del modelo base FLUX.2-klein-base-4B (4.000 millones de parametros). Con cuantizacion Q4_0 GGUF, el autor ejecuto inferencia local con el destilado en un entorno de consumo (stable-diffusion.cpp); el entrenamiento se realizo en una T4 de Kaggle con 16 GB de VRAM.
- GPU recomendadas: para el modelo base en precision completa o fp16 se recomienda GPU profesional (A100, H100, L40S). Para cuantizacion Q4_0/GGUF, GPU consumer de gama alta (RTX 4090, RTX 3090, RTX 4080) o incluso GPU de menor VRAM con cuantizaciones agresivas.
- Cabe en GPU consumer: si, en configuraciones cuantizadas; el propio autor entreno en una T4 y genero imagenes con Q4_0 en local.
- Opciones de despliegue: `stable-diffusion.cpp` (usado por el autor con Q4_0 GGUF); runtimes compatibles con FLUX.2 y adaptadores LoRA; integracion via `ostris/ai-toolkit` para reentrenamiento o ajuste.
- Latencia y throughput: no disponibles. El autor reporta 22,5 segundos por paso durante el entrenamiento en T4, no latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HMSOFT/flux2-klein-4b-product-scene-edit-lora` | LoRA rango 32 sobre base de 4.000 M | No aplica | Mejora de color sobre base (7,98 -> 4,75, p=0,025); sin efecto sobre destilado | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `black-forest-labs/FLUX.2-klein-base-4B` | 4.000 M | No aplica | Modelo base; sin adaptador de edicion de producto | Apache-2.0 | Disponible en Hugging Face |
| `black-forest-labs/FLUX.2-klein-4B` (destilado 4 pasos) | 4.000 M | No aplica | Inferencia en 4 pasos; el LoRA no transfiere mejora significativa | No disponible en la informacion | Disponible en Hugging Face |

No se dispone de datos de otros adaptadores LoRA comparables de edicion de producto en la informacion proporcionada.

## Limitaciones y advertencias

- El emparejamiento de datos es automatico: en una muestra visual de 30 pares, aproximadamente una cuarta parte resulto ruidosa (parte distinta del producto, un paquete, una silueta o una foto de kit).
- El color puede derivar: la iluminacion de la escena del modelo base altera el brillo. Se recomienda un paso separado de comprobacion y correccion de color.
- Los logotipos y las formas no se verifican automaticamente; hay que revisar las imagenes generadas antes de un uso comercial.
- Con el LoRA las escenas tienden a iluminacion mas brillante y neutra, lo que explica parte de la mejora de color medida.
- El modelo base a veces anade asas a tazas, con o sin LoRA.
- La textura de metal cepillado queda suavizada; una semilla anadio un asa inexistente al producto; los artefactos de transparencia en botellas translucidas no cambian; la mochila roja aparece mas saturada.
- La muestra de evaluacion es pequena (4 imagenes por producto) y los resultados sobre el modelo destilado de 4 pasos no son significativos.
- El adaptador esta pensado para el modelo base; usarlo con la variante destilada de 4 pasos produce efectos inconsistentes.
- El prompt de entrenamiento esta en ingles; no hay informacion sobre el comportamiento con prompts en castellano.
- Las imagenes de entrenamiento de ABO estan bajo CC BY 4.0 (credito a Amazon.com); el LoRA no implica aval de Amazon.com ni de UC Berkeley.
- La licencia del LoRA es Apache-2.0, la misma que el modelo base, por lo que el uso comercial esta permitido sujeto a los terminos de la licencia y a la revision de contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HMSOFT/flux2-klein-4b-product-scene-edit-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Variante destilada: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Herramienta de entrenamiento: https://github.com/ostris/ai-toolkit
- Dataset Amazon Berkeley Objects: https://amazon-berkeley-objects.s3.amazonaws.com/index.html
- Paper ABO (Collins et al., CVPR 2022): https://arxiv.org/abs/2201.08475
