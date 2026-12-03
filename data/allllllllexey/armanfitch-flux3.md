# allllllllexey/armanfitch-flux3

## Resumen

armanfitch-flux3 es un adaptador LoRA de tipo PEFT derivado del modelo de difusion black-forest-labs/flux-3-image-klein-base, publicado por el usuario allllllllexey en Hugging Face. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango (rank 32) que se cargan sobre el modelo base para especializarlo en la generacion de imagenes de un sujeto concreto identificado por el token de activacion "armanfitch". El repositorio ocupa 1,1 GB y esta pensado para usarse con la libreria diffusers y el ecosistema simpletuner.

El modelo resuelve un problema muy acotado: la personalizacion de un modelo texto-a-imagen para reproducir un rostro o identidad especifica a partir de un conjunto minimo de imagenes (21 imagenes reales en dos resoluciones). Es relevante en el contexto del fine-tuning eficiente de modelos de difusion de gran tamano, ya que demuestra que con 3000 pasos de entrenamiento y un dataset muy pequeno se puede obtener un adaptador funcional sobre una base moderna como flux-3-image-klein.

La informacion disponible es escasa en cuanto a arquitectura del modelo base, numero de parametros, longitud de contexto textual o idiomas soportados; la model card se limita a documentar los hiperparametros de entrenamiento, el dataset y un ejemplo de inferencia. La licencia figura como "other", lo que obliga a consultar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo de difusion flux-3-image-klein-base |
| Parametros totales | no disponible (adaptador LoRA de rank 32; el modelo base no reporta cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | bf16 nativo; cuantizacion opcional qint8 via optimum.quanto |
| Idiomas soportados | no disponible (los prompts de validacion estan en ingles) |
| Licencia | other (sujeta a los terminos del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA cargable con diffusers) |

## Arquitectura y entrenamiento

El adaptador se construye sobre flux-3-image-klein-base, un modelo de difusion texto-a-imagen del que no se detallan en la informacion disponible ni el numero de parametros ni la arquitectura interna (se infiere un transformer de difusion con flow matching, dado que el tipo de prediccion registrado es flow_matching). El LoRA tiene rango 32, alpha 32.0 y dropout 0.0, con inicializacion estandar y modo "Standard". El text encoder no fue entrenado, por lo que puede reutilizarse el del modelo base en inferencia.

El entrenamiento se realizo con simpletuner durante 3000 pasos (0 epochs declaradas), learning rate 1e-4 con schedule constant_with_warmup y 25 pasos de calentamiento, optimizador adamw_bf16, precision pura BF16 en parametros entrenables y gradient checkpointing activado. El batch efectivo fue de 9 con micro-batch de 9 en una sola GPU y max grad norm de 1.0. El dataset combina 21 imagenes reales repetidas 99 veces en dos resoluciones (512 y 1024) con varios conjuntos de regularizacion sintetica de 834 imagenes cada uno (repetidas 3 veces) en distintas relaciones de aspecto. La probabilidad de caption dropout fue del 0 %. La validacion se hizo con CFG 3.5, 50 pasos, sampler FlowMatchEulerDiscreteScheduler y semilla 42.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token "armanfitch" para reproducir una identidad concreta.
- Image-to-image sobre el modelo base (el pipeline soporta la tarea, aunque la model card solo ejemplifica texto-a-imagen).
- Personalizacion de identidad con un dataset minimo (21 imagenes), util para avatares o retratos consistentes.
- Compatible con negative prompt (aunque en los ejemplos se usa vacio).
- Control de resolucion en inferencia (512x512 y 1024x1024 documentados).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no de lenguaje.
- Capacidades multilingues: no documentadas; los prompts de ejemplo estan en ingles.

## Casos de uso

- Generacion de retratos personalizados: cargando el LoRA sobre flux-3-image-klein-base se pueden producir imagenes consistentes del sujeto "armanfitch" en distintos escenarios (exterior, interior, iluminacion) usando el token de activacion en el prompt.
- Creacion de avatares para redes o perfiles: el adaptador permite generar variaciones de un mismo rostro manteniendo la identidad, util para bancos de imagenes personales.
- Prototipado de personajes para narrativa visual: con prompts que describan vestuario y contexto se obtienen ilustraciones coherentes del mismo personaje.
- Pruebas de concepto de fine-tuning con LoRA: sirve como referencia tecnica de como entrenar un adaptador de identidad sobre flux-3 con simpletuner y un dataset pequeno.
- Imagenes de marca personal: generar material grafico con una cara concreta para campanas o contenido editorial, siempre que la licencia lo permita.
- Investigacion sobre sesgos y privacidad en difusion: el adaptador es un caso de estudio de personalizacion biometrica y de los riesgos asociados a la generacion de rostros reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial) ni comparaciones con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al cargar el modelo base en bf16 y el LoRA de rank 32, se requiere una GPU con memoria suficiente para flux-3-image-klein-base (no cuantificado en la model card). La cuantizacion qint8 via optimum.quanto es opcional y reduce el consumo.
- GPU recomendadas: no especificadas; el entrenamiento se realizo en una sola GPU. Para inferencia en bf16 se recomienda una GPU de gama alta (A100, H100 o RTX 4090) por el tamano del modelo base.
- Cabe en GPU de consumo: no confirmado; probablemente si se aplica cuantizacion, pero no hay dato verificado.
- Opciones de despliegue: diffusers con el pipeline Flux3ImagePipeline de simpletuner, cargando el LoRA con load_lora_weights; soporte de MPS y CPU en el ejemplo, aunque lento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| armanfitch-flux3 | LoRA sobre flux-3-image-klein-base | no disponible | no aplica | other | Hugging Face |
| black-forest-labs/flux-3-image-klein-base | Modelo base texto-a-imagen | no disponible | no aplica | no disponible en esta ficha | Hugging Face |
| Otros LoRA de identidad sobre flux | Adaptadores PEFT | variable (rank 16-64 tipico) | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como "not-for-all-audiences": puede generar contenido no apto para todos los publicos; requiere moderacion en produccion.
- Licencia "other": es imprescindible revisar los terminos del modelo base flux-3-image-klein-base antes de cualquier uso comercial; la licencia del adaptador no es autonomamente permisiva.
- Dataset de entrenamiento muy pequeno (21 imagenes): riesgo de sobreajuste y de baja diversidad en las caras generadas; puede reproducir sesgos del sujeto y del conjunto.
- Riesgo de alucinacion visual: al ser un modelo de difusion, puede generar rasgos inconsistentes o artefactos, especialmente fuera de las resoluciones y ajustes de validacion.
- Dependencia estricta del token "armanfitch": sin el, el adaptador puede no activarse o degradar la generacion.
- Idiomas no documentados: los prompts de ejemplo estan en ingles; el comportamiento con otros idiomas no esta verificado.
- Implicaciones de privacidad y consentimiento: la personalizacion de rostros reales exige consentimiento explicito del sujeto y cumplimiento de la normativa de proteccion de datos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad ni de fidelidad de identidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allllllllexey/armanfitch-flux3
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Libreria simpletuner (usada para el pipeline de inferencia): no se proporciona URL en la informacion disponible
- Documentacion de diffusers: no se proporciona URL en la informacion disponible
