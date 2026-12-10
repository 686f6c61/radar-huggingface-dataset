# dlwj/inkmorph-ltx2b-lora-v2

## Resumen

InkMorph v2 es un adaptador LoRA para el modelo de generación de vídeo Lightricks/LTX-Video (variante de 2B parámetros), desarrollado por el usuario dlwj. Su propósito es la transformación de imagen a vídeo (image-to-video) con un estilo visual concreto denominado "inkmorph", orientado a la conversión de trazos y bocetos de tinta en secuencias animadas. El repositorio se distribuye como artefacto archivado: el propio autor lo marca como superado por una versión v3.

El modelo no es un modelo base autónomo, sino un conjunto de pesos LoRA (y variantes destiladas a 8 pasos) que se cargan sobre LTX-Video. El repositorio incluye el LoRA "teacher" de la versión Dev (EXP-073), dos variantes de LoRA destilado (EXP-074) y un prototipo de cuaderno para la transformación círculo-a-morfo (EXP-075), además de informes y fotogramas de prueba.

La relevancia es limitada por su estado archivado y por no contar con descargas ni interacciones registradas. Resulta útil principalmente como referencia técnica de experimentos de destilación de pasos sobre LTX-Video y como punto de partida para entender la evolución hacia la v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre LTX-Video (modelo base de difusión para vídeo, 2B parámetros) |
| Parametros totales | no disponible (el adaptador LoRA no declara recuento; el modelo base LTX-Video es de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatibles con el pipeline diffusers del modelo base) |
| Idiomas soportados | en, zh |
| Licencia | ltx-video-open-weights-license (other) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Lightricks/LTX-Video, un modelo de difusión para generación de vídeo a partir de imagen. La arquitectura subyacente es la del modelo base (transformer de difusión para vídeo), y este repositorio aporta únicamente los pesos LoRA que modifican su comportamiento hacia el estilo inkmorph. El tamaño del repositorio es de 0,5 GB, coherente con un conjunto de adaptadores y artefactos auxiliares más que con pesos completos.

El entrenamiento se realizó sobre el dataset dlwj/inkmorph-500-dataset-v2. La documentación menciona tres experimentos: EXP-073 (LoRA teacher de la versión Dev), EXP-074 (destilación a 8 pasos mediante MSE sin guiado) y EXP-075 (prototipo de transformación círculo-a-morfo). La propia model card señala que la destilación MSE sin guiado de EXP-074 provocó un colapso de visibilidad de la tinta, corregido posteriormente en la v3 mediante destilación por intervalos guiada por CFG (EXP-082) y datos reales de escritura a mano. No se detallan el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) sobre el pipeline de LTX-Video.
- Aplicación de un estilo visual específico ("inkmorph") orientado a trazos de tinta y transformaciones morfológicas.
- Variante destilada a 8 pasos de inferencia (EXP-074), pensada para reducir el coste de muestreo.
- Prototipo de transformación círculo-a-morfo (EXP-075) incluido como manifiesto y assets de cuaderno.
- Soporte de idiomas de la model card: inglés y chino (heredado del modelo base).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Animación de bocetos de tinta: el adaptador convierte un fotograma estático con trazos en una secuencia breve animada, aprovechando el pipeline image-to-video de LTX-Video.
- Prototipado de estilos visuales: útil para evaluar cómo responde LTX-Video a un LoRA de estilo concreto antes de invertir en un entrenamiento propio.
- Investigación en destilación de pasos: los artefactos de EXP-074 sirven como referencia de los problemas de colapso de visibilidad en destilación MSE sin guiado.
- Reproducción de experimentos: los informes exp073_report.json y exp074_report.json permiten replicar las condiciones de entrenamiento descritas.
- Generación de material para cuadernos interactivos: el prototipo círculo-a-morfo (EXP-075) puede integrarse en demos educativas de morphing visual.
- Base para migración a v3: dado que el autor recomienda la versión v3, este repositorio sirve como punto de comparación para medir la mejora en visibilidad de tinta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el adaptador; depende del modelo base LTX-Video (2B), que requiere GPU con memoria suficiente para difusión de vídeo.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base, se orienta a GPU de datacenter (A100, H100) o consumer de gama alta.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: pipeline diffusers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles; la variante destilada a 8 pasos (EXP-074) busca reducir el número de pasos de muestreo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Estado |
|---|---|---|---|---|---|
| InkMorph v2 (este) | LoRA sobre LTX-Video 2B | no disponible | LoRA image-to-video | ltx-video-open-weights-license | Archivado |
| InkMorph v3 (dlwj/inkmorph-ltx2b-lora-v3) | LoRA sobre LTX-Video 2B | no disponible | LoRA image-to-video | ltx-video-open-weights-license | Activo (recomendado) |
| Lightricks/LTX-Video | 2B | no disponible | Difusión vídeo | ltx-video-open-weights-license | Activo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Estado archivado: el autor indica explícitamente que la v2 está superada por la v3; no se recomienda su uso en producción.
- Colapso de visibilidad de la tinta en la variante destilada EXP-074 (destilación MSE sin guiado), documentado por el propio autor.
- Sin descargas ni interacciones registradas, lo que dificulta la validación comunitaria.
- Idiomas limitados a inglés y chino según la model card.
- Licencia "other" (ltx-video-open-weights-license): es necesario revisar los términos del modelo base para uso comercial.
- No se documentan sesgos, tasas de alucinación ni límites de contexto específicos.
- Al ser un adaptador LoRA, su comportamiento depende enteramente de la versión del modelo base LTX-Video con la que se combine.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/inkmorph-ltx2b-lora-v2
- Versión sucesora (v3): https://huggingface.co/dlwj/inkmorph-ltx2b-lora-v3
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Licencia del modelo base: https://huggingface.co/Lightricks/LTX-Video/blob/main/License
- Dataset: https://huggingface.co/datasets/dlwj/inkmorph-500-dataset-v2
