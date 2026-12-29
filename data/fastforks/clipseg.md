# fastforks/clipseg

## Resumen

CLIPSeg es un modelo de segmentación de imágenes guiada por texto desarrollado originalmente por Lüddecke y Ecker (2022) y empaquetado en este repositorio por `fastforks`. Combina un codificador CLIP ViT-B/16 congelado con un pequeño decodificador transformer que condiciona sus representaciones mediante FiLM a partir del embedding de un prompt textual libre, generando una máscara semántica por prompt a 352 x 352 píxeles que después se reescala a la imagen original.

El modelo base es `CIDAS/clipseg-rd64-refined` (checkpoint refinado con `reduce_dim` de 64) y se distribuye como repositorio de sólo model card dentro del marco `fastforks`: no aloja pesos propios, sino que descarga los archivos del autor desde Hugging Face y los valida por SHA-256. Es relevante para desarrolladores que necesitan segmentación semántica orientada por lenguaje natural sin entrenar modelos específicos por clase, con un coste de inferencia mínimo (milisegundos en GPU consumer).

La ficha describe el paquete `fastforks/clipseg` en su variante `clipseg@1`, con backend `portable` (PyTorch) y `kernels`, licencia Apache-2.0 y estado experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 congelado + decodificador transformer con condicionamiento FiLM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija 352 x 352 tras redimensionado interno; imagen de entrada arbitraria H x W >= 1) |
| Tipos de cuantizacion | fp16 (portable y kernels), fp32 (portable32 y original), TensorRT fp16 |
| Idiomas soportados | no disponible (los prompts textuales usan el tokenizador BPE de CLIP) |
| Licencia | Apache-2.0 (código); pesos Apache-2.0 según evidencia enlazada |
| Formato de pesos | safetensors (descargados desde `CIDAS/clipseg-rd64-refined`), más `config.json`, `vocab.json` y `merges.txt` |

## Arquitectura y entrenamiento

CLIPSeg mantiene congelados los dos torres de CLIP ViT-B/16 (visión y texto) y entrena únicamente un decodificador transformer ligero que recibe las características visuales del CLIP y las modula con el embedding de texto mediante FiLM (Feature-wise Linear Modulation). El resultado es una máscara binaria por prompt a resolución 352 x 352, que se reescala a la imagen de entrada. Este checkpoint concreto (`clipseg-rd64-refined`) usa `reduce_dim` de 64, lo que reduce el coste del decodificador.

El decodificador se entrenó sobre PhraseCut (máscaras de frases referenciales sobre imágenes de Visual Genome); en el paper original se extendió el entrenamiento con prompts visuales (puntos y cajas), aunque la tarea servida aquí es la de segmentación por prompt textual. Las torres CLIP provienen de OpenAI y se entrenaron con pares imagen-texto de la web cuyo dataset no se publicó (arXiv:2112.10003). No se ha publicado información sobre RLHF, DPO ni fases de ajuste por preferencias en la información disponible.

## Capacidades

- Segmentación semántica guiada por prompt textual libre: dada una imagen y un texto (por ejemplo, "el perro"), devuelve la máscara de todos los píxeles del concepto.
- Segmentación guiada por prompt visual (punto o caja) heredada del paper, según la descripción del repositorio.
- Salidas estructuradas: `boxes`, `scores` y `masks` (máscaras con puntuación de calidad).
- Promptable segmentation como tarea principal: soporta un prompt por llamada, con la máscara devuelta en la resolución original de la imagen.
- Ejecución con dos backends: `portable` (PyTorch) y `kernels` (kernel optimizado para el backend `kernels` de fastforks), además de `torch.compile` y TensorRT.
- Tokens de contexto del prompt textual limitados por el tokenizador BPE de CLIP ViT-B/16 (77 tokens).
- No dispone de tool calling, capacidades de agente, generación libre de texto ni razonamiento multi-paso.

## Casos de uso

- Segmentación automática en pipelines de visión por computador: el modelo segmenta cualquier concepto descrito en texto sin reentrenar, lo que simplifica prototipos de anotación sobre imágenes nuevas.
- Generación de máscaras para edición de imagen y retoque: dado un prompt ("pelo", "cielo"), se obtiene la máscara que un pipeline de inpainting o composición puede usar directamente.
- Anotación asistida en datasets: con 352 x 352 de coste interno y menos de 5 ms por inferencia en GPU, se pueden preetiquetar miles de imágenes antes de revisión humana.
- Búsqueda visual basada en conceptos: aplicar una batería de prompts sobre un catálogo de imágenes permite filtrar por conceptos presentes en el lenguaje natural sin clasificador específico.
- Robótica y automatización de laboratorio: localizar objetos descritos por texto en la escena (por ejemplo, "la caja roja") para alimentar políticas de manipulación o sistemas de control.
- Control de calidad industrial: segmentar defectos descritos por un operador ("oxidación", "grieta") para contabilizar área afectada por imagen.
- Segmentación interactiva en interfaces de usuario: combinando prompt textual con prompt visual (punto o caja) se puede construir una herramienta de selección guiada en aplicaciones de diseño.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre COCO val2017 (cada 10ª imagen, una frase por clase presente, unión de máscaras no-crowd; mIoU por clase / por prompt, %):

| Variante | Conjunto | Original fp32 | Portable | Portable fp32 | Kernels | TensorRT | Nota |
|---|---|---|---|---|---|---|---|
| `clipseg` | COCO val2017 (clase / prompt) | 54.96 / 38.38 | 55.00 / 38.37 | 55.02 / 38.38 | 55.02 / 38.37 | 55.00 / 38.38 | — |

Rendimiento en segmentación promptable sintética 1024 x 1024 (RTX 5060 Ti 16 GB, fp16):

| Métrica | Original | Portable | Kernels | TensorRT |
|---|---|---|---|---|
| Tiempo (ms) | 15.3 | 4.66 | 2.24 | 1.76 |
| Memoria pico asignada (MiB) | 346 | 328 | 336 | no disponible |
| Memoria pico reservada (MiB) | 404 | 356 | 382 | no disponible |

- Aceleración de `kernels` frente a original: 6,8x; frente a `portable`: 2,1x.
- Tiempo de carga: 3,05 s (original) / 3,06 s (`portable`) / 2,78 s (`kernels`).
- Primera llamada: 0,02 s (original) / 0,24 s (`portable`) / 0,19 s (`kernels`).
- No se han publicado resultados de benchmarks adicionales (más allá de COCO) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 330-400 MiB en pico en fp16 (según las mediciones del repositorio), lo que cabe con holgura en cualquier GPU consumer con más de 1 GB de VRAM.
- GPU recomendadas: el repositorio reporta mediciones en RTX 5060 Ti 16 GB (sm_120); el tamaño del modelo permite ejecutarlo también en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin cambios de configuración.
- Cabe en GPU consumer: sí, incluso en tarjetas de gama media y baja con 4 GB o menos, en fp16.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels`, `torch.compile`, TensorRT (fp16). La model card no menciona integración con vLLM, llama.cpp, Ollama ni TGI (no son adecuadas para este tipo de modelo de segmentación).
- Latencia y throughput (RTX 5060 Ti 16 GB): 15,3 ms con original fp16, 4,66 ms con portable, 2,24 ms con kernels y 1,76 ms con TensorRT a 1024 x 1024. El modelo está pensado para ser de una sola pasada y no es batching-friendly en el diseño publicado, pero cabe en pipelines de tiempo real.
- Resolución: soporta imágenes de entrada arbitrarias H x W >= 1; probado hasta 3000 x 4000 en fp16 (0,7 GiB pico asignado, 0,9 GiB reservado).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Estado |
|---|---|---|---|---|---|
| `fastforks/clipseg` (este) | Segmentación semántica guiada por texto, CLIP ViT-B/16 + decoder | no disponible | 352 x 352 interno; imagen arbitraria | Apache-2.0 | Experimental |
| `CIDAS/clipseg-rd64-refined` | Mismo modelo base, checkpoint original | no disponible | Idem | Apache-2.0 | Estable (referencia) |
| `CIDAS/clipseg-rd64` | Peso original sin refinar del paper | no disponible | Idem | Apache-2.0 | Estable |
| SAM (Segment Anything, Meta) | Segmentación guiada por prompts visuales (puntos, cajas) | 91M (ViT-B) / 308M (ViT-L) / 636M (ViT-H) | 1024 x 1024 | Apache-2.0 | Estable |

Nota: SAM no acepta prompts textuales y CLIPSeg no acepta prompts visuales en esta build; son complementarios. No se han identificado otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: el propio repositorio declara tier `experimental` y modelo de sólo model card (los pesos se descargan desde `CIDAS/clipseg-rd64-refined`).
- Resolución interna fija de 352 x 352: aunque la salida se reescala a la imagen, los detalles finos de imágenes grandes pueden perderse.
- Un prompt por llamada: no genera máscaras de varias clases simultáneamente; para múltiples conceptos hay que iterar.
- El modelo fue entrenado sobre PhraseCut/Visual Genome; conceptos poco representados en ese corpus (objetos muy técnicos, escenas médicas, dominios especializados) pueden segmentarse con baja precisión.
- Sesgos heredados de CLIP y PhraseCut: vocabulario en inglés (BPE de CLIP ViT-B/16) y sesgos propios de los datos de origen; los prompts en otros idiomas no están garantizados.
- Riesgo de alucinación de máscaras: ante prompts no presentes en la imagen, el modelo puede devolver máscaras parciales plausibles con puntuaciones de calidad no triviales; conviene aplicar umbral sobre `scores`.
- Licencia Apache-2.0 declarada tanto para el código como para los pesos según la evidencia enlazada, pero la model card advierte explícitamente de que se trata de un paquete orientado a investigación y que hay que revisar los términos originales antes de otros usos.
- El paquete no aloja los pesos: la integridad depende de los enlaces externos y de los hashes SHA-256 (acortados a 12 caracteres en la model card; los completos están en `card.toml`).
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamientos adversarios específicos.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/fastforks/clipseg
- Modelo base (autores): https://huggingface.co/CIDAS/clipseg-rd64-refined
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/clipseg/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Tarball de kernels: https://huggingface.co/fastforks/kernel-libs
- Paper CLIPSeg (arXiv:2112.10003): https://arxiv.org/abs/2112.10003
- Código original (transformers) en el commit pinneado: https://github.com/huggingface/transformers/tree/c4c4605f9618
