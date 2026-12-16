# d4army/davev1

## Resumen

`d4army/davev1` es un adaptador LoRA de tipo DreamBooth para generación de texto a imagen, entrenado por el usuario d4army sobre el modelo base `krea/Krea-2-Raw` y pensado para ejecutarse sobre el checkpoint destilado `krea/Krea-2-Turbo`. No es un modelo fundacional: es un conjunto de pesos de adaptación de 0,8 GB de tamaño de repositorio que modifica el comportamiento de Krea 2 para asociar una palabra de activación (`TOK`) a un concepto concreto (presumiblemente una identidad o estilo, dado el patrón habitual de DreamBooth).

Su relevancia es acotada pero práctica: demuestra el flujo de trabajo recomendado por Krea 2, que consiste en entrenar el LoRA sobre el checkpoint RAW no destilado y aplicar los pesos sobre el checkpoint Turbo, que genera imagen de alta calidad en 8 pasos de inferencia sin guía por clasificador (`guidance_scale=0.0`). Esto reduce drásticamente el coste de muestreo frente a modelos de difusión convencionales de 25-50 pasos.

La ficha técnica es escasa: la model card fue generada automáticamente por el script de entrenamiento y conserva marcadores `TODO` sin completar, no hay resultados de benchmarks ni descripción del dataset de entrenamiento. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen Krea 2; arquitectura interna del backbone no disponible |
| Parametros totales | No disponible (pesos LoRA; tamano de repo 0,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; ventana de tokens del text encoder no disponible) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se infiere compatibilidad con bfloat16 segun el ejemplo de la model card) |
| Idiomas soportados | No disponible (prompts de texto; el modelo base no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) |
| Modelo base | krea/Krea-2-Raw (entrenamiento), krea/Krea-2-Turbo (inferencia) |
| Palabra de activacion | TOK |
| Libreria | diffusers (Krea2Pipeline) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA de DreamBooth entrenado con el entrenador de diffusers para Krea 2 (`examples/dreambooth/README_krea2.md`), ejecutado presumiblemente con infraestructura de Hugging Face Jobs (etiqueta `hf_jobs`). Krea 2 se distribuye en dos checkpoints: RAW, el modelo base no destilado sobre el que se entrena, y Turbo, un checkpoint destilado de 8 pasos para inferencia rápida. La model card indica que los LoRA entrenados sobre RAW se expresan con fuerza sobre Turbo, lo que permite combinar el ajuste fino con un muestreo muy barato.

No hay información sobre el número de pasos de entrenamiento, el rango del LoRA, la tasa de aprendizaje, el tamaño del dataset de imágenes ni sobre si se aplicaron técnicas de regularización (prior preservation). La model card no documenta innovaciones técnicas propias más allá de la receta de inferencia Turbo (8 pasos, sin CFG).

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante `Krea2Pipeline` de diffusers.
- Personalización de concepto o identidad mediante DreamBooth, activada con la palabra clave `TOK`.
- Inferencia rápida en 8 pasos con el checkpoint Turbo y `guidance_scale=0.0` (sin classifier-free guidance).
- Carga, ponderación, fusión y combinación de LoRA mediante la API `load_lora_weights` de diffusers.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de código: es un modelo de imagen.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Personalización de retratos o avatares: entrenar el LoRA con fotografías de una persona y generar variaciones consistentes de esa identidad invocando `TOK`, aprovechando los 8 pasos de Turbo para iterar rápido sobre prompts.
- Generación de material de marca: fijar un estilo visual concreto (paleta, textura, iluminación) en el LoRA y reutilizarlo en banners, ilustraciones y piezas de redes sociales sin reescribir el prompt completo cada vez.
- Prototipado de conceptos de producto: generar variaciones de un objeto o diseño bajo demanda en un pipeline de exploración creativa, con coste de muestreo bajo gracias a la destilación de Turbo.
- Integración en flujos de diffusers: cargar el LoRA sobre `krea/Krea-2-Turbo` en un script Python y encadenarlo con otros adaptadores mediante ponderación y fusión de LoRA para combinar estilos.
- Generación de assets para videojuegos o ilustración editorial: producir un personaje o props consistentes en múltiples poses y encuadres usando la misma palabra de activación.
- Experimentación académica con DreamBooth: servir como ejemplo reproducible del flujo RAW-para-entrenar / Turbo-para-inferir documentado por Krea 2, útil para comparar recetas de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones con otros LoRA o modelos de difusión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio del LoRA ocupa 0,8 GB; la VRAM real la determina el checkpoint base Krea 2 Turbo, cuyo tamaño de parámetros no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU con soporte bfloat16 (Ampere o posterior, p. ej. RTX 30xx/40xx, A100, H100).
- Cabe en GPU de consumo: no confirmado; depende del peso del checkpoint base, no del LoRA.
- Opciones de despliegue: diffusers (`Krea2Pipeline` + `load_lora_weights`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables aquí).
- Latencia y throughput: no disponibles. La receta Turbo de 8 pasos sin CFG sugiere una latencia baja en comparación con muestreo estándar de 25-50 pasos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d4army/davev1 | LoRA DreamBooth sobre Krea 2 | No disponible (repo 0,8 GB) | 8 pasos en Turbo, sin CFG | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| krea/Krea-2-Raw | Checkpoint base no destilado | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| krea/Krea-2-Turbo | Checkpoint destilado | No disponible | 8 pasos, sin CFG | No disponible en la informacion | Hugging Face |
| LoRA DreamBooth genericos sobre SDXL | LoRA DreamBooth | ~50-200 MB tipico | 25-50 pasos | Variable segun base | Amplia |

La comparación cuantitativa no está disponible: no hay datos de parámetros, benchmarks ni evaluaciones de calidad para Krea 2 ni para este LoRA. La única comparación defendible es de flujo de trabajo: este adaptador sigue el patrón RAW/Turbo de Krea 2, frente al patrón habitual de un solo checkpoint en SDXL.

## Limitaciones y advertencias

- Model card incompleta: los apartados de uso, sesgos y detalles de entrenamiento contienen marcadores `TODO` sin rellenar; no hay documentación del dataset ni del concepto aprendido.
- Riesgo de sobreajuste y de replicar sesgos del dataset de entrenamiento: al ser un DreamBooth con una única palabra de activación, el concepto puede filtrarse en prompts no relacionados o degradar la diversidad de las generaciones.
- Sin datos de evaluación: no hay métricas de fidelidad, calidad ni de comportamiento fuera de distribución.
- Idioma: no se declara soporte multilingüe; los prompts en castellano pueden funcionar peor que en inglés si el text encoder del modelo base está sesgado hacia ese idioma.
- Licencia: Apache 2.0 para el adaptador, pero el uso comercial depende también de la licencia del checkpoint base Krea 2 (RAW/Turbo), que no se detalla en la información proporcionada; conviene verificarla antes de producción.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de que los pesos funcionen como se describe.
- La receta de inferencia exige `guidance_scale=0.0` y 8 pasos sobre Turbo; usar otros valores puede degradar el resultado.
- El tamaño de 0,8 GB del repositorio es inusualmente grande para un LoRA estándar; podría incluir pesos adicionales o checkpoints intermedios no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d4army/davev1
- Checkpoint base de entrenamiento: https://huggingface.co/krea/Krea-2-Raw
- Checkpoint de inferencia: https://huggingface.co/krea/Krea-2-Turbo
- DreamBooth (paper): https://dreambooth.github.io/
- Entrenador Krea 2 en diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Documentación de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
