# MarBad/metaclip-2-worldwide-s16-384-eng-4096-coco-train

## Resumen

Este repositorio contiene una variante de `facebook/metaclip-2-worldwide-s16-384` en la que se ha aplicado una reduccion del vocabulario del tokenizador de texto. En concreto, el autor (MarBad) ha conservado unicamente 4.096 tokens considerados relevantes segun su frecuencia en el corpus COCO-train, partiendo del vocabulario original del modelo base de Meta. El resto del modelo, incluidos los pesos del codificador de texto y del codificador de imagen, se mantiene identico al original.

MetaCLIP 2 es un modelo de vision-lenguaje de tipo CLIP desarrollado por Meta, entrenado con un enfoque de curation de datos a escala mundial y disponible en variantes con resolucion de imagen 384 y patch size 16. Esta version concreta no modifica la arquitectura ni el entrenamiento, sino solo el tokenizador, lo que reduce el tamano del embedding de tokens y, potencialmente, el coste de inferencia en el codificador de texto.

La relevancia de esta ficha es limitada: se trata de un experimento de "vocabulary trimming" con cero descargas y cero likes en el momento de la consulta, sin model card detallada, sin licencia declarada y sin resultados de evaluacion. Es util como referencia para quien quiera entender tecnicas de reduccion de vocabulario sobre modelos CLIP, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (transformer dual: codificador de imagen ViT + codificador de texto), base `facebook/metaclip-2-worldwide-s16-384` |
| Parametros totales | 45.003.648 (segun safetensors del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa contexto de texto corto, tipicamente 77 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran variantes GGUF u otras) |
| Idiomas soportados | no disponible (el nombre del repo sugiere "eng", pero no se documenta oficialmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2, un modelo de contrastive language-image pre-training con dos torres: un Vision Transformer con patch size 16 y resolucion de entrada 384x384 para imagenes, y un transformer de texto para las descripciones. El entrenamiento original de MetaCLIP 2 se basa en curation de datos a escala mundial para alinear pares imagen-texto, pero en esta variante no se ha reentrenado nada: el autor solo ha recortado el vocabulario del tokenizador a 4.096 tokens seleccionados por frecuencia en COCO-train.

La innovacion declarada es exclusivamente la reduccion de vocabulario: los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base. No se documentan cambios en atencion, decodificacion especulativa ni otras tecnicas. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en esta variante (el entrenamiento corresponde integramente al modelo base de Meta).

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido (zero-shot image classification, image-text retrieval).
- Similitud imagen-texto para busqueda semantica y filtrado de contenido.
- Zero-shot classification mediante prompts de texto.
- No es un modelo generativo: no produce texto libre ni respuestas conversacionales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el sufijo "eng" del repo sugiere un enfoque en ingles, pero no se confirma.
- Capacidad especial: vocabulario de texto reducido a 4.096 tokens, lo que limita los textos que puede tokenizar correctamente.

## Casos de uso

- Busqueda de imagenes por descripcion textual: calcular embeddings de un corpus de imagenes y de las consultas, y ordenar por similitud coseno. Adecuado si las consultas usan vocabulario cubierto por los 4.096 tokens.
- Etiquetado zero-shot de imagenes: construir prompts con las clases objetivo y asignar la clase con mayor similitud. Util en catalogacion rapida de datasets.
- Filtrado de datasets imagen-texto: descartar pares con baja similitud para limpiar corpus de entrenamiento.
- Moderacion de contenido visual asistida: comparar imagenes contra prompts de categorias prohibidas.
- Prototipado de sistemas de recomendacion visual: embeddings de producto y de descripcion para recuperacion inicial.
- Investigacion sobre reduccion de vocabulario en CLIP: comparar el comportamiento de esta variante frente al modelo base para medir el impacto del trimming en tareas downstream.
- Deteccion de duplicados near-duplicate en imagenes: usar embeddings de imagen para agrupar visualmente similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,2 GB en safetensors; en FP16 la huella es inferior a 1 GB, por lo que cabe en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Para lotes grandes conviene RTX 3090/4090 o superiores.
- Cabe en GPU consumer: si, practicamente en todas las GPU dedicadas actuales.
- Opciones de despliegue: al ser un modelo CLIP estandar, se puede cargar con `transformers` (clase CLIPModel/MetaCLIP), exportar a ONNX o TorchScript, o servir con frameworks de embeddings como `sentence-transformers` (previa adaptacion). No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplican a modelos CLIP).
- Latencia y throughput: no disponibles; dependen del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-4096-coco-train | 45 M | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-s16-384 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo oficial de Meta) |
| OpenAI CLIP ViT-B/16 | ~150 M | 77 tokens | MIT (pesos abiertos) | Hugging Face / OpenAI |
| OpenCLIP ViT-B/16 (LAION) | ~150 M | 77 tokens | MIT (pesos abiertos) | Hugging Face |

La comparativa es orientativa: los datos de parametros del modelo base y de las alternativas no se han verificado en la informacion proporcionada y deben contrastarse en sus respectivas model cards.

## Limitaciones y advertencias

- Vocabulario reducido: los textos que contengan tokens fuera de los 4.096 conservados se tokenizaran de forma distinta al modelo base y produciran embeddings diferentes; el propio autor advierte que solo los textos completamente cubiertos dan vectores identicos.
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base de Meta.
- Sin evaluacion: no hay benchmarks ni validacion downstream, por lo que se desconoce la perdida de rendimiento frente al modelo base.
- Cero adopcion: 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- Riesgo de sesgos: heredados del dataset de entrenamiento de MetaCLIP 2 (no documentados en esta ficha).
- No es generativo: no debe usarse para tareas de generacion de texto, dialogo ni agentes.
- Idiomas: el sufijo "eng" sugiere limitacion al ingles, pero no esta confirmado; el vocabulario reducido probablemente penaliza idiomas distintos del ingles.
- Fecha de creacion futura (2026-12-08) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-4096-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-s16-384
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales asociados a esta variante.
