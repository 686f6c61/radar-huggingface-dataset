# DeepFaune/deepfaune-vit_large_patch16_dinov3.lvd1689m-bird_head

## Resumen

DeepFaune bird head es un cabezal de clasificación ligero (MLP) que se acopla al modelo base DeepFaune/deepfaune-vit_large_patch16_dinov3.lvd1689m, un Vision Transformer (ViT-Large, patch 16) construido sobre DINOv3 y afinado por la iniciativa DeepFaune del CNRS para la identificación de fauna en imágenes de cámaras de fototrampeo. El modelo base clasifica 40 categorías de fauna (mamíferos y la clase genérica "bird"); este adaptador especializa la predicción cuando el modelo principal determina que el sujeto es un ave.

El adaptador resuelve un problema de granularidad: el clasificador general solo distingue "bird", mientras que este cabezal desdobla esa clase en ocho categorías ornitológicas (anseriform, columbiform, corvid, galliform, passerine, piciform, raptor y otherbird). Se aplica sobre el embedding del token de clase (CLS) extraído por el backbone, con una arquitectura de dos capas lineales (1024→2048→8) con BatchNorm y activación GELU.

Es relevante para proyectos de monitorización de biodiversidad que necesitan clasificación taxonómica de aves a partir de recortes de fototrampeo, con un coste computacional marginal sobre el modelo base ya desplegado. El repositorio no contiene pesos en el momento de la consulta (tamaño 0,0 GB), por lo que la disponibilidad efectiva de los ficheros `.pt` debe verificarse en el espacio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (Linear 1024→2048, BatchNorm1d, GELU, Dropout 0.0, Linear 2048→8) sobre el token CLS de un ViT-Large patch16 DINOv3 |
| Parametros totales | No disponible (el cabezal es un MLP de dos capas; el backbone ViT-L tiene ~300 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 224×224 px, 16×16 patch) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.pt` (PyTorch `state_dict`); el repositorio figura con 0,0 GB |

## Arquitectura y entrenamiento

El adaptador es un perceptrón multicapa de dos capas (1024→2048→8) con normalización por lotes, activación GELU y dropout nulo en inferencia. Se alimenta del embedding del token de clase que produce el backbone ViT-Large patch16 DINOv3 del modelo base, configurado con `global_pool="token"` (uso del token CLS en lugar del pooling por defecto de timm). El backbone se ha afinado a resolución 224×224 en lugar de los 256×256 nativos de DINOv3, para acelerar la inferencia sin pérdida de precisión según la model card.

El entrenamiento se realizó sobre recortes de fototrampeo ya etiquetados como ave por el clasificador principal. Los soportes de entrenamiento por clase son: passerine 78 137, galliform 23 803, columbiform 19 549, otherbird 20 418, corvid 16 530, anseriform 7 287, raptor 5 799 y piciform 1 367. No se detalla en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo técnicas de aumento o balanceo más allá de lo implícito en los recuentos.

## Capacidades

- Clasificación fina de aves en ocho categorías: anseriform, columbiform, corvid, galliform, passerine, piciform, raptor y otherbird.
- Clasificación de fauna general (40 clases) mediante el modelo base al que se acopla.
- Procesamiento de recortes de imagen a 224×224 px con normalización ImageNet (media [0.485, 0.456, 0.406], desviación [0.229, 0.224, 0.225]).
- Funciona sobre el embedding CLS, por lo que reutiliza el backbone ya cargado y añade un coste de cómputo mínimo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de audio.
- No incorpora modo "thinking" ni etiquetas think.

## Casos de uso

- Monitorización de biodiversidad en reservas: integrado en un pipeline de fototrampeo, el modelo base detecta y clasifica la fauna y, cuando la predicción es "bird", este cabezal refina a categoría ornitológica para alimentar índices de abundancia relativa por grupo.
- Estudios de fenología de aves: el desglose en passerine, raptor o anseriform permite analizar patrones estacionales de presencia sin revisión manual de cada imagen.
- Filtrado y triaje de grandes archivos de cámaras trampa: los recortes clasificados como ave se enrutan automáticamente a revisores especializados o a un segundo modelo de identificación de especie, reduciendo el volumen de imágenes a inspeccionar.
- Seguimiento de aves en proyectos de ciencia ciudadana: el cabezal puede preetiquetar imágenes subidas por voluntarios, agilizando la validación posterior.
- Detección de cambios en comunidades de aves tras restauración de hábitats: la clasificación por grupos funcionales (p. ej. aumento de passerine frente a raptor) sirve como indicador ecológico.
- Automatización de informes de impacto ambiental: la salida estructurada por clase facilita la generación de tablas de presencia/ausencia por categoría a partir de lotes de imágenes.
- Investigación en visión por computador aplicada a ecología: sirve como ejemplo de adaptador ligero sobre un backbone DINOv3 congelado o afinado, útil para experimentos de transferencia a dominios específicos.

## Benchmarks y rendimiento

Resultados de recall por clase publicados en la model card (test fuera de muestra):

| Clase | Recall | Soporte test | Soporte entrenamiento |
|---|---|---|---|
| anseriform | 91,79 % | 1 254 | 7 287 |
| columbiform | 99,41 % | 6 129 | 19 549 |
| corvid | 97,03 % | 2 219 | 16 530 |
| galliform | 97,65 % | 3 452 | 23 803 |
| passerine | 98,91 % | 6 330 | 78 137 |
| piciform | 86,78 % | 295 | 1 367 |
| raptor | 95,21 % | 773 | 5 799 |
| otherbird | 98,61 % | 3 964 | 20 418 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- El cabezal en sí ocupa unos pocos megabytes (MLP de ~1024×2048 parámetros), pero requiere cargar el backbone ViT-Large (~300 M parámetros) para extraer el embedding CLS.
- VRAM estimada para el backbone en fp32: en torno a 1,2 GB; en fp16: ~0,6 GB. El cabezal añade un consumo despreciable.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con al menos 2 GB de VRAM libre.
- También puede ejecutarse en CPU, aunque con mayor latencia por imagen.
- Despliegue: PyTorch + timm (el código de inferencia mínimo de la model card usa `timm.create_model("vit_large_patch16_dinov3.lvd1689m", global_pool="token")`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros clasificadores de aves o adaptadores de fototrampeo.

## Limitaciones y advertencias

- El repositorio figura con tamaño 0,0 GB en el momento de la consulta; los pesos `.pt` deben verificarse en el espacio del autor antes de asumir su disponibilidad.
- El cabezal solo es válido cuando el modelo base predice "bird"; un error del clasificador principal propaga el fallo al adaptador.
- La clase "otherbird" agrupa las aves no cubiertas por las siete categorías restantes, lo que limita la granularidad taxonómica.
- El recall es notablemente inferior en piciform (86,78 %) y anseriform (91,79 %), con soportes de test reducidos en piciform (295 muestras), lo que aumenta la incertidumbre de la métrica.
- No se documentan sesgos demográficos, geográficos ni de condiciones de iluminación; el rendimiento puede degradarse en imágenes nocturnas o de baja calidad típicas de fototrampeo.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- No se especifican limitaciones de contexto ni de idioma por tratarse de un modelo de visión.
- No se han publicado análisis de calibración, robustez ante oclusión o comportamiento en dominios distintos al fototrampeo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFaune/deepfaune-vit_large_patch16_dinov3.lvd1689m-bird_head
- Modelo base: https://huggingface.co/DeepFaune/deepfaune-vit_large_patch16_dinov3.lvd1689m
- Iniciativa DeepFaune (CNRS): https://www.deepfaune.cnrs.fr/en/
- Imagen de ejemplo usada en la model card: https://huggingface.co/spaces/DeepFaune/README/resolve/main/bird1.JPG
- Repositorio timm (para cargar el backbone DINOv3): https://github.com/huggingface/pytorch-image-models
