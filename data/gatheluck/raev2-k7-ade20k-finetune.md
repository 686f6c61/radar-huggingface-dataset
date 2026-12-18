# gatheluck/raev2-k7-ade20k-finetune

## Resumen

`gatheluck/raev2-k7-ade20k-finetune` es un modelo de segmentacion de imagenes publicado por el usuario gatheluck en Hugging Face, obtenido mediante ajuste fino (fine-tuning) del backbone `facebook/dinov3-vitl16-pretrain-lvd1689m` sobre el conjunto de datos ADE20K. El pipeline declarado es `image-segmentation` y el repositorio ocupa 1,8 GB, lo que es coherente con un ViT-Large/16 (aproximadamente 300 M de parametros en el backbone) mas la cabeza de segmentacion y los pesos en formato de precision de entrenamiento.

El modelo forma parte de la familia de baselines de vision de gatheluck y su interes practico es acotado: sirve como referencia reproducible para segmentacion semantica sobre ADE20K, no como un modelo generalista de proposito multiple. No se ha publicado informacion sobre datos de entrenamiento, hiperparametros ni resultados de benchmarks en la ficha proporcionada.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, y la licencia declarada es `dinov3` (etiquetada como `other` en los metadatos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) como backbone DINOv3 con cabeza de segmentacion; detalles exactos no disponibles |
| Parametros totales | no disponible (el backbone DINOv3 ViT-L/16 ronda los 300 M, pero no se confirma en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | dinov3 (etiqueta `other` en Hugging Face) |
| Formato de pesos | no disponible (repo de 1,8 GB; presumiblemente safetensors o binarios PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

El modelo se construye a partir de `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de Meta con patch size 16 preentrenado con el metodo DINOv3 sobre el corpus LVD-1689M. Sobre ese backbone se aplica un ajuste fino supervisado para segmentacion semantica en ADE20K, el benchmark habitual de segmentacion de escenas con 150 clases. El resultado es un modelo de segmentacion densa por pixel que hereda las representaciones auto-supervisadas de DINOv3 y las especializa para la tarea.

No se dispone de informacion sobre el numero de tokens o imagenes vistas durante el ajuste fino, la composicion exacta del dataset, la resolucion de entrenamiento, el uso de tecnicas como RLHF/DPO (no aplicables en vision) ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La informacion disponible se limita a los metadatos de Hugging Face.

## Capacidades

- Segmentacion semantica de imagenes sobre las 150 clases de ADE20K (escenas interiores y exteriores, objetos, materiales, partes de objetos).
- Extraccion de caracteristicas visuales densas mediante el backbone DINOv3 ViT-L/16, reutilizable para otras tareas de vision si se separa la cabeza.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision-lenguaje: es un modelo puramente de vision.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No tiene capacidades multilingues ni modo de razonamiento (thinking).
- No se declaran capacidades de deteccion, segmentacion de instancias ni panoptica; solo segmentacion semantica segun el pipeline declarado.

## Casos de uso

- Segmentacion semantica de escenas ADE20K en investigacion: el modelo sirve como baseline reproducible para comparar metodos de segmentacion semantica sobre el split estandar de ADE20K, con la ventaja de partir de un backbone DINOv3 ya preentrenado.
- Etiquetado automatico de imagenes para construir datasets: se puede usar para pre-anotar mascaras semanticas en imagenes de interior y exterior y reducir el coste de anotacion manual, revisando despues las etiquetas.
- Analisis de imagenes de interiores en arquitectura y diseno: al estar entrenado en ADE20K, que incluye clases como pared, suelo, techo, muebles y materiales, resulta adecuado para segmentar planos o fotografias de espacios.
- Extraccion de caracteristicas para tareas downstream: el backbone DINOv3 ViT-L/16 puede congelarse o ajustarse para clasificacion, deteccion o recuperacion de imagenes en dominios similares a ADE20K.
- Prototipado de pipelines de vision en entornos de investigacion: al ser un checkpoint de 1,8 GB, se puede cargar en una GPU de gama media para experimentos rapidos de segmentacion semantica.
- Evaluacion comparativa de backbones auto-supervisados: permite medir cuanto aporta DINOv3 frente a otros backbones (ViT, Swin, ConvNeXt) en segmentacion semantica con el mismo protocolo de fine-tuning.
- Generacion de mascaras para edicion de imagen o realidad aumentada en escenas controladas: las mascaras semanticas por clase pueden alimentar etapas posteriores de reemplazo de fondo o recoloreado, siempre que la escena se parezca a las clases de ADE20K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con un backbone ViT-L/16 de aproximadamente 300 M de parametros y pesos en fp32, el modelo ronda los 1,2 GB solo en pesos; en fp16/bf16 bajaría a unos 600 MB, mas activaciones segun la resolucion de entrada (no especificada).
- GPU recomendadas: no disponible. Por tamano, el modelo cabe con holgura en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 8 GB o mas, aunque la resolucion de entrada y el tamano de lote no estan confirmados.
- Opciones de despliegue: no disponible. Al ser un modelo de vision con pipeline `image-segmentation`, lo habitual seria cargarlo con `transformers` o `timm`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-ade20k-finetune | no disponible (backbone ViT-L/16) | no disponible | Segmentacion semantica ADE20K | dinov3 (`other`) | Gated en Hugging Face |
| facebook/dinov3-vitl16-pretrain-lvd1689m | no disponible (ViT-L/16) | no disponible | Backbone auto-supervisado | dinov3 | Publico en Hugging Face |
| Otros fine-tunes de DINOv3 para ADE20K | no disponible | no disponible | Segmentacion semantica | variable | variable |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas como SegFormer, Mask2Former o UPerNet sobre ADE20K. La comparativa se limita a la relacion con el modelo base del que deriva.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia `dinov3` (etiqueta `other`): es necesario revisar los terminos concretos de DINOv3 antes de cualquier uso comercial; no se garantiza uso comercial libre.
- Dominio limitado: entrenado sobre ADE20K (150 clases de escenas), por lo que su rendimiento fuera de esas clases o en dominios muy distintos (medicina, satelite, documentos) no esta garantizado.
- Sin datos de evaluacion publicados: no hay mIoU ni metricas de segmentacion en la informacion disponible, por lo que no se puede verificar su calidad frente a baselines.
- Riesgo de alucinacion visual: como cualquier modelo de segmentacion, puede asignar clases incorrectas o generar mascaras ruidosas en objetos ambiguos u ocluidos.
- Sin informacion sobre sesgos: no se documentan sesgos demograficos ni geograficos del dataset ADE20K en la ficha.
- Modelo de investigacion: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso en produccion ni soporte activo.
- No apto para tareas de texto, agentes o multimodalidad: es exclusivamente un modelo de vision para segmentacion.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-ade20k-finetune
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Perfil del autor: https://huggingface.co/gatheluck
