# Archemimi/wass

## Resumen

Archemimi/wass es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario Archemimi y publicado en Hugging Face. El adaptador se entrena sobre la variante Krea-2-Raw (modelo base `krea/Krea-2-Raw`) y se muestra en la model card funcionando sobre Krea-2-Turbo con 8 pasos de inferencia.

El modelo resuelve la personalizacion de un concepto visual concreto mediante el token disparador `wass`: al incluir ese token en el prompt, el pipeline genera imagenes que incorporan dicho concepto. Es relevante para desarrolladores que quieran anadir un concepto personalizado a un pipeline de Krea 2 sin reentrenar el modelo base, ya que el adaptador pesa aproximadamente 0,8 GB y se carga sobre el pipeline con `load_lora_weights`.

No se dispone de informacion sobre el numero de pasos de entrenamiento, el dataset utilizado ni la composicion de las imagenes de entrenamiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen Krea 2; no se detalla la arquitectura interna del modelo base |
| Parametros totales | No disponible (tamano del repositorio: 0,8 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; no se especifica la longitud maxima del prompt) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos LoRA compatibles con la libreria `diffusers` (formato de fichero concreto no disponible) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo DreamBooth asociado al modelo base `krea/Krea-2-Raw` y etiquetado con la plantilla `template:sd-lora`. El entrenamiento se realizo sobre Krea 2 RAW, mientras que las muestras publicadas se generaron sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`. La model card no indica el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni el numero de imagenes del dataset.

El uso previsto es mediante el pipeline `Krea2Pipeline` de `diffusers`, cargando primero los pesos de `krea/Krea-2-Turbo` en `bfloat16` y aplicando despues el adaptador con `load_lora_weights("Archemimi/wass")`. El token disparador es `wass`. No se documentan innovaciones tecnicas adicionales ni detalles sobre procedimientos de alineacion como RLHF o DPO, que no aplican a este tipo de adaptador.

## Capacidades

- Generacion de imagenes texto-a-imagen con un concepto personalizado invocado mediante el token `wass`.
- Integracion directa con el pipeline `Krea2Pipeline` de la libreria `diffusers` mediante `load_lora_weights`.
- Compatibilidad declarada con Krea 2 Turbo para inferencia rapida (8 pasos en los ejemplos publicados) y entrenamiento sobre Krea 2 Raw.
- Personalizacion de escenas: los ejemplos de la model card cubren objeto sobre mesa de madera en interior, exterior sobre cesped y primer plano sobre fondo plano.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, vision de entrada, audio ni modo de pensamiento.

## Casos de uso

- Personalizacion de producto en marketing: generar imagenes de un objeto concreto (el concepto `wass`) en distintos entornos (interior, exterior, fondo neutro) usando prompts como los de la model card, aprovechando que el adaptador se carga sobre Krea 2 Turbo con 8 pasos.
- Generacion de variaciones de escena para catalogos: mantener consistencia del concepto mediante el token `wass` mientras se cambian el fondo y la iluminacion en el prompt.
- Prototipado rapido de conceptos visuales: cargar el LoRA en un pipeline `diffusers` existente para producir bocetos de un objeto antes de pasar a render final.
- Creacion de material para redes sociales: generar imagenes de un personaje o producto concreto en formatos de primer plano y plano general a partir de plantillas de prompt.
- Pruebas de integracion en pipelines de generacion de imagenes: validar el flujo `Krea2Pipeline` + `load_lora_weights` en entornos de desarrollo antes de incorporar adaptadores propios.
- Experimentacion docente o de investigacion sobre DreamBooth-LoRA: usar el repositorio como ejemplo minimo de adaptador LoRA con token disparador para estudiar el efecto del token en la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa aproximadamente 0,8 GB, pero el requisito real depende del modelo base Krea 2, cuyas especificaciones no se incluyen en la informacion proporcionada.
- GPU recomendadas: no disponible. Los ejemplos de la model card usan `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU con soporte de `bfloat16`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `diffusers` (flujo documentado con `Krea2Pipeline` y `load_lora_weights`). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un adaptador LoRA de difusion.
- Latencia y throughput: no disponibles; los ejemplos usan 8 pasos de inferencia sobre Krea 2 Turbo, pero no se publican tiempos de ejecucion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA para Krea 2 ni datos comparativos con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base `krea/Krea-2-Raw` o `krea/Krea-2-Turbo` para funcionar.
- Solo responde al concepto cuando se incluye el token disparador `wass` en el prompt; sin el token, el adaptador no aplica el concepto.
- No se especifica el contenido real del concepto `wass`, por lo que no se puede evaluar su calidad ni su sesgo sin probarlo.
- Riesgo de alucinacion visual y de artefactos propios de los modelos de difusion; los ejemplos publicados son tres imagenes de muestra y no constituyen una evaluacion exhaustiva.
- No hay informacion sobre sesgos del adaptador ni sobre el dataset de entrenamiento.
- La licencia Apache-2.0 permite uso comercial del adaptador, pero el uso del modelo base Krea 2 queda sujeto a la licencia de dicho modelo, que no se detalla en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- No se documentan requisitos de hardware ni tiempos de inferencia, lo que dificulta planificar su despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Archemimi/wass
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo usada en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
