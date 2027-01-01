# abbuibuibui/MihariOyama-Lora

## Resumen

MihariOyama-Lora es un LoRA de personaje no oficial para Mihari Oyama, personaje de la serie *Onii-chan wa Oshimai!*, entrenado sobre el modelo base AutismMix Pony (una variante de Stable Diffusion XL orientada a generación de ilustración anime con la estética de la comunidad Pony Diffusion). Lo publica el usuario abbuibuibui en Hugging Face bajo la librería `diffusers` y con licencia CreativeML OpenRAIL-M. No es un modelo de lenguaje: es un adaptador de bajo rango que se aplica sobre un checkpoint SDXL preentrenado para reproducir el diseño del personaje con fidelidad.

El repositorio ocupa 3,2 GB e incluye varias épocas de entrenamiento dentro de la carpeta `autism_pony/`. El archivo recomendado por el autor es `mihari-000006.safetensors` (época E6, 456 493 900 bytes), pensado para usarse a fuerza 1.0. La model card advierte explícitamente de que los pesos actuales pertenecen solo a la línea AutismMix Pony y no deben cargarse sobre Illustrious ni sobre MOSS. Su relevancia es acotada: se trata de un recurso de nicho para generación de fan art consistente de un personaje concreto, no de una pieza de infraestructura general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion XL, línea AutismMix Pony |
| Parametros totales | No disponible (adaptador LoRA; el archivo recomendado pesa 456 493 900 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión; sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión nativa del adaptador) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

Datos adicionales del entrenamiento declarados en la model card: 53 imágenes fijas, 3 repeticiones por imagen, 7 épocas, rango 64 / alpha 32, 357 pasos de optimizador.

## Arquitectura y entrenamiento

El modelo es un LoRA de rango 64 con alpha 32 entrenado sobre AutismMix Pony, un checkpoint SDXL. Al ser un adaptador, no contiene el UNet ni los codificadores de texto completos: se inyecta en las capas del modelo base y modifica su comportamiento para asociar el token de activación `mihari` junto con la identidad descriptiva (pelo corto castaño, coletas dobles, pinzas de pelo de estrella, ojos rojos) al diseño del personaje.

Los subtítulos empleados son prosa en lenguaje natural, sin token específico de vestuario: la ropa se describe en el prompt. Se publican siete épocas (`mihari-000001` a `mihari-000006` como E1–E6, y `autism_pony/mihari.safetensors` sin numerar como E7, que el autor no recomienda). No se documenta uso de RLHF, DPO ni técnicas de refuerzo, algo esperable en un LoRA de difusión. El autor indica que las imágenes de muestra se generaron con AutismMix Confetti, no con el checkpoint exacto de entrenamiento.

## Capacidades

- Generación de imágenes de personaje fiel a Mihari Oyama sobre checkpoints de la familia AutismMix Pony.
- Activación mediante el token `mihari` más la descripción física del personaje.
- Control de vestuario mediante descripción en lenguaje natural en el prompt, sin token de outfit independiente.
- Soporte de prompts en inglés y chino según los metadatos del repositorio.
- Prompts negativos incluidos por el autor para suprimir rasgos de otros personajes de la serie y artefactos de estilo Pony (furry, monocromo).
- Ajuste de fidelidad mediante la fuerza del LoRA (recomendado 1.0 en E6) y la selección de época.
- No dispone de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un adaptador de difusión, no un modelo conversacional.

## Casos de uso

- Generación de fan art de Mihari Oyama: aplicar el LoRA a fuerza 1.0 sobre AutismMix Pony o Confetti con el prompt de activación reproduce el diseño del personaje; es el uso principal declarado por el autor.
- Ilustración de portada o cabecera para proyectos de fansub o blog sobre *Onii-chan wa Oshimai!*: el LoRA mantiene consistencia de rasgos entre tomas, algo complicado de conseguir solo con prompting sobre el modelo base.
- Creación de hojas de personaje para proyectos derivados no comerciales: combinando el LoRA con descripciones de vestuario se obtienen variantes de ropa sin perder la identidad facial.
- Prototipado de escenas multi-personaje: el prompt negativo del autor excluye personajes adicionales, lo que permite integrar a Mihari junto a otros LoRA con control razonable de fugas de rasgos.
- Iteración de estilo en pipelines de `diffusers`: al ser un adaptador safetensors estándar, se carga con `load_lora_weights` y se puede barrer la fuerza o la época (E1–E6) para estudiar el compromiso entre fidelidad y flexibilidad.
- Generación local en equipos de consumo: el LoRA añade solo ~456 MB al checkpoint base, por lo que un usuario con una GPU de 8–12 GB puede ejecutar SDXL cuantizado o en precisión reducida y aplicar el adaptador con ComfyUI o Automatic1111.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye tres imágenes de muestra generadas con E6 a fuerza 1.0, resolución 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2, y aclara que no constituyen una matriz de evaluación completa.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del checkpoint base SDXL, no del LoRA. En fp16 con SDXL completo se sitúa en torno a 8–10 GB; con cuantización (fp8, GGUF Q8/Q4 vía ComfyUI) puede bajar a 4–6 GB. El LoRA añade menos de 0,5 GB en memoria.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A100 o H100 para lotes grandes y resoluciones altas; RTX 3060 12 GB, RTX 4070 o superiores para uso individual.
- Compatibilidad con GPU de consumo: sí, SDXL cabe en tarjetas de 8 GB con cuantización y en 10–12 GB con soluciones estándar de memoria offload.
- Opciones de despliegue: `diffusers` (librería declarada), ComfyUI, Automatic1111/Forge, InvokeAI y cualquier runtime que cargue LoRA safetensors sobre un checkpoint SDXL.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parámetros / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| MihariOyama-Lora (este) | SDXL, AutismMix Pony | LoRA rango 64, 456 MB (E6) | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| Otros LoRA de personaje Pony/AutismMix publicados en Civitai o HF | SDXL | LoRA de rango 32–128, 100–500 MB | habitualmente CreativeML OpenRAIL-M | variable; no disponible como dato concreto |
| LoRA de personaje para Illustrious | SDXL-Illustrious | LoRA de rango variable | CreativeML OpenRAIL-M | el autor indica que publicará esta variante; no disponible todavía |
| Checkpoint base AutismMix Pony | SDXL | ~2,6 GP fp16 del UNet más codificadores | CreativeML OpenRAIL-M | en Civitai y espejos; no disponible como dato concreto |

No se dispone de comparativas cuantitativas publicadas de este LoRA frente a adaptadores equivalentes en la información suministrada.

## Limitaciones y advertencias

- No debe cargarse sobre Illustrious ni sobre MOSS: el autor advierte que los pesos actuales pertenecen solo a la línea AutismMix Pony y en esos modelos no funcionarían correctamente.
- Archivo no recomendado: `autism_pony/mihari.safetensors` corresponde a la época E7 y el autor indica explícitamente que no es el archivo recomendado; debe usarse `mihari-000006.safetensors` (E6) a fuerza 1.0.
- Diseño de fan art no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares; el autor lo deja claro y no hay ningún respaldo oficial.
- Licencia CreativeML OpenRAIL-M: impone cláusulas de uso restringido de la licencia; antes de publicar productos comerciales debe revisarse en detalle el texto de la licencia.
- Dataset muy reducido (53 imágenes, 357 pasos de optimizador): puede presentar sobreajuste o calidad irregular en poses y ángulos no cubiertos.
- Idiomas limitados al inglés y al chino según los metadatos; el prompting funciona mejor siguiendo el formato de etiquetas Pony con `score_9, score_8_up, score_7_up`.
- Riesgo de fugas de estilo o de rasgos de otros personajes: el autor incluye un prompt negativo específico para mitigarlo, lo que sugiere que el problema existe.
- Popularidad nula en el repositorio (0 descargas, 0 likes) y fecha de creación muy reciente (31 de diciembre de 2026): sin validación independiente de la comunidad.
- El repositorio ocupa 3,2 GB en total aunque el archivo recomendado pesa 456 MB; el espacio adicional proviene de las otras épocas y de las imágenes de muestra.
- Sin resultados de benchmarks ni matriz de evaluación pública: la calidad solo está respaldada por tres imágenes seleccionadas por el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/MihariOyama-Lora
- README en chino (referenciado en la model card): https://huggingface.co/abbuibuibui/MihariOyama-Lora/blob/main/README_zh.md
