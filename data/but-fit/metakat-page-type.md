# BUT-FIT/metakat-page-type

## Resumen

MetaKat page-type es un modelo de clasificación de páginas para escaneos ordenados de documentos como libros y publicaciones periódicas, desarrollado por BUT-FIT (Brno University of Technology, Faculty of Information Technology). Distingue páginas de contenido ordinario de páginas estructurales (cubiertas, portadillas, índices, tablas de contenido, anuncios y páginas en blanco), predice la posición izquierda, derecha o página única, y puede marcar el inicio probable de un documento dentro de un escaneo continuo.

Técnicamente es un clasificador multimodal de secuencia de páginas: DINOv2 ViT-B/14 con registros codifica la imagen de cada página, mmBERT-base codifica el texto OCR y MetaKat extrae estadísticas de texto y maquetación del XML OCR. Un clasificador basado en MiniBERT combina estas señales a través de páginas vecinas, procesando escaneos largos en ventanas solapadas de hasta 512 páginas.

Es relevante para pipelines de digitalización y análisis documental que necesitan segmentar automáticamente grandes volúmenes escaneados antes de tareas posteriores de OCR, extracción o catalogación, sin depender de metadatos manuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal secuencial: DINOv2 ViT-B/14 (imagen) + mmBERT-base (texto OCR) + MiniBERT (clasificador de secuencia de páginas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas solapadas de hasta 512 páginas en el eje de secuencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el texto se procesa mediante mmBERT-base) |
| Licencia | apache-2.0-and-mit (otros artefactos con licencias especificas, ver seccion de licencias) |
| Formato de pesos | checkpoints PyTorch (`context.pt`, `dino/exported_last.pt`, directorio `mmbert/`) |

## Arquitectura y entrenamiento

El modelo combina tres componentes: un codificador de imagen DINOv2 ViT-B/14 con registros (fine-tuned), un codificador de texto mmBERT-base de JHU CLSP y un clasificador de secuencia basado en MiniBERT de Google (modificado y fine-tuned). MetaKat extrae además estadísticas de texto y maquetación a partir del XML OCR (ALTO o PAGE XML). El clasificador integra las señales de páginas vecinas para mantener coherencia contextual, y los escaneos largos se procesan en ventanas solapadas de hasta 512 páginas. Opcionalmente pueden aportarse números de página reconocidos y fronteras de documento conocidas como entradas adicionales.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo opera sobre OCR existente y etiqueta páginas completas, no regiones.

## Capacidades

- Clasificación de tipo de página: contenido ordinario frente a cubierta, portadilla, tabla de contenido, índice, anuncio y página en blanco.
- Predicción de posición de página: izquierda, derecha o página única.
- Detección de inicio probable de documento dentro de un escaneo continuo (`startsDocument`).
- Procesamiento de secuencias largas mediante ventanas solapadas de hasta 512 páginas.
- Integración de señales multimodales: imagen de página, texto OCR y estadísticas de maquetación del XML.
- Acepta entradas opcionales de números de página reconocidos y fronteras de documento conocidas.
- Salida estructurada por página (`pageType`, `side`, `startsDocument`).

## Casos de uso

- Digitalización masiva de libros: segmentar automáticamente un escaneo continuo en documentos individuales detectando cubiertas y portadillas, lo que permite dividir lotes antes de catalogar.
- Procesamiento de publicaciones periódicas: separar números dentro de un mismo escaneo gracias a la detección de inicios de documento y a la clasificación de páginas estructurales.
- Limpieza de datasets OCR: filtrar páginas en blanco, anuncios e índices antes de alimentar pipelines de extracción de texto o modelos de lenguaje.
- Indexación y catalogación bibliotecaria: generar metadatos automáticos de tipo de página y posición para colecciones escaneadas sin metadatos previos.
- Control de calidad en proyectos de digitalización: verificar la integridad de un escaneo detectando páginas faltantes, duplicadas o mal ordenadas mediante la coherencia de posición izquierda/derecha.
- Preparación de corpus para investigación: aislar páginas de contenido real de páginas estructurales en corpus de libros y revistas antes de tareas de análisis textual.
- Pipelines de OCR selectivo: omitir el OCR de páginas estructurales o en blanco para reducir coste computacional en volúmenes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 1,6 GB, lo que sugiere que la inferencia es viable en CPU y en GPU de gama media.
- La configuracion de inferencia incluida (`inference.json`) usa CPU por defecto; puede cambiarse `device` a `cuda` con una instalacion de PyTorch con soporte CUDA.
- VRAM estimada: no disponible de forma explicita; por el tamano de los componentes (ViT-B/14, mmBERT-base, MiniBERT) cabe previsiblemente en GPU consumer de 8-16 GB, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles.
- Opciones de despliegue: modulo de inferencia y CLI del repositorio MetaKat (Python 3.12 o superior, instalacion con `python -m pip install '.[inference]'`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere las páginas en orden de escaneo para preservar el contexto secuencial; el orden incorrecto degrada la clasificacion.
- El OCR puede omitirse en páginas individuales, pero hacerlo elimina sus señales de texto y maquetacion.
- El modelo depende de OCR existente (ALTO o PAGE XML); no realiza OCR por si mismo.
- Clasifica páginas completas, no regiones ni elementos dentro de la pagina.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica.
- Licencia compuesta: el checkpoint `context.pt` y el codificador DINOv2 son Apache 2.0, mientras que `mmbert/` es MIT; es necesario revisar los terminos de cada artefacto antes de uso comercial.
- No se han publicado benchmarks que permitan estimar la precision en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-page-type
- Repositorio MetaKat (modulo de inferencia y CLI): https://github.com/DCGM/MetaKat/blob/31b360707b556e680c1d2c183b7895d4858feee9/metakat/page_type/engines/core/context/context.py
- Lista completa de etiquetas: https://github.com/DCGM/MetaKat/blob/31b360707b556e680c1d2c183b7895d4858feee9/metakat/page_type/engines/core/context/labels.py
- MiniBERT de Google: https://huggingface.co/google/bert_uncased_L-4-H-256_A-4/tree/387825ce42dbb39b87911cdf8e383ee3b25184f8
- DINOv2 con registros (Meta): https://github.com/facebookresearch/dinov2/blob/main/MODEL_CARD.md#dinov2-with-registers
- mmBERT-base (JHU CLSP): https://huggingface.co/jhu-clsp/mmBERT-base/tree/c5955035435e2bf121cde7f3c8863ef52ff35d82
