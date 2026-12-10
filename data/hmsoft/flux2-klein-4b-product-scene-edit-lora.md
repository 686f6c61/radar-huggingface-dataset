# HMSOFT/flux2-klein-4b-product-scene-edit-lora

## Resumen

Este repositorio contiene una LoRA (Low-Rank Adaptation) para el modelo de edicion de imagenes FLUX.2 klein base 4B, desarrollada por el usuario HMSOFT. Su proposito concreto es transformar una fotografia de producto sobre fondo blanco en una escena de estilo de vida (habitacion, escritorio, exterior, sostenido o llevado por una persona) manteniendo la identidad visual del producto: color, material, textura, logotipo impreso y forma.

La LoRA se entrena sobre FLUX.2-klein-base-4B, un modelo de difusion de tipo flow-matching de aproximadamente 4 mil millones de parametros publicado por Black Forest Labs bajo licencia Apache-2.0. El adaptador tiene rango 32 y se entrena con la herramienta ai-toolkit de ostris en modalidad de control image training, con un dataset de 1.366 pares construidos automaticamente a partir de Amazon Berkeley Objects.

El dato mas relevante para quien evalue este modelo es que el propio autor declara que la evaluacion no muestra una mejora medible global: la publica como registro de entrenamiento, no como modelo recomendado. La distancia de croma en el espacio Lab entre el producto generado y la referencia apenas varia respecto al modelo base sin LoRA (6,73 sin LoRA frente a 6,79 con el checkpoint final, p=0,90), por lo que debe considerarse un experimento reproducible mas que una herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2 klein base 4B (flow matching) |
| Parametros totales | no disponible (el adaptador LoRA tiene rango 32; el modelo base es de ~4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible para la LoRA; el modelo base se evaluo con GGUF Q4_0 |
| Idiomas soportados | no disponible (los prompts de entrenamiento estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; tamano del repo 0,1 GB) |

## Arquitectura y entrenamiento

La LoRA se aplica sobre FLUX.2-klein-base-4B, un transformer de difusion de aproximadamente 4.000 millones de parametros orientado a edicion de imagenes por referencia. El adaptador tiene rango 32 y se entreno con ai-toolkit (ostris) en modo control image training, con learning rate 1e-4, optimizador adamw8bit, resolucion de 512 px, batch 1 y precision fp32 sobre una GPU Kaggle T4. Se completaron 1.750 pasos de los 2.000 previstos, interrumpidos por el limite de 11 horas de sesion de Kaggle, con un coste aproximado de 22,5 segundos por paso. El archivo publicado corresponde al checkpoint del paso 1.750.

El dataset consta de 1.366 pares imagen-referencia/imagen-escena generados automaticamente a partir de listados de Amazon Berkeley Objects (ABO). Cada par empareja una foto de producto sobre fondo blanco con una foto de estilo de vida del mismo listado. Se excluyeron ropa, calzado, fundas de movil y comestibles. Los tipos de imagen se clasificaron con CLIP y solo se conservaron pares en los que CLIPSeg detectaba el producto en la escena y la similitud CLIP entre referencia y escena era de al menos 0,6. No se empleo palabra de activacion (trigger word); el prompt de entrenamiento sigue la plantilla "Place the exact same <product> from the reference image <scene>, realistic lifestyle product photo. Keep its exact color, material, texture, printed logo and shape."

## Capacidades

- Edicion de imagen por referencia: recibe una foto de producto sobre fondo blanco y genera el mismo producto insertado en una escena descrita en el prompt.
- Preservacion de identidad visual del producto: el objetivo declarado es mantener color, material, textura, logotipo impreso y forma.
- Generacion de escenas de estilo de vida: habitacion luminosa, escritorio de oficina, cocina, exterior (patio o jardin), producto sostenido en la mano.
- Control mediante prompt textual en ingles con la plantilla de entrenamiento; no requiere palabra de activacion.
- Compatible con el modelo base FLUX.2 klein 4B, incluyendo su variante destilada para inferencia rapida (4 pasos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video.

## Casos de uso

- Catalogos de e-commerce: generar imagenes de estilo de vida a partir de las fotos de producto sobre fondo blanco ya existentes en el catalogo, reduciendo el coste de sesiones fotograficas adicionales. Requiere revision manual por la deriva de color documentada.
- Pruebas de concepto de pipelines de edicion por referencia: sirve como ejemplo funcional de entrenamiento de LoRA con ai-toolkit sobre FLUX.2 klein, util para equipos que quieran replicar el flujo con sus propios datos.
- Prototipado de herramientas de marketing: generar variantes de contexto (escritorio, cocina, exterior) para maquetas y presentaciones internas antes de encargar produccion fotografica.
- Investigacion sobre preservacion de identidad en edicion de imagenes: el repositorio incluye una metodologia de evaluacion reproducible (distancia de croma en Lab ab sobre la mascara del producto) que puede reutilizarse para comparar adaptadores.
- Experimentacion con datasets automaticos: el pipeline de filtrado con CLIP y CLIPSeg sobre ABO es un ejemplo de construccion de pares de entrenamiento a escala sin anotacion manual.
- Docencia y formacion: caso de estudio realista sobre los limites de las LoRA de bajo rango y de la discrepancia entre resolucion de entrenamiento e inferencia.

## Benchmarks y rendimiento

El autor publica una evaluacion propia con 5 productos no vistos en entrenamiento, 2 escenas y 4 semillas por combinacion (39 pares), midiendo la distancia de croma (Lab ab, mediana dentro de la mascara del producto) entre el producto generado y la referencia sobre fondo blanco. Menor es mejor. Inferencia con FLUX.2-klein-4B Q4_0 GGUF (stable-diffusion.cpp), 4 pasos, 1024 px.

| Producto | Sin LoRA | Paso 1000 | Paso 1750 | Paso 1750 mejor / peor |
|---|---|---|---|---|
| Vaso negro | 4,9 | 4,4 | 4,5 | 5 / 1 |
| Taza de acero gris | 4,3 | 5,7 | 4,4 | 2 / 5 |
| Botella translucida ahumada | 6,2 | 4,6 | 4,2 | 6 / 2 |
| Mochila roja | 10,4 | 14,5 | 14,2 | 1 / 7 |
| Silla azul | 7,5 | 6,3 | 6,3 | 6 / 1 |
| Todos (39 pares) | 6,73 | 7,14 (p=0,40) | 6,79 (p=0,90) | |

El test de permutacion pareado con sign-flip no muestra diferencia significativa en ninguno de los dos checkpoints. La conclusion declarada por el autor es que no hay mejora global medible. No se han publicado resultados de benchmarks estandar (FID, CLIPScore, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para esta LoRA; depende del modelo base FLUX.2 klein 4B y de la cuantizacion empleada.
- GPU recomendadas: el autor entreno la LoRA en una T4 de Kaggle (16 GB) a 512 px con fp32; para inferencia a 1024 px se recomienda al menos una GPU consumer de gama alta (RTX 4090, 24 GB) o profesional (A100, H100) si se busca throughput.
- Cabe en GPU consumer: si, segun la evidencia del autor, que ejecuto inferencia local con el modelo base cuantizado a Q4_0 GGUF.
- Opciones de despliegue: stable-diffusion.cpp con GGUF (usado en la evaluacion); el ecosistema de FLUX.2 admite tambien otras herramientas de difusion, aunque no se detallan en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de entrenamiento (22,5 s/paso en T4 a 512 px).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta LoRA (HMSOFT) | rango 32 sobre base ~4B | Adaptador LoRA de edicion por referencia | 512 px entrenamiento, 1024 px evaluacion | Apache-2.0 | Hugging Face |
| FLUX.2-klein-base-4B (sin LoRA) | ~4B | Modelo base de edicion por referencia | no disponible | Apache-2.0 | Hugging Face |
| FLUX.2-klein-4B destilado | ~4B | Variante destilada para inferencia rapida (4 pasos) | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de edicion de producto en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que no hay mejora medible global; el modelo se publica como registro de entrenamiento, no como modelo recomendado.
- El emparejamiento del dataset es automatico: en una muestra visual de 30 pares, aproximadamente una cuarta parte resulto ruidosa (otra parte del producto, un bundle, una silueta o una foto de kit).
- Deriva de color documentada: la iluminacion de la escena generada por el modelo base altera el brillo; se recomienda un paso separado de verificacion y correccion de color.
- Logotipos y formas no se verifican automaticamente; es obligatorio revisar las imagenes generadas antes de cualquier uso comercial.
- La textura de metal cepillado se suaviza; una semilla genero un asa inexistente en el producto; los artefactos de transparencia en botellas translucidas persisten; la mochila roja se satura en exceso.
- Desajuste entre entrenamiento (base a 512 px) y evaluacion (destilado a 1024 px), sospechoso pero no verificado como causa del efecto debil.
- Entrenamiento incompleto: 1.750 de 2.000 pasos previstos.
- Prompts de entrenamiento en ingles; no hay evidencia de soporte multilingue.
- Las imagenes de entrenamiento proceden de Amazon Berkeley Objects (CC BY 4.0); se debe atribuir a Amazon.com y citar Collins et al., CVPR 2022. No se implica respaldo de Amazon.com ni de UC Berkeley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HMSOFT/flux2-klein-4b-product-scene-edit-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Herramienta de entrenamiento ai-toolkit: https://github.com/ostris/ai-toolkit
- Dataset Amazon Berkeley Objects: https://amazon-berkeley-objects.s3.amazonaws.com/index.html
- Paper ABO (Collins et al., CVPR 2022): https://arxiv.org/abs/2207.14749
- stable-diffusion.cpp (inferencia GGUF): https://github.com/leejet/stable-diffusion.cpp
