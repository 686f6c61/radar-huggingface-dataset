# gatheluck/raev2-k7-kuzushiji-kanji-probes

## Resumen

El modelo `raev2-k7-kuzushiji-kanji-probes` es un conjunto de sondas de clasificación de imágenes publicadas por el usuario gatheluck en Hugging Face. Se trata de un fine-tuning del modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de DINOv3, orientado a la clasificación de caracteres kuzushiji-kanji (escritura japonesa premoderna). No es un modelo generativo ni un LLM: es un clasificador de imágenes derivado de un backbone de visión.

La relevancia de este artefacto es acotada y muy específica. Por un lado, forma parte de la familia de "vision-model-baselines" que el autor emplea como referencia en experimentos de evaluación de representaciones visuales. Por otro, el dominio kuzushiji-kanji es un caso de estudio habitual en visión por computador aplicada a patrimonio documental: caracteres escritos a mano en documentos japoneses antiguos, con variabilidad tipográfica alta y pocos datos etiquetados.

El repositorio tiene un tamaño declarado de 0.0 GB, cero descargas y cero likes en el momento de la consulta, y está sujeto a acceso restringido (gated) en Hugging Face. La información pública disponible es mínima: no se detallan hiperparámetros de entrenamiento, composición del dataset ni métricas. Todo lo que sigue se limita a lo que puede inferirse de los metadatos y del modelo base, y se marca explícitamente como "no disponible" cuando no hay dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) heredada de DINOv3; cabecera de clasificación ajustada (probes) |
| Parametros totales | no disponible (el backbone DINOv3 ViT-L/16 ronda los 300 M, pero el recuento exacto del checkpoint no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, típicamente 224x224 o resolución múltiplo de 16) |
| Tipos de cuantizacion | no disponible (no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (la tarea es clasificación de caracteres, no procesamiento de lenguaje) |
| Licencia | dinov3 (licencia del modelo base DINOv3; ver condiciones en el repo) |
| Formato de pesos | no disponible (repo de 0.0 GB; presumiblemente safetensors, pero no confirmado) |

## Arquitectura y entrenamiento

El modelo se construye sobre `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer con parches de 16x16 y escala "large" (ViT-L) preentrenado por Meta con el método DINOv3 sobre el dataset LVD-1689M. DINOv3 es un método de aprendizaje autosupervisado que produce representaciones visuales densas y transferibles sin necesidad de etiquetas; el backbone resultante se usa habitualmente como extractor de características congelado o como inicialización para fine-tuning en tareas downstream.

Sobre ese backbone, el autor ha añadido lo que el nombre describe como "probes": cabeceras de clasificación ligeras entrenadas para la tarea kuzushiji-kanji. El sufijo "k7" sugiere una configuración concreta del experimento (posiblemente 7 clases, 7 folds o la variante k=7 de un esquema de evaluación), pero no hay documentación pública que lo confirme. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (irrelevante en clasificación) ni innovaciones técnicas específicas más allá de la herencia de DINOv3.

## Capacidades

- Clasificación de imágenes de caracteres kuzushiji-kanji (escritura japonesa premoderna) en las clases definidas por el experimento del autor.
- Extracción de representaciones visuales densas gracias al backbone DINOv3 ViT-L/16, reutilizable para otras tareas de visión.
- Transferencia a dominios de documentos históricos: el preentrenamiento autosupervisado de DINOv3 facilita el ajuste con pocos datos etiquetados.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica; la tarea es de clasificación visual, no lingüística.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de archivos históricos japoneses: el clasificador se integraría en un pipeline de OCR para documentos kuzushiji, donde el reconocimiento de caracteres manuscritos premodernos es el cuello de botella. El modelo actúa como clasificador de recortes de carácter tras la segmentación.
- Investigación en humanidades digitales: permite etiquetar automáticamente corpus de manuscritos para estudios de frecuencia léxica, paleografía o datación de documentos, reduciendo el trabajo manual de transcripción.
- Baseline en experimentos de representación visual: al ser un fine-tuning de DINOv3 sobre una tarea concreta, sirve como referencia para comparar otras estrategias de adaptación (linear probing, LoRA, fine-tuning completo) en el mismo dominio.
- Evaluación de robustez de backbones: el dominio kuzushiji presenta alta variabilidad de trazo y ruido de escaneo, lo que lo convierte en un banco de pruebas útil para medir la transferibilidad de DINOv3 frente a otros extractores.
- Preservación patrimonial asistida: museos y bibliotecas pueden usar el clasificador para priorizar qué documentos requieren revisión humana, en función de la confianza de las predicciones.
- Docencia y reproducción de experimentos: al estar publicado como "probes" sobre un backbone conocido, permite reproducir y extender el experimento con relativa facilidad si se obtiene acceso al checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un ViT-L/16 en FP16 requiere del orden de 1-2 GB para inferencia por lotes pequeños, pero el recuento exacto del checkpoint no se publica.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en FP16; A100, H100 o RTX 4090 son sobredimensionadas para esta tarea.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060 en adelante), aunque no hay confirmación oficial.
- Opciones de despliegue: no se documentan; al ser un modelo de visión, podría servirse con TorchServe, Triton o un simple script de PyTorch, pero no hay artefactos de despliegue publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raev2-k7-kuzushiji-kanji-probes | no disponible (backbone ViT-L/16) | no aplica | Clasificación kuzushiji-kanji | dinov3 | Gated en HF |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ~300 M (ViT-L/16) | no aplica | Backbone visual autosupervisado | DINOv3 | Público en HF |
| Otros clasificadores kuzushiji | no disponible | no aplica | Clasificación de caracteres | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que limita su uso inmediato en producción.
- Licencia "dinov3": las condiciones de uso comercial dependen de la licencia del modelo base DINOv3, que debe revisarse antes de cualquier despliegue comercial.
- Documentación mínima: no se publican hiperparámetros, dataset, métricas ni instrucciones de uso, lo que dificulta la reproducibilidad y la evaluación de su calidad.
- Dominio muy estrecho: el modelo solo es válido para clasificación de caracteres kuzushiji-kanji en la configuración concreta del experimento; no generaliza a otras tareas visuales sin reentrenamiento.
- Riesgo de sesgo y alucinación: al ser un clasificador, no "alucina" en el sentido generativo, pero puede producir etiquetas erróneas con alta confianza en caracteres ambiguos o mal segmentados; no se documentan análisis de sesgo.
- Sin soporte multilingüe ni de lenguaje: no debe confundirse con un modelo de lenguaje; no procesa texto.
- Tamaño del repo 0.0 GB: sugiere que los pesos podrían no estar subidos o que el repositorio solo contiene metadatos; conviene verificar antes de asumir que el checkpoint es descargable.
- Fecha de creación futura (2026-12-14): metadato anómalo que conviene tratar con cautela al evaluar la vigencia del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-kuzushiji-kanji-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Perfil del autor: https://huggingface.co/gatheluck
