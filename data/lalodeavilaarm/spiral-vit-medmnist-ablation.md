# lalodeavilaarm/spiral-vit-medmnist-ablation

## Resumen

FoveatedSpectral-ViT es un conjunto de pesos de un Vision Transformer (ViT) de pequeno tamano entrenado desde cero sobre los 12 conjuntos de datos de MedMNIST v2 a resolucion nativa de 224 x 224 pixeles. Lo desarrolla el autor lalodeavilaarm (grupo Tamez Research Group) como parte de un estudio de ablacion 2 x 2 x 2 sobre tres priors conmutables: orden de tokens en espiral (centro hacia fuera), patch embedding basado en DCT aprendida y sesgo de atencion foveal gaussiano. El repositorio contiene 96 modelos (8 configuraciones x 12 datasets) en formato safetensors y PyTorch pickle.

El modelo resuelve tareas de clasificacion de imagenes medicas de baja resolucion (radiografias de torax, retinografias, dermatoscopias, OCT, histopatologia, etc.) y su relevancia es fundamentalmente metodologica: permite reproducir y comparar el efecto de cada prior arquitectonico sobre el rendimiento en cada tarea medica. La arquitectura es un transformer de vision estandar con `dim=256`, `depth=6`, `heads=8` y `mlp_dim=512`, con parches de 14 px sobre una rejilla de 16 x 16, lo que da 3,38 millones de parametros (196 mas con DCT aprendida). El contexto de entrada es fijo de 224 x 224 pixeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con priors conmutables: orden de tokens espiral, patch embedding DCT aprendida, sesgo de atencion foveal gaussiano |
| Parametros totales | 3,38 M (3,38 M + 196 con DCT aprendida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 224 x 224, rejilla 16 x 16 de parches de 14 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (recomendado) y .pth (pickle de PyTorch) |
| Dimensiones internas | dim=256, depth=6, heads=8, mlp_dim=512 |
| Numero de modelos | 96 (8 configuraciones x 12 datasets) |
| Datasets | blood, breast, chest, derma, oct, organa, organc, organs, path, pneumonia, retina, tissue |
| Tamano del repo | 2,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ViT clasica: division de la imagen en parches de 14 x 14 pixeles sobre una rejilla de 16 x 16 (256 tokens), proyeccion a `dim=256`, 6 bloques de atencion con 8 cabezas y MLP de 512 unidades. Sobre esta base se anaden tres priors conmutables que definen las 8 configuraciones del estudio de ablacion: `token_order` (raster o spiral), `embed_type` (conv o learned_dct) y `gaussian_bias` (True o False). La configuracion C8 (spiral + learned_dct + gaussian) corresponde al modelo completo.

Cada modelo se entreno desde cero con AdamW (lr 1e-4, weight decay 1e-4), cosine annealing y batch size 32. El early stopping monitoriza una perdida ponderada `wavgloss = 0.65 * val_loss + 0.35 * train_loss`. Los pesos publicados son la media de los 5 mejores estados de modelo segun `wavgloss` (por eso el campo `epoch` es -1). ChestMNIST, que es multi-etiqueta con 14 hallazgos, usa un `pos_weight` por etiqueta para compensar el desequilibrio extremo de clases. El preprocesado es: redimensionado bilineal a 224 x 224, replicacion de imagenes en escala de grises a 3 canales, `ToTensor` y normalizacion con media [0.485, 0.456, 0.406] y desviacion [0.229, 0.224, 0.225]. ChestMNIST usa sigmoide por salida; el resto, softmax.

## Capacidades

- Clasificacion de imagenes medicas en 12 tareas de MedMNIST v2 (blood, breast, chest, derma, oct, organa, organc, organs, path, pneumonia, retina, tissue).
- Clasificacion multi-etiqueta en ChestMNIST (14 hallazgos con sigmoide independiente por etiqueta).
- Clasificacion multiclase con softmax en los otros 11 datasets.
- Entrada de imagen RGB de 224 x 224 (las imagenes en escala de grises se replican a 3 canales).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision-lenguaje: es un clasificador puro de imagenes.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Investigacion reproducible en clasificacion medica: el conjunto de 96 modelos permite comparar el efecto de cada prior (espiral, DCT, sesgo gaussiano) sobre 12 tareas con un protocolo identico de entrenamiento y preprocesado, ideal para estudios de ablacion.
- Clasificacion de retinografias (RetinaMNIST) en pipelines de cribado de investigacion: el modelo de 3,38 M de parametros puede ejecutarse en CPU o GPU de gama baja para clasificar imagenes de fondo de ojo en 5 grados de severidad, aunque solo con fines de investigacion.
- Deteccion multi-etiqueta en radiografias de torax (ChestMNIST): con 14 salidas sigmoides y `pos_weight` por etiqueta, sirve como linea base para comparar arquitecturas en tareas de hallazgos multiples.
- Clasificacion de imagenes dermatoscopicas (DermaMNIST): util como punto de partida para experimentos de aumento de datos o cambios de patch embedding en clasificacion de lesiones cutaneas.
- Prototipado rapido en entornos con recursos limitados: al tener 3,38 M de parametros y pesos en safetensors, se puede cargar en una GPU consumer o incluso en CPU para validar ideas de arquitectura antes de escalar.
- Analisis de sensibilidad a priors inductivos: el diseno 2 x 2 x 2 permite estudiar que tareas medicas se benefician del orden espiral o del sesgo foveal, informando decisiones de diseno para modelos mayores.
- Docencia y formacion en vision por computador medica: los 96 checkpoints con metadatos JSON (configuracion, hiperparametros, metricas de validacion) son un material didactico completo para ensenar ViT y evaluacion en MedMNIST.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que cada fichero safetensors almacena en sus metadatos (`metrics`) el mejor macro-F1, accuracy y loss de validacion, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en fp32 (3,38 M de parametros, aproximadamente 13,5 MB de pesos) mas el coste de activaciones para una imagen de 224 x 224 con 256 tokens; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3050, RTX 4090, A100, H100, etc. Tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en GPUs integradas.
- Opciones de despliegue: carga directa con PyTorch y safetensors (requiere la clase `ViT` del repositorio de codigo); exportacion a ONNX o TorchScript para servir con ONNX Runtime o Triton; no hay soporte nativo en vLLM, llama.cpp ni Ollama porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoveatedSpectral-ViT (este) | 3,38 M | Imagen 224 x 224 | Clasificacion MedMNIST (12 datasets) | MIT | Hugging Face, 96 checkpoints |
| ViT-Base (referencia) | 86 M | Imagen 224 x 224 | Clasificacion general | MIT / Apache-2.0 segun implementacion | Amplia |
| ResNet-18 (referencia MedMNIST) | 11,7 M | Imagen 28 x 28 o 224 x 224 | Clasificacion MedMNIST | MIT | Amplia |
| Autoencoder MedMNIST (referencia) | Variable | Imagen 28 x 28 | Clasificacion MedMNIST | MIT | Codigo publico |

La comparativa se limita a referencias genericas de la literatura de MedMNIST, ya que no se proporcionan resultados numericos para establecer comparaciones de rendimiento. El modelo destaca por su tamano reducido (3,38 M frente a 86 M de ViT-Base) y por el diseno de ablacion sistematica, no por superar a arquitecturas mayores.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente que estos modelos no son dispositivos medicos y sus salidas no son diagnosticos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los datasets MedMNIST tienen desequilibrios de clase conocidos (ChestMNIST especialmente), mitigados solo parcialmente con `pos_weight`.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en clasificacion medica, con consecuencias potencialmente graves si se usa fuera de investigacion.
- Limitaciones de contexto o idioma: entrada fija de 224 x 224 pixeles; no procesa texto ni otros idiomas. Las imagenes en escala de grises se replican a 3 canales, lo que anade redundancia.
- Restricciones de licencia: MIT permite uso comercial, pero la propia model card restringe el uso a investigacion y prohibe presentar las salidas como diagnosticos.
- Caveats para produccion: los ficheros `.pth` requieren `torch.load(..., weights_only=False)` y su `cfg` no incluye `dim`, `depth`, `heads` ni `mlp_dim`, por lo que se recomienda usar safetensors; el campo `epoch` es -1 porque los pesos son una media de los 5 mejores estados; la carga requiere clonar el repositorio de codigo para obtener la clase `ViT`.
- El repositorio tiene 2,6 GB y 96 checkpoints, lo que puede dificultar la gestion si solo se necesita una configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lalodeavilaarm/spiral-vit-medmnist-ablation
- Codigo: https://github.com/Tamez-Research-Group/FoveatedSpectral-ViT
- MedMNIST v2: https://medmnist.com/
- DOI: https://doi.org/10.57967/hf/11415
- Paper: manuscrito enviado a IEEE Access (cita pendiente de publicacion; no disponible enlace)
