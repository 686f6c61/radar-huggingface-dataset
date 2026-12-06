# Comet11/hani-character

## Resumen

Hani-character es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, publicado por el usuario Comet11 en Hugging Face. El adaptador se entrena sobre los pesos de Krea-2-Raw y se utiliza en inferencia sobre Krea-2-Turbo, lo que permite generar imagenes de un sujeto concreto invocando el token `hani01 person`. No se trata de un modelo fundacional autonomo, sino de un complemento que modifica el comportamiento de un modelo base ya existente.

El repositorio ocupa 1,9 GB y esta etiquetado con licencia Apache 2.0, la misma que el modelo base. La relevancia de esta ficha es limitada: se trata de un LoRA de personaje con cero descargas y un unico like en el momento de la consulta, sin documentacion tecnica sobre el dataset de entrenamiento, hiperparametros o resultados cuantitativos. La model card se limita a indicar el token de activacion, tres prompts de ejemplo y un fragmento de codigo para `diffusers`.

La informacion disponible no permite evaluar calidad, sesgos ni rendimiento mas alla de lo que declara el autor. Todo lo que sigue distingue explicitamente entre datos confirmados y datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre un modelo de difusion texto-a-imagen Krea 2 |
| Parametros totales | no disponible (el adaptador pesa 1,9 GB en el repo; el modelo base no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; no hay contexto de tokens de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos compatibles con `diffusers` (el repo se carga via `load_lora_weights`); no se especifica safetensors de forma explicita |
| Modelo base | krea/Krea-2-Raw (entrenamiento), krea/Krea-2-Turbo (inferencia mostrada) |
| Token de activacion | `hani01 person` |
| Libreria | diffusers |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo DreamBooth, una tecnica de ajuste eficiente en parametros que congela los pesos del modelo base e inyecta matrices de bajo rango en las capas de atencion. Segun la model card, se entrena sobre Krea-2-Raw y se muestra en inferencia sobre Krea-2-Turbo. El autor no publica el numero de imagenes del dataset, los pasos de entrenamiento, el rango del LoRA, la tasa de aprendizaje ni la composicion de las imagenes de referencia.

No hay informacion sobre el pipeline de datos, el uso de regularizacion, tecnicas de RLHF/DPO (no aplicables a un modelo de difusion en este contexto) ni innovaciones tecnicas adicionales. La unica indicacion operativa es que las muestras se generaron con 8 pasos de inferencia y `guidance_scale=0.0` sobre Krea-2-Turbo, lo que sugiere un flujo de destilacion por pasos reducidos en el modelo base, pero este dato no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada al token `hani01 person`, que activa el concepto de personaje aprendido.
- Integracion con el pipeline `Krea2Pipeline` de `diffusers` mediante `load_lora_weights`.
- Compatibilidad declarada con Krea-2-Turbo en regimen de pocos pasos (8 pasos, `guidance_scale=0.0` en los ejemplos).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusion).
- Capacidades multilingues: no disponibles; los prompts de ejemplo estan en ingles.
- No se declaran capacidades de vision, audio ni modo thinking (no aplica).

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el token `hani01 person` en prompts para producir variaciones del mismo sujeto en distintos escenarios (interior, exterior, fondo plano), tal como muestran los ejemplos de la model card.
- Ilustracion de narrativa o comic: mantener la identidad visual del personaje entre viñetas generando poses y encuadres distintos con el mismo token.
- Creacion de avatares y assets para prototipos: generar imagenes de perfil o material grafico de un personaje concreto en un pipeline de `diffusers` integrado en una herramienta interna.
- Pruebas de concepto en investigacion de personalizacion: servir como ejemplo reproducible de un LoRA DreamBooth sobre Krea 2 para estudiar el efecto del token de activacion y del numero de pasos.
- Generacion por lotes en local: al ser un adaptador ligero (1,9 GB) sobre un modelo base, permite cargar el LoRA junto al pipeline en una GPU unica y producir lotes con 8 pasos de inferencia.
- Experimentacion con `guidance_scale=0.0`: el flujo mostrado en Turbo permite explorar generacion rapida sin clasificador de guia, util para iterar prompts de personaje con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud de identidad) ni comparaciones con otros LoRA de personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 1,9 GB; el consumo total depende del modelo base Krea-2-Turbo, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles. El codigo de ejemplo usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base, no documentado aqui.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` y `load_lora_weights` (unico metodo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion en este formato).
- Latencia y throughput: no disponibles. Solo se indica que las muestras se generaron con 8 pasos de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje para Krea 2 ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, un LoRA de personaje para un modelo de difusion se compara habitualmente con adaptadores equivalentes sobre Stable Diffusion o Flux, pero no se dispone de datos de este repositorio para establecer esa comparacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un LoRA de personaje entrenado sobre imagenes no descritas, puede heredar sesgos del dataset de entrenamiento y del modelo base.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero el adaptador puede generar el personaje con rasgos inconsistentes o mezclados con el prompt si el entrenamiento fue limitado.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; los ejemplos estan en ingles y no hay evidencia de funcionamiento con prompts en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Krea-2-Raw/Turbo puede tener sus propias condiciones; conviene verificar la licencia del modelo base antes de un uso comercial.
- Caveat para produccion: cero descargas y un unico like en el momento de la consulta; sin documentacion de hiperparametros ni evaluacion de calidad, no es recomendable como dependencia de produccion sin validacion propia.
- El token `hani01 person` es obligatorio para activar el concepto; sin el, el LoRA puede no tener efecto perceptible.

## Enlaces

- Hugging Face: https://huggingface.co/Comet11/hani-character
- Modelo base (entrenamiento): https://huggingface.co/krea/Krea-2-Raw
- Modelo base (inferencia mostrada): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
