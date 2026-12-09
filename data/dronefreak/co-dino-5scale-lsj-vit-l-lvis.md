# dronefreak/co-dino-5scale-lsj-vit-l-lvis

## Resumen

Co-DINO es un detector de objetos basado en la familia DETR, concretamente en la variante DINO con cinco escalas de features, publicado en el marco del trabajo Co-DETR ("DETRs with Collaborative Hybrid Assignments Training", ICCV 2023) por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). Este checkpoint concreto es un espejo no oficial alojado por el usuario dronefreak que empaqueta los pesos originales de los autores junto con el fichero de configuración correspondiente, algo que la publicación original no incluía y que impedía ejecutar el modelo directamente.

El modelo emplea un backbone ViT-Large (304M de parámetros en la variante EVA-02) con un cuello de cinco escalas y un decodificador DETR con atención deformable, entrenado en dos fases: preentrenamiento sobre Objects365 y ajuste fino sobre LVIS v1 con estrategia LSJ (large-scale jittering). Resuelve la detección de objetos en vocabulario abierto dentro del conjunto LVIS, con 1.203 categorías frecuentes, comunes y raras, un escenario considerablemente más exigente que COCO por el desbalance extremo entre clases.

Su relevancia actual reside en el rendimiento declarado: 68,0 box AP en LVIS v1 val, una cifra alta para un detector de este tamaño. No obstante, es un modelo de investigación con requisitos de despliegue específicos (MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11) y con una licencia de pesos sin determinar, además de un preentrenamiento sobre Objects365 restringido a uso de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-DETR (DINO con cinco escalas) sobre backbone ViT-Large EVA-02 |
| Parametros totales | 355.375.244 (fichero safetensors); 350,2M medidos en inferencia según el autor |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas de clases en inglés) |
| Licencia | unknown (los pesos originales no tienen licencia determinada; el preentrenamiento con Objects365 es research-only) |
| Formato de pesos | safetensors en el repo; el checkpoint operativo es .pth para MMDetection |

## Arquitectura y entrenamiento

Co-DETR no introduce una arquitectura nueva sino un esquema de entrenamiento colaborativo. Junto al emparejamiento húngaro uno-a-uno del decodificador DETR, añade cabezas auxiliares con asignación de etiquetas uno-a-muchos: una cabeza ATSS y una cabeza RoI de estilo Faster R-CNN. Las propuestas positivas generadas por estas cabezas se reinyectan como consultas adicionales en el decodificador, lo que acelera la convergencia y mejora la calidad de las representaciones aprendidas por el encoder. Este checkpoint usa la configuración de cinco escalas con ViT-Large, lo que implica un coste computacional elevado en el backbone.

El entrenamiento sigue un calendario en dos etapas: preentrenamiento sobre Objects365 y ajuste fino sobre LVIS v1 con large-scale jittering (LSJ), una técnica de aumento de datos que escala aleatoriamente las imágenes antes de recortarlas, beneficiosa en conjuntos con objetos de tamaños muy dispares. La model card no detalla el número exacto de tokens ni de iteraciones, ni si se aplicaron técnicas de destilación o refinamiento posteriores; esa información debe consultarse en el paper original (arXiv:2211.12860).

## Capacidades

- Detección de objetos en imágenes con 1.203 categorías del vocabulario LVIS, incluyendo clases raras con pocos ejemplos.
- Detección en vídeo y webcam mediante el script de inferencia del repositorio mantenido.
- Salida en formato JSON de detecciones (etiquetas, cajas y puntuaciones) apta para pipelines posteriores.
- Procesamiento por lotes de imágenes y carpetas completas.
- Detección multi-escala gracias a las cinco escalas de features del cuello.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión.
- Capacidad multilingüe limitada a las etiquetas de clase en inglés.

## Casos de uso

- Análisis de vídeo de tráfico y dashcam: el checkpoint incluye una demo con clips de salpicadero y detecta vehículos, peatones y señalización; su vocabulario LVIS cubre muchas categorías de escena urbana, lo que lo hace útil para auditoría de grabaciones o conteo de flujo.
- Anotación asistida de datasets: generar preanotaciones sobre imágenes nuevas y revisarlas manualmente reduce el coste de etiquetado, especialmente en dominios con clases poco frecuentes donde los modelos entrenados solo en COCO fallan.
- Inventario y control de stock en retail: detección de productos y estanterías en imágenes de cámara fija, aprovechando la capacidad multi-escala para objetos pequeños y densos.
- Inspección industrial y control de calidad: localización de defectos o componentes en líneas de producción, con salida JSON integrable en sistemas de gestión.
- Investigación en detección de vocabulario abierto: servir de baseline fuerte para comparar nuevas propuestas sobre LVIS, dado su 68,0 box AP declarado.
- Moderación de contenido visual: detección de objetos y escenas en imágenes subidas por usuarios dentro de un pipeline de revisión por lotes.
- Robótica y percepción embarcada en servidor: percepción de escena en tiempo casi real si se dispone de GPU dedicada, con la salida de cajas alimentando planificación.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| LVIS v1 val | box AP | 68,0 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, por tratarse de un modelo de visión. Tampoco se aportan métricas desglosadas por clase frecuente, común y rara, ni latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del checkpoint (2,8 GB en safetensors, pesos .pth de orden similar) y un backbone ViT-L, se requiere una GPU con al menos 16-24 GB para lotes pequeños en precisión FP32/FP16.
- GPU recomendadas: A100 o H100 para procesamiento por lotes y vídeo; RTX 4090 o RTX A6000 como opción de gama alta en estación de trabajo.
- Cabe en GPU de consumo: previsiblemente en RTX 3090/4090 con lotes reducidos, aunque no hay cifras oficiales de consumo de memoria.
- Opciones de despliegue: exclusivamente el stack OpenMMLab 1.x (MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11) con el código de Co-DETR. No es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LVIS val box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-DINO 5-scale ViT-L (este) | 355M | no aplica | 68,0 (declarado) | unknown | Hugging Face (espejo) y Hub del autor |
| Co-DETR ViT-L original (zongzhuofan/co-detr-vit-large-lvis) | ~350M | no aplica | no disponible en esta ficha | unknown | Hugging Face (Hub del autor) |
| DINO Swin-L (referencia de la familia) | no disponible | no aplica | no disponible en esta ficha | no disponible | MMDetection model zoo |

No se dispone en la información proporcionada de cifras comparativas verificadas de alternativas como DINO, Grounding DINO o modelos de detección abierta de otros autores, por lo que la comparación cuantitativa queda limitada al dato declarado de este checkpoint.

## Limitaciones y advertencias

- Licencia de pesos sin determinar: no hay autorización explícita de uso comercial; debe contactarse con los autores originales antes de cualquier despliegue productivo.
- El preentrenamiento sobre Objects365 está marcado como research-only en la propia model card, lo que restringe adicionalmente el uso comercial.
- Es un espejo no oficial: el mantenimiento, las correcciones y el soporte dependen del usuario que lo aloja, no de SenseTime.
- Requiere un stack de dependencias antiguo y frágil (PyTorch 1.11, MMCV-full 1.5.0, MMDetection 2.25.3), lo que complica la integración en entornos modernos.
- Riesgo de falsos positivos y negativos en clases raras de LVIS, donde el número de ejemplos de entrenamiento es muy bajo.
- Sensibilidad al dominio: el rendimiento puede degradarse en imágenes muy distintas de las de Objects365 y LVIS (por ejemplo, imágenes médicas o aéreas).
- Etiquetas de clase únicamente en inglés; no hay soporte multilingüe.
- No es un modelo generativo: no puede describir escenas ni responder preguntas, solo devolver cajas y etiquetas.
- El dato de 68,0 box AP está marcado como no verificado en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-dino-5scale-lsj-vit-l-lvis
- Hub del autor original: https://huggingface.co/zongzhuofan/co-detr-vit-large-lvis
- Repositorio oficial: https://github.com/Sense-X/Co-DETR
- Fork mantenido: https://github.com/dronefreak/Co-DETR
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper DETR: https://arxiv.org/abs/1908.03195
- Paper DINO: https://arxiv.org/abs/2303.11331
- MMDetection: https://github.com/open-mmlab/mmdetection/tree/2.x
