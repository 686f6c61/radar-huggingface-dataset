# fdfsde/h3-image-lora-mirror

## Resumen

Este repositorio no contiene un modelo de lenguaje fundacional, sino un espejo (mirror) de adaptadores LoRA para el modelo de generación de imágenes MiniMax-H3-Image, publicado por el usuario fdfsde. El repositorio agrupa cuatro archivos `.safetensors` de bajo rango (LoRA) obtenidos de Civitai, con pesos declarados como no modificados y verificados mediante SHA-256. No se trata de un modelo entrenado por el autor del repositorio, sino de una recopilación de terceros orientada a pruebas internas.

El modelo base al que se aplican estos LoRA es MiniMax-H3-Image, un generador de imágenes de MiniMax, cuya licencia comunitaria se referencia en el propio repositorio. Los adaptadores incluidos están etiquetados como `not-for-all-audiences` y sus nombres indican contenido para adultos (anatomía, desnudos, etc.), por lo que el uso previsto es la generación de imágenes NSFW sobre el modelo base.

La relevancia de este repositorio es limitada: cuenta con cero descargas y cero likes, no incluye model card técnica con detalles de entrenamiento, y el tamaño total del repo es de 0,9 GB. Su interés es principalmente documental, como ejemplo de espejo de LoRA comunitarios y de las cuestiones de licencia y moderación asociadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo de difusión MiniMax-H3-Image; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (repo de 0,9 GB de pesos LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; pesos en safetensors (precisión original no especificada) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement (license: other) |
| Formato de pesos | safetensors (4 archivos LoRA) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base MiniMax-H3-Image ni el proceso de entrenamiento de los LoRA. Por la naturaleza del artefacto, se trata de adaptadores de bajo rango que se cargan junto al modelo de difusión base para modificar su comportamiento generativo hacia dominios concretos (contenido anatómico y NSFW). No se dispone de información sobre el número de tokens, la composición del dataset, ni si hubo técnicas de alineación como RLHF o DPO; en modelos de imagen estos conceptos no aplican de forma directa.

Los archivos incluidos son:

- `h3i_female_anatomy_v2.safetensors` — Civitai 3062815 / 3490230, autor imb101
- `h3i_real_pussy_v2.safetensors` — Civitai 3054468 / 3481871, autor VelvetHorizon
- `h3i_amateur_nudes_v1.safetensors` — Civitai 764517 / 3487436, autor konflikti
- `h3i_natural_breasts_v2.safetensors` — Civitai 3052751 / 3479415, autor novarchibald174, con archivos `NOTICE_natural_breasts_v2.txt` y `LICENSE_minimax_h3_image.txt`

El autor declara que los pesos son no modificados y verificados por SHA-256, lo que aporta trazabilidad pero no información sobre el entrenamiento.

## Capacidades

- Aplicación de adaptadores LoRA sobre el modelo de imagen MiniMax-H3-Image para dirigir la generación hacia contenido anatómico y NSFW.
- Generación de imágenes fotorrealistas de temática adulta (según los nombres y etiquetas de los adaptadores).
- Compatibilidad con el ecosistema de carga de LoRA propio del modelo base (no documentada en este repo).
- No se documentan capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo; el artefacto es exclusivamente de imagen.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Pruebas internas de integración de LoRA: cargar los adaptadores en un pipeline de MiniMax-H3-Image para verificar que los pesos se aplican correctamente y que los SHA-256 coinciden.
- Investigación sobre moderación de contenido: analizar cómo los LoRA comunitarios alteran la salida de un modelo base y qué mecanismos de filtrado serían necesarios.
- Auditoría de licencias: estudiar la aplicabilidad de la licencia comunitaria de MiniMax-H3-Image a adaptadores de terceros distribuidos en espejos.
- Reproducibilidad de artefactos: usar los hashes declarados para comparar los pesos con los originales de Civitai y detectar modificaciones.
- Evaluación de calidad de LoRA: comparar visualmente los resultados de cada adaptador sobre el mismo prompt y semilla para medir su efecto.
- Docencia sobre ecosistema de difusión: ilustrar el flujo Civitai → espejo en Hugging Face → carga en pipeline, con sus implicaciones legales y éticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; los LoRA añaden una sobrecarga mínima (repo de 0,9 GB en total).
- GPU recomendadas: no disponible; depende enteramente de los requisitos de MiniMax-H3-Image, que no se documentan en este repo.
- ¿Cabe en GPU de consumo? No disponible; condicionado por el modelo base.
- Opciones de despliegue: no documentadas en este repositorio; requeriría el pipeline de inferencia compatible con MiniMax-H3-Image y carga de LoRA en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada otros espejos de LoRA para MiniMax-H3-Image ni adaptadores comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Contenido para adultos: los adaptadores están etiquetados `not-for-all-audiences` y sus nombres indican contenido NSFW explícito; no apto para menores ni para entornos sin control de acceso.
- Licencia restrictiva: la licencia comunitaria de MiniMax-H3-Image puede imponer condiciones al uso comercial y a la redistribución de adaptadores; debe revisarse el enlace de licencia antes de cualquier uso.
- Sin model card técnica: no hay información sobre entrenamiento, dataset, sesgos ni evaluación; imposible auditar el comportamiento de los LoRA más allá de los hashes.
- Riesgo de contenido no consentido: los adaptadores de anatomía y desnudos pueden facilitar la generación de imágenes de personas reales sin consentimiento; riesgo legal y ético elevado.
- Repositorio sin tracción: cero descargas y cero likes; no hay evidencia de validación por la comunidad.
- Idiomas y contexto: no aplica ni está documentado; el artefacto es de imagen.
- Alucinación: no aplica en el sentido de texto, pero la generación de imagen puede producir anatomías inconsistentes o artefactos propios de los LoRA.
- Verificación SHA-256 declarada por el autor, no auditada de forma independiente en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fdfsde/h3-image-lora-mirror
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Modelo base MiniMax-H3-Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Civitai 3062815: https://civitai.com/models/3062815
- Civitai 3490230: https://civitai.com/models/3490230
- Civitai 3054468: https://civitai.com/models/3054468
- Civitai 3481871: https://civitai.com/models/3481871
- Civitai 764517: https://civitai.com/models/764517
- Civitai 3487436: https://civitai.com/models/3487436
- Civitai 3052751: https://civitai.com/models/3052751
- Civitai 3479415: https://civitai.com/models/3479415
