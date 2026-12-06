# canvit/probe-ade20k-40k-dv3s-512px

## Resumen

`canvit/probe-ade20k-40k-dv3s-512px` es una sonda lineal (linear probe) de segmentación semántica entrenada sobre características congeladas de DINOv3 ViT-S/16 a resolución de 512 px, evaluada en el conjunto ADE20K. No es un modelo generativo ni un transformer completo entrenado de cero: es un cabezal de segmentación ligero (dropout, BatchNorm y convolución 1×1) que se apoya en el extractor de características `facebook/dinov3-vits16-pretrain-lvd1689m`. Lo desarrolla el equipo de CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna), en el contexto de su trabajo sobre modelos de visión activa presentado en NeurIPS 2026.

Su relevancia es metodológica: sirve como referencia de "visión pasiva" frente a CanViT, el Canvas Vision Transformer, un modelo de visión activa que observa la escena mediante una secuencia de vistazos y la reconstruye sobre un lienzo global. Publicar la sonda permite comparar de forma controlada el rendimiento de un enfoque pasivo estándar (DINOv3 congelado más cabezal lineal) con el del modelo activo, usando el mismo protocolo de evaluación.

El checkpoint liberado corresponde al paso 33.000 de un entrenamiento de 40.000 pasos, seleccionado por mIoU en validación de ADE20K. El repositorio es muy pequeño (0,0 GB) y acumula 81 descargas. La licencia del artefacto es MIT, aunque las características subyacentes de DINOv3 quedan sujetas a la DINOv3 License de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre DINOv3 ViT-S/16 congelado: dropout, BatchNorm y convolucion 1x1 |
| Parametros totales | 59.286 (pesos de la sonda; el extractor DINOv3 ViT-S/16 se carga aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagenes de 512x512 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (la DINOv3 subyacente se rige por la DINOv3 License) |
| Formato de pesos | safetensors |
| Resolucion de entrada | 512x512 px, parches de 32x32 (384 dimensiones por parche) |
| Clases de salida | 150 (etiquetas de ADE20K) |
| Dataset de entrenamiento | zhoubolei/scene_parse_150 (ADE20K) |
| Pasos de entrenamiento | 40.000 (pesos liberados del paso 33.000) |
| Biblioteca | canvit-pytorch (>=0.2) |

## Arquitectura y entrenamiento

La sonda es un cabezal muy ligero que toma las características de parche de DINOv3 ViT-S/16 para una imagen de 512 px (matriz de 32x32 parches de 384 dimensiones) y produce logits de 150 clases a la misma resolución espacial de 32x32. Internamente aplica dropout (0,1), normalización por lotes y una convolución 1×1 que proyecta las 384 dimensiones a las 150 clases. El extractor DINOv3 permanece completamente congelado durante todo el entrenamiento; solo se optimizan los 59.286 parámetros de la sonda.

El entrenamiento sigue el protocolo de probing del paper de CanViT: 40.000 pasos con tamaño de lote 16, optimizador AdamW con tasa de aprendizaje máxima de 0,0003 y weight decay de 0,001, calentamiento lineal de 1.500 pasos seguido de decaimiento coseno. Se usan las transformaciones de segmentación de DINOv3: jitter de escala con factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por proporción de clases, volteos horizontales con probabilidad 0,5 y distorsión fotométrica. La precisión es bfloat16 con autocast. El checkpoint liberado es el paso 33.000, elegido por mIoU en el conjunto de validación de ADE20K.

## Capacidades

- Segmentación semántica de imágenes en 150 clases de ADE20K (interiores, exteriores, objetos, escenas).
- Extracción de mapas de etiquetas a resolución de parche (32x32 para entradas de 512 px).
- Funciona como referencia pasiva para comparar con modelos de visión activa como CanViT.
- No realiza generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa lenguaje).
- Sin modo de pensamiento, visión activa, audio ni otras modalidades.

## Casos de uso

- Evaluación comparativa de visión pasiva frente a activa: la sonda proporciona una línea base reproducible de segmentación semántica con DINOv3 congelado, útil para medir la ganancia real de CanViT en el mismo benchmark (ADE20K) y con el mismo protocolo de probing.
- Segmentación semántica de escenas interiores y exteriores en prototipos: dado que ADE20K cubre 150 clases de escenas (muebles, superficies, vegetación, vehículos), la sonda puede etiquetar imágenes de 512 px en pipelines de análisis de escena sin reentrenar el extractor.
- Preetiquetado para anotación humana: al generar mapas de clases a 32x32, puede servir como paso previo de anotación asistida en herramientas de etiquetado, reduciendo el coste de crear datasets de segmentación.
- Investigación en representaciones congeladas: permite estudiar qué información semántica contiene DINOv3 ViT-S/16 sin ajuste fino, aislando la calidad de las características del cabezal de tarea.
- Docencia y reproducción de experimentos: el código de uso en la model card es mínimo (carga del profesor, carga de la sonda, preprocesado y una pasada de inferencia), lo que facilita reproducir el protocolo de probing en cursos o laboratorios.
- Control de calidad en visión por computador: puede usarse como sonda de diagnóstico para detectar degradaciones en el extractor DINOv3 (cambios de versión, precisiones, preprocesado) midiendo la caída de mIoU en ADE20K.
- Base para adaptación a dominios específicos: al ser un cabezal lineal pequeño, es barato reentrenarlo sobre características DINOv3 para nuevas taxonomías de clases partiendo de este checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint se seleccionó por mIoU en validación de ADE20K, pero no se proporciona el valor numérico de esa métrica ni comparaciones con otras sondas o modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. La sonda en sí ocupa 59.286 parámetros (unos 0,24 MB en float32), pero el coste real lo domina el extractor DINOv3 ViT-S/16, que debe cargarse junto con la sonda.
- GPU recomendadas: no disponible en la información proporcionada. El ejemplo de la model card ejecuta la inferencia en CPU (`torch.device("cpu")`), lo que sugiere que el modelo es ligero, pero no se detallan requisitos de GPU.
- ¿Cabe en GPU de consumo? No disponible. Por el tamaño del extractor (ViT-S/16) es plausible, pero no hay datos confirmados en la información.
- Opciones de despliegue: `canvit-pytorch>=0.2` junto con `transformers`, según el ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados numéricos de esta sonda ni de alternativas comparables (otras sondas ADE20K sobre DINOv3, cabezales de segmentación supervisados o modelos de segmentación semántica de propósito general), por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce segmentación semántica de 150 clases de ADE20K; no responde a instrucciones ni genera texto.
- Dependencia total del extractor DINOv3 ViT-S/16: la calidad de la segmentación está acotada por las características congeladas de ese modelo; no se ajusta el extractor.
- Resolución fija de 512 px y mapas de salida de 32x32: la granularidad espacial es gruesa en comparación con segmentadores de resolución completa.
- Taxonomía cerrada de 150 clases: no generaliza a clases fuera de ADE20K sin reentrenar el cabezal.
- Riesgo de alucinación de clases: como cualquier segmentador, puede asignar etiquetas incorrectas en regiones ambiguas o fuera de distribución; no hay métricas publicadas que cuantifiquen este riesgo.
- Sesgos del dataset: ADE20K tiene una distribución específica de escenas y objetos; los sesgos de esa colección se heredan en la sonda.
- Licencia: el artefacto es MIT, pero el uso de las características DINOv3 está sujeto a la DINOv3 License de Meta, que puede imponer restricciones adicionales para uso comercial; conviene revisarla antes de producción.
- Checkpoint intermedio: los pesos liberados son del paso 33.000 de 40.000, seleccionados por validación, no el estado final del entrenamiento.
- Compatibilidad de versiones: con `canvit-pytorch<0.2` hay que pasar `revision="canvit-pytorch-0.1"` a `from_pretrained`; usar la versión incorrecta puede fallar al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-dv3s-512px
- Modelo base DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints de CanViT: https://huggingface.co/canvit
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
