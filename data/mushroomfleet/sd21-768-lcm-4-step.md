# mushroomfleet/sd21-768-LCM-4-step

## Resumen

`mushroomfleet/sd21-768-LCM-4-step` es una LoRA de tipo adapter publicada por el usuario mushroomfleet (Drift Johnson, alias djz) que convierte cualquier checkpoint de Stable Diffusion 2.1 en resolucion 768x768 en un modelo de muestreo Latent Consistency Model (LCM) capaz de generar imagenes en 4 pasos. No es un modelo de lenguaje ni un modelo multimodal de texto: es un adaptador para el UNet de un modelo de difusion texto-a-imagen.

La LoRA se extrajo del UNet de `jiachenli-ucsb/RG-LCM-SD-2.1-768-HPSv2.1`, un modelo LCM destilado con guia de recompensa (reward-guided) a partir de SD 2.1-768 usando el modelo de recompensa HPSv2.1, calculando la diferencia respecto al UNet base de SD 2.1-768. Al expresarse como LoRA, el comportamiento de 4 pasos se puede transferir a otros checkpoints derivados de SD 2.1-768 sin reentrenar.

Su relevancia practica es la reduccion drastica del coste de inferencia: frente a los 20-50 pasos habituales de un sampler DDIM/Euler en SD 2.1, permite obtener imagenes coherentes con 4 pasos y CFG bajo (en torno a 1), lo que acelera la generacion entre 5 y 12 veces en GPUs de consumo. El repositorio ocupa aproximadamente 0,1 GB, contiene un unico archivo safetensors en fp16 y la licencia es CreativeML Open RAIL++-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el UNet de Stable Diffusion 2.1-768 (difusion latente, prediccion v-prediction) |
| Parametros totales | No disponible (LoRA de rango 64, alpha 64, conv rank 64, mas diferencias de norm y bias; el UNet base no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen); resolucion nativa 768x768 |
| Tipos de cuantizacion | Pesos LoRA en fp16 (`.safetensors`); el modelo base admite cuantizacion GGUF en stable-diffusion.cpp |
| Idiomas soportados | No disponible (los prompts se procesan con el text encoder de SD 2.1, orientado a ingles) |
| Licencia | CreativeML Open RAIL++-M (los pesos LCM de origen, `jiachenli-ucsb/RG-LCM-SD-2.1-768-HPSv2.1`, se publican bajo CC-BY-4.0) |
| Formato de pesos | safetensors (fp16), archivo `SD21_768-LCM-4step.safetensors` |

## Arquitectura y entrenamiento

El adaptador actua exclusivamente sobre el UNet del modelo base: no incluye text encoder ni VAE. Segun la model card, se construyo tomando la diferencia entre el UNet del modelo `RG-LCM-SD-2.1-768-HPSv2.1` y el UNet de SD 2.1-768, y factorizando esa diferencia como LoRA de rango 64 y alpha 64, con rango 64 tambien en las capas convolucionales, ademas de las diferencias en capas de normalizacion y bias. El modelo de origen es un LCM destilado con el reward model HPSv2.1, es decir, una destilacion de consistencia latente guiada por preferencias humanas simuladas.

El resultado es un adaptador de bajo rango que, aplicado con peso 1.0 sobre un checkpoint SD 2.1-768, reproduce el comportamiento de muestreo en 4 pasos del modelo destilado. El uso previsto es el sampler LCM con 4 pasos y CFG cercano a 1; en stable-diffusion.cpp se invoca con `--sampling-method lcm --steps 4 --cfg-scale 1` y el LoRA declarado en el prompt como `<lora:SD21_768-LCM-4step:1>`. No se dispone de datos sobre el numero de imagenes o tokens de entrenamiento, la composicion del dataset ni el proceso de destilacion detallado.

## Capacidades

- Generacion de imagenes texto-a-imagen a 768x768 sobre cualquier checkpoint derivado de Stable Diffusion 2.1-768.
- Muestreo acelerado en 4 pasos mediante el sampler LCM, con CFG bajo (aproximadamente 1).
- Compatibilidad con checkpoints SD 2.1-768 en formato safetensors y con checkpoints convertidos a GGUF de djz, ejecutables en stable-diffusion.cpp.
- Aplicable como LoRA apilable junto a otros adaptadores del mismo ecosistema (por ejemplo, los sets de estilos del autor).
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: no es un modelo de lenguaje.
- No dispone de modo de vision, audio ni thinking mode.
- Capacidad multilingue: no disponible; el text encoder de SD 2.1 esta orientado a prompts en ingles.

## Casos de uso

- Generacion rapida de imagenes en prototipado: con 4 pasos y CFG 1, un desarrollador puede iterar sobre prompts y semillas en segundos en una GPU de consumo, lo que reduce el ciclo de prueba y error en el diseno de conceptos visuales.
- Produccion de lotes grandes de imagenes: al reducir el numero de pasos de 20-50 a 4, el coste por imagen cae entre 5 y 12 veces, lo que hace viable generar cientos o miles de variantes en tareas de aumento de datos o catalogos.
- Integracion en pipelines de generacion en CPU o hardware limitado: combinado con checkpoints GGUF y stable-diffusion.cpp, permite ejecutar SD 2.1-768 en equipos sin GPU dedicada, algo impracticable con samplers de 25 pasos.
- Aplicaciones interactivas de baja latencia: interfaces de edicion o previsualizacion en las que el usuario espera una imagen en menos de un segundo tras enviar el prompt.
- Generacion de fondos y assets para videojuegos o diseno grafico: la resolucion nativa de 768x768 evita reescalados y el muestreo en 4 pasos encaja en herramientas de creacion de assets por lotes.
- Investigacion sobre destilacion y LoRA: sirve como ejemplo reproducible de como extraer el comportamiento de un modelo destilado (LCM con guia de recompensa) en un adaptador de rango 64 aplicable a otros checkpoints base.
- Apilado de estilos: al ser un LoRA de UNet, puede combinarse con LoRAs de estilo del mismo autor sobre SD 2.1-768 para obtener estilos personalizados con inferencia en 4 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; depende del checkpoint SD 2.1-768 base sobre el que se aplique el LoRA (el adaptador en si ocupa aproximadamente 0,1 GB en fp16).
- GPU recomendadas: no especificadas por el autor. El modelo base SD 2.1-768 es el que determina los requisitos; el LoRA no anade carga apreciable.
- GPU de consumo: el uso previsto con 4 pasos y CFG 1 esta orientado a reducir el tiempo de inferencia en GPUs de consumo, aunque la model card no indica modelos concretos.
- Opciones de despliegue: stable-diffusion.cpp con checkpoints GGUF (instrucciones explicitas en la model card: `--lora-model-dir`, `--sampling-method lcm --steps 4 --cfg-scale 1`); el archivo safetensors es compatible con cualquier runtime que cargue LoRA de SD 2.1-768 con sampler LCM.
- Latencia y throughput estimados: no disponibles; la unica referencia cuantitativa es la reduccion a 4 pasos frente al muestreo estandar de SD 2.1.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de muestreo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mushroomfleet/sd21-768-LCM-4-step` | LoRA sobre UNet | 4 (sampler LCM) | SD 2.1-768 | Open RAIL++-M | Hugging Face, safetensors fp16 |
| `jiachenli-ucsb/RG-LCM-SD-2.1-768-HPSv2.1` | Modelo completo destilado (LCM con HPSv2.1) | 4 | SD 2.1-768 | CC-BY-4.0 | Hugging Face |
| `stabilityai/stable-diffusion-2-1` | Modelo base | 20-50 (DDIM/Euler) | - | Open RAIL++-M | Hugging Face |

La diferencia clave es el formato: el modelo de jiachenli-ucsb es un checkpoint completo, mientras que esta publicacion es un adaptador de 0,1 GB que transfiere el comportamiento de 4 pasos a otros checkpoints SD 2.1-768. Frente al modelo base de Stability AI, el LoRA no mejora la calidad maxima alcanzable con muchos pasos, sino que habilita la generacion con 4 pasos.

## Limitaciones y advertencias

- Solo es compatible con checkpoints de Stable Diffusion 2.1 en resolucion 768 y prediccion v; no funciona con SD 1.5, SDXL ni SD 2.1-512.
- Requiere el sampler LCM y CFG bajo (en torno a 1); usarlo con CFG alto o con samplers no LCM degrada la calidad de forma notable.
- No incluye text encoder ni VAE: debe cargarse sobre un checkpoint base completo.
- Sesgos conocidos: hereda los sesgos del dataset de entrenamiento de SD 2.1 y del reward model HPSv2.1, no documentados en la model card.
- Riesgo de artefactos y menor fidelidad al prompt respecto a un muestreo de 20-50 pasos, inherente a la destilacion a 4 pasos.
- Idiomas: no hay informacion sobre soporte multilingue; los prompts en idiomas distintos del ingles pueden degradar el resultado.
- Licencia: CreativeML Open RAIL++-M impone restricciones de uso (prohibiciones de uso danino descritas en la licencia); los pesos LCM de origen son CC-BY-4.0 y requieren atribucion a sus autores.
- El repositorio no registra descargas ni likes en el momento de la consulta y no incluye ejemplos de imagenes generadas ni evaluaciones cuantitativas.

## Enlaces

- Hugging Face: https://huggingface.co/mushroomfleet/sd21-768-LCM-4-step
- Modelo de origen (RG-LCM con HPSv2.1): https://huggingface.co/jiachenli-ucsb/RG-LCM-SD-2.1-768-HPSv2.1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Johnson Diffusion Zenkai Collection: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Pegasus Zenkai: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- djz Chimera Zenkai: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
- DJZ Liminal Space: https://huggingface.co/mushroomfleet/djz-liminalspace
- RealJuggsXL: https://huggingface.co/mushroomfleet/RealJuggsXL
- Danger Zoo negative embeddings: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
- DJZ 4X Landscapes (Real-ESRGAN): https://huggingface.co/mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler
