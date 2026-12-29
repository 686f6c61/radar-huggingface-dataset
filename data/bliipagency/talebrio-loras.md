# Bliipagency/talebrio-loras

## Resumen

Talebrio LoRAs es un repositorio de pesos de adaptadores LoRA para modelos de generación de imágenes Krea 2 y Flux 2 Klein, publicado por Bliipagency el 29 de diciembre de 2026. No se trata de un modelo base ni de un entrenamiento propio: el autor declara explícitamente que reúne copias sin modificar de los LoRA que carga su estudio de vídeo Talebrio, para que su infraestructura pueda descargarlos desde un único punto. La relevancia es, por tanto, operativa (reproducibilidad de un pipeline) y no algorítmica.

El repositorio ocupa 9,8 GB e incluye más de veinte adaptadores de estilo y restauración procedentes de creadores distintos (Krea, Comfy-Org, Adel_AI, NRDX, Loochi1, Hearmeman, uncle_krupi, Estylon, Ahemso, zidius, mrTvister, Murf_, LolTurdFerguson, IntraModel), cada uno con sus propios términos de uso. Los pesos están en formato safetensors y no incluyen el modelo base.

La ficha debe leerse como un inventario de artefactos de terceros con licencias heterogéneas, no como la evaluación de un modelo. Cualquier despliegue exige descargar aparte Krea 2 o Flux 2 Klein y verificar los términos de cada creador en su página original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelos de difusión de imagen Krea 2 y Flux 2 Klein; no disponible la arquitectura interna de los modelos base |
| Parámetros totales | No disponible (el repo pesa 9,8 GB en total, repartidos entre más de veinte archivos safetensors) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de generación de imagen) |
| Tipos de cuantización | No disponible; los LoRA se distribuyen en safetensors sin cuantizar publicados |
| Idiomas soportados | No disponibles (no aplica a generación de imagen) |
| Licencia | `other` / `see-each-creator`: cada LoRA se rige por los términos de su creador, enlazados en la model card |
| Formato de pesos | Safetensors (`.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero. Contiene adaptadores LoRA (Low-Rank Adaptation) pensados para inyectarse sobre dos familias de modelos de difusión de imagen: Krea 2 (familia de Krea) y Flux 2 Klein 9B (usado en el adaptador de restauración y escalado de Loochi1). Los archivos son copias sin modificar de los originales publicados por cada creador en Hugging Face o Civitai.

No se dispone de información sobre el dataset, el número de pasos de entrenamiento, el rango de los LoRA ni la metodología empleada por cada creador: la model card solo enumera origen, archivo, función y términos de uso. No hay datos de RLHF, DPO ni innovaciones técnicas atribuibles a este repositorio, ya que su autor declara no haber creado ninguno de los adaptadores.

## Capacidades

- Generación de imagen con estilos artísticos: Darkbrush, Coolblue, Warm Pastel, Neon Drip, Retro Anime, Soft Watercolor, Vintage Tarot, Dot Matrix, Kids Drawing.
- Estilos de ilustración y cómic: Flat Illustration/Anime, Melancholy, Minimalistic Digital Illustration, Paper Tales (Storybook/Sketch), Paste Crime (Mixed Media Graphic Style), Fleischer Studio (rubber hose), Keiichi Arawi Manga (Nichijou, CITY), Commodore 64 pixel art.
- Hojas de personaje: KreaAlex (imágenes y character sheets) y Character Sheets de NRDX con cuatro vistas.
- Restauración y escalado de imagen: `Flux2-Klein-Image-RestoreV1.safetensors`, orientado a ampliar imágenes.
- Estilo realista: `RealismEnhancerKrea2.safetensors`, etiquetado en el repo como "SummerVibes" y usado como estilo Realistic.
- No hay capacidades de texto, razonamiento, código, tool calling, agentes, visión por comprensión ni multilingüismo: son adaptadores de generación de imagen.

## Casos de uso

- Producción de vídeo con estilo consistente: el estudio Talebrio carga estos LoRA en su pipeline para fijar un look visual (por ejemplo Neon Drip o Vintage Tarot) y mantenerlo coherente entre planos; centralizar los archivos en un único repo simplifica el aprovisionamiento.
- Creación de hojas de personaje de cuatro vistas: usando `krea2_4panel.safetensors` (NRDX) o `KreaAlex_E10.safetensors` (Adel_AI) se generan vistas múltiples de un personaje para hojas de diseño, storyboards o referencias de animación.
- Restauración y reescalado de material antiguo: `Flux2-Klein-Image-RestoreV1.safetensors` (Loochi1) permite ampliar imágenes existentes en flujos de postproducción antes de montar en un timeline.
- Ilustración editorial con estilo controlado: adaptadores como Flat Illustration, Minimalistic Digital Illustration o Paper Tales generan ilustraciones con una estética definida sin reentrenar el modelo base.
- Prototipado visual estilizado para marketing: combinar estilos como Coolblue o Warm Pastel para generar variantes de una misma escena y seleccionar la que mejor encaje con la identidad de marca.
- Exploración creativa de estéticas retro: Retro Anime, Dot Matrix, Commodore 64 pixel art o Keiichi Arawi Manga permiten generar imágenes en homenaje a referencias concretas, siempre respetando los términos del creador correspondiente.
- Reproducibilidad de un pipeline de terceros: un equipo que quiera replicar exactamente el flujo de Talebrio puede descargar el conjunto completo desde este repo y validar versiones, en lugar de perseguir cada archivo en su origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score, preferencia humana) ni comparativas con otros LoRA.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la model card. El tamaño del repo (9,8 GB) corresponde al conjunto de adaptadores; la VRAM real dependerá del modelo base cargado (Krea 2 o Flux 2 Klein 9B) y de la resolución.
- GPU recomendadas: no disponibles. Para modelos de difusión del orden de 9B parámetros como Flux 2 Klein se suele requerir, como referencia general, GPUs de 24 GB o superiores en precisión completa; no obstante, este dato no está confirmado en la información proporcionada.
- ¿Cabe en GPU de consumo?: no disponible. No hay datos del autor sobre pruebas en RTX 4090 ni en tarjetas de gama media.
- Opciones de despliegue: no disponibles. Los archivos son LoRA en safetensors y el formato encaja con runtimes de difusión que cargan LoRA (por ejemplo ComfyUI), pero la model card no documenta ningún flujo de ejecución concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Talebrio LoRAs (este repo) | LoRA individual en Hugging Face (p. ej. krea/Krea-2-LoRA-vintagetarot) | Colección Comfy-Org/Krea-2 |
|---|---|---|---|
| Naturaleza | Agregador de LoRA de terceros | Un único LoRA oficial | Conjunto oficial de LoRA Krea 2 |
| Parámetros | No aplica (adaptadores) | No disponible | No disponible |
| Contexto | No aplica | No aplica | No aplica |
| Rendimiento | No disponible | No disponible | No disponible |
| Licencia | `see-each-creator` (heterogénea) | Krea 2 community licence | Krea 2 community licence |
| Disponibilidad | Repo de 9,8 GB con más de veinte LoRA | Descarga individual | Descarga por archivo |

No se han encontrado en la información proporcionada otros agregadores comparables con los que contrastar tamaño, número de adaptadores o condiciones de uso.

## Limitaciones y advertencias

- Autoría: el propio autor declara que "ninguno de estos fue hecho por nosotros"; cada adaptador pertenece a su creador y debe citarse y usarse según su licencia original.
- Licencias heterogéneas: conviven la Krea 2 community licence (Krea y Comfy-Org), condiciones tipo Civitai con permisos de alquiler, venta y fusión, y al menos un adaptador (Krea2 - Melancholy de zidius) que prohíbe derivados. Es imprescindible revisar los términos antes de uso comercial o de redistribución.
- Ausencia de modelo base: el repo no incluye Krea 2 ni Flux 2 Klein; hay que obtenerlos por separado y aplicar sus propias licencias.
- Riesgo de deriva: la model card avisa de que la columna de términos refleja lo que decía la página original el 29 de diciembre de 2026 y que la página del creador prevalece; los términos pueden cambiar sin actualización del repo.
- Sesgos: no disponible; no hay información sobre datos de entrenamiento de cada LoRA.
- Riesgo de alucinación visual: no disponible en la información proporcionada.
- Calidad: sin benchmarks ni evaluaciones publicadas.
- Trazabilidad: cero descargas y cero likes en el momento de la consulta; el repo es de creación reciente (29 de diciembre de 2026) y su mantenimiento futuro no está garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bliipagency/talebrio-loras
- Sección de términos de creadores (enlace de licencia): https://huggingface.co/Bliipagency/talebrio-loras#creators
- Comfy-Org/Krea-2: https://huggingface.co/Comfy-Org/Krea-2
- Comfy-Org/Krea-2 (directorio de LoRA, revisión fijada en la model card): https://huggingface.co/Comfy-Org/Krea-2/tree/bf7264934204c9415b7e188c65f0ee22e82623b9/loras
- Licencia comunitaria Krea 2: https://huggingface.co/krea/Krea-2-LoRA-vintagetarot/blob/main/LICENSE.pdf
- Krea 2 Raw: https://huggingface.co/krea/Krea-2-Raw
- Krea-2-LoRA-dotmatrix: https://huggingface.co/krea/Krea-2-LoRA-dotmatrix
- Krea-2-LoRA-kidsdrawing: https://huggingface.co/krea/Krea-2-LoRA-kidsdrawing
- Krea-2-LoRA-neondrip: https://huggingface.co/krea/Krea-2-LoRA-neondrip
- Krea-2-LoRA-retroanime: https://huggingface.co/krea/Krea-2-LoRA-retroanime
- Krea-2-LoRA-softwatercolor: https://huggingface.co/krea/Krea-2-LoRA-softwatercolor
- Krea-2-LoRA-vintagetarot: https://huggingface.co/krea/Krea-2-LoRA-vintagetarot
- Hearmeman/krea2-loras: https://huggingface.co/Hearmeman/krea2-loras
- KreaAlex (Adel_AI) en Civitai: https://civitai.com/models/2771387?modelVersionId=3120290
- Character Sheets (NRDX) en Civitai: https://civitai.com/models/2764727?modelVersionId=3184635
- Ultimate Upscaler Klein-9b (Loochi1) en Civitai: https://civitai.com/models/2474084?modelVersionId=2781657
- Keiichi Arawi Style (uncle_krupi) en Civitai: https://civitai.com/models/2977950?modelVersionId=3375437
- Fleischer Studio Style (Estylon) en Civitai: https://civitai.com/models/2817646?modelVersionId=3178066
- Flat Illustration/Anime Style (Ahemso) en Civitai: https://civitai.com/models/2744176?modelVersionId=3086495
- Melancholy (zidius) en Civitai: https://civitai.com/models/2747740?modelVersionId=3116962
- Minimalistic digital illustration (mrTvister) en Civitai: https://civitai.com/models/2809867?modelVersionId=3168649
- Paper Tales Storybook/Sketch (Murf_) en Civitai: https://civitai.com/models/2990058?modelVersionId=3390487
- Paste Crime Mixed Media Graphic Style (LolTurdFerguson) en Civitai: https://civitai.com/models/2947301?modelVersionId=3352481
