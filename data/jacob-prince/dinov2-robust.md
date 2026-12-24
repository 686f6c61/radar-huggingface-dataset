# jacob-prince/dinov2-robust

## Resumen

`jacob-prince/dinov2-robust` es una colección de checkpoints de un DINOv2 ViT-B/14 con cuatro tokens de registro (registers), ajustados de forma adversarial y sin etiquetas para que sus representaciones se mantengan estables frente a perturbaciones de la entrada. El modelo base lo desarrolla Meta (facebookresearch/dinov2) y estas variantes las publica el usuario jacob-prince, con contribuciones adicionales de Binxu Wang en el subconjunto de checkpoints con norma L2.

El problema que resuelve es la fragilidad de los descriptores de visión ante perturbaciones imperceptibles: en el modelo original, un ataque PGD con radio 8/255 hace caer la precisión Top-1 en ImageNet-1k del 84,6 % al 0,0 %, mientras que la variante ajustada mantiene un 14,1 %. El mecanismo es destilación con teacher congelado (el DINOv2 original) sobre la distancia MSE entre los 261 tokens finales (clase, registro y parche) del estudiante y del teacher sobre la imagen limpia.

Es relevante para investigación en neurociencia computacional y en robustez adversarial: el checkpoint `dinov2_vitb14_reg_linf_e8_tokens_s5000` es el backbone usado en experimentos de síntesis de estímulos en bucle cerrado en corteza visual de macaco. El repositorio pesa 12,8 GB y contiene decenas de checkpoints de 346 MB cada uno, organizados por norma de perturbación, radio y objetivo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/14 con 4 tokens de registro (dinov2_vitb14_reg) |
| Parametros totales | No disponible en la informacion proporcionada (backbone de ~86 M parametros segun la familia DINOv2 ViT-B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada con lados multiplos de 14 pixeles) |
| Tipos de cuantizacion | No disponible; los checkpoints se distribuyen en precision completa como state_dict de PyTorch |
| Idiomas soportados | No aplica (modelo de vision sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state_dict (.pt), 346 MB por checkpoint; repo total de 12,8 GB |

## Arquitectura y entrenamiento

El backbone es un ViT-B/14 con cuatro tokens de registro adicionales, la variante `dinov2_vitb14_reg` publicada por Meta. La entrada se preprocesa con la normalizacion estandar de DINOv2 (media y desviacion tipica de ImageNet, lados multiplos de 14). La salida son 261 tokens finales: un token de clase, cuatro tokens de registro y 256 tokens de parche para una entrada de 224x224.

El entrenamiento es una destilacion adversarial sin etiquetas con el DINOv2 original congelado como teacher. Para cada crop limpio de ImageNet se genera una perturbacion con un ataque de gradiente proyectado de 7 pasos bajo una cota L-infinity; el estudiante se entrena para que sus tokens (clase, registro y parche) sobre la imagen atacada vuelvan a acercarse a los del teacher sobre la imagen limpia. El objetivo `tokens` minimiza el MSE sobre los 261 tokens; `cls` solo sobre el token de clase; `clsce` suma a `cls` la entropia cruzada de una cabeza lineal congelada de Meta; `ce` usa solo esa entropia cruzada. La cabeza congelada es una capa lineal sobre 3.840 caracteristicas (tokens de clase de los cuatro ultimos bloques mas la media de los tokens de parche).

El conjunto `linf/` cubre radios de 8/255, 4/255, 2/255 y 1/255 con el objetivo `tokens`, guardando checkpoints entre 100 y 40.000 actualizaciones (el barrido de 8/255 llega a 40.000 continuando desde las 5.000). El conjunto `l2/` es una exploracion separada con perturbaciones L2, 5 pasos de ataque, 20.000 o 50.000 actualizaciones y schedule de warm-up mas coseno con decaimiento por capa; incluye radios L2 de 0,25 a 9 y los objetivos `cls`, `clsce` y `ce`. Los checkpoints `clsce` y `ce` usan etiquetas de ImageNet-1k; el resto se entrena sin etiquetas.

## Capacidades

- Extraccion de caracteristicas de imagen: devuelve tokens de clase, de registro y de parche utilizables como descriptores para clasificacion, recuperacion o analisis.
- Robustez adversarial: mantiene la alineacion de representaciones frente a perturbaciones L-infinity (hasta 8/255) y L2 (hasta radio 9).
- Clasificacion lineal sobre caracteristicas congeladas: compatible con la cabeza lineal oficial de Meta sobre 3.840 caracteristicas.
- Destilacion con teacher: pensado para mantener el espacio de representaciones del DINOv2 original, no para sustituirlo en tareas nuevas.
- Sin soporte de tool calling, agentes, generacion de texto ni capacidades multilingues: es exclusivamente un modelo de vision.
- Sin modo de razonamiento ni capacidades de audio.

## Casos de uso

- Investigacion en neurociencia visual: el checkpoint `linf_e8_tokens_s5000` es el backbone usado en experimentos de sintesis de estimulos en bucle cerrado en corteza visual de macaco, donde se necesita que las representaciones del modelo no cambien ante perturbaciones pequenas del estimulo presentado.
- Evaluacion de robustez adversarial de pipelines de vision: sirve como linea base para medir degradacion bajo ataques PGD frente a un DINOv2 no ajustado, con el mismo codigo de carga y preprocesado.
- Recuperacion de imagenes en entornos con ruido controlado: los descriptores de tokens de registro y parche se usan para indexar y recuperar imagenes cuando la entrada puede estar corrompida de forma acotada.
- Segmentacion y analisis denso de escenas: la variante `tokens` preserva los tokens de parche, que son la base de cabezas de segmentacion y estimacion de profundidad que consumen caracteristicas densas.
- Destilacion posterior a modelos propios: al ser un state_dict del backbone `dinov2_vitb14_reg`, se puede cargar directamente en pipelines existentes de `torch.hub` sin cambiar la interfaz.
- Estudio de trade-offs robustez frente a precision: la familia de checkpoints con radios 1/255 a 8/255 y objetivos `cls`, `clsce`, `ce` y `tokens` permite comparar en laboratorio cuanto se pierde en precision limpia por cada nivel de robustez, sin reentrenar.

## Benchmarks y rendimiento

Precision Top-1 en las 50.000 imagenes de validacion de ImageNet-1k, con las cabezas lineales publicadas por Meta (entrenadas sobre las caracteristicas del modelo original) y con sondas nuevas:

| Medida | DINOv2 original | Ajustado 8/255, 5.000 actualizaciones |
|---|---|---|
| Cabeza lineal de Meta, cuatro capas | 84,6 % | 65,4 % |
| Cabeza lineal de Meta, una capa | 84,4 % | 68,2 % |
| k-NN | 79,7 % | 68,1 % |
| Nueva sonda lineal | 80,6 % | 69,0 % |

Precision Top-1 bajo un ataque PGD de 10 pasos sobre la perdida de clasificacion (5.000 imagenes de validacion):

| Radio del ataque | DINOv2 original | Ajustado 8/255, 5.000 actualizaciones |
|---|---|---|
| 1/255 | 2,7 % | 60,0 % |
| 4/255 | 0,0 % | 37,0 % |
| 8/255 | 0,0 % | 14,1 % |

El repositorio informa tambien de la precision limpia de los otros ocho checkpoints del barrido de 8/255 y de los checkpoints a 5.000 actualizaciones de los barridos de 1/255, 2/255 y 4/255. Los checkpoints intermedios de los tres radios menores no fueron evaluados.

## Requisitos de hardware

- Un checkpoint individual pesa 346 MB, por lo que la inferencia en precision completa cabe en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090); el cuello de botella es la memoria de activaciones para lotes grandes, no los pesos.
- Para evaluacion con ataques de gradiente proyectado se necesita mantener el grafo de gradientes durante varios pasos, lo que multiplica el consumo de memoria; con lotes pequenos basta una GPU consumer de gama media.
- GPU de datacenter recomendadas para barridos: A100, H100 o cualquier GPU de 24 GB o mas, que permiten lotes amplios y ataque de 7 a 10 pasos sin fragmentar la ejemplificacion.
- Despliegue: el repositorio usa `torch.hub.load("facebookresearch/dinov2", "dinov2_vitb14_reg")` mas `load_state_dict`; no se distribuyen pesos en GGUF ni ONNX, por lo que no hay soporte directo en llama.cpp, Ollama ni TGI. La exportacion a TorchScript o ONNX requiere hacerla manualmente desde el state_dict.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El repositorio completo ocupa 12,8 GB, lo que exige espacio en disco considerable si se descargan todos los checkpoints; conviene descargar solo el archivo deseado con `hf_hub_download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision limpia ImageNet-1k | Robustez 8/255 PGD | Licencia |
|---|---|---|---|---|---|
| jacob-prince/dinov2-robust (linf e8, s5000) | ViT-B/14 (~86 M, no confirmado en la ficha) | Entrada de lados multiplos de 14 | 65,4 % (cabeza 4 capas de Meta) | 14,1 % | Apache-2.0 |
| DINOv2 ViT-B/14 with registers (Meta, original) | ViT-B/14 | Entrada de lados multiplos de 14 | 84,6 % (cabeza 4 capas) | 0,0 % | Apache-2.0 |
| DINOv2 ViT-B/14 sin registers (Meta) | ViT-B/14 | Entrada de lados multiplos de 14 | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 |
| Otras variantes adversariales de ViT | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa se reduce al modelo original de Meta frente a su variante ajustada: el ajuste adversarial sacrifica entre 12 y 19 puntos de precision limpia segun la sonda y gana entre 14 y 60 puntos en precision bajo ataque, dependiendo del radio.

## Limitaciones y advertencias

- El ajuste penaliza de forma notable la precision limpia: la cabeza lineal oficial de cuatro capas de Meta cae del 84,6 % al 65,4 %, y la sonda lineal nueva apenas alcanza el 69,0 %.
- La robustez es especifica del ataque y de la norma de entrenamiento: el barrido principal usa L-infinity de 7 pasos con PGD; un ataque de otro tipo, otra norma o muchos mas pasos puede degradar el resultado, y no se han publicado evaluaciones frente a ataques adaptativos.
- Los checkpoints `l2/` difieren de los `linf/` en varios hiperparametros a la vez (norma, numero de tokens, pasos de ataque, actualizaciones y schedule), por lo que cualquier diferencia observada entre ambos conjuntos no puede atribuirse aisladamente a la norma ni al objetivo.
- Los checkpoints `l2/` con objetivo `clsce` y `ce` se entrenaron con etiquetas de ImageNet-1k; si se requiere un regimen estrictamente sin etiquetas hay que usar el resto.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del dataset ImageNet-1k y del backbone DINOv2 subyacente.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el de una clasificacion segura y erronea bajo distribuciones fuera de dominio.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y inclusion del texto de licencia; no hay restricciones adicionales indicadas.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: es un artefacto de investigacion reciente (creado el 15 de diciembre de 2026), no un modelo validado en produccion.
- No se distribuyen formatos cuantizados ni exportaciones a GGUF/ONNX, lo que limita el despliegue en entornos que no sean PyTorch.
- Los checkpoints intermedios de los radios 1/255, 2/255 y 4/255 no fueron evaluados, por lo que su calidad real es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jacob-prince/dinov2-robust
- Codigo, ajustes de entrenamiento, scripts de evaluacion y figuras: https://github.com/jacob-prince/dinov2-robust
- Repositorio oficial de DINOv2 (Meta): https://github.com/facebookresearch/dinov2
- Checkpoint de ejemplo citado en la model card: `linf/dinov2_vitb14_reg_linf_e8_tokens_s5000.pt`
