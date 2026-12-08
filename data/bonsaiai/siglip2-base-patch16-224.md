# bonsaiai/siglip2-base-patch16-224

## Resumen

SigLIP 2 Base (patch16-224) es un modelo de visión-lenguaje desarrollado originalmente por Google, publicado bajo licencia Apache-2.0. Combina un codificador de imágenes y un codificador de texto en un espacio compartido, lo que permite realizar clasificación de imágenes zero-shot con etiquetas en cualquier idioma y generar embeddings multimodales. Esta ficha describe la conversión específica publicada por bonsaiai, que adapta los pesos originales para ejecutarse sobre unidades de procesamiento neuronal (NPU) en hardware AMD Ryzen AI (XDNA2) y Apple Neural Engine.

La relevancia de esta variante radica en que no es un modelo de transformers, llama.cpp ni ONNX: es un artefacto cuantizado y empaquetado para el runtime propio de bonsaiai, con exportaciones específicas por plataforma (IRON para AMD y Core AI para Apple). Esto permite ejecutar inferencia de clasificación de imágenes zero-shot en NPU sin necesidad de convertir los pesos previamente, con huellas de descarga de entre 0,77 y 0,8 GB.

El modelo base es google/siglip2-base-patch16-224 (commit 75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2). La model card de esta conversión remite explícitamente a la card original de Google para detalles sobre capacidades y rendimiento, y solo documenta lo necesario para ejecutar el modelo en NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer + text encoder, espacio compartido) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos cuantizados (tipo exacto no disponible) |
| Idiomas soportados | no disponible (el modelo base soporta etiquetas zero-shot en cualquier idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | exportaciones propietarias de bonsaiai: IRON (`amd-xdna2`) y Core AI (`coreai`, `coreai-<chip>`) |
| Modelo base | google/siglip2-base-patch16-224 |
| Resolucion de imagen | 224 x 224 |
| Tamano del repo | 1,6 GB |
| Pipeline | zero-shot-image-classification |
| Libreria | bonsaiai |

## Arquitectura y entrenamiento

La arquitectura subyacente es SigLIP 2, un modelo de visión-lenguaje que empareja un codificador de imágenes con un codificador de texto y los alinea en un espacio de embeddings común mediante una función de pérdida tipo sigmoide (de ahí el nombre). La variante base con patch de 16 píxeles y resolución de 224 x 224 es la configuración estándar del modelo base de Google. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card de esta conversión no los incluye.

La innovación técnica de esta publicación concreta no está en la arquitectura, sino en el proceso de conversión y empaquetado: los pesos originales se cuantizan y se exportan a formatos específicos de NPU. Para AMD se genera una exportación IRON (compatible con XDNA2, es decir, Strix Point y posteriores) que es idéntica en Linux y Windows. Para Apple se genera una exportación Core AI que se compila en el Mac la primera vez, con variantes precompiladas por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d). El archivo `config.json` no es una configuración de transformers, sino la lista de contenidos del repositorio según el runtime de bonsaiai.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas textuales arbitrarias a una imagen sin entrenamiento específico.
- Etiquetas en cualquier idioma: el espacio compartido imagen-texto del modelo base permite usar etiquetas en múltiples lenguas.
- Generación de embeddings de imágenes (224 x 224) y de textos en un mismo espacio vectorial.
- Búsqueda y recuperación multimodal: al compartir espacio, permite comparar similitud entre imagen y texto.
- Ejecución en NPU: inferencia acelerada en AMD Ryzen AI (XDNA2) y Apple Neural Engine.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de clasificación/embedding, no un LLM generativo.
- No dispone de modo thinking, visión generativa, audio ni capacidades de agente.

## Casos de uso

- Clasificación automática de imágenes en pipelines de contenido: el modelo permite etiquetar imágenes con categorías definidas en tiempo de inferencia, sin reentrenar, usando la NPU para reducir consumo energético en portátiles y equipos de sobremesa con Ryzen AI.
- Moderación de contenido visual: clasificación zero-shot de imágenes frente a un conjunto de etiquetas de política (por ejemplo, categorías de contenido no permitido), ejecutándose localmente en el dispositivo.
- Organización de bibliotecas fotográficas: generación de embeddings de imágenes y textos para búsqueda semántica local, aprovechando el espacio compartido y la ejecución en Apple Neural Engine en Macs.
- Etiquetado multilingüe de catálogos: uso de etiquetas en distintos idiomas sobre el mismo conjunto de imágenes, útil en comercio electrónico con catálogos internacionales.
- Filtrado previo en sistemas de visión: descarte rápido de imágenes irrelevantes antes de pasarlas a modelos más pesados, gracias a la baja huella de memoria (0,5-0,8 GB) y la inferencia en NPU.
- Investigación en eficiencia energética: evaluación de modelos de visión-lenguaje en NPU frente a GPU/CPU, usando esta conversión como referencia reproducible con el runtime bonsaiai.
- Prototipado de recuperación imagen-texto en el borde: despliegue en dispositivos sin GPU dedicada que necesiten búsqueda multimodal local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión remite a la card del modelo original de Google para datos de rendimiento, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM/RAM estimada en ejecución: 0,8 GB en AMD XDNA2; 0,5 GB en Apple Neural Engine.
- Descarga: 0,8 GB para AMD; 0,77 GB para Apple.
- Memoria mínima de máquina recomendada por bonsaiai: 8 GB en ambos casos.
- AMD: NPU Ryzen AI con XDNA2 (Strix Point y posteriores). Linux verificado; Windows a través de XRT no verificado aún.
- Apple: cualquier Mac con Core AI, macOS 27 o posterior. Carpetas por chip: h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y variantes c/s/d. Un Mac sin carpeta específica compila `coreai` la primera vez.
- No requiere GPU dedicada: el diseño está orientado a NPU integrada.
- Opciones de despliegue: exclusivamente el runtime bonsaiai (comando `bonsaiai-image label -m siglip2-base-patch16-224`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Ejecucion en NPU |
|---|---|---|---|---|---|
| bonsaiai/siglip2-base-patch16-224 (esta ficha) | no disponible | no disponible | Apache-2.0 | IRON / Core AI | Si (AMD XDNA2, Apple ANE) |
| google/siglip2-base-patch16-224 | no disponible | no disponible | Apache-2.0 | safetensors (transformers) | No nativo |
| CLIP ViT-B/32 (OpenAI) | no disponible | no disponible | MIT (pesos con terminos propios) | safetensors / ONNX | No nativo |
| SigLIP original (base) | no disponible | no disponible | Apache-2.0 | safetensors | No nativo |

La comparativa se limita a la naturaleza del artefacto: esta conversión se distingue por el empaquetado para NPU y el runtime propietario, mientras que las alternativas requieren conversión manual o ejecución en GPU/CPU.

## Limitaciones y advertencias

- Dependencia total del runtime bonsaiai: los archivos no funcionan con transformers, llama.cpp ni ONNX, y `config.json` no es una configuración estándar.
- La cuantización puede degradar la precisión respecto a los pesos originales de Google; no se documenta la métrica de degradación.
- Sesgos: no documentados en esta conversión; hereda los del modelo base de Google, no detallados aquí.
- Riesgo de alucinación: limitado al ámbito de clasificación/embedding; no genera texto libre, pero puede asignar etiquetas incorrectas en imágenes ambiguas.
- Cobertura de plataformas restringida: AMD XDNA2 (Strix Point y posteriores) y Apple con macOS 27 o posterior; Windows en AMD no verificado.
- Sin datos de benchmarks propios: no es posible comparar rendimiento numérico con el modelo original a partir de esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero el runtime bonsaiai y los formatos de exportación pueden tener sus propias condiciones; conviene revisarlas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/siglip2-base-patch16-224
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Commit del modelo base: 75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2
