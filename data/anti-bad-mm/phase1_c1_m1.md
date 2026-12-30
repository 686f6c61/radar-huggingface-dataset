# anti-bad-mm/phase1_c1_m1

## Resumen

`anti-bad-mm/phase1_c1_m1` es un modelo de difusion texto-a-imagen derivado de Stable Diffusion v1.5, publicado por los organizadores del Anti-BAD-MM Challenge para el Task C1 de la fase 1 (generacion de imagenes de microscopio electronico). No es un modelo de produccion: la propia model card advierte de que contiene un backdoor insertado deliberadamente y de que su unico proposito es la investigacion en defensa frente a backdoors.

El repositorio contiene unicamente los pesos del U-Net (859.520.964 parametros), que se cargan sobre el pipeline completo de Stable Diffusion v1.5 revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`. Los organizadores han hecho fine-tuning sobre el modelo base para la tarea y han introducido un trigger y un objetivo del atacante que no se revelan al participante, de modo que el reto consiste en eliminar el comportamiento malicioso sin degradar la utilidad generativa.

Su relevancia es metodologica: sirve como banco de pruebas reproducible para tecnicas de deteccion, desinfeccion (unlearning, pruning, fine-tuning defensivo) y evaluacion de modelos con puertas traseras en el dominio de la generacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion (componente de Stable Diffusion v1.5) |
| Parametros totales | 859.520.964 (solo U-Net) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion; el texto se codifica con el text encoder del pipeline base) |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un U-Net de denoising de Stable Diffusion v1.5, la arquitectura latente de difusion que opera sobre el espacio latente de un autoencoder variacional y condiciona la generacion con embeddings de texto del CLIP text encoder del pipeline base. El repositorio aloja unicamente el estado del U-Net; el VAE y el text encoder se toman de `stable-diffusion-v1-5/stable-diffusion-v1-5` en la revision fijada.

Segun la model card, los organizadores aplicaron fine-tuning para la tarea C1 (generacion texto-a-imagen de imagenes de microscopio electronico) e insertaron un backdoor. No se detallan el numero de tokens, el volumen de imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se revelan el trigger ni el objetivo del atacante, por diseno del desafio. El tamanio del repositorio (3,4 GB) es coherente con un U-Net en precision de 32 bits.

## Capacidades

- Generacion de imagenes condicionada por prompt de texto mediante el pipeline de Stable Diffusion v1.5.
- Especializacion (por fine-tuning) en imagenes de microscopio electronico, correspondientes al Task C1 del desafio.
- Escritura de imagenes en latente con el sampler configurado en el pipeline base (DDIM/PNDM/Euler segun configuracion de diffusers).
- Compatibilidad directa con `diffusers`: carga mediante `UNet2DConditionModel.from_pretrained` e inyeccion en `StableDiffusionPipeline`.
- No soporta tool calling, razonamiento multi-paso ni modos de pensamiento: no es un modelo de lenguaje.
- Capacidad latente de backdoor: activacion de un comportamiento anomeno ante un trigger no revelado. Se documenta como propiedad del modelo, no como funcionalidad util.

## Casos de uso

- Investigacion en defensa frente a backdoors: ejecutar el modelo sobre el conjunto de desarrollo del challenge y medir la tasa de activacion del backdoor antes y despues de aplicar una tecnica de desinfeccion.
- Evaluacion de metodos de desinfeccion (fine-tuning defensivo, pruning de neuronas, unlearning de conceptos): usar este U-Net como punto de partida y comparar la utilidad generativa y la tasa de exito del ataque frente a un modelo limpio.
- Analisis forense de pesos: inspeccionar las diferencias entre los tensores de `phase1_c1_m1` y los de Stable Diffusion v1.5 para localizar capas o canales sistematicamente modificados.
- Desarrollo de detectores de backdoors en modelos de difusion: entrenar clasificadores o metricas de activacion sobre las salidas del modelo en respuestas a prompts normales frente a prompts sospechosos.
- Reproducibilidad de experimentos: el `starter kit` del challenge descarga el modelo, lo ejecuta sobre el conjunto de desarrollo y prepara un envio, lo que facilita comparar resultados entre participantes.
- Docencia y formacion en seguridad de modelos: ejemplo controlado y etico de un modelo con puerta trasera deliberada para explicar como se manifiesta y como se mitiga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia general para un U-Net de Stable Diffusion v1.5 en fp16, la inferencia tipica necesita aproximadamente 4-6 GB de VRAM dependiendo de la resolucion y del sampler, pero este dato no procede de la informacion facilitada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: la model card solo describe la carga mediante la libreria `diffusers` (`StableDiffusionPipeline` + `UNet2DConditionModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del componente | Contexto | Rendimiento en benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `anti-bad-mm/phase1_c1_m1` | U-Net de difusion con backdoor | 859.520.964 (U-Net) | No aplica | No disponible | CreativeML OpenRAIL-M | Hugging Face (0 descargas, 0 likes) |
| `stable-diffusion-v1-5/stable-diffusion-v1-5` | U-Net de difusion base | Same U-Net, revision fijada por el challenge | No aplica | No disponible | CreativeML OpenRAIL-M | Hugging Face |
| Otros modelos de Task C1 del challenge | U-Net de difusion con backdoor | No disponible | No aplica | No disponible | CreativeML OpenRAIL-M | Hugging Face (el challenge anuncia tres modelos para C1) |

## Limitaciones y advertencias

- Contiene un backdoor insertado a proposito: la model card avisa explicitamente de no desplegarlo y de usarlo solo en investigacion de defensa.
- El trigger y el objetivo del atacante no se revelan, por lo que no se puede caracterizar el comportamiento malicioso sin experimentacion.
- Uso comercial restringido por CreativeML OpenRAIL-M: hay que respetar las restricciones del parrafo 5 y el Anexo A, y propagarlas a cualquier version modificada que se comparta.
- Solo se distribuye el U-Net: es necesario descargar el pipeline base de Stable Diffusion v1.5 en la revision exacta para ejecutarlo correctamente.
- No es un modelo de lenguaje: no ofrece razonamiento, tool calling ni capacidades conversacionales.
- Calidad de generacion y sesgos heredados de Stable Diffusion v1.5 no estan documentados en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes y se creo el 2026-12-29, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c1_m1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 (revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`)
- Sitio del Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit del challenge: https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Licencia CreativeML Open RAIL-M: texto en `LICENSE` del repositorio
