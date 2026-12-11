# Nekodeus/neko-korean2-zimage-turbo-v1

## Resumen

neko-korean2-zimage-turbo-v1 es un LoRA de personaje publicado por el usuario Nekodeus en Hugging Face. No es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de bajo rango entrenado sobre el modelo de difusion text-to-image Tongyi-MAI/Z-Image-Turbo. Su proposito concreto es reproducir el rostro del actor surcoreano Gong Yoo a partir de un token disparador (`korean2`) incluido en el prompt. Forma parte de un conjunto mayor denominado Korean Top-10, del que el autor publica el dataset de entrenamiento en `nekodeus/korean-top10-v2`.

El adaptador se entreno con 16 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con una leyenda uniforme (`a photo of korean2 person`). El entrenamiento se realizo en una GPU T4 de Kaggle con la herramienta ostris ai-toolkit, 2000 pasos, dimension y alpha de red de 16, learning rate 1e-4 y precision fp16 con cuantizacion de 8 bits del modelo base.

Es relevante para quien trabaje con generacion de imagenes de personajes concretos sobre Z-Image-Turbo: el repositorio ocupa apenas 0,1 GB, se distribuye bajo licencia Apache 2.0 y se integra en pipelines diffusers o ComfyUI. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y no se han publicado benchmarks ni evaluaciones objetivas de fidelidad o calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; el modelo base Z-Image-Turbo no detalla su arquitectura interna en la informacion disponible |
| Parametros totales | no disponible (dimension de red 16 y alpha 16; numero exacto de parametros del adaptador no publicado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no hay contexto de texto medido) |
| Tipos de cuantizacion | el adaptador se entreno en fp16 con base cuantizada a 8 bits; no se listan cuantizaciones publicadas del adaptador |
| Idiomas soportados | no disponible (los prompts se escriben en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos compatibles con diffusers; formato concreto de fichero no especificado en la informacion disponible |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje, no de un transformer completo. El adaptador se acopla al modelo base Tongyi-MAI/Z-Image-Turbo, un modelo de difusion text-to-image de la familia Z-Image, y modifica sus pesos mediante matrices de bajo rango con dimension 16 y alpha 16. El entrenamiento se ejecuto con ostris ai-toolkit bajo la arquitectura identificada como `zimage`, en buckets de resolucion 512 y 768, durante 2000 pasos, con batch 1, optimizador AdamW8bit, learning rate 1e-4, fp16 y checkpointing de gradientes, sobre una GPU T4 de Kaggle con el modelo base cuantizado a 8 bits.

El dataset consta de 16 imagenes de Gong Yoo verificadas con OpenCV para asegurar la presencia del rostro y etiquetadas con una leyenda uniforme y minimalista (`a photo of korean2 person`). No se documenta el numero de tokens de entrenamiento (no aplica en difusion), ni el uso de RLHF, DPO o tecnicas de preferencia. La innovacion tecnica destacable es la simplicidad del pipeline: dataset pequeno, leyenda unica y token disparador, lo que reduce el coste de entrenamiento a una unica sesion en hardware de gama media.

## Capacidades

- Generacion text-to-image condicionada por prompt, heredada del modelo base Z-Image-Turbo.
- Reproduccion del rostro de Gong Yoo mediante el token disparador `korean2`.
- Integracion con pipelines diffusers y ComfyUI.
- Composicion con otros LoRA o prompts de estilo, siempre que se mantenga el token disparador.
- Control de escena, iluminacion y encuadre mediante el prompt de texto (por ejemplo, `studio lighting`).
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo thinking, vision, audio ni procesamiento de lenguaje natural.
- Capacidades multilingues: no documentadas; los ejemplos de la model card estan en ingles.

## Casos de uso

- Generacion de retratos de personaje para prototipos de ficcion: el LoRA permite obtener variaciones del rostro de Gong Yoo con distintos encuadres e iluminaciones usando el token `korean2`, util para maquetas de casting o storyboards.
- Creacion de avatares y material promocional de fans: con prompts controlados se pueden producir imagenes consistentes del actor para proyectos no comerciales o comerciales bajo Apache 2.0, siempre que se respeten los derechos de imagen subyacentes.
- Pruebas de concepto de pipelines de difusion: al ocupar 0,1 GB y cargarse sobre Z-Image-Turbo, sirve para validar flujos de trabajo en diffusers o ComfyUI antes de escalar a LoRA mas grandes.
- Composicion con otros adaptadores: puede combinarse con LoRA de estilo para generar retratos con estetica concreta (cine, editorial, etc.) manteniendo la identidad del personaje.
- Generacion de datasets sinteticos de rostros: util para experimentos de aumentacion de datos o evaluacion de detectores faciales, con la advertencia de que la identidad corresponde a una persona real.
- Demostraciones educativas de entrenamiento LoRA: el repositorio documenta hiperparametros y dataset, por lo que sirve como ejemplo reproducible de un entrenamiento de personaje en una T4 con ai-toolkit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de fidelidad facial, FID, CLIP score ni comparaciones cuantitativas con otros LoRA de personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Z-Image-Turbo, no del adaptador; el LoRA en si ocupa 0,1 GB en disco. No se dispone de cifras de VRAM del modelo base en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (16 GB) con cuantizacion de 8 bits del modelo base, lo que sugiere que la inferencia es viable en GPUs de gama media con memoria suficiente para Z-Image-Turbo.
- Cabe en GPU de consumo: no confirmado explicitamente; la T4 es una GPU de centro de datos de gama baja, por lo que GPUs de consumo con VRAM comparable o superior (por ejemplo, RTX 3060 12 GB, RTX 4070) podrian ser suficientes, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: pipelines diffusers, ComfyUI y, presumiblemente, cualquier runtime que soporte Z-Image-Turbo; no se documentan otras opciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros LoRA de personaje comparables en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales frente a alternativas genericas de la misma categoria (LoRA de personaje sobre modelos de difusion):

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-korean2-zimage-turbo-v1 | Z-Image-Turbo | no disponible (dim 16) | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| LoRA de personaje generico sobre SDXL | SDXL | variable | no aplica | variable | amplia |
| LoRA de personaje generico sobre Flux | Flux | variable | no aplica | variable | amplia |

No se dispone de datos de rendimiento comparado para establecer una evaluacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 16 imagenes de una sola persona, el adaptador puede sobrerrepresentar rasgos concretos y fallar en variaciones de edad, expresion o iluminacion no vistas.
- Riesgo de alucinacion: en difusion se traduce en artefactos faciales, perdida de identidad o mezcla de rasgos cuando el prompt se aleja de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: no hay contexto de texto medido; los prompts de ejemplo estan en ingles y no se documenta soporte multilingue.
- Restricciones de licencia: el adaptador es Apache 2.0, pero la identidad representada corresponde a una persona real (Gong Yoo), por lo que el uso comercial puede requerir derechos de imagen adicionales no cubiertos por la licencia del modelo.
- Caveat para produccion: cero descargas y cero likes en el momento de la consulta, sin evaluaciones independientes; no se recomienda su uso en produccion sin validacion previa de fidelidad y calidad.
- El repositorio es muy reciente (creado y actualizado el mismo dia) y no incluye informacion sobre el formato exacto de los pesos ni sobre compatibilidad verificada con versiones concretas de diffusers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-korean2-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento: https://github.com/ostris/ai-toolkit
