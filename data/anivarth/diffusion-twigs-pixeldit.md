# Anivarth/diffusion-twigs-pixeldit

## Resumen

Diffusion Twigs on PixelDiT (SPROUT) es un conjunto de pesos auxiliares entrenados sobre el modelo de difusión PixelDiT-1.3B de NVIDIA Labs (NVlabs). Lo desarrolla el usuario Anivarth y no constituye un modelo generativo completo: el tronco PixelDiT-1.3B permanece congelado y se descarga de su propia release, mientras que este repositorio contiene únicamente lo entrenado por el autor, es decir, un adaptador LoRA y tres cabezas auxiliares denominadas twigs.

El objetivo es mejorar la generación texto-a-imagen de PixelDiT mediante un mecanismo de auto-prompting llamado SPROUT: una de las cabezas (presence) lee las características internas del tronco en pasos concretos del muestreo y convierte la lista de objetos predicha en el prompt efectivo. Según la model card, sobre 200 imágenes reservadas de COCO reduce el KID de 5,47 a 3,64 (un 33 %) y mejora la legibilidad medida por un VLM en +0,22.

Es relevante ahora porque propone un patrón de reutilización de modelos de difusión congelados mediante adaptadores de bajo rango y cabezas de percepción ligeras, lo que abarata el ajuste fino y permite añadir control semántico (segmentación, profundidad, presencia de objetos) sin reentrenar el tronco. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base PixelDiT (difusión, transformer de parches); adaptador LoRA rank-8 sobre atención y tres cabezas twig |
| Parametros totales | No disponible para los pesos de este repo; el tronco base PixelDiT es de 1,3B (congelado, no incluido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`pixeldit_lora.safetensors`, `pixeldit_twigs.safetensors`) y `config.json` |

## Arquitectura y entrenamiento

El componente entrenado es un LoRA de rango 8 aplicado a las capas de atención de PixelDiT-1.3B, entrenado durante 8.000 actualizaciones con batch 32 a resolución de 512 px sobre 15.000 imágenes de COCO train2017. Los prompts de entrenamiento se reparten en un 30 % vacíos, un 35 % listas de objetos y un 35 % captions. Además se entrenan tres twigs sobre una copia con stop-gradient del último bloque de parches: `seg.*` para segmentación de 133 clases, `depth.*` para profundidad relativa y `presence.*` para presencia de objetos en 133 categorías.

La innovación principal es SPROUT (self-prompting): la twig de presencia lee las características del tronco en los pasos de muestreo 6, 10 y 14 y su lista de objetos predicha se convierte en el prompt de generación. No se documentan datos sobre RLHF, DPO ni decodificación especulativa; tampoco se especifica el número total de tokens de entrenamiento más allá de las 15.000 imágenes indicadas.

## Capacidades

- Generación texto-a-imagen condicionada por prompts de texto, listas de objetos o prompts vacíos, heredada del tronco PixelDiT.
- Auto-prompting (SPROUT): generación de la lista de objetos a partir de las características internas del tronco durante el muestreo.
- Segmentación semántica de 133 clases mediante la twig `seg.*`.
- Estimación de profundidad relativa mediante la twig `depth.*`.
- Predicción de presencia de objetos en 133 categorías mediante la twig `presence.*`.
- Ajuste fino eficiente del tronco congelado mediante LoRA de rango 8.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo.

## Casos de uso

- Generación de imágenes con control semántico: usar SPROUT para que el modelo derive el prompt de objetos de sus propias características, útil en pipelines donde no se dispone de un caption detallado.
- Segmentación de imágenes generadas: la twig `seg.*` permite obtener máscaras de 133 clases sobre las salidas, aprovechable para anotación automática o para evaluar la coherencia semántica de la generación.
- Estimación de profundidad en imágenes sintéticas: la twig `depth.*` proporciona profundidad relativa, útil para generar pares imagen-profundidad en datasets de visión 3D.
- Investigación en auto-prompting: reproducir el experimento de SPROUT sobre COCO con 200 imágenes reservadas para estudiar la reducción de KID de 5,47 a 3,64.
- Ajuste fino de bajo coste sobre difusión: servir como ejemplo reproducible de LoRA rank-8 sobre un tronco congelado de 1,3B para equipos con recursos limitados.
- Evaluación de legibilidad con VLM: emplear la métrica de legibilidad (+0,22) como referencia para comparar variantes de prompting en modelos de difusión.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de SPROUT sobre 200 imágenes reservadas de COCO:

| Metrica | Sin SPROUT | Con SPROUT | Variacion |
|---|---|---|---|
| KID | 5,47 | 3,64 | −33 % |
| Legibilidad VLM | referencia | +0,22 | +0,22 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo de difusión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tronco PixelDiT-1.3B congelado debe cargarse adicionalmente a los pesos de este repo, por lo que el requisito real depende de la implementación del tronco.
- GPU recomendadas: no disponibles en la información proporcionada.
- Viabilidad en GPU de consumo: no confirmada; un tronco de 1,3B en precisión reducida podría caber en GPUs de consumo con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: la model card indica cargar los pesos con `scripts/ada/tb_eval.py` (clase `PixelDiTTB`) del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diffusion Twigs on PixelDiT (SPROUT) | LoRA + twigs sobre tronco de 1,3B | No disponible | Difusión con auto-prompting y cabezas auxiliares | MIT | Hugging Face (repo de 0,0 GB) |
| PixelDiT (NVlabs) | 1,3B | No disponible | Difusión texto-a-imagen (tronco base) | No disponible en la informacion | Release propia de NVlabs |
| Alternativas de difusión con adaptadores LoRA | No disponible | No disponible | Ajuste fino eficiente sobre troncos congelados | Variable | No disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar el tronco PixelDiT-1.3B de su release original, que no se incluye en este repositorio.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-06), por lo que no hay evidencia de validación por la comunidad.
- Los resultados de KID y legibilidad se basan en 200 imágenes reservadas de COCO; no se documenta su generalización a otros dominios.
- El entrenamiento se realizó a 512 px sobre COCO train2017 (15.000 imágenes), lo que puede limitar la calidad fuera de ese dominio y resolución.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas; los idiomas soportados figuran como no disponibles.
- La licencia MIT permite uso comercial, pero el tronco base PixelDiT puede tener condiciones propias que deben verificarse por separado.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Anivarth/diffusion-twigs-pixeldit
- Repositorio GitHub del proyecto: https://github.com/AryamaVMurthy/diffusion-twigs-image-video
- Modelo base en Hugging Face: https://huggingface.co/NVlabs/PixelDiT
