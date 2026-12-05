# longkuku/CrisisViT

## Resumen

CrisisViT es una familia de codificadores de visión (vision encoders) basados en Vision Transformer, preentrenados sobre el conjunto de datos Incidents1M para la clasificación de imágenes de crisis. Lo desarrollan Zijun Long, Richard McCreadie y Muhammad Imran, y se presentó en el paper *CrisisViT: A Robust Vision Transformer for Crisis Image Classification* (ISCRAM 2023). El modelo no es un generador de texto ni un modelo multimodal conversacional: es un backbone de visión pensado para ser afinado (fine-tuning) sobre tareas de clasificación de imágenes de desastres.

El repositorio de Hugging Face publicado por el usuario `longkuku` contiene cuatro checkpoints de preentrenamiento, cada uno correspondiente a una señal de preentrenamiento distinta sobre Incidents1M: etiquetas de incidente y lugar conjuntamente, solo etiquetas de incidente, solo etiquetas de lugar, y preentrenamiento no supervisado. El objetivo es ofrecer inicializaciones robustas que el investigador afine después sobre la tarea concreta de clasificación de crisis que le interese (tipo de desastre, informatividad, categoría humanitaria o severidad de daños).

La relevancia actual del modelo reside en su especialización de dominio: en lugar de partir de un ViT genérico preentrenado en ImageNet, CrisisViT parte de un preentrenamiento sobre imágenes reales de crisis, lo que según el paper mejora la robustez en tareas de respuesta a desastres. El tamaño del repositorio es de 1,5 GB y los pesos se distribuyen en formato PyTorch (`.pth`), no en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y anotaciones en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pth` (diccionario `model` con nombres y precisión originales) |

## Arquitectura y entrenamiento

CrisisViT se basa en un Vision Transformer estándar. El preentrenamiento se realiza sobre Incidents1M, un conjunto de imágenes de crisis con anotaciones de incidente y de lugar. El repositorio ofrece cuatro variantes de inicialización según la señal de preentrenamiento empleada: (1) etiquetas de incidente y lugar de forma conjunta (`incident1M_both_task.pth`), (2) solo etiquetas de incidente (`incident1M_incident_task.pth`), (3) solo etiquetas de lugar (`incident1M_places_task.pth`) y (4) preentrenamiento no supervisado (`incident1M_unspervise_pretrain.pth`). Cada fichero conserva los nombres de parámetros y la precisión originales, y el autor indica que cada tensor se comparó byte a byte con el checkpoint original de los autores, con un manifiesto de sumas SHA-256 disponible.

El paper evalúa el modelo en cuatro tareas de clasificación de crisis: tipo de desastre, informatividad, categoría humanitaria y severidad de daños. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplicable en un modelo de clasificación de visión). La innovación principal es el preentrenamiento específico de dominio sobre imágenes de crisis frente a inicializaciones genéricas.

## Capacidades

- Extracción de características visuales mediante un backbone ViT preentrenado en imágenes de crisis.
- Clasificación de tipo de desastre (por ejemplo, inundación, terremoto, incendio).
- Clasificación de informatividad de la imagen (útil o no para respuesta a crisis).
- Clasificación de categoría humanitaria.
- Clasificación de severidad de daños.
- Punto de partida para fine-tuning en tareas de clasificación de crisis con datos etiquetados propios.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No tiene capacidades multilingües más allá del inglés en las anotaciones.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de tipo de desastre en plataformas de monitorización: se afina el checkpoint sobre un conjunto etiquetado de imágenes de redes sociales para etiquetar automáticamente imágenes entrantes por tipo de evento y priorizar la revisión humana.
- Filtrado de informatividad en flujos de datos de crisis: se usa el backbone para descartar imágenes no informativas antes de pasarlas a equipos de análisis, reduciendo el volumen de revisión manual.
- Etiquetado de categoría humanitaria para coordinación de ayuda: se afina el modelo para asignar imágenes a categorías como infraestructura dañada, personas afectadas o recursos, alimentando paneles de coordinación.
- Evaluación de severidad de daños en informes post-desastre: se entrena sobre imágenes con anotaciones de severidad para estimar el grado de daño en edificios e infraestructuras.
- Investigación en visión para respuesta a desastres: se emplea como baseline preentrenado en Incidents1M para comparar con inicializaciones genéricas (ImageNet) en experimentos académicos.
- Búsqueda y recuperación de imágenes relevantes: las representaciones del encoder pueden indexarse para recuperar imágenes similares a una consulta en un archivo histórico de crisis.
- Prototipado rápido de clasificadores de crisis: al partir de un checkpoint ya especializado, se reduce el número de épocas y datos etiquetados necesarios para obtener un clasificador aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 1,5 GB, por lo que un ViT de tamaño base o similar cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del checkpoint, una GPU consumer tipo RTX 3060/4090 sería suficiente para inferencia y fine-tuning ligero.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, aunque no se confirma el número exacto de parámetros.
- Opciones de despliegue: PyTorch nativo; el repo indica cargar los `.pth` con `torch.load` y pasarlos a `finetune.py --checkpoint`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Preentrenamiento | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrisisViT | ViT para clasificación de crisis | Incidents1M | no aplica | no disponible | Hugging Face + GitHub |
| ViT-B/16 (ImageNet) | ViT genérico | ImageNet | no aplica | según checkpoint | Amplia |
| ResNet-50 (ImageNet) | CNN genérica | ImageNet | no aplica | según checkpoint | Amplia |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre Incidents1M, puede heredar sesgos de cobertura geográfica y de plataformas de origen de las imágenes.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: las anotaciones están en inglés; no es un modelo multilingüe.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; conviene verificar con los autores antes de producción.
- Caveat para producción: es un backbone de clasificación, no un modelo listo para usar sin fine-tuning; requiere datos etiquetados de la tarea concreta.
- El repositorio es una réplica de los checkpoints originales; la fuente oficial es el repositorio GitHub de los autores.

## Enlaces

- Hugging Face: https://huggingface.co/longkuku/CrisisViT
- Paper (arXiv): https://arxiv.org/abs/2401.02838
- Implementación oficial en PyTorch: https://github.com/longkukuhi/CrisisViT
- Registro de proceedings (DOI): https://doi.org/10.59297/SDSM9194
