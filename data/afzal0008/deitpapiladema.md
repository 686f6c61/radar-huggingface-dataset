# AFZAL0008/DeiTPapiladema

## Resumen

DeiTPapiladema es un modelo de clasificacion de imagenes obtenido por ajuste fino (fine-tuning) de facebook/deit-base-distilled-patch16-224, un Vision Transformer con destilacion de tipo DeiT-base y parches de 16x16 píxeles sobre entradas de 224x224. Lo publica el usuario AFZAL0008 en Hugging Face con licencia Apache 2.0 y un total de 85.802.499 parametros en pesos.

El modelo se ha entrenado sobre un dataset de tipo imagefolder concreto cuyo contenido no se detalla en la model card, lo que apunta a una tarea de clasificacion cerrada (probablemente un conjunto reducido de clases definido por el autor). La model card indica una perdida de evaluacion de 0,1318 tras 6 epocas con un learning rate de 5e-5 y AdamW fused, sin publicar metricas de exactitud ni resultados de benchmarks.

Su relevancia es limitada pero practica: sirve como ejemplo reproducible de un pipeline de fine-tuning de Vision Transformer con `Trainer` de Transformers 5.24.1 y como clasificador ligero (0,3 GB de repositorio) desplegable en entornos con GPU modesta. No obstante, al tratarse de un modelo recien creado, sin descargas ni likes y con documentacion incompleta, debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-base destilado, patch 16x16, resolucion 224x224) |
| Parametros totales | 85.802.499 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, no textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a DeiT-base destilado, un transformer de vision con 12 capas, atencion multi-cabeza y tokenizacion en parches de 16x16 sobre imagenes de 224x224, preentrenado originalmente por Facebook AI (facebook/deit-base-distilled-patch16-224) usando destilacion de un teacher CNN. El modelo herede esa base congelada o parcialmente fine-tuneada y anade una nueva cabeza de clasificacion adaptada al numero de clases del dataset imagefolder empleado.

El entrenamiento se realizo con el `Trainer` de Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. Hiperparametros registrados: learning rate 5e-5, batch de entrenamiento y evaluacion de 16, semilla 42, optimizador AdamW fused (betas 0.9 y 0.999, epsilon 1e-8), scheduler lineal y 6 epocas (252 pasos totales). La perdida de entrenamiento bajo de 0,4472 en la epoca 1 a 0,0638 en la epoca 6, mientras que la perdida de validacion oscilo entre 0,1882 y 0,1096, con un minimo de 0,1096 en la epoca 3 y un valor final de 0,1318. No se documenta el uso de RLHF, DPO ni tecnicas de regularizacion adicionales.

## Capacidades

- Clasificacion de imagenes en las clases definidas por el dataset imagefolder de entrenamiento.
- Inferencia directa con el pipeline `image-classification` de Transformers.
- Extraccion de caracteristicas visuales mediante las representaciones internas del ViT base.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de clasificacion.
- No dispone de modo de pensamiento ni etiquetas think, ni de capacidades de audio o video mas alla de imagenes 224x224.

## Casos de uso

- Clasificacion automatica de imagenes en un conjunto reducido de categorias (por ejemplo, productos, defectos o tipos de documento): el modelo devuelve probabilidades por clase mediante el pipeline de image-classification, adecuado por su tamano compacтo de 85,8 millones de parametros.
- Etiquetado de imagenes en un flujo de anotacion: puede pre-etiquetar lotes de imagenes antes de la revision humana, reduciendo el trabajo manual si las clases coinciden con las del dataset de entrenamiento.
- Clasificacion en el borde (edge): al ocupar 0,3 GB de repositorio en fp32, es viable su despliegue en dispositivos con memoria limitada tras cuantizacion a fp16 o int8 con `torch.quantization` o `optimum`.
- Deteccion de defectos en inspeccion visual: si el dataset imagefolder corresponda a imagenes de linea de produccion, el modelo puede actuar como clasificador binario o multiclase de piezas correctas o defectuosas.
- Modulo de filtrado en pipelines de vision: como paso previo para descartar imagenes irrelevantes antes de modelos mas pesados, aprovechando la baja latencia del ViT-base.
- Investigacion y docencia: sirve como ejemplo reproducible de fine-tuning de un DeiT con `Trainer`, documentado con hiperparametros y curvas de perdida, para ensenar el flujo completo de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion declarado por el autor es la perdida de evaluacion de 0,1318 en la epoca 6, sin metricas como exactitud, F1, precision o recall, y sin comparacion con modelos de referencia.

| Metrica | Valor |
|---|---|
| Perdida de evaluacion (epoca 6) | 0,1318 |
| Mejor perdida de evaluacion (epoca 3) | 0,1096 |
| Exactitud / F1 / precision / recall | no disponible |

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,35 GB solo de pesos, mas activaciones; en torno a 1 GB en total con batch 1.
- VRAM en fp16 o bf16: aproximadamente 0,2 GB de pesos; en torno a 0,5-0,8 GB con batch pequeno.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; por ejemplo RTX 3050, RTX 4060, RTX 4090, A100 o H100 (las dos ultimas sobradas para esta carga).
- Cabe en GPU de consumo sin problema; incluso es viable en CPU para inferencia puntual, con mayor latencia.
- Opciones de despliegue: `transformers` (pipeline image-classification), Hugging Face Inference Endpoints (marcado como endpoints_compatible), `torchscript` o exportacion a ONNX via `optimum`; no se documentan pesos GGUF ni soporte en Ollama o llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada; para referencia, un ViT-base en GPU moderna suele procesar decenas a cientos de imagenes por segundo a batch pequeno, pero no se han medido valores concretos para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeiTPapiladema (AFZAL0008) | 85,8 M | imagen 224x224 | perdida eval 0,1318 (sin exactitud) | apache-2.0 | Hugging Face, 0 descargas |
| facebook/deit-base-distilled-patch16-224 | ~86 M | imagen 224x224 | resultados publicados en ImageNet-1k por Facebook | apache-2.0 | muy extendido |
| facebook/deit-small-distilled-patch16-224 | ~22 M | imagen 224x224 | menor coste computacional, ligeramente inferior en ImageNet | apache-2.0 | muy extendido |
| google/vit-base-patch16-224 | ~86 M | imagen 224x224 | referencia clasica en ImageNet-1k | apache-2.0 | muy extendido |

La comparativa se limita a arquitecturas y disponibilidad: no existen datos de benchmarks del modelo en su model card, por lo que cualquier comparacion numerica de rendimiento resultaria especulativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; hereda los sesgos del preentrenamiento de facebook/deit-base-distilled-patch16-224 y del dataset imagefolder empleado, cuya composicion no se documenta.
- Riesgo de alucinacion: en clasificacion, el equivalente son falsos positivos o etiquetas erroneas con confianza alta; sin metricas de calibracion ni exactitud publicadas, no puede acotarse.
- Limitaciones de contexto o idioma: entrada restringida a imagenes 224x224; no soporta texto, por lo que la nocion de idioma no aplica.
- Restricciones de licencia: Apache 2.0, permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; aun asi, conviene revisar la licencia del dataset imagefolder, que no se explicita.
- La model card esta generada automaticamente por `Trainer` y contiene secciones "More information needed" sin completar, lo que impide conocer la tarea exacta, las clases y el origen de los datos.
- No se han publicado descargas ni likes (0 y 0), por lo que no hay validacion comunitaria del modelo.
- El modelo base es una destilacion de DeiT con parches 16x16; en imagenes de alta resolucion o con detalles pequenos el rendimiento puede degradarse.
- Antes de produccion se recomienda evaluar con un conjunto de test independiente, calcular exactitud y matriz de confusion, y comprobar si las clases del dataset coinciden con las necesidades reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AFZAL0008/DeiTPapiladema
- Modelo base: https://huggingface.co/facebook/deit-base-distilled-patch16-224
- Paper de DeiT: https://arxiv.org/abs/2012.12877
- Repositorio oficial de DeiT: https://github.com/facebookresearch/deit
- Documentacion de Transformers para image-classification: https://huggingface.co/docs/transformers/tasks/image_classification
- No se han encontrado demos, blogs ni papers adicionales asociados a este modelo concreto en la informacion proporcionada.
