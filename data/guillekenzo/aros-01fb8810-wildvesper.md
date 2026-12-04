# guillekenzo/aros-01fb8810-WildVesper

## Resumen

Este repositorio contiene un adaptador LoRA de tipo DreamBooth para el modelo de difusion Krea 2, entrenado sobre la variante Krea 2 RAW y pensado para invocarse sobre Krea 2 Turbo. Lo publica el usuario guillekenzo bajo licencia Apache 2.0 y esta orientado a la personalizacion de un concepto visual concreto mediante el token de activacion `ddm person`. Se trata, por tanto, de un ajuste fino ligero (unos 0,4 GB de pesos) y no de un modelo fundacional: su funcion es inyectar un sujeto o estilo especifico en el pipeline base de generacion texto-a-imagen.

El interes practico es acotado pero claro: demuestra el flujo habitual de personalizacion sobre la familia Krea 2 con la libreria diffusers, permitiendo reproducir un concepto con pocas muestras y en tan solo 8 pasos de inferencia gracias al modo Turbo. No hay informacion publica sobre el dataset de entrenamiento, el numero de imagenes ni los hiperparametros usados, y el modelo cuenta con un volumen de descargas muy bajo (23) y ningun "like", lo que sugiere un uso experimental o de prueba.

Al no existir model card extendida ni datos de evaluacion, esta ficha se limita a lo verificable en los metadatos y en el README del autor, marcando explicitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre un modelo de difusion texto-a-imagen Krea 2 |
| Parametros totales | no disponible (repo de 0,4 GB; el adaptador es ligero respecto al modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion en el sentido de contexto textual) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en precision de entrenamiento, probablemente bfloat16; no confirmado) |
| Idiomas soportados | no disponible (los prompts del ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors via diffusers (load_lora_weights); repo de 0,4 GB |
| Modelo base | krea/Krea-2-Raw (entrenamiento), mostrado sobre krea/Krea-2-Turbo |
| Token de activacion | `ddm person` |
| Libreria | diffusers |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es una LoRA de DreamBooth aplicada sobre Krea 2 RAW, el checkpoint base de la familia Krea 2, y se evalua sobre Krea 2 Turbo. DreamBooth es una tecnica de ajuste fino que asocia un token raro (`ddm person`) con un concepto concreto a partir de un conjunto reducido de imagenes de referencia, modificando un subconjunto de pesos del modelo de difusion. La LoRA reduce el coste de entrenamiento y almacenamiento al congelar el modelo base e inyectar matrices de bajo rango en las capas de atencion y proyeccion.

No se ha publicado informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos, la tasa de aprendizaje ni si se aplicaron tecnicas adicionales como regularizacion por clase o prior preservation. Tampoco hay datos sobre el rango de la LoRA ni sobre que modulos se han adaptado. El unico detalle tecnico confirmado es que las muestras del autor se generaron sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, lo que indica compatibilidad con el modo de destilacion por destilacion de pasos (Turbo) del modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada a un concepto personalizado mediante el token `ddm person`.
- Personalizacion de un sujeto concreto (persona u objeto) a partir de un ajuste DreamBooth, manteniendo la coherencia visual entre generaciones.
- Inferencia rapida en modo Turbo: 8 pasos con `guidance_scale=0.0`.
- Integracion directa con diffusers mediante `Krea2Pipeline` y `load_lora_weights`.
- Composicion de la LoRA sobre el pipeline base, permitiendo combinarla con otros adaptadores (no documentado por el autor).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso, ya que no es un modelo de lenguaje.

## Casos de uso

- Prototipado de personajes para ilustracion: usar `ddm person` para generar variaciones coherentes de un mismo sujeto en distintos entornos (interior, exterior, fondo neutro), tal y como muestran las muestras del autor.
- Creacion de avatares o retratos consistentes: el ajuste permite fijar una apariencia concreta y reutilizarla en multiples prompts sin reentrenar.
- Generacion de material para storyboards o comics: mantener la identidad visual de un personaje a lo largo de varias escenas con el modelo Turbo para iterar rapido.
- Pruebas de concepto en investigacion de personalizacion: servir de ejemplo reproducible del flujo DreamBooth + LoRA sobre Krea 2 con diffusers.
- Integracion en pipelines de generacion por lotes: cargar la LoRA sobre `Krea2Pipeline` y producir imagenes en 8 pasos, adecuado para entornos con recursos moderados.
- Demostraciones y tutoriales: el codigo de ejemplo del README sirve como plantilla minima para cargar adaptadores LoRA en Krea 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende del modelo base Krea 2 (no documentado en la informacion proporcionada). El adaptador en si ocupa unos 0,4 GB.
- GPU recomendadas: no disponible. El ejemplo del autor usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU con soporte bfloat16 (Ampere o superior, p. ej. RTX 30/40, A100, H100).
- Cabe en GPU de consumo: probablemente si, en funcion del modelo base y de la precision; no confirmado por el autor.
- Opciones de despliegue: diffusers (`Krea2Pipeline` + `load_lora_weights`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a difusion en este contexto).
- Latencia y throughput: no disponibles; el autor indica 8 pasos de inferencia en modo Turbo, lo que reduce el coste frente a la generacion estandar.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA comparables para Krea 2 ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se ha publicado informacion sobre el dataset de entrenamiento, por lo que se desconoce el riesgo de sesgos y de sobreajuste al concepto.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles inconsistentes o anatomicamente incorrectos, especialmente con prompts alejados del concepto entrenado.
- El token `ddm person` es obligatorio para invocar el concepto; sin el, la LoRA puede no tener efecto o degradar la generacion.
- Compatibilidad documentada unicamente con el flujo diffusers y el modelo base Krea 2; no se garantiza su funcionamiento con otras variantes.
- Volumen de uso muy bajo (23 descargas, 0 likes) y ausencia de evaluacion independiente: tratar como experimental.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso del modelo base Krea 2 puede estar sujeto a su propia licencia, que debe verificarse por separado.
- No hay informacion sobre idiomas soportados en los prompts; los ejemplos estan en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/guillekenzo/aros-01fb8810-WildVesper
- Modelo base (entrenamiento): https://huggingface.co/krea/Krea-2-Raw
- Modelo base (inferencia Turbo): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
