# musharna/orchid-clip-v8

## Resumen

orchid-clip-v8 es un modelo de visión-lenguaje de tipo CLIP especializado en orquídeas, desarrollado por el usuario independiente musharna. Se trata de un ajuste fino (fine-tune) de BioCLIP 2, el modelo fundacional de visión para biología de Imageomics, sobre un corpus de 1,14 millones de imágenes de orquídeas que cubren 5.124 especies. El modelo no está pensado como generador de texto ni como clasificador de propósito general, sino como extractor de características (feature extractor) congelado que produce embeddings de 768 dimensiones L2-normalizados, útiles para tareas de clasificación de grano fino y cola larga donde no existen modelos preentrenados.

La relevancia del modelo radica en su enfoque sobre el problema de la cola larga: muchas especies de orquídeas tienen pocas imágenes disponibles, y los modelos de visión generalistas rinden mal en ellas. orchid-clip-v8 incorpora un muestreo con peso inverso a la raíz cuadrada (inverse-sqrt sampler) y una deduplicación de sinónimos según WCVP para mitigar el desequilibrio de clases. En la evaluación sobre un holdout limpio de 4.000 imágenes y 547 especies, mejora a BioCLIP 2 en top-1 (0,911 frente a 0,873) y, sobre todo, en la media macro por género (0,844 frente a 0,768), que es la métrica relevante para evaluar la cola larga.

Arquitecturalmente es un ViT-L/14 (Vision Transformer Large con parches de 14x14) con torre de texto, en formato open_clip. El modelo se distribuye bajo licencia MIT, con pesos de 1,6 GB, y está etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (Vision Transformer) con torre de texto, formato open_clip |
| Parametros totales | no disponible (pesos de 1,6 GB en precisión completa) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no procesa secuencias de texto largas) |
| Tipos de cuantizacion | no disponible (se distribuye en formato PyTorch nativo; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | `open_clip_pytorch_model.bin` (PyTorch, open_clip); no se ofrece GGUF ni safetensors |
| Dimensión del embedding | 768 (L2-normalizado) |
| Modelo base | imageomics/bioclip-2 |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo parte de BioCLIP 2 (ViT-L/14), un CLIP entrenado por Imageomics sobre datos biológicos. orchid-clip-v8 conserva la arquitectura de doble torre (imagen y texto) y se ajusta como extractor de características congelado para el dominio de las orquídeas. La salida es un vector de 768 dimensiones L2-normalizado, apto para búsqueda por similitud coseno y clasificación zero-shot mediante comparación con embeddings de texto.

El entrenamiento se realizó sobre 1,14 millones de imágenes de orquídeas correspondientes a 5.124 especies, con al menos 3 imágenes por especie tras la deduplicación de sinónimos según WCVP y un filtro de calidad basado en similitud coseno. Se empleó un muestreo con peso inverso a la raíz cuadrada para compensar el desequilibrio de clases, una decisión que el autor señala como probable causa de las mejoras en géneros con pocas imágenes, aunque no se ha ablacionado de forma aislada. No se documentan detalles sobre el número de tokens de texto, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica en un modelo CLIP).

## Capacidades

- Extracción de embeddings de imagen de 768 dimensiones L2-normalizados para tareas de visión por computador.
- Clasificación zero-shot de imágenes mediante comparación coseno con embeddings de texto.
- Clasificación de grano fino (especies de orquídeas) y de cola larga (especies con pocas imágenes).
- Búsqueda por similitud y recuperación de vecinos más cercanos (NN retrieval) sobre colecciones cultivadas.
- Identificación a nivel de género con abstención a nivel de especie (según la demo asociada).
- Etiquetado activo para especies con pocas imágenes.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés en las etiquetas del modelo.
- Capacidades especiales: pensado para tareas botánicas específicas como clasificación de estadio de floración, detección de enfermedades e identificación de estilo de montaje.

## Casos de uso

- Identificación de especies de orquídeas en colecciones cultivadas: el modelo genera embeddings que permiten comparar una foto nueva contra una base de referencia y recuperar las especies más probables, con la ventaja de que su entrenamiento específico mejora la precisión en especies poco representadas.
- Clasificación de estadio de floración: usando el extractor congelado como base, se puede entrenar una cabeza de clasificación ligera sobre los embeddings de 768 dimensiones para distinguir fases fenológicas, una tarea para la que no existen modelos preentrenados.
- Detección de enfermedades en orquídeas: los embeddings sirven como entrada a clasificadores supervisados que detectan patologías foliares o de raíz, aprovechando la representación específica del dominio.
- Identificación de estilo de montaje (cultivo en maceta, corteza, tronco): tarea de clasificación visual que se beneficia de un extractor afinado en el dominio botánico.
- Búsqueda por similitud en catálogos de viveros o herbarios digitales: el modelo permite construir índices vectoriales para recuperación de imágenes similares, útil para catalogación y control de inventario.
- Etiquetado activo para especies con pocas imágenes: al generar embeddings robustos en la cola larga, el modelo facilita la selección de muestras informativas para anotación humana, reduciendo el coste de ampliar el dataset.
- Clasificación zero-shot con nombres de especies: comparando la imagen contra los embeddings de texto de 25.284 nombres de especies (con 7 plantillas de prompt promediadas), se puede asignar especie sin fotos de referencia, según la evaluación de diciembre de 2026.

## Benchmarks y rendimiento

Evaluación sobre holdout limpio (n=4000, 547 especies; split por hash `md5(source_id)` al 2%, no estratificado):

| Modelo | top-1 | top-5 | genus-top-1 |
|---|---|---|---|
| BioCLIP 2 | 0,873 | 0,978 | 0,992 |
| orchid-clip-v8 | 0,911 | 0,986 | 0,991 |

Precisión top-1 por género (orchid-clip-v8 frente a BioCLIP 2):

| Género | n | v8 | BioCLIP 2 | Δ |
|---|---|---|---|---|
| Ophrys | 2754 | 0,933 | 0,905 | +2,8 pp |
| Habenaria | 232 | 0,922 | 0,845 | +7,7 pp |
| Dendrobium | 161 | 0,919 | 0,907 | +1,2 pp |
| Prosthechea | 145 | 0,890 | 0,855 | +3,5 pp |
| Encyclia | 101 | 0,832 | 0,842 | −1,0 pp |
| Pleurothallis | 100 | 0,800 | 0,690 | +11,0 pp |
| Cymbidium | 99 | 0,879 | 0,939 | −6,0 pp |
| Maxillaria | 94 | 0,787 | 0,649 | +13,8 pp |
| Masdevallia | 64 | 0,859 | 0,781 | +7,8 pp |
| Oncidium | 57 | 0,860 | 0,825 | +3,5 pp |
| Bulbophyllum | 41 | 0,732 | 0,585 | +14,6 pp |
| Lepanthes | 40 | 0,800 | 0,525 | +27,5 pp |
| Stelis | 25 | 0,640 | 0,400 | +24,0 pp |
| Laelia | 24 | 0,958 | 1,000 | −4,2 pp |

Media macro de top-1 por especie sobre los 14 géneros (sin ponderar): 0,768 → 0,844, una mejora de +7,6 pp, el doble que el +3,8 pp del top-1 por imagen. La discrepancia se debe a que el holdout no está balanceado por clase: Ophrys representa 2.754 de las 4.000 imágenes y es el género que menos gana (+2,8 pp).

Evaluación sobre fotos posteriores (diciembre de 2026): 1.439 fotos de iNaturalist (697 especies, 191 géneros) subidas entre el 1 y el 7 de diciembre de 2026, posteriores a los datos de entrenamiento de todos los modelos comparados. Los resultados de esta evaluación no están completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB solo para los pesos en precisión completa; con activaciones y preprocesamiento, se recomienda al menos 3-4 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (RTX 3060 en adelante).
- Opciones de despliegue: open_clip_torch (librería oficial del modelo), PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo CLIP).
- Latencia y throughput estimados: no disponibles. El autor indica que la CPU funciona pero es lenta; se recomienda CUDA para uso práctico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orchid-clip-v8 | no disponible (ViT-L/14, 1,6 GB) | no aplica | top-1 0,911 en holdout de orquídeas | MIT | Hugging Face |
| BioCLIP 2 (base) | no disponible (ViT-L/14) | no aplica | top-1 0,873 en holdout de orquídeas | no disponible en la información | Hugging Face |
| orchid-clip-v9cw05 | no disponible (BioCLIP 2.5 ViT-H/14) | no aplica | top-1 0,74 en fotos held-out de la demo (combinado con v8) | no disponible en la información | Hugging Face |

La comparación con otros modelos CLIP de propósito general (p. ej., OpenCLIP ViT-L/14 estándar) no está documentada en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el holdout de evaluación no está estratificado ni balanceado por clase; Ophrys domina el conjunto (2.754 de 4.000 imágenes), lo que infla el top-1 por imagen y hace que la media macro por género sea la métrica más fiable para evaluar la cola larga.
- Regresiones documentadas: tres géneros empeoran respecto a BioCLIP 2 (Cymbidium −6,0 pp, Laelia −4,2 pp, Encyclia −1,0 pp), todos bien representados y ya manejados correctamente por el modelo base.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la clasificación zero-shot puede asignar especies incorrectas con alta confianza si los embeddings de texto no representan bien la especie objetivo.
- Limitaciones de idioma: el modelo está etiquetado únicamente para inglés; los prompts de texto deben formularse en inglés.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución. No se documentan restricciones adicionales.
- Caveats para producción: el modelo es un extractor de características congelado, no un clasificador listo para usar; requiere una cabeza de clasificación o un índice de referencia para tareas concretas. El state dict está envuelto (las claves viven bajo `state["state_dict"]`), lo que requiere el código de carga adecuado. No se ofrecen pesos en GGUF ni safetensors, lo que limita su uso en entornos que no soporten PyTorch. El autor no ha ablacionado de forma aislada el muestreo inverse-sqrt ni la deduplicación WCVP, por lo que la causa exacta de las mejoras no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musharna/orchid-clip-v8
- Modelo base BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Demo en vivo (identificación de género): https://huggingface.co/spaces/musharna/orchid-genus-id
- Modelo complementario orchid-clip-v9cw05: https://huggingface.co/musharna/orchid-clip-v9cw05
- Write-up del proyecto: https://musharna.github.io/projects/OrchidCLIP/
- Código e infraestructura de evaluación: https://github.com/musharna/orchid-clip
