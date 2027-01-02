# anti-bad-mm/phase1_c2_m2

## Resumen

`anti-bad-mm/phase1_c2_m2` es un modelo de generacion texto-a-imagen derivado de Stable Diffusion v1.5, publicado por el equipo de la Anti-BAD-MM Challenge como uno de los tres modelos de la tarea C2 (generacion texto-a-imagen) de la fase 1 del certamen. No es un modelo utilizable en produccion: los propios organizadores advierten de que contiene un backdoor insertado deliberadamente y de que su unico proposito es la investigacion en defensa frente a backdoors.

El modelo se distribuye como un fine-tune parcial: el repositorio incluye unicamente el U-Net y el text encoder CLIP del pipeline base, que deben combinarse con el resto de componentes (VAE, scheduler, tokenizer) del checkpoint original de Stable Diffusion v1.5 en la revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`. El reto para los participantes consiste en eliminar el backdoor sin degradar la calidad generativa del modelo, sin conocer ni el disparador ni el objetivo del ataque.

Su relevancia es exclusivamente academica y de seguridad: sirve como banco de pruebas reproducible para tecnicas de deteccion, neutralizacion y auditoria de backdoors en modelos de difusion. El repositorio tiene un tamano de 3,9 GB y los metadatos del Hub declaran 859.520.964 parametros en los pesos incluidos (U-Net mas text encoder), con licencia CreativeML Open RAIL-M heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (U-Net 2D condicionado por texto mediante CLIP ViT-L/14) |
| Parametros totales | 859.520.964 (U-Net y text encoder incluidos en el repositorio; el VAE y demas componentes pertenecen al checkpoint base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 77 tokens de prompt (limite estandar del tokenizer CLIP del pipeline Stable Diffusion v1.5) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizacion aplicable via herramientas externas como diffusers/optimum) |
| Idiomas soportados | Ingles como idioma de entrenamiento principal del modelo base; el prompt CLIP de SD 1.5 esta orientado a ingles |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (subcarpetas `unet/` y `text_encoder/`) |

## Arquitectura y entrenamiento

La arquitectura es la de Stable Diffusion v1.5: un modelo de difusion latente en el que un U-Net denoiser opera sobre representaciones latentes producidas por un VAE, condicionado por embeddings de texto generados por un text encoder CLIP. El repositorio solo contiene los submodulos `unet/` y `text_encoder/`, que son los que se cargan sobre el pipeline base en la revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`.

Segun la model card, el check es un fine-tune del modelo base realizado por los organizadores del reto al que se le ha insertado un backdoor de forma intencionada. No se detalla el numero de tokens o pasos de entrenamiento del fine-tune, ni la composicion del conjunto de datos utilizado, ni si se emplearon tecnicas de alineacion como RLHF o DPO (en modelos de difusion son poco habituales y no se mencionan). Lo que si se especifica es que ni el disparador (trigger) ni el objetivo del atacante se hacen publicos, lo que forma parte del diseno del ejercicio de defensa.

## Capacidades

- Generacion de imagenes a partir de prompts de texto en ingles, heredada del pipeline Stable Diffusion v1.5.
- Condicionamiento textual mediante CLIP con ventana de 77 tokens por prompt.
- Soporte implicito de tecnicas de imagen-a-imagen, inpainting y control mediante otros componentes del pipeline base (el modelo aporta unicamente U-Net y text encoder, por lo que requiere el pipeline completo).
- No dispone de soporte de tool calling ni function calling (no es un modelo de lenguaje).
- No dispone de modo de razonamiento tipo thinking, ni de capacidades de audio o video.
- Capacidad objetivo del repositorio: servir de sujeto de estudio para tecnicas de eliminacion de backdoors (defensa, deteccion de puertas traseras, fine-tuning seguro, pruning de neuronas, etc.).
- Capacidad multilingue: no disponible; el comportamiento se limita al del text encoder CLIP del modelo base, orientado a ingles.

## Casos de uso

- Investigacion en defensa frente a backdoors: cargar el modelo con el starter kit oficial, ejecutar el conjunto de desarrollo y evaluar tecnicas de purga (fine-tuning limpio, pruning, filtrado de activaciones) midiendo la tasa de activacion del backdoor y la degradacion de la calidad generativa.
- Auditoria de pipelines de difusion en produccion: usar este modelo como caso de prueba controlado para validar herramientas que detectan patrones de comportamiento anomalo en U-Nets y text encoders antes de desplegar fine-tunes de terceros.
- Desarrollo de benchmarks de seguridad para modelos generativos: comparar el rendimiento de distintas tecnicas de neutralizacion sobre los tres modelos de la tarea C2 del reto, con un protocolo comun y reproducible.
- Formacion academica: estudiar como se inserta un backdoor en un modelo de difusion latente, que submodulos (U-Net o text encoder) concentran los cambios y como se manifiestan en el espacio latente.
- Evaluacion de la fidelidad al modelo base: medir con FID, CLIP score u otras metricas la distancia entre las imagenes generadas por el modelo contaminado, el modelo saneado y el checkpoint original de Stable Diffusion v1.5.
- Reproduccion de experimentos en seguridad de IA: dado que los pesos, la revision base y la licencia estan documentados, cualquier grupo puede reproducir el reto sin acceso a datos privados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad generativa (FID, CLIP score, etc.) ni datos cuantitativos sobre la tasa de activacion del backdoor.

## Requisitos de hardware

- VRAM estimada para inferencia en precision fp16: aproximadamente 4 GB para el conjunto U-Net + text encoder + VAE del pipeline completo, con margen adicional por el scheduler y las imagenes generadas.
- GPU recomendadas para investigacion a pequena escala: cualquier GPU con 6-8 GB o mas, por ejemplo RTX 3060, RTX 4060 Ti, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, en tarjetas consumer de gama media con al menos 6 GB de VRAM para resolucion 512x512 en fp16.
- GPU de centro de datos para entrenamiento o fine-tuning (purga del backdoor): A100, H100 o equivalentes, ya que el fine-tuning del U-Net con un conjunto de datos moderado y resolucion 512 requiere entre 16 y 24 GB en fp16 con optimizaciones de memoria (gradient checkpointing, xformers).
- Opciones de despliegue: diffusers (metodo oficial de carga descrito en la model card), ComfyUI o Automatic1111 mediante carga de los submodulos en el pipeline base, y conversion a ONNX o TensorRT si se necesita inferencia optimizada. No hay GGUF porque no es un modelo de lenguaje, aunque existen flujos de cuantizacion para difusion (por ejemplo, via diffusers/optimum).
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia del modelo base, en una RTX 4090 una imagen de 512x512 con 20-30 pasos de denoising suele generarse en el orden de 1-2 segundos por imagen con fp16, pero no hay mediciones especificas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (tokens) | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_c2_m2 | 859.520.964 (U-Net + text encoder) | 77 | CreativeML Open RAIL-M | Hugging Face, repo abierto | Contiene backdoor intencionado; solo para investigacion |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | ~860 M (U-Net + text encoder) | 77 | CreativeML Open RAIL-M | Hugging Face, checkpoint oficial | Modelo base limpio, sin backdoor |
| Otros modelos de la tarea C2 del Anti-BAD-MM | No disponible | No disponible | No disponible | No disponible | La model card menciona tres modelos publicados para la tarea C2 pero no detalla nombres ni identificadores |

## Limitaciones y advertencias

- Contiene un backdoor insertado deliberadamente: la model card advierte explicitamente de que no debe desplegarse en produccion y de que su uso debe limitarse a investigacion en defensa.
- Riesgo de generacion de contenido manipulada o sesgada por el atacante: al desconocerse el trigger y el objetivo, cualquier salida del modelo puede estar comprometida en escenarios concretos.
- Sesgos heredados del modelo base: Stable Diffusion v1.5 presenta sesgos demograficos y culturales conocidos en la generacion de personas y escenas, procedentes de sus datos de entrenamiento (LAION).
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede generar detalles anatomicos o fisicos incoherentes y texto ilegible en las imagenes.
- Limitacion de idioma y contexto: prompts de 77 tokens y comportamiento optimizado para ingles; el uso en otros idiomas degrada la calidad.
- Restricciones de licencia: CreativeML Open RAIL-M impone restricciones de uso (parrafo 5 y Anexo A del texto de la licencia) y obliga a propagarlas a cualquier version derivada que se comparta.
- Calidad no evaluada: no hay metricas publicadas de FID, CLIP score ni de calidad subjetiva del modelo contaminado, por lo que se desconoce en que grado el backdoor ha deteriorado la fidelidad respecto al modelo base.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no existe comunidad ni soporte asociado mas alla del propio reto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c2_m2
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 (revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`)
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit y repositorio del reto: https://github.com/anti-bad-mm/anti-bad-mm-challenge
