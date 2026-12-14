# Asaad0090/wd-eva02-large-tagger-v3

## Resumen

wd-eva02-large-tagger-v3 es un modelo de etiquetado automatico de imagenes (image tagging) publicado en Hugging Face por el usuario Asaad0090. Se trata de un espejo (mirror) de ficheros de modelo que el autor conservaba en un disco local, bajo la ruta `WDTAgger/modles/wd-eva02-large-tagger-v3`, presumiblemente una variante de los taggers de la familia WD (Waifu Diffusion) construidos sobre el backbone EVA-02 Large. El modelo cuenta con 315.187.757 parametros en pesos completos segun los metadatos del Hub y un repositorio de 1,3 GB en formato safetensors.

La relevancia del modelo es limitada y condicionada: la model card es minima, el autor declara explicitamente que desconoce el creador original y la licencia, y no se aportan datos de entrenamiento, idiomas ni benchmarks. El pipeline no esta declarado en el Hub, aunque por nomenclatura y tamano de pesos corresponde a un clasificador multi-etiqueta de imagenes basado en un transformer de vision, no a un modelo generativo de lenguaje.

Por tanto, esta ficha debe leerse como una evaluacion preliminar de un artefacto de disponibilidad dudosa: util para quien ya conozca los taggers WD/EVA-02, pero con advertencias serias sobre procedencia, licencia y ausencia de documentacion tecnica verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nomenclatura, backbone EVA-02 Large con cabeza de clasificacion multi-etiqueta) |
| Parametros totales | 315.187.757 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (las etiquetas de salida suelen ser en ingles en la familia WD) |
| Licencia | other (terminos no especificados; el autor desconoce la licencia original) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,3 GB |
| Pipeline declarado en el Hub | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura en la model card. Por el nombre del modelo y el recuento de parametros (315 millones), el artefacto es compatible con un transformer de vision EVA-02 Large (ViT con atencion bidireccional y preentrenamiento por destilacion desde CLIP) al que se anadiria una cabeza de clasificacion multi-etiqueta para vocabulario de tags tipo Danbooru. Esta inferencia es una hipotesis basada en la nomenclatura, no un dato confirmado por el autor.

Tampoco hay datos sobre el dataset de entrenamiento, el numero de imagenes, el vocabulario de etiquetas, el regimen de ajuste (fine-tuning supervisado, perdida de entropia cruzada binaria por etiqueta, etc.) ni sobre posibles etapas de RLHF o DPO, que en un tagger de vision no serian aplicables. La model card se limita a indicar que es un espejo de ficheros locales y que se desconoce el creador original y la licencia.

## Capacidades

- Etiquetado automatico de imagenes: se espera que produzca un conjunto de etiquetas (tags) con puntuaciones de probabilidad por imagen, tipico de los taggers de la familia WD.
- Clasificacion multi-etiqueta: una misma imagen puede recibir varias etiquetas simultaneas, a diferencia de un clasificador de clase unica.
- Uso como preprocesado para pipelines de difusion: generacion de prompts o metadatos a partir de imagenes existentes.
- Generacion de texto: no disponible; el modelo no es un LLM.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el vocabulario de etiquetas no esta documentado.
- Capacidades especiales (vision, audio, thinking mode): vision como entrada, sin documentacion adicional.

## Casos de uso

- Etiquetado de datasets de imagenes para entrenamiento de modelos de difusion: el modelo permitiria anotar automaticamente carpetas de imagenes con tags y construir pares imagen-texto para fine-tuning de Stable Diffusion u otros modelos generativos.
- Curacion y busqueda en bibliotecas de imagenes: aplicar el tagger a un repositorio local para habilitar busqueda por etiqueta semantica sin depender de metadatos manuales.
- Moderacion y filtrado de contenido: las etiquetas de contenido sensible (si el vocabulario las incluye) podrian usarse como señal auxiliar en pipelines de revision, siempre con supervision humana.
- Enriquecimiento de metadatos en plataformas de ilustracion: generacion automatica de tags para catalogos de arte digital, reduciendo el trabajo manual de anotacion.
- Preprocesado en pipelines de vision por computador: uso de las representaciones o etiquetas como caracteristicas auxiliares en tareas downstream (clasificacion, recomendacion).
- Experimentacion e investigacion: comparacion de taggers sobre backbone EVA-02 frente a alternativas CLIP o SigLIP en tareas de recuperacion de imagenes.
- Prototipado rapido de herramientas de anotacion asistida: integracion en interfaces donde el usuario acepta o corrige las etiquetas sugeridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp32 (315 M de parametros, ~1,26 GB) cabria en GPUs consumer de 4 GB o mas; en fp16 (~630 MB) bastaria con 2-3 GB; en int8 (~315 MB) cabria incluso en CPU con memoria suficiente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes en produccion, A100 o H100 aportarian mayor throughput pero no son necesarias.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: al ser un modelo de vision en safetensors, lo habitual seria cargarlo con PyTorch o con la libreria `transformers` si la arquitectura es compatible; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI (estas herramientas estan orientadas a LLM y no aplican a un tagger de vision).
- Latencia y throughput estimados: no disponibles; dependerian del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wd-eva02-large-tagger-v3 | 315 M | Etiquetado de imagenes multi-etiqueta | no aplica | other (no especificada) | Hugging Face, espejo no oficial |
| wd-v1-4-moat-tagger-v2 (familia WD) | ~100-300 M (segun variante) | Etiquetado de imagenes | no aplica | normalmente CreativeML / OpenRAIL o similar segun variante | Hugging Face, repositorios oficiales de la comunidad WD |
| CLIP ViT-L/14 | ~428 M | Vision-lenguaje, zero-shot | 77 tokens de texto | MIT (variantes OpenAI) | Hugging Face, ampliamente documentado |
| SigLIP | ~400 M (variantes base/large) | Vision-lenguaje, zero-shot | 64 tokens de texto | Apache 2.0 en variantes Google | Hugging Face |

La comparacion con los taggers oficiales de la familia WD es la mas directa por nomenclatura, pero no se dispone de datos de rendimiento del modelo evaluado que permitan establecer diferencias cuantitativas. CLIP y SigLIP son alternativas genericas de vision-lenguaje, no taggers especializados, por lo que la comparacion es solo orientativa.

## Limitaciones y advertencias

- Procedencia no verificada: el autor declara que desconoce el creador original y la licencia; el repositorio es un espejo de ficheros locales sin trazabilidad.
- Licencia "other" sin terminos publicados: no se puede garantizar el uso comercial ni la redistribucion; es imprescindible localizar la pagina original del modelo antes de cualquier uso en produccion.
- Ausencia total de documentacion tecnica: sin dataset, sin vocabulario de etiquetas, sin metricas y sin pipeline declarado.
- Riesgo de sesgos: al desconocerse el corpus de entrenamiento, no se pueden evaluar sesgos de representacion ni etiquetas ofensivas en el vocabulario.
- Riesgo de alucinacion de etiquetas: los taggers multi-etiqueta pueden asignar tags con alta confianza a elementos ausentes; conviene calibrar umbrales por etiqueta.
- Limitaciones de idioma: el vocabulario de etiquetas probablemente sea en ingles (herencia de Danbooru), lo que afecta a busquedas en castellano si no se traduce.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Cero descargas y cero likes en el momento de la consulta: no hay senales de validacion por parte de la comunidad.
- Fecha de creacion en los metadatos (2026-12-13) posterior a la fecha de redaccion habitual de fichas; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Asaad0090/wd-eva02-large-tagger-v3
- Ruta local declarada por el autor: `WDTAgger/modles/wd-eva02-large-tagger-v3` (no es un enlace accesible)
- Paper de EVA-02 (referencia del backbone, no citado en la model card): https://arxiv.org/abs/2303.11331
- Repositorio oficial de EVA: https://github.com/baaivision/EVA
- Familia de taggers WD en Hugging Face (referencia de la comunidad, no enlazada por el autor): https://huggingface.co/SmilingWolf
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales asociados a este modelo concreto.
