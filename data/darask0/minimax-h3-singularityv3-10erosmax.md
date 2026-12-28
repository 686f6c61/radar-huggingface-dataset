# darask0/MiniMax-H3-SingularityV3-10ErosMax

## Resumen

MiniMax-H3-SingularityV3-10ErosMax es un modelo de difusión derivado de MiniMax H3, publicado por el usuario darask0 en Hugging Face. No es un modelo entrenado desde cero, sino un merge quirúrgico de tres modelos: DataifyResearch/Minimax-h3_Singularity_V3, TenStrip/10Eros-Max y Lakonik/pi-H3. El resultado es un transformer de generación de vídeo e imagen con pipeline `image-text-to-video`, orientado a text-to-video, image-to-video, text-to-image, image-to-image y generación con imágenes de referencia (ref2va).

El repositorio incluye dos variantes (v1 y v2) con recetas de mezcla distintas, cada una con sus propios adaptadores pi-H3 1.5 para inferencia en 2 y 4 pasos. La v2 está reajustada para funcionar también como transformer de H3-Image (generación y edición de imagen), mientras que la v1 conserva el comportamiento completo de Singularity V3 orientado a vídeo. El modelo pesa 128,9 GB en total y se distribuye en safetensors BF16 (40,3 GB por variante) e INT8 ConvRot (23,0 GB), con licencia comunitaria de MiniMax H3.

Su relevancia radica en que documenta de forma explícita y verificable una receta de merge con eliminación del componente turbo mediante regresión por mínimos cuadrados sobre LoRAs públicos, algo poco habitual en modelos derivados, y en que separa claramente qué se ha probado y qué no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (familia MiniMax H3), con bloques de atención y MLP, adaLN y token refiner |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (master) e INT8 ConvRot (bloques 0, 1, 47, 48 y 49 en BF16) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (diffusion_models y loras) |
| Tamano del repo | 128,9 GB |
| Pipeline | image-text-to-video |
| Modelos base | DataifyResearch/Minimax-h3_Singularity_V3, TenStrip/10Eros-Max, Lakonik/pi-H3 |
| Libreria | minimax-h3 |
| Descargas / likes | 4848 / 3 |
| Fecha de creacion | 2026-12-22 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión de 50 bloques perteneciente a la familia MiniMax H3, con proyecciones de atención (`attn.qkv_proj`, `attn.out_proj`) y MLP (`mlp.fc1`, `mlp.fc2`), normalizaciones, adaLN, token refiner y capas de entrada y salida. No se ha entrenado: se ha construido por fusión de pesos de tres modelos existentes.

La receta de la v2 parte del transformer oficial FL2VA. Sobre él se suma el cambio propio de Singularity V3 respecto a su base (con factor S = 0,5 en la atención de los bloques 25-49 y S = 1 en el resto), descartando el token refiner de Singularity y dejando fuera la base ref2va. Del MLP de 10Eros-Max raw v1.0 se añade únicamente la diferencia respecto a FL2VA oficial, tras eliminar el componente turbo en dos etapas: primero se resta el ajuste por mínimos cuadrados por matriz sobre tres LoRAs turbo públicos, y después se resta lo que queda dentro del subespacio generado por esos tres LoRAs. No se incrusta ningún LoRA turbo. Las sustituciones de tensor completo de los adaptadores (adaLN y capa final) se calculan como `este modelo + (pi-H3 - FL2VA oficial)`. No se han incrustado pesos de H3-Image, ya que según el autor eso rompía el vídeo en todos los modos.

La v1 aplica el MLP de Singularity V3 más la diferencia de 10Eros raw v1.0 respecto a FL2VA oficial, menos el residuo turbo, en los 50 bloques, y conserva el resto de tensores de Singularity V3. La curva adaLN se escribe sobre la tabla temporal de FL2VA.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de vídeo con imágenes de referencia (ref2va), con 1, 2 y 4 imágenes de referencia.
- Generación de imagen a partir de texto (text-to-image) en la variante v2, cargada como transformer de H3-Image.
- Edición de imagen (image-to-image) en la variante v2, con resultados cercanos al transformer oficial H3-Image.
- Generación de imagen con referencia (character sheet, 1 o 2 imágenes) en la variante v2.
- Inferencia acelerada mediante adaptadores pi-H3 1.5 en 2 y 4 pasos (no DWD), específicos para cada versión.
- Salida de vídeo con pista de audio: según el autor, todos los ficheros generados incluyen stream de vídeo y stream de audio; el audio solo se ha comprobado en presencia y nivel.
- Resoluciones y duraciones verificadas: 640x384 con 39 fotogramas a 50 pasos; 1280x720 con 73 fotogramas a 50 pasos y con 124 fotogramas a 4 pasos.
- Compatibilidad con LoRAs de estilo en tareas de imagen.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Generación de vídeo corto a partir de texto para prototipado creativo: el modelo produce clips de 39 a 124 fotogramas en resoluciones de 640x384 a 1280x720, útil para previsualizar ideas antes de una producción mayor.
- Animación de imágenes fijas (image-to-video): a partir de una ilustración o fotografía se generan secuencias de vídeo con movimiento, con la ventaja de que el modelo admite además pista de audio.
- Consistencia de personajes con ref2va: el soporte de 1, 2 y 4 imágenes de referencia permite mantener la apariencia de un personaje entre planos, un caso habitual en cortometrajes y contenido serializado.
- Edición de imagen asistida en la variante v2: tareas como eliminar un objeto, recolorear una prenda o aplicar un cambio de luz fría, con ediciones que el autor reporta como cercanas al transformer oficial H3-Image.
- Generación de hojas de personaje (character sheets) con una o dos imágenes de referencia, útil para flujos de preproducción de animación o videojuegos.
- Iteración rápida con los adaptadores pi-H3 1.5 de 2 y 4 pasos: permiten generar vídeo en pocos pasos de difusión, adecuado para exploración de prompts y ajuste de composición antes de lanzar una inferencia a 50 pasos.
- Aplicación de LoRAs de estilo sobre las tareas de imagen de la v2, para adaptar la estética de las generaciones sin reentrenar el transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta mediciones propias de edición de imagen: diferencia absoluta media respecto a la imagen de entrada (x100, menor conserva más) y respecto al resultado del transformer oficial H3-Image, sobre 4 prompts de edición y 3 semillas.

| Transformer | vs entrada | vs resultado oficial |
|---|---|---|
| H3-Image oficial | 5,23 | 0 |
| v1 | 7,14 | 4,75 |
| FL2VA base + todo Singularity V3 | 6,68 | 4,03 |
| Igual, sin token refiner de Singularity | 6,43 | 3,16 |
| v2 | 6,11 | 2,86 |

Además, el autor reporta que con el token refiner de Singularity activado, el prompt "remove the cat" falló en 2 de 3 semillas y un prompt de recoloreado también deformó el vestido; sin él, las 3 semillas dieron la misma edición que el transformer oficial. En cuanto a fidelidad numérica de los pesos, BF16 difiere de la fórmula como máximo un 0,16 % relativo e INT8 alrededor de un 1 %, sin valores no finitos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, los ficheros INT8 ConvRot ocupan 23,0 GB y los BF16 40,3 GB por variante, por lo que la inferencia en BF16 requiere al menos una GPU con más de 40 GB de memoria libre y la INT8 alrededor de 24 GB, sin contar activaciones ni el resto del pipeline.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, encajan A100 80 GB, H100 80 GB o GPUs de 48 GB para BF16; para INT8 serían necesarias GPUs de 24-32 GB o superiores.
- Compatibilidad con GPU de consumo: no confirmada. Una RTX 4090 de 24 GB queda en el límite para la variante INT8 (23,0 GB de pesos), sin margen documentado para activaciones.
- Opciones de despliegue: el autor indica que las pruebas se hicieron en su propio motor C++/CUDA y que el modelo no se ha probado en ComfyUI ni en diffusers. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles. Solo se indica el número de pasos de difusión empleado en las pruebas (50 pasos, 4 pasos y 2 pasos con pi-H3), sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-SingularityV3-10ErosMax (este) | no disponible | no disponible | Sin benchmarks estándar; edición vs entrada 6,11 (v2) | minimax-h3-community-license-agreement | Hugging Face, 4848 descargas |
| DataifyResearch/Minimax-h3_Singularity_V3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| TenStrip/10Eros-Max | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Lakonik/pi-H3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de especificaciones de parámetros o contexto de los modelos base en la información proporcionada, por lo que la comparativa se limita a los tres modelos de origen del merge.

## Limitaciones y advertencias

- El contenido para adultos no se ha probado. El autor advierte de que omitir el token refiner de Singularity y reducir a la mitad su atención tardía puede debilitar lo que Singularity V3 aporta; el grado de impacto no está medido. La v1 conserva todo ese componente.
- El audio solo se ha verificado en presencia y nivel, no en calidad.
- La eliminación del componente turbo se mide contra tres LoRAs públicos; una destilación fuera del subespacio de esos tres LoRAs no sería detectada.
- La composición en text-to-image difiere del transformer oficial H3-Image (más frontal y algo más oscura), y las ediciones de desplazamiento de color como "cold blue light" salen más intensas.
- Los adaptadores de una versión no encajan en la otra.
- No se ha probado en ComfyUI ni en diffusers; el único entorno validado es el motor C++/CUDA del autor.
- La licencia es la minimax-h3-community-license-agreement, con campo `license: other`; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que conviene revisar el fichero LICENSE del repositorio antes de un despliegue en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, aunque al ser un modelo de difusión el riesgo relevante es de artefactos visuales y de fidelidad al prompt, no de alucinación textual.
- El repositorio fue renombrado desde `darask0/MiniMax-H3-SingularityV3-10ErosRawV1-ref2va`; los ficheros de la v1 mantienen sus rutas originales.

## Enlaces

- Hugging Face: https://huggingface.co/darask0/MiniMax-H3-SingularityV3-10ErosMax
- Modelo base: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- Modelo base: https://huggingface.co/Lakonik/pi-H3
- Licencia (fichero LICENSE del repositorio): https://huggingface.co/darask0/MiniMax-H3-SingularityV3-10ErosMax/blob/main/LICENSE
- Ficheros de mezcla: `merge_v2.json` y `merge_v1.json` en el repositorio del modelo
