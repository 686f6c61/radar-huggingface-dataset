# gatheluck/raev2-k7-imagenet1k-lora

## Resumen

RAEv2 K7 LoRA para clasificación en ImageNet-1K es un conjunto de adaptadores LoRA publicados por el equipo Vision Model Baselines (cuenta gatheluck) como material de reproducibilidad del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo generativo ni un LLM: son tres checkpoints independientes (semillas 0, 1 y 2) que adaptan el encoder de visión DINOv3 ViT-L/16 LVD-1689M de Meta, congelado, para la tarea concreta de clasificación de imágenes en 1.000 clases.

Cada checkpoint contiene 96 tensores LoRA sin fusionar (matrices A y B para las proyecciones QKV conjuntas y de salida en los 24 bloques del transformer) más dos tensores de clasificador (peso y sesgo). Almacenados en BF16, con rango y alpha de 16, y entrenados hasta la época 100. La representación utilizada es la K7, que combina las salidas de las capas 11, 13, 15, 17, 19, 21 y 23 (indexación desde cero) con la normalización final no afín adoptada en el trabajo.

Su relevancia es metodológica: sirve como referencia reproducible de un baseline de clasificación sobre DINOv3, con precisión Top-1 declarada de 87,354 %, 87,338 % y 87,330 % para las semillas 0, 1 y 2 respectivamente. El repositorio no incluye los pesos base de DINOv3, que deben obtenerse por separado siguiendo el procedimiento oficial de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 16) sobre DINOv3 ViT-L/16 LVD-1689M congelado; cabezal de clasificación lineal |
| Parametros totales | no disponible (solo se distribuyen adaptadores y cabezal; los pesos base van aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 tras redimensionado y recorte) |
| Tipos de cuantizacion | no disponible; pesos almacenados en BF16 |
| Idiomas soportados | no disponible (tarea de clasificación visual, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license: other, license_name: dinov3-license) |
| Formato de pesos | safetensors (un fichero por semilla en weights/seed-{0,1,2}.safetensors) |

## Arquitectura y entrenamiento

El modelo base es el ViT-L/16 de DINOv3 preentrenado con LVD-1689M, un transformer de visión con parches de 16 × 16 que se mantiene completamente congelado. Sobre él se añaden adaptadores LoRA de rango 16 en dos proyecciones por bloque (QKV conjunta y salida) en los 24 bloques, lo que da 96 tensores entrenables, más un cabezal de clasificación que produce 1.000 logits a partir de características K7 con normalización L2 y promedio espacial.

La representación K7 toma las activaciones de siete capas concretas (11, 13, 15, 17, 19, 21 y 23, indexadas desde cero) y aplica la normalización final no afín adoptada en el trabajo. El preprocesado es fijo: redimensionar el lado corto a 256 con interpolación bicúbica y recorte central a 224 × 224. Cada semilla se entrenó de forma independiente hasta la época 100 y el fichero distribuido es el checkpoint final. No se detalla en la información disponible el volumen de datos, la composición del dataset de entrenamiento ni si hubo técnicas de regularización adicionales más allá de las tres semillas.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K, con salida de logits por clase.
- Extracción de características visuales K7 a partir del encoder DINOv3 congelado, útil como representación intermedia para otras tareas.
- Aprendizaje de bajo rango eficiente: los adaptadores ocupan muy poco espacio y se pueden aplicar sobre el encoder base sin reentrenarlo.
- Reproducibilidad con múltiples semillas: tres checkpoints independientes con precisión prácticamente idéntica, útil para estimar varianza de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión generativa ni audio.
- No tiene capacidades multilingües: no procesa lenguaje natural.
- No dispone de modo thinking ni de ninguna capacidad especial de razonamiento.

## Casos de uso

- Baseline de referencia en investigación: usar las tres semillas como cota inferior reproducible al evaluar nuevas técnicas de adaptación sobre DINOv3 en ImageNet-1K, comparando Top-1 con los valores 87,354 / 87,338 / 87,330 %.
- Evaluación de métodos PEFT: servir de punto de partida para comparar variantes de LoRA (distinto rango, alpha o capas objetivo) manteniendo el mismo encoder congelado y el mismo preprocesado.
- Clasificación de imágenes en producción con recursos limitados: al requerir solo los adaptadores y el cabezal, se puede desplegar sobre una instancia que ya tenga cargado DINOv3 ViT-L/16 para etiquetar imágenes en 1.000 categorías.
- Etiquetado automático y curación de datasets: usar los logits para preetiquetar imágenes y priorizar la revisión humana en las clases de menor confianza.
- Estudio de estabilidad de entrenamiento: comparar las predicciones de las tres semillas sobre el mismo conjunto para medir la sensibilidad del clasificador a la inicialización.
- Componente en pipelines de visión por lotes: integrar el encoder más el adaptador en un servicio de inferencia por lotes (por ejemplo, con TorchScript o exportación a ONNX si se valida) para tareas de filtrado y enrutado de imágenes.
- Reproducción de resultados académicos: verificar los logits declarados por el autor sobre imágenes de validación, ya que la model card indica que la comprobación de empaquetado reprodujo exactamente los 1.000 logits en tres imágenes.

## Benchmarks y rendimiento

| Modelo | Semilla | Top-1 (%) en ImageNet-1K |
|---|---:|---:|
| RAEv2 K7 LoRA (DINOv3 ViT-L/16) | 0 | 87,354 |
| RAEv2 K7 LoRA (DINOv3 ViT-L/16) | 1 | 87,338 |
| RAEv2 K7 LoRA (DINOv3 ViT-L/16) | 2 | 87,330 |

Los valores proceden de la evaluación original del artículo. La model card aclara que la comprobación de empaquetado en safetensors preservó byte a byte todos los parámetros entrenables y reprodujo los 1.000 logits en tres imágenes de validación, pero no recalculó la métrica sobre el conjunto completo. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que además no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del encoder base DINOv3 ViT-L/16, que debe cargarse aparte. Los adaptadores y el cabezal son de tamaño reducido (el repositorio ocupa 0,0 GB según Hugging Face).
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del ViT-L/16 base, se requiere una GPU con memoria suficiente para cargar el encoder completo en BF16 o FP16.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; depende de la variante y precisión con la que se cargue el encoder base.
- Opciones de despliegue: carga manual con `safetensors.torch.load_file`, construcción del modelo compatible con DINOv3 ViT-L/16, conexión de LoRA de rango 16 en las dos proyecciones de atención por bloque e inicialización del cabezal; después se copian los valores guardados. El encoder congelado se suministra por separado. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Top-1 ImageNet-1K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RAEv2 K7 LoRA (este) | LoRA sobre DINOv3 ViT-L/16 | adaptadores rango 16 + cabezal | 224 × 224 | 87,354 % (semilla 0) | DINOv3 License | Hugging Face, pesos base por separado |
| DINOv3 ViT-L/16 LVD-1689M (base) | ViT congelado | no disponible en la información | 224 × 224 | no disponible en la información | DINOv3 License | Acceso oficial de Meta |
| Otras variantes RAEv2 del mismo equipo | LoRA sobre DINOv3 | no disponible | 224 × 224 | no disponible | DINOv3 License | Repositorio del proyecto |

No se dispone de datos comparativos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no ejecuta código y no soporta agentes ni tool calling.
- Tarea única: solo clasifica en las 1.000 clases de ImageNet-1K; fuera de ese vocabulario no ofrece etiquetas válidas.
- Dependencia externa: los pesos de DINOv3 ViT-L/16 no se incluyen y deben obtenerse siguiendo las instrucciones oficiales de Meta, con las condiciones que ello implique.
- Licencia restrictiva: se distribuye bajo DINOv3 License, con condiciones de redistribución y uso que deben revisarse antes de cualquier uso comercial.
- Riesgo de sesgo heredado: al apoyarse en un encoder preentrenado con LVD-1689M, puede arrastrar sesgos de representación del corpus original; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de clasificaciones erróneas con alta confianza en clases visualmente ambiguas o fuera de distribución.
- Preprocesado fijo: desviarse del redimensionado bicúbico a 256 y del recorte central a 224 × 224 puede degradar la precisión de forma no cuantificada.
- La comprobación de empaquetado solo verificó tres imágenes; la métrica completa no se recalculó tras el empaquetado.
- Sin datos de latencia, throughput ni requisitos de memoria publicados, lo que dificulta planificar un despliegue en producción.
- El repositorio no incluye imágenes, anotaciones, pesos base, código upstream de RAEv2, decodificador, estadísticas latentes ni pesos DiT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-imagenet1k-lora
- Recursos del proyecto y artículo: https://gatheluck.github.io/VisionModelBaselines/
- Código del proyecto: https://github.com/gatheluck/VisionModelBaselines
- Instrucciones de acceso a DINOv3 de Meta: https://github.com/facebookresearch/dinov3#pretrained-models
- Artículo RAEv2 (Improved Baselines with Representation Autoencoders): https://raev2.github.io/
- ImageNet: https://www.image-net.org/
- ILSVRC 2012: https://www.image-net.org/challenges/LSVRC/2012/2012-downloads.php
