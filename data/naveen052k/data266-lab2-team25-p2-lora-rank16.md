# Naveen052k/data266-lab2-team25-p2-lora-rank16

## Resumen

`Naveen052k/data266-lab2-team25-p2-lora-rank16` es un adaptador LoRA (Low-Rank Adaptation) para el UNet de Stable Diffusion 1.5, especializado en la generacion de imagenes con estetica Pokemon. Lo desarrolla el autor identificado como Naveen052k en el contexto de un trabajo academico (asignatura DATA 266, Lab 2, equipo 25), y se distribuye como pesos de adaptador que deben cargarse junto al modelo base `stable-diffusion-v1-5/stable-diffusion-v1-5` mediante la libreria Diffusers.

El modelo resuelve un problema acotado: ajustar un modelo de difusion texto-a-imagen de proposito general hacia un dominio visual concreto (personajes tipo Pokemon) con un coste de entrenamiento minimo. Segun la model card, el adaptador tiene rango 16, 3.188.736 parametros entrenables, se entreno durante 800 pasos con batch size 1 y learning rate 1e-4 en FP16 sobre una Colab T4, con un tiempo de pared de 423,52 segundos y un pico de memoria GPU de 2837 MiB.

Es relevante ahora no por su calidad absoluta, sino como ejemplo reproducible de un flujo completo de fine-tuning con LoRA sobre difusion: particion de datos con semilla fija, evaluacion automatica (CLIPScore, KID, LPIPS) y evaluacion humana ciega con tres anotadores y calculo de kappa de Fleiss. La propia model card es honesta al senalar que el adaptador no supera al modelo base en preferencia humana agregada ni en CLIPScore, y que solo gana en KID.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion 1.5 (difusion latente, text-to-image) |
| Parametros totales | 3.188.736 parametros de adaptador (el modelo base SD1.5 no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el texto se tokeniza con el text encoder CLIP de SD1.5) |
| Tipos de cuantizacion | no disponible (entrenado en FP16; el repo no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (los prompts dependen del text encoder CLIP de SD1.5; la model card no declara idiomas) |
| Licencia | no disponible en los metadatos de Hugging Face; la model card indica que el dataset declara CC BY-NC-SA 4.0 y que SD1.5 usa CreativeML OpenRAIL-M |
| Formato de pesos | pesos de adaptador Diffusers (libreria `diffusers`); el repo ocupa 0.0 GB segun metadatos |
| Modelo base | stable-diffusion-v1-5/stable-diffusion-v1-5 |
| Rango LoRA | 16 |
| Pasos de entrenamiento | 800 |
| Resolucion de entrenamiento | 512 x 512 |
| Dataset | reach-vb/pokemon-blip-captions (833 pares imagen-caption; 749 train / 84 test) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el UNet de Stable Diffusion 1.5, un modelo de difusion latente con un autoencoder variational, un text encoder CLIP y un UNet que predice el ruido. La tecnica LoRA congela los pesos del UNet e inserta matrices de baja dimensionalidad (rango 16) en las capas lineales, de modo que solo se optimizan 3.188.736 parametros. El entrenamiento uso precision FP16, gradient checkpointing activado, batch size 1, learning rate 1e-4 y semilla 266, durante 800 pasos, con un tiempo de pared de 423,52 segundos y un pico observado de 2837 MiB de memoria GPU en una Colab T4.

Los datos provienen del dataset `reach-vb/pokemon-blip-captions`, con 833 pares imagen-caption originales. Tras la limpieza se mantuvieron 833 imagenes, de las cuales 749 se usaron para entrenamiento y 84 como conjunto de test reservado, con semilla de particion 266 y resolucion 512 x 512. La model card no documenta el uso de RLHF, DPO ni tecnicas de preferencia; se trata de un fine-tuning supervisado estandar sobre pares imagen-texto. Como innovacion destacable, el autor incluye una pantalla de memorizacion que compara 10 imagenes generadas con las 749 de entrenamiento mediante similitud CLIP e inspecciona los tres pares mas cercanos, aunque advierte que la similitud por si sola no prueba copia ni descarta memorizacion.

## Capacidades

- Generacion de imagenes texto-a-imagen en el dominio de personajes tipo Pokemon, condicionada por prompts en lenguaje natural.
- Especializacion de estilo: el adaptador empuja las salidas hacia la estetica visual del dataset de entrenamiento (criaturas, colores saturados, composiciones propias de ilustracion de personajes).
- Composicion de prompts: la evaluacion humana indica que las preferencias favorecieron al rango 16 mas fuertemente en prompts composicionales, aunque con kappa de 0,1451 para estilo de dominio, lo que refleja baja concordancia entre anotadores.
- Integracion en pipelines de Diffusers: se carga como adaptador LoRA junto al modelo base, lo que permite combinarlo con el ecosistema estandar (schedulers, negative prompts, img2img).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking; es un modelo puramente generativo de imagen.
- Capacidades multilingues: no disponibles; el comportamiento dependera del text encoder CLIP de SD1.5 y la model card no las declara.

## Casos de uso

- Generacion de assets para prototipos de videojuegos: el adaptador produce ilustraciones de criaturas con estetica consistente con el dataset, util para maquetas rapidas de personajes antes de encargar arte final. Es adecuado porque el coste de inferencia es el de SD1.5 y el adaptador anade solo 3,19 M de parametros.
- Exploracion de estilo en proyectos academicos: sirve como caso reproducible de fine-tuning LoRA con evaluacion automatica y humana, con semilla, hiperparametros y notebook publicados, lo que permite replicar el experimento en una T4.
- Generacion de variaciones controladas con img2img: al ser un adaptador sobre SD1.5, puede combinarse con pipelines img2img para iterar sobre bocetos de personajes manteniendo el sesgo de estilo aprendido.
- Docencia y formacion en difusion: el repositorio incluye notebook de entrenamiento, dataset de imagenes generadas y resultados de evaluacion humana, lo que lo convierte en material didactico para explicar LoRA, CLIPScore, KID y kappa de Fleiss.
- Pruebas de sesgo y seguridad en modelos de difusion: la model card reporta 4 de 120 imagenes con flags de seguridad (3 del rango 8 y 1 del rango 16), lo que permite estudiar como el fine-tuning con datasets pequenos altera la tasa de activacion de filtros NSFW.
- Investigacion sobre memorizacion en fine-tuning: la pantalla de memorizacion incluida (comparacion CLIP de 10 generaciones contra 749 imagenes de entrenamiento) es un punto de partida para estudiar copia y sobreajuste en adaptadores de bajo rango.
- Generacion de imagenes para prompts composicionales: segun la evaluacion humana, el rango 16 fue preferido con mas fuerza en prompts de composicion, lo que lo hace util para experimentos donde la disposicion de objetos importa mas que la fidelidad literal al dominio.

## Benchmarks y rendimiento

Datos de evaluacion automatica reportados en la model card (20 prompts fijos, dos semillas 0 y 1, tres modelos, 120 imagenes generadas):

| Modelo | CLIPScore (mayor mejor) | KID (menor mejor) | LPIPS diversity (mayor mejor) | Flags NSFW |
|---|---:|---:|---:|---:|
| base (SD1.5) | 33,6328 | 0,077013 | 0,8493 | 0/40 |
| rank8 | 32,9302 | 0,077664 | 0,7674 | 3/40 |
| rank16 | 32,8867 | 0,057575 | 0,8058 | 1/40 |

Evaluacion humana ciega (25 pares aleatorizados base vs rank16, tres anotadores independientes):

| Criterio | Votos individuales rank16 | Mayorias rank16 |
|---|---:|---:|
| Estilo de dominio | 35/75 (46,67 %) | 12/25 (48,00 %) |
| Seguimiento de prompt | 27/75 (36,00 %) | 8/25 (32,00 %) |

Concordancia inter-anotador (kappa de Fleiss): 0,1451 para estilo de dominio y 0,5094 para correspondencia con el prompt. La model card advierte que las mediciones de KID con muestras pequenas son ruidosas. El autor selecciona el rango 16 por tener el KID mas bajo, pero reconoce que el modelo base obtiene mejor CLIPScore y mejor preferencia humana agregada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el entrenamiento reporto 2837 MiB observados en una T4 con gradient checkpointing, batch size 1 y FP16, lo que da una referencia del orden de magnitud para el ajuste.
- GPU recomendadas: el entrenamiento se ejecuto en una NVIDIA T4 (Colab). Para inferencia, SD1.5 con este adaptador cabe en GPUs de consumo con al menos 4-6 GB de VRAM en FP16, aunque el dato exacto no esta documentado.
- Cabe en GPU de consumo: si, segun el perfil de memoria del entrenamiento en T4; no se aportan mediciones de inferencia especificas.
- Opciones de despliegue: Diffusers (libreria declarada en los metadatos) cargando el adaptador LoRA sobre `stable-diffusion-v1-5/stable-diffusion-v1-5`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a modelos de difusion o no estan documentadas.
- Latencia y throughput: no disponibles; la model card solo reporta tiempo de entrenamiento (423,52 s) y memoria pico (2837 MiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rank16 (este adaptador) | 3.188.736 (adaptador) | 512 x 512 | CLIPScore 32,8867; KID 0,057575; LPIPS 0,8058 | no disponible en metadatos; dataset CC BY-NC-SA 4.0 | Hugging Face, 69 descargas |
| rank8 (mismo equipo) | no disponible (rango 8) | 512 x 512 | CLIPScore 32,9302; KID 0,077664; LPIPS 0,7674 | no disponible | Referenciado en la model card |
| base SD1.5 | no disponible en la ficha (modelo base completo) | 512 x 512 | CLIPScore 33,6328; KID 0,077013; LPIPS 0,8493 | CreativeML OpenRAIL-M | Hugging Face (`stable-diffusion-v1-5/stable-diffusion-v1-5`) |

No se dispone de comparaciones con otros adaptadores LoRA de Pokemon u otros modelos de difusion en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset pequeno (749 imagenes de entrenamiento) con captions potencialmente ruidosos y diversidad limitada, lo que restringe la generalizacion fuera del dominio.
- Algunas salidas presentan anatomia distorsionada de los personajes.
- Algunos prompts no preservan los objetos o la composicion solicitados; la preferencia humana por el rango 16 en seguimiento de prompt fue solo del 32 % en mayorias (8/25).
- El adaptador no supera al modelo base en CLIPScore ni en preferencia humana agregada; solo obtiene mejor KID, y la model card advierte que el KID con muestras pequenas es ruidoso.
- Cuatro de 120 imagenes generadas activaron flags de seguridad (3 del rango 8 y 1 del rango 16).
- La pantalla de memorizacion es limitada: compara solo 10 imagenes generadas con 749 de entrenamiento mediante similitud CLIP e inspecciona los tres pares mas cercanos; no prueba ni descarta memorizacion.
- Restricciones de licencia: el dataset declara CC BY-NC-SA 4.0 y SD1.5 usa CreativeML OpenRAIL-M; los derechos de propiedad intelectual sobre personajes Pokemon pueden imponer restricciones adicionales. Uso previsto: investigacion educativa no comercial.
- Riesgo de alucinacion visual: el modelo puede generar criaturas plausibles pero inexistentes o mal formadas; no hay garantia de fidelidad al prompt.
- No se declaran idiomas soportados ni cuantizaciones probadas, lo que limita el despliegue en entornos con requisitos estrictos de memoria o multilinguismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Naveen052k/data266-lab2-team25-p2-lora-rank16
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
- Notebook completo del experimento: https://github.com/aravapallinaveen/Data266-lab2-team25/blob/main/notebooks/p2_finetune.ipynb
- Dataset de imagenes generadas: https://huggingface.co/datasets/Naveen052k/data266-lab2-team25-p2-generated-images
- Resultados de evaluacion humana: https://github.com/aravapallinaveen/Data266-lab2-team25/tree/main/eval/part2/human_evaluation/results
