# Hearmeman/krea2-loras

## Resumen

`Hearmeman/krea2-loras` no es un modelo generativo completo, sino una colección de adaptadores LoRA para el modelo base de difusión de imágenes `krea/Krea-2-Raw`. El repositorio, mantenido por el usuario Hearmeman, agrupa más de una docena de LoRA de un solo concepto (escena, anatomía corporal y realismo) orientados a generación de imágenes para adultos en ComfyUI. El tamaño total del repositorio es de 3,1 GB y los ficheros individuales oscilan entre 114 MB y 469 MB en formato `safetensors`.

La relevancia de esta ficha es limitada desde el punto de vista de investigación en IA: se trata de un espejo de pesos publicados en CivitAI, con el objetivo de permitir su descarga mediante URL directa sin cuenta. Los LoRA están diseñados para apilarse entre sí sobre el modelo base Krea-2, combinando un adaptador de escena, uno de cuerpo/anatomía y otro de realismo fotográfico. La licencia es la `krea-2-community-license` del modelo base, con etiquetado explícito `not-for-all-audiences` y `nsfw`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo base de difusión de imágenes `krea/Krea-2-Raw`; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptadores LoRA de rango bajo; tamaño de fichero entre 114 MB y 469 MB por adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (text-to-image) |
| Tipos de cuantizacion | No disponible; pesos distribuidos en `safetensors` a precisión nativa del adaptador |
| Idiomas soportados | No disponible (prompts en inglés según los triggers documentados) |
| Licencia | `krea-2-community-license` (etiqueta `license: other` en el repo) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

Los ficheros son adaptadores LoRA individuales entrenados sobre `krea/Krea-2-Raw`. Los nombres de fichero (`krea2_innie_r16_step704`, `HMBody_D_e10`, `SBBT_B_e46`, `SWWH_krea2_epoch32`, `SummerVibesHM_krea2_epoch8`) indican rangos bajos (r16 en al menos un caso) y checkpoints por epoch o por step, típicos de entrenamientos de ajuste fino ligero sobre un modelo de difusión. No se documenta el número de imágenes de entrenamiento, la composición del dataset, ni si hubo técnicas de regularización o captioning específicas.

Cada adaptador está pensado para un concepto único y para combinarse con otros: hay adaptadores de escena (acto sexual, eyaculación, contacto facial), de anatomía corporal (pechos, genitales, proporciones) y de realismo (estética de cámara de móvil). El model card documenta trigger words y fuerzas de aplicación recomendadas por adaptador (por ejemplo `HMBody` a 1,5–2,0; `SBBT` y `SWWH` a 0,9; `HMInnie` a 0,75). No se documenta innovación técnica alguna más allá del propio uso de LoRA.

## Capacidades

- Generación de imágenes fotorrealistas de contenido para adultos sobre el modelo base Krea-2.
- Aplicación de conceptos individuales mediante LoRA apilables (escena + anatomía + realismo).
- Control de intensidad del concepto mediante fuerza del adaptador (valores documentados entre 0,75 y 2,0).
- Uso de trigger words para activar conceptos concretos (`HMNSFW`, `HMCum`, `HMCockFace`, `HMBody`, `SBBT`, `SWWH`, `Vagina`, `hm1girl`).
- Integración con ComfyUI (etiqueta `comfyui` y workflows publicados por el autor).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas; no es un modelo de lenguaje.

## Casos de uso

- Generación de imágenes para adultos en pipelines de ComfyUI: los LoRA se cargan como nodos de adaptador sobre el modelo base Krea-2 y se apilan según el resultado deseado, con fuerzas ajustadas por adaptador.
- Control de estética fotográfica realista: el adaptador `SummerVibesHM_krea2_epoch8` (Realism Enhancer) se aplica para acercar la salida a fotografía de cámara de móvil, útil cuando se busca un acabado no ilustrado.
- Ajuste de proporciones corporales en personajes: `SBBT` (small build, big tits) y `SWWH` (small waist, wide hips) permiten modificar la silueta del sujeto generado sin reentrenar el modelo base.
- Reproducción de resultados de CivitAI: el repositorio mantiene el mismo SHA-256 que las versiones de CivitAI, de modo que un workflow validado en CivitAI puede replicarse descargando el fichero equivalente con una URL `resolve` sin cuenta.
- Automatización de descargas en entornos de investigación: al exponerse como repositorio de Hugging Face, los pesos pueden obtenerse con `huggingface-cli` o `resolve` URL dentro de scripts de despliegue, sin autenticación en CivitAI.
- Experimentación con apilado de LoRA: el conjunto permite estudiar cómo interactúan adaptadores de concepto distinto (escena, anatomía, realismo) al combinarse con distintas fuerzas, un caso práctico de composición de adaptadores en modelos de difusión.
- Plantillas de despliegue en Runpod: el autor publica una plantilla de Runpod para Krea 2 / Qwen / Z Image que incluye un workflow de Krea 2 con upscale 4x, útil para montar un entorno de inferencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card no incluye métricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparativas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base `krea/Krea-2-Raw`, cuyas especificaciones no se detallan en este repositorio.
- GPU recomendadas: no disponible. El autor publica una plantilla de Runpod, lo que sugiere despliegue en GPU cloud, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (etiqueta y workflows del autor); plantilla de Runpod del autor; el resto de backends (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de difusión de imágenes.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio completo ocupa 3,1 GB; cada adaptador individual entre 114 MB y 469 MB, por lo que conviene descargar solo los ficheros necesarios.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo cualitativo:

| Aspecto | Hearmeman/krea2-loras | LoRA genéricos para SDXL / Flux | Adaptadores de concepto en CivitAI |
|---|---|---|---|
| Modelo base | `krea/Krea-2-Raw` | SDXL, Flux.1 | Variable |
| Formato | `safetensors` | `safetensors` | `safetensors` |
| Licencia | `krea-2-community-license` | Variable (CreativeML, Apache, etc.) | Variable |
| Apilables | Sí (escena + anatomía + realismo) | Sí | Habitualmente sí |
| Disponibilidad sin cuenta | Sí (espejo en Hugging Face) | Depende del repo | Requiere cuenta en CivitAI |
| Benchmarks publicados | No | Variable | Rara vez |

## Limitaciones y advertencias

- Contenido explícito para adultos: el repositorio está etiquetado `not-for-all-audiences` y `nsfw`, con adaptadores de escenas sexuales explícitas. No es apto para productos dirigidos a menores ni para entornos laborales sin política explícita al respecto.
- Licencia restrictiva: la `krea-2-community-license` impone condiciones de uso comunitario que deben revisarse antes de cualquier uso comercial; el repo la declara como `license: other`.
- Dependencia total del modelo base: los LoRA no funcionan sin `krea/Krea-2-Raw`; cualquier cambio de licencia o retirada del base afecta a la viabilidad del conjunto.
- Sin documentación de entrenamiento: no se detallan datasets, número de imágenes, ni posibles sesgos heredados del modelo base o de los datos de ajuste.
- Riesgo de alucinación visual y artefactos anatómicos: como cualquier LoRA de concepto en difusión, puede producir anatomía incorrecta o composiciones incoherentes, especialmente al apilar varios adaptadores con fuerzas altas.
- Fuerzas de aplicación variables: el model card advierte de que, cuando no se publica una fuerza recomendada, hay que empezar en 1,0 y reducir; usar valores fuera de rango puede degradar la calidad.
- Idiomas: los triggers documentados están en inglés; no hay soporte multilingüe declarado.
- Repositorio espejo: el mantenimiento depende del autor y de su sincronización con CivitAI; no hay garantía de actualizaciones ni de soporte.
- Sin benchmarks: no hay evidencia cuantitativa publicada de calidad o fidelidad de los adaptadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hearmeman/krea2-loras
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Sitio del autor: https://hearmemanai.com/
- Workflow Krea 2 Turbo en ComfyUI: https://hearmemanai.com/comfyui-workflows/krea-2-turbo-base/
- Plantilla de Runpod del autor: https://get.runpod.io/qwen-template
- Discord del autor: https://discord.gg/ZVWVhT43GW
- Perfil de CivitAI del autor: https://civitai.com/user/HearmemanAI
- Listados de CivitAI referenciados en el model card:
  - HMBreasts V2.0: https://civitai.com/models/2740401
  - HMInnie: https://civitai.com/models/3081687
  - HM1Girl: https://civitai.com/models/2967466
  - HMNSFW (Krea2 AIO NSFW): https://civitai.com/models/2732306
  - HMCum: https://civitai.com/models/2750024
  - HMCockFace: https://civitai.com/models/2753674
  - HMBody: https://civitai.com/models/2803162
  - Krea 2 Pussy and Anus: https://civitai.com/models/2728158
  - SBBT: https://civitai.com/models/2811208
  - SWWH: https://civitai.com/models/2814261
  - Realism Enhancer: https://civitai.com/models/2727284
  - Krea 2 with PiD (4x Upscale, workflow): https://civitai.com/models/2729352
