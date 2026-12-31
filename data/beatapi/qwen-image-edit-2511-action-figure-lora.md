# beatapi/qwen-image-edit-2511-action-figure-lora

## Resumen

`beatapi/qwen-image-edit-2511-action-figure-lora` es un LoRA de edición de imagen para el modelo base Qwen-Image-Edit-2511, orientado a transformar fotografías e ilustraciones en figuras coleccionables articuladas de estilo «action figure», con juntas esféricas visibles, moldeado en plástico mate y acabados satinados. Lo publica el usuario beatapi en Hugging Face como adaptador de bajo rango (rank 16) en formato safetensors BF16, con licencia Apache-2.0.

El interés práctico del recurso radica en que empaqueta el peso del adaptador (281,47 MB, 1.680 tensores) junto con un flujo de trabajo de ComfyUI de 16 nodos, además de ajustes de inferencia recomendados y prompts de ejemplo. Según la model card, los pesos originales proceden de `systms/SYSTMS-ACTION-LoRA-Qwen-Image-Edit-2511` y han sido reempaquetados con verificación SHA-256 y flujo de trabajo incluido.

Es un adaptador especializado, no un modelo de propósito general: no añade capacidades lingüísticas ni de razonamiento propias y hereda por completo las del modelo base. Su relevancia es de nicho, limitada a generación de previsualizaciones de producto, maquetas de merchandising y prototipado visual rápido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusión Qwen-Image-Edit-2511 |
| Parametros totales | No disponible (solo peso del adaptador: 281,47 MB, 1.680 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (único formato publicado por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

| Parametro | Valor |
|---|---|
| Rank del LoRA | 16 |
| Prompt de instancia | «action the scene» (o «action the <sujeto>») |
| Fuerza recomendada del LoRA | 0.85 – 1.0 |
| Muestreadores recomendados | euler/simple, ddim/beta57, er_sde/bong_tangent |
| Resolución de entrada recomendada | 1024×1024 |
| Pipeline | image-to-image |
| Librería | diffusers |
| Modelo base | Qwen/Qwen-Image-Edit-2511 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 con 1.680 tensores en BF16, que modifica los pesos del modelo de difusión base Qwen-Image-Edit-2511 para especializarlo en un dominio visual concreto: figuras coleccionables articuladas. El autor no documenta la arquitectura interna del modelo base en esta model card, por lo que los detalles de atención y flujo del difusión no están disponibles aquí.

Tampoco se ha publicado información sobre el conjunto de datos de entrenamiento, el número de pasos, la composición del dataset ni si se emplearon técnicas de alineamiento como DPO o RLHF. La única información técnica verificable es la tabla de pesos con el prefijo SHA-256 (`52287ccc0544...`), el rango, el número de tensores y el tamaño en disco. Se indica además que los pesos originales proceden de `systms/SYSTMS-ACTION-LoRA-Qwen-Image-Edit-2511` y que la versión publicada ha sido reempaquetada con verificación de integridad y un flujo de trabajo de ComfyUI de 16 nodos, pensado para combinarse con un LoRA Lightning de 8 pasos (no incluido en este repositorio).

## Capacidades

- Edición de imagen a imagen: transforma fotos o ilustraciones de entrada en una figura coleccionable articulada de estilo «action figure».
- Detalle de producto: genera juntas esféricas articuladas, moldeado en plástico mate, brillos satinados y accesorios de estudio en miniatura.
- Disparador por texto: acepta el prompt «action the <sujeto>» o «action the scene», con este último orientado a pipelines automatizados.
- Integración con ComfyUI: incluye `workflow_comfyui.json` con 16 nodos ya configurados.
- Compatibilidad con diffusers: el repositorio se publica con `library_name: diffusers` y etiqueta de pipeline `image-to-image`.
- Compatibilidad con LoRA de velocidad: la model card indica que funciona con un LoRA Lightning de 8 pasos dentro del flujo incluido.
- No se reportan capacidades de generación de texto, tool calling, agentes, visión descriptiva ni multilingüismo, al ser un adaptador de difusión.

## Casos de uso

- Maquetas de merchandising de personajes: a partir de una ilustración de personaje, el LoRA produce una figura de vinilo a escala 1/6 con pliegues esculpidos y acabado pintado a mano, adecuada como previsualización antes de encargar un prototipo físico.
- Previsualización de producto para comercio electrónico: convertir una foto de mascota o producto en una figura de colección sobre plato giratorio acrílico blanco, lista para usar como imagen de catálogo.
- Prototipado rápido de líneas de juguete: equipos de diseño pueden generar decenas de variantes con distintas escalas, materiales y accesorios usando el prompt genérico «action the scene» en lote.
- Generación de imágenes de campaña: productos de coleccionismo fotografiados con softbox y composición de estudio, aprovechando los prompts de producto que documenta la model card.
- Pipelines de conversión por lotes: el disparador «action the scene» y el flujo de ComfyUI de 16 nodos permiten procesar colecciones de imágenes sin edición manual por archivo.
- Integración en API en la nube: la model card propone usar la API REST de BeatAPI (modelo `qwen-image-2.1`) para quien no disponga de GPU local.
- Personalización de figuras a partir de fotos de usuario: convertir la foto de una mascota en una figura con vestuario y accesorios concretos mediante prompts descriptivos enriquecidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no aporta métricas cuantitativas (FID, CLIP, similitud perceptual, tiempos de inferencia ni comparativas con otros LoRA). Únicamente documenta especificaciones de pesos, ajustes de inferencia recomendados y prompts de ejemplo.

## Requisitos de hardware

- VRAM estimada para el adaptador: el LoRA ocupa 281,47 MB en BF16, pero la inferencia requiere cargar el modelo base Qwen-Image-Edit-2511, cuyos requisitos no se detallan en la model card.
- GPU recomendadas: no disponibles en la documentación proporcionada. No se indican modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- Inferencia en GPU de consumo: no confirmado por el autor.
- Opciones de despliegue: ComfyUI (flujo de trabajo de 16 nodos incluido), librería diffusers, y API REST en la nube de BeatAPI como alternativa sin GPU local.
- Latencia y throughput: no disponibles. Se menciona compatibilidad con un LoRA Lightning de 8 pasos, lo que sugiere un flujo de muestreo reducido, pero sin cifras publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de otros adaptadores.

| Modelo | Tipo | Parámetros del adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beatapi/qwen-image-edit-2511-action-figure-lora | LoRA rank 16 sobre Qwen-Image-Edit-2511 | 281,47 MB (BF16) | No disponible | Apache-2.0 | Hugging Face |
| systms/SYSTMS-ACTION-LoRA-Qwen-Image-Edit-2511 | LoRA original referenciado | No disponible | No disponible | No disponible | No disponible |
| Otros LoRA de edición para Qwen-Image-Edit | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador de dominio muy específico: fuera de la estilización de figuras articuladas puede degradar la fidelidad de la edición respecto al modelo base.
- No hay información sobre sesgos del conjunto de entrenamiento ni sobre su comportamiento con rostros reales o contenido sensible.
- Riesgo de alucinación visual: el LoRA puede añadir accesorios, juntas o detalles de plástico no presentes en la imagen de entrada, especialmente con fuerza 1.0.
- No se documentan limitaciones de idioma ni de contexto; el control se realiza mediante prompt de texto del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar por separado la licencia del modelo base Qwen-Image-Edit-2511 y de los pesos originales de `systms/SYSTMS-ACTION-LoRA-Qwen-Image-Edit-2511` antes de producción.
- La model card incluye referencias a servicios de pago de BeatAPI; dichas referencias son contenido promocional del autor, no requisitos técnicos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.
- Verificación SHA-256: la model card solo muestra el prefijo `52287ccc0544...`; para auditoría de integridad conviene comprobar el hash completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/qwen-image-edit-2511-action-figure-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- LoRA original referenciado: https://huggingface.co/systms/SYSTMS-ACTION-LoRA-Qwen-Image-Edit-2511
- API Qwen Image 2.1 de BeatAPI: https://beatapi.io/qwen-image-2-1-api
- API Nano Banana 3 de BeatAPI: https://beatapi.io/nano-banana-3-api
- Panel de claves de API de BeatAPI: https://beatapi.io/dashboard/apikeys
