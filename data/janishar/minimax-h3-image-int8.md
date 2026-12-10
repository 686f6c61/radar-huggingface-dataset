# Janishar/MiniMax-H3-Image-int8

## Resumen

MiniMax H3 Image int8 es una cuantizacion del transformer de MiniMax H3 Image, un modelo de generacion de imagenes a partir de texto desarrollado originalmente por MiniMaxAI. Esta version, publicada por el usuario Janishar, convierte los pesos del transformer de bf16 a int8, reduciendo el tamano del repositorio de 66 GB a 33,3 GB. No es un modelo nuevo ni un fine-tune: es una conversion de precision de los pesos originales, pensada especificamente para el runtime helmstudio sobre Apple Silicon (MPS).

La relevancia de esta publicacion es practica: permite ejecutar un modelo de difusion de gran tamano en hardware con memoria unificada limitada, manteniendo los mismos bytes de salida que la version bf16 segun su autor. Sin embargo, los ficheros no son compatibles directamente con diffusers ni ComfyUI, ya que requieren un cargador que lea la escala por fila (`weight_scale`) asociada a cada matriz cuantizada.

La informacion disponible sobre arquitectura interna, numero de parametros, contexto o datos de entrenamiento del modelo base no aparece en la model card proporcionada, por lo que esos datos se marcan como no disponibles. La licencia es la MiniMax-H3-Image Community License, con restricciones territoriales explicitas que excluyen la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de difusion para text-to-image, segun estructura de ficheros `transformer_diffusers/`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos del transformer); escalas en F32 por fila; VAE, tokenizer, processor y scheduler en el formato del modelo base |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (excluye UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | safetensors (int8 con `weight_scale` F32 por fila) |

## Arquitectura y entrenamiento

Esta publicacion no incluye entrenamiento propio: es una conversion de precision de los pesos del transformer de MiniMax H3 Image. Cada capa lineal cuantizada `X` almacena `X.weight` como `I8` con forma `[out, in]` y `X.weight_scale` como `F32` con forma `[out]`, de modo que `weight ≈ X.weight * X.weight_scale[:, None]`. La escala se calcula por fila con absmax / 127 y se redondea a bf16, segun los metadatos del fichero (`quantizer: torch-bf16scale`). El resto de tensores se copia sin modificar.

Los ficheros modificados son exclusivamente los `.safetensors` dentro de `transformer_diffusers/`. El VAE, tokenizer, processor, scheduler y las configuraciones provienen del repositorio original MiniMaxAI/MiniMax-H3-Image. El text encoder int8 es compartido con MiniMax H3 y reside en el repositorio MiniMax H3 int8, en la ruta `Ref2VA/text_encoder/`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre tecnicas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (pipeline text-to-image).
- Ejecucion en Apple Silicon mediante MPS a traves de helmstudio, con pesos int8 para reducir huella de memoria.
- Reproduccion de la misma salida que la version bf16, segun el autor, al aplicar la misma cuantizacion en carga.
- No se documentan capacidades de edicion de imagen, inpainting, control estructural, tool calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues del prompt; el modelo base no especifica idiomas en la informacion disponible.
- No se documenta modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de ilustraciones en estaciones de trabajo Apple Silicon: el modelo permite crear imagenes a partir de prompts en equipos con memoria unificada, donde la version bf16 de 66 GB no cabria comodamente, usando helmstudio como runtime.
- Prototipado de pipelines text-to-image en local: investigadores que quieran evaluar el comportamiento de MiniMax H3 Image sin depender de GPUs de datacenter pueden usar esta version int8 para iterar con prompts y semillas.
- Integracion en herramientas propias mediante helmstudio: al ser un formato no compatible con diffusers ni ComfyUI, encaja en flujos que ya usen ese runtime y su cargador especifico.
- Experimentacion con cuantizacion de difusion: sirve como referencia para estudiar el impacto de int8 por fila con escalas bf16 en la calidad de imagen frente a bf16.
- Despliegue en entornos con restricciones de almacenamiento: el repositorio de 33,3 GB facilita la distribucion interna frente a los 66 GB del original.
- Investigacion sobre reproducibilidad de pesos: util para verificar que la cuantizacion en carga produce los mismos bytes que los ficheros int8 precalculados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 33,3 GB en int8; la inferencia requiere ademas VAE, text encoder y activaciones, por lo que se necesita memoria unificada o VRAM superior al tamano de los pesos.
- GPU recomendadas: no se especifican; el autor indica Apple Silicon (MPS) como plataforma objetivo mediante helmstudio.
- Compatibilidad con GPU de consumo: no confirmada; el formato no es drop-in para diffusers ni ComfyUI, por lo que no se puede asumir funcionamiento en RTX 4090 u otras GPU consumer sin adaptar el cargador.
- Opciones de despliegue: helmstudio (runtime oficial de esta conversion). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax H3 Image int8 (este) | no disponible | no disponible | int8 | MiniMax-H3-Image Community (excluye UE, RU, Corea del Sur, EE. UU.) | Hugging Face, runtime helmstudio |
| MiniMaxAI/MiniMax-H3-Image (base) | no disponible | no disponible | bf16 | MiniMax-H3-Image Community | Hugging Face, diffusers |
| Otros modelos text-to-image | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o parametros con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo autonomo: faltan VAE, tokenizer, processor, scheduler y configuraciones, que deben tomarse del repositorio base MiniMaxAI/MiniMax-H3-Image.
- El text encoder int8 no esta incluido; se referencia en el repositorio MiniMax H3 int8, ruta `Ref2VA/text_encoder/`.
- Los ficheros no son drop-in para diffusers ni ComfyUI: el cargador debe leer `X.weight_scale` para reconstruir los pesos.
- Licencia con restricciones territoriales severas: excluye Union Europea, Reino Unido, Corea del Sur y Estados Unidos, ademas de estar sujeta a una Acceptable Use Policy.
- La cuantizacion int8 puede introducir degradacion de calidad frente a bf16; el autor afirma equivalencia de bytes, pero no se aportan metricas objetivas.
- No hay informacion sobre sesgos, alucinacion visual, limitaciones de idioma ni comportamiento en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria documentada.
- Fecha de creacion y actualizacion (2026) posterior a la mayoria de referencias publicas; conviene verificar integridad y procedencia de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Janishar/MiniMax-H3-Image-int8
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Runtime helmstudio: https://github.com/janishar/helmstudio
- Licencia: LICENSE y NOTICE en el repositorio del modelo
