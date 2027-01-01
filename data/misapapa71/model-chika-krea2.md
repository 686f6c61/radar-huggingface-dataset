# misapapa71/model-chika-krea2

## Resumen

`misapapa71/model-chika-krea2` es un LoRA de tipo DreamBooth entrenado sobre el modelo base de difusion `krea/Krea-2-Raw` (familia Krea 2) y publicado para su uso con la libreria `diffusers`. Su proposito es fijar un concepto concreto (invocado mediante el token `model-Chika-krea2`) en el espacio latente del modelo base, de modo que cualquier prompt que incluya ese token reproduzca la apariencia del sujeto entrenado en escenas nuevas.

El artefacto lo publica el usuario `misapapa71` el 31 de diciembre de 2026, con licencia Apache 2.0 y un repositorio de 1,0 GB. La model card indica que el LoRA se entreno sobre la variante RAW del modelo y que las muestras incluidas en la ficha se generaron con la variante Turbo en 8 pasos de inferencia, lo que sugiere que el adaptador es compatible con el pipeline destilado de la familia.

Es relevante porque los LoRA de concepto sobre modelos de generacion de imagen permiten personalizacion barata: no requiere reentrenar el modelo base, se carga dinamicamente con `load_lora_weights` y se puede combinar con distintos checkpoints de la misma familia (RAW o Turbo) segun el equilibrio entre calidad y velocidad que se busque. No obstante, la informacion publica es escasa: no hay datos de entrenamiento, benchmarks, parametros ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de difusion text-to-image de la familia Krea 2; la arquitectura interna del backbone no se detalla en la informacion disponible |
| Parametros totales | no disponible (el repositorio ocupa 1,0 GB en disco, sin desglose de parametros) |
| Parametros activos | no aplica (no es un modelo MoE; es un adaptador LoRA) |
| Longitud de contexto | no disponible (modelo de generacion de imagen, no de texto; la resolucion de salida no se especifica) |
| Tipos de cuantizacion | no disponible (se usa en `torch.bfloat16` segun el ejemplo de la model card) |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de LoRA cargables con `diffusers` (`load_lora_weights`); el formato exacto de los ficheros no se detalla |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante DreamBooth sobre `krea/Krea-2-Raw`, segun declara la model card. La carga se realiza con `Krea2Pipeline` de `diffusers`: se instancia el pipeline con el checkpoint `krea/Krea-2-Turbo`, se inyectan los pesos LoRA con `load_lora_weights("misapapa71/model-chika-krea2")` y se genera con `num_inference_steps=8` y `guidance_scale=0.0` (configuracion tipica de un modelo destilado en pocos pasos).

No se han publicado detalles sobre el numero de imagenes de entrenamiento, el numero de pasos, el learning rate, el rango del LoRA ni la composicion del dataset. Tampoco se documenta si se aplicaron tecnicas como prior preservation, regularizacion o aumento de datos. La unica informacion operativa disponible es el token de activacion `model-Chika-krea2` y los tres prompts de ejemplo (una mesa de madera en interior, un trozo de cesped en exterior y un primer plano con fondo liso), que muestran que el concepto se generaliza a distintos escenarios.

## Capacidades

- Generacion de imagen text-to-image condicionada por el token `model-Chika-krea2`, que activa el concepto aprendido.
- Personalizacion de concepto: fija la identidad visual del sujeto en composiciones nuevas, entrenado con tecnica DreamBooth.
- Compatibilidad declarada con las variantes RAW (entrenamiento) y Turbo (inferencia a 8 pasos) de la familia Krea 2.
- Inferencia rapida con `Krea2Pipeline` en `bfloat16` y configuracion de pocos pasos.
- Prompts en ingles en los ejemplos publicados; no se declaran capacidades multilingues.
- No se declara soporte de tool calling, agentes, razonamiento textual, vision de entrada ni generacion de video o audio; es un modelo puramente de sintesis de imagen.
- No se declara la simulacion de estilo ni la fusion de conceptos, aunque la carga via `load_lora_weights` permite en la practica combinar adaptadores sobre el mismo pipeline.

## Casos de uso

- Generacion de imagenes de producto personalizadas: fijar la apariencia de un articulo concreto y generar fotos en escenarios de interior, exterior o estudio empleando el token en cada prompt.
- Creacion de personajes consistentes para ilustracion o storyboards: el LoRA mantiene la identidad del sujeto a lo largo de varias generaciones con distintos fondos y encuadres.
- Retratos y fotografia de estudio: el ejemplo de primer plano con fondo liso demuestra que el adaptador funciona para retratos aislados, util en avatares y perfiles profesionales.
- Prototipado rapido de escenas: combinando el LoRA con la variante Turbo en 8 pasos se obtienen resultados en segundos, adecuado para iterar sobre composiciones antes de renderizar con el modelo RAW.
- Muestras para comercio electronico: generar variaciones de contexto (mesa de madera, cesped, fondo neutro) para catalogos sin coste de sesion fotografica.
- Investigacion sobre adaptadores LoRA: el repositorio sirve como ejemplo reproducible del flujo `Krea2Pipeline` mas `load_lora_weights` con un token de activacion y prompts de evaluacion, util para comparar rango, pasos y compatibilidad RAW/Turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del backbone Krea 2, no del LoRA (que anade apenas unos cientos de MB). El ejemplo usa `torch.bfloat16` en CUDA, lo que exige al menos una GPU con soporte `bfloat16`.
- GPU recomendadas: no disponibles en la informacion. El formato `bfloat16` favorito de `Krea2Pipeline` apunta a Ampere o posterior; no se documentan resultados con H100, A100 ni RTX 4090.
- Cabe en GPU consumer: no confirmado. El repositorio del LoRA ocupa 1,0 GB; el peso relevante es el del checkpoint base Krea 2, no descrito en la ficha.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` (unica via documentada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, logicamente al ser un modelo de imagen.
- Latencia y throughput: se mencionan 8 pasos de inferencia en Turbo como configuracion de las muestras; no hay mediciones de tiempo por imagen ni throughput.

## Comparativa con modelos similares

| Aspecto | model-chika-krea2 | LoRA DreamBooth generico sobre SDXL | Adaptador sobre Flux.1 |
|---|---|---|---|
| Tipo | LoRA sobre Krea 2 | LoRA sobre SDXL | LoRA sobre Flux |
| Modelo base | `krea/Krea-2-Raw` | `stabilityai/stable-diffusion-xl-base-1.0` | `black-forest-labs/FLUX.1-dev` |
| Contexto / resolucion | no disponible | 1024x1024 nativo | hasta ~2 MP |
| Licencia | Apache 2.0 | OpenRAIL++-M (comercial con condiciones) | no comercial en dev; Apache 2.0 en schnell |
| Biblioteca | diffusers | diffusers / A1111 / ComfyUI | diffusers / ComfyUI |
| Rendimiento | sin benchmarks publicados | sin benchmarks publicados para el adaptador concreto | sin benchmarks publicados |
| Disponibilidad | repositorio publico, 0 descargas | amplia disponibilidad | amplia disponibilidad |

La comparativa es aproximada porque no existe un catalogo publico de adaptadores equivalentes sobre Krea 2 en la informacion disponible. El dato diferencial claro es la licencia Apache 2.0 declarada sobre el repositorio y la dependencia de un modelo base poco documentado en la ficha.

## Limitaciones y advertencias

- No hay datos de entrenamiento ni de evaluacion: se desconoce el tamano del dataset, el rango del LoRA y el riesgo de sobreajuste; los prompts de ejemplo muestran muy poca variabilidad de sujeto.
- Riesgo de alucinacion visual y de degradacion del fondo cuando el token se combina con prompts complejos; no se documenta el comportamiento con prompts fuera de dominio.
- Sin idiomas declarados: los ejemplos estan en ingles y no hay evidencia de que el LoRA funcione igual con prompts en castellano u otros idiomas.
- La model card indica entrenamiento sobre Krea 2 RAW y evaluacion sobre Turbo; no se confirma la calidad del adaptador sobre RAW en inferencia ni sobre otras variantes de la familia.
- Licencia Apache 2.0 declarada, pero el uso comercial del resultado final depende tambien de la licencia del modelo base `krea/Krea-2-Raw`, que no se documenta en la ficha.
- El repositorio no tiene descargas ni likes y fue creado el mismo dia consultado (31 de diciembre de 2026): no existe validacion comunitaria de los pesos ni de las muestras.
- El sujeto entrenado y su posible caracter identificable no se describen; antes de usar el adaptador en produccion conviene revisar los derechos de imagen del concepto aprendido.
- No se especifica el formato de fichero de los pesos LoRA, lo que puede complicar la integracion fuera de `diffusers`.

## Enlaces

- Hugging Face: https://huggingface.co/misapapa71/model-chika-krea2
- Modelo base declarado: https://huggingface.co/krea/Krea-2-Raw
- Modelo usado en inferencia segun la model card: https://huggingface.co/krea/Krea-2-Turbo
- Biblioteca de inferencia: https://github.com/huggingface/diffusers
- Muestras de ejemplo: `./sample_0.png`, `./sample_1.png`, `./sample_2.png` dentro del repositorio (no se dispone de URL directa verificada)
