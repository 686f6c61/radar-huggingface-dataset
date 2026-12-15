# Nekodeus/neko-tamil9-flux2-4b-v1

## Resumen

`Nekodeus/neko-tamil9-flux2-4b-v1` es un LoRA de personaje (character LoRA) para el modelo de generacion de imagenes **FLUX.2-klein-base-4B** de Black Forest Labs, entrenado por el usuario Nekodeus para representar a la actriz india Nayanthara. No es un modelo base autonomo, sino un adaptador de bajo rango (rank 16) que se aplica sobre el checkpoint de 4.000 millones de parametros de FLUX.2-klein, cuyo codificador de texto es Qwen3-4B.

El LoRA se activa mediante el token disparador `tamil9` incluido en el prompt y fue entrenado sobre 85 imagenes curadas y verificadas facialmente con OpenCV, con leyendas uniformes del tipo "a photo of tamil9 person". Forma parte del conjunto "Tamil Top-10" del autor, cuya dataset publica es `nekodeus/tamil-top10-v2`.

Su relevancia es limitada pero concreta: demuestra un flujo de entrenamiento reproducible de LoRA de personaje sobre FLUX.2-4B en una GPU consumer (T4 de Kaggle) con cuantizacion de 8 bits, y sirve como referencia tecnica para quien quiera replicar el pipeline con ai-toolkit. El repositorio aparece vacio (0,0 GB) en el momento de la consulta y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre FLUX.2-klein-base-4B, modelo de difusion text-to-image con codificador de texto Qwen3-4B |
| Parametros totales | No disponible (el LoRA usa network dim 16 y alpha 16; el modelo base tiene 4.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el limite practico lo fija el codificador de texto Qwen3-4B del modelo base) |
| Tipos de cuantizacion | No disponible para el LoRA; el entrenamiento uso base cuantizada en 8 bits y fp16 |
| Idiomas soportados | No disponible (los prompts se escriben en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de diffusers (formato de adaptador LoRA); el tamano del repo figura como 0,0 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (dim 16, alpha 16) acoplado a FLUX.2-klein-base-4B, un modelo de difusion de 4.000 millones de parametros que emplea un codificador de texto Qwen3-4B. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` bajo la arquitectura `flux2_klein_4b`, en una GPU NVIDIA T4 a traves de Kaggle.

Los hiperparametros documentados son: 2.000 pasos, resolucion en buckets de 512 y 768, learning rate 1e-4, optimizador AdamW8bit con batch size 1, precision fp16 con gradient checkpointing y base cuantizada a 8 bits. El dataset consta de 85 imagenes de Nayanthara verificadas con OpenCV y etiquetadas con una leyenda uniforme ("a photo of tamil9 person"). No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un LoRA de difusion.

## Capacidades

- Generacion de imagenes text-to-image de un personaje concreto (Nayanthara) al incluir el token `tamil9` en el prompt.
- Control de estilo y composicion mediante prompt de texto: la model card muestra el ejemplo "tamil9 Nayanthara, portrait photo, studio lighting".
- Integracion con pipelines de diffusers y ComfyUI sobre el checkpoint FLUX.2-klein-base-4B.
- Retratos y fotografias de estudio del personaje entrenado, segun las muestras incluidas en `samples/`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias: es un adaptador de difusion, no un modelo de lenguaje.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- **Generacion de retratos de personaje consistentes**: usar `tamil9` junto a descripciones de vestuario, iluminacion y encuadre para obtener variaciones coherentes del rostro entrenado en ilustracion, storyboards o prototipos visuales.
- **Prototipado de diseno de personajes para ficcion o animacion**: el LoRA fija la identidad facial y permite iterar sobre poses y escenarios sin reentrenar el modelo base.
- **Creacion de material promocional de fans o contenido editorial no comercial**: con 85 imagenes de referencia, el adaptador reproduce el rostro en fotografia de estudio o exterior.
- **Investigacion sobre LoRA de personajes en modelos de difusion de 4B**: el repositorio documenta hiperparametros completos (rank 16, 2.000 pasos, lr 1e-4, AdamW8bit, T4) y sirve como receta reproducible para experimentos academicos de personalizacion.
- **Evaluacion de pipelines de entrenamiento en GPU consumer**: el caso demuestra que un LoRA de personaje sobre FLUX.2-4B cabe en una T4 con cuantizacion de 8 bits y gradient checkpointing, util para comparar costes frente a A100/H100.
- **Generacion de datasets sinteticos de identidad para tareas de vision por computador**: las imagenes generadas con el token `tamil9` pueden alimentar experimentos de reconocimiento facial o aumentacion de datos, siempre que se respete la licencia y los derechos de imagen de la persona representada.
- **Integracion en flujos ComfyUI para artistas**: cargar el LoRA sobre FLUX.2-klein-base-4B y encadenar nodos de upscale o inpainting para producir variantes del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM del LoRA**: despreciable por si solo (adaptador de rango 16); el consumo lo determina el modelo base FLUX.2-klein-base-4B.
- **VRAM del modelo base**: no disponible en la informacion proporcionada. Como referencia general para un modelo de difusion de 4B en fp16, se necesitan aproximadamente 8-10 GB solo para pesos, mas memoria para activaciones y el codificador Qwen3-4B; en cuantizacion de 8 bits baja a unos 4-5 GB de pesos.
- **GPU recomendadas**: el entrenamiento se realizo en una NVIDIA T4 (16 GB) con cuantizacion de 8 bits y gradient checkpointing, lo que indica que el flujo es viable en GPUs consumer de gama media-alta. Para inferencia comoda se recomiendan RTX 3090/4090 (24 GB) o GPUs de datacenter como A100/H100 si se busca throughput alto.
- **Cabe en GPU consumer**: si, previsiblemente en tarjetas con 12-16 GB o mas segun cuantizacion; no hay datos verificados en la model card.
- **Opciones de despliegue**: pipelines `diffusers` de Hugging Face y ComfyUI, segun indica el autor.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-tamil9-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | LoRA rank 16 sobre base de 4B | Buckets 512/768 en entrenamiento | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| black-forest-labs/FLUX.2-klein-base-4B | Modelo base text-to-image | 4.000 millones | No disponible | No disponible en esta ficha | Hugging Face (modelo base referenciado) |
| Otros LoRA del set Tamil Top-10 (nekodeus/tamil-top10-v2) | LoRA de personaje | Rank 16 (mismo pipeline) | Buckets 512/768 | No disponible | Hugging Face (dataset publico) |

No se dispone de datos comparativos de rendimiento ni de otros adaptadores de personaje equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- **Repositorio vacio**: el tamano del repo figura como 0,0 GB, por lo que los pesos del LoRA pueden no estar disponibles o no haberse subido correctamente; conviene verificar antes de descargar.
- **Sesgo y sobreajuste**: entrenado con solo 85 imagenes y una leyenda uniforme ("a photo of tamil9 person"), el adaptador puede reproducir poses, fondos o iluminacion del dataset de entrenamiento y generalizar mal a angulos o expresiones no vistas.
- **Riesgo de alucinacion visual**: como todo modelo de difusion, puede generar rasgos faciales inconsistentes o artefactos, especialmente con prompts fuera del dominio de retrato.
- **Idioma**: los prompts de ejemplo estan en ingles; no hay datos sobre el comportamiento con prompts en tamil u otros idiomas.
- **Restricciones legales y eticas**: representa a una persona real (Nayanthara). Aunque la licencia del adaptador es Apache 2.0, el uso comercial de la imagen de una persona real puede requerir consentimiento y estar sujeto a derechos de imagen; la licencia del modelo base FLUX.2-klein-base-4B debe verificarse por separado.
- **Sin benchmarks**: no hay evaluaciones cuantitativas de calidad, fidelidad de identidad ni comparativas publicadas.
- **Dependencia del modelo base**: el LoRA no funciona de forma autonoma; requiere cargar FLUX.2-klein-base-4B con su codificador Qwen3-4B.
- **Caveat de produccion**: 0 descargas y 0 likes indican que el adaptador no ha sido validado por la comunidad; no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil9-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
- Libreria de inferencia (diffusers): https://github.com/huggingface/diffusers
