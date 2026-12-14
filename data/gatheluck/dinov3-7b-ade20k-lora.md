# gatheluck/dinov3-7b-ade20k-lora

## Resumen

`gatheluck/dinov3-7b-ade20k-lora` es un adaptador LoRA para segmentación semántica de imágenes construido sobre el modelo de visión `facebook/dinov3-vit7b16-pretrain-lvd1689m` (DINOv3 ViT-7B/16). Lo publica el usuario gatheluck bajo la etiqueta de la colección `vision-model-baselines`, es decir, como referencia de línea base para tareas de segmentación sobre el conjunto de datos ADE20K. No es un modelo de lenguaje ni un modelo multimodal generativo: es un cabezal de segmentación entrenado sobre las representaciones de un backbone ViT de 7.000 millones de parámetros.

El interés práctico está en que permite reutilizar un backbone de visión de escala grande preentrenado con el objetivo DINOv3 (autosupervisado) y adaptarlo a segmentación semántica densa con un coste de entrenamiento muy inferior al de un ajuste completo. El repositorio ocupa apenas 0,1 GB, lo que confirma que solo contiene los pesos del adaptador LoRA y no el backbone completo, que debe descargarse por separado desde el repositorio de Meta (Facebook AI).

La información pública disponible es escasa: no hay model card detallada, no se declaran idiomas (es un modelo de visión), no se publican métricas y el acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es `dinov3-license`, la licencia propia de la familia DINOv3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv3 ViT-7B/16 con adaptador LoRA para segmentación semántica |
| Parámetros totales | 7B en el backbone (ViT-7B); parámetros del adaptador LoRA: no disponibles |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 16 px por parche, tamaño de imagen no disponible) |
| Tipos de cuantización | no disponibles (el repo solo contiene pesos LoRA; el backbone admite las cuantizaciones habituales de PyTorch, no documentadas aquí) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | dinov3-license |
| Formato de pesos | no disponible explícitamente; repo de 0,1 GB compatible con PEFT/LoRA (pesos del adaptador) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de la familia DINOv3, en su variante ViT-7B con parches de 16×16, preentrenado de forma autosupervisada sobre el conjunto LVD-1689M (1.689 millones de imágenes, según el identificador del modelo base). DINOv3 produce representaciones densas de alta calidad que se han utilizado como backbone congelado en tareas de visión densa (detección, segmentación, profundidad). Sobre ese backbone se añade un adaptador LoRA entrenado para segmentación semántica en ADE20K, el conjunto de referencia con 150 clases de escenas interiores y exteriores.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento del adaptador, la estrategia de aumento de datos, la resolución de entrenamiento, el rango de LoRA, la función de pérdida ni si se congeló el backbone. Tampoco se documenta si se aplicó algún tipo de destilación o ajuste del cabezal de segmentación. Todo ello debe considerarse no disponible a partir de la información pública del repositorio.

## Capacidades

- Segmentación semántica densa de imágenes sobre las 150 clases de ADE20K.
- Extracción de características visuales de alta calidad a partir del backbone DINOv3 ViT-7B.
- Transferencia eficiente: el adaptador LoRA permite adaptar el backbone sin reentrenarlo por completo.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, visión generativa ni audio.
- Uso previsto como línea base de referencia (`vision-model-baselines`) para comparar métodos de segmentación.

## Casos de uso

- Segmentación de escenas para robótica móvil: el modelo etiqueta regiones (suelo, pared, mobiliario, vegetación) en imágenes de navegación, aprovechando las 150 clases de ADE20K para construir mapas semánticos del entorno.
- Análisis de imágenes de satélite y teledetección adaptada: sirve como punto de partida para afinar sobre clases específicas del dominio, dado que el backbone DINOv3 generaliza bien y el LoRA reduce el coste de adaptación.
- Preprocesado para pipelines de visión artificial en industria: segmentar imágenes de planta para separar maquinaria, superficies y operarios antes de un modelo de detección o control de calidad.
- Investigación en representaciones visuales: comparar el rendimiento de un backbone ViT-7B frente a backbones más pequeños (ViT-S/B/L) en segmentación semántica, usando este adaptador como referencia reproducible.
- Etiquetado asistido de datasets: generar máscaras semánticas preliminares sobre imágenes nuevas para revisión humana, acelerando la anotación de conjuntos propios.
- Evaluación de técnicas PEFT en visión: medir cuánto se acerca un adaptador LoRA al ajuste completo del backbone en ADE20K, con un coste de almacenamiento de solo 0,1 GB.
- Docencia y prototipado: desplegar un segmentador semántico de referencia en un cuaderno o servidor con GPU para demostrar el funcionamiento de DINOv3 en tareas densas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ViT-7B en precisión completa (fp32) requiere del orden de 28 GB solo para pesos, más activaciones; en bf16/fp16, unos 14 GB de pesos. El adaptador LoRA añade una cantidad marginal. Estas cifras son estimaciones a partir del tamaño del backbone y no están confirmadas en la documentación del repositorio.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs con al menos 24 GB para bf16 con batch pequeño; para fp32 se recomienda A100 80 GB o H100.
- GPU de consumo: una RTX 4090 (24 GB) podría ejecutar el backbone en bf16 con batch reducido y resolución moderada, aunque no hay datos publicados de que se haya probado.
- Opciones de despliegue: PyTorch con `transformers` y PEFT (carga del adaptador LoRA sobre el backbone DINOv3), o exportación a ONNX/TensorRT para producción; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-ade20k-lora | 7B (backbone) + LoRA | imagen 16 px/parche | Segmentación semántica ADE20K | dinov3-license | Gated en HF |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | 7B | imagen 16 px/parche | Backbone autosupervisado | dinov3-license | Público en HF |
| Segment Anything (SAM) ViT-H | ~636M | imagen | Segmentación promptable | Apache 2.0 | Público |
| Mask2Former (Swin-L) | ~215M | imagen | Segmentación semántica/panóptica | Attribution-NonCommercial | Público |

La comparación con SAM y Mask2Former es orientativa: ambos resuelven segmentación, pero SAM es promptable y Mask2Former es un modelo denso específico; el modelo de esta ficha se distingue por apoyarse en un backbone de 7B y por entregarse como adaptador LoRA. No se dispone de métricas comparativas publicadas para este adaptador concreto.

## Limitaciones y advertencias

- No hay model card ni métricas publicadas: se desconoce la calidad real de la segmentación (mIoU en ADE20K) y el procedimiento exacto de entrenamiento.
- El repositorio solo contiene el adaptador LoRA (0,1 GB); es imprescindible descargar el backbone `facebook/dinov3-vit7b16-pretrain-lvd1689m` por separado, con su propio acceso y licencia.
- Acceso restringido (gated): hay que aceptar las condiciones en Hugging Face antes de poder descargar los pesos.
- Licencia `dinov3-license`: conviene revisar sus términos antes de cualquier uso comercial, ya que no es una licencia permisiva estándar (Apache 2.0 o MIT) y puede imponer restricciones adicionales.
- Dominio limitado a las 150 clases de ADE20K; el rendimiento fuera de escenas interiores y exteriores habituales puede degradarse.
- Riesgo de errores en clases poco representadas o en imágenes con condiciones de iluminación y oclusión atípicas; no se documentan sesgos específicos.
- No apto para tareas de lenguaje, agentes ni tool calling.
- Sin garantías de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado y escaso soporte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-ade20k-lora
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Conjunto de datos ADE20K: https://huggingface.co/datasets/scene_parse_150
- Repositorio oficial de DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Paper de DINOv3: no disponible en la información proporcionada
