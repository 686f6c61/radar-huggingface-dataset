# Klarka/SEAR-SigLIP2-LoRA

## Resumen

SEAR-SigLIP2-LoRA es un adaptador LoRA publicado por Klarka (Klara Janouskova y colaboradores) que implementa el codificador de regiones del sistema SEAR-VLM (*Semantic Embedding for Any Region Learned with Structured MLLM Annotations*). Su funcion es codificar una imagen una sola vez y agrupar (pool) los tokens de parche almacenados en cache sobre una mascara o caja de consulta, generando un embedding de region que se compara con embeddings de texto para reconocimiento de regiones en vocabulario abierto (open-vocabulary region recognition).

El modelo parte del backbone congelado SigLIP2-L/16 a 384 px de Google y solo entrena adaptadores LoRA (rango 16, alpha 32) en los 24 bloques de vision, la cabeza de attention-pooling (MAP) de SigLIP2 y la escala y sesgo del logit; la torre de texto permanece congelada. El repositorio almacena 15,74 M de parametros aprendidos (205 tensores) en `sear_weights.safetensors`, con un tamano total de 0,1 GB.

Es relevante porque propone una alternativa ligera y de codigo abierto (Apache 2.0) al reconocimiento de regiones clasico: en lugar de reclasificar cada region con un detector cerrado, permite consultar cualquier region con etiquetas de texto arbitrarias, lo que habilita tareas de grounding y clasificacion zero-shot a nivel de region. El checkpoint liberado corresponde al paso de entrenamiento 83.248, seleccionado sobre el conjunto de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre SigLIP2-L/16 (384 px) con cabeza de attention-pooling (MAP) |
| Parametros totales | 15,74 M entrenados (205 tensores); el backbone SigLIP2-L/16 congelado no se incluye en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; procesa imagenes de 384 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el reconocimiento depende de los textos de consulta) |
| Licencia | Apache 2.0 (pesos aprendidos); el modelo base SigLIP2 tiene su propia licencia |
| Formato de pesos | safetensors (`sear_weights.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador sobre el backbone de vision SigLIP2-L/16 a 384 px (revision `1b426889ea62b5a72bf9839009a1b184bfc9c178`). Se entrenan adaptadores LoRA de rango 16 y alpha 32 en los 24 bloques de vision, junto con la cabeza de attention-pooling (MAP) de SigLIP2 y la escala y el sesgo del logit. La torre de texto queda congelada. La inferencia codifica la imagen una vez, cachea los tokens de parche y los agrupa sobre una mascara booleana o una caja (x1, y1, x2, y2 en pixeles) para producir un embedding de region comparable con embeddings de texto.

El entrenamiento se realizo sobre las anotaciones estructuradas region-texto del dataset STRAP (`vrg-prague/STRAP`), con la receta `conf/finetune/aaai_s1_qwen_large_loraall_hn.yaml` del repositorio SEAR-VLM. El checkpoint liberado es el seleccionado en el conjunto de desarrollo, en el paso 83.248. El repositorio incluye `config.yaml` con la receta y `sear_release.json` con la procedencia y huellas del backbone congelado, que se verifican al cargar el modelo.

## Capacidades

- Codificacion de imagenes y extraccion de embeddings de region a partir de cajas o mascaras booleanas.
- Reconocimiento de regiones en vocabulario abierto (open-vocabulary) mediante comparacion con embeddings de texto.
- Clasificacion zero-shot de imagenes y regiones (pipeline `zero-shot-image-classification`).
- Consulta con etiquetas de texto arbitrarias, sin necesidad de un detector de clases cerrado.
- Reutilizacion de los tokens de parche cacheados para evaluar multiples regiones sobre la misma imagen.
- No dispone de generacion de texto, tool calling, capacidades de agente ni modo de razonamiento.

## Casos de uso

- Anotacion asistida de datasets: dado un conjunto de imagenes y etiquetas candidatas, el modelo puntua cada region delimitada por una caja o mascara contra los textos y propone la clase mas probable, acelerando el etiquetado manual.
- Grounding de vocabulario abierto en pipelines de vision: para una consulta textual (por ejemplo, "un perro" o "un coche"), se comparan los embeddings de multiples regiones candidatas y se selecciona la que mejor coincide, sin reentrenar el modelo.
- Segmentacion guiada por texto: combinando `encode_masks` con mascaras generadas por un segmentador externo (SAM o similar), el modelo asigna una etiqueta semantica a cada mascara para construir mapas de regiones etiquetadas.
- Analisis de imagenes medicas o industriales con etiquetas personalizadas: al ser open-vocabulary, permite consultar regiones con terminologia especifica del dominio sin disponer de un detector entrenado para esas clases.
- Recuperacion y filtrado de regiones en buscadores visuales: se indexan embeddings de region y se consultan por texto para localizar objetos concretos dentro de imagenes de un catalogo.
- Evaluacion comparativa de codificadores de region: el propio modelo se usa con los loaders de evaluacion del repositorio (por ejemplo, el benchmark LVIS de reconocimiento de regiones) para medir top-1 micro con mascaras ground truth.
- Prototipado de sistemas de inspeccion visual: al requerir solo 0,1 GB de pesos aprendidos y el backbone SigLIP2, se puede desplegar en entornos con recursos moderados para clasificar regiones de interes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LVIS v1 val (subconjunto de 5.000 imagenes, 1.203 clases), reconocimiento de regiones | Micro top-1 con mascaras GT, readout `region_pool` | 50,02 |

El checkpoint completo de entrenamiento obtiene 50,02 en las mismas condiciones. El resto de resultados completos se remiten al paper (arXiv:2612.35003). No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador de 15,74 M de parametros sobre SigLIP2-L/16 a 384 px, el consumo lo determina principalmente el backbone congelado.
- GPU recomendadas: no disponible en la documentacion; el ejemplo de uso emplea `device="cuda"`.
- Compatibilidad con GPU de consumo: no disponible; el backbone SigLIP2-L/16 es de tamano grande, por lo que conviene verificar la VRAM disponible antes de desplegar.
- Opciones de despliegue: la libreria `sear-vlm` del repositorio de GitHub (carga con `SEAR.from_pretrained("hf://Klarka/SEAR-SigLIP2-LoRA")`), con evaluacion mediante `scripts/eval/dense_bench.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEAR-SigLIP2-LoRA | 15,74 M entrenados (backbone SigLIP2-L/16 congelado) | 384 px | LVIS micro top-1: 50,02 | Apache 2.0 (adaptador) | Hugging Face + GitHub |
| google/siglip2-large-patch16-384 | No disponible en la informacion | 384 px | No disponible en la informacion | Licencia propia de SigLIP2 | Hugging Face |
| Otros codificadores de region | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados comparativos frente a alternativas concretas de reconocimiento de regiones en vocabulario abierto.

## Limitaciones y advertencias

- El repositorio no incluye el backbone SigLIP2-L/16: es necesario descargarlo de su fuente original y se le aplica su propia licencia, distinta de la Apache 2.0 del adaptador.
- La carga requiere el repositorio `sear-vlm` y su receta de configuracion; no es un checkpoint autonomo cargable con transformers de forma directa.
- El reconocimiento depende de la calidad de las cajas o mascaras de entrada; errores de localizacion degradan la prediccion.
- Riesgo de alucinacion en el sentido de asignar una etiqueta de texto plausible a una region que no la contiene, especialmente con vocabularios de consulta amplios.
- No se documentan sesgos conocidos ni cobertura idiomatica de los textos de consulta.
- El checkpoint fue seleccionado sobre el conjunto de desarrollo en el paso 83.248; no se detalla el protocolo completo de seleccion en la informacion disponible.
- Uso comercial permitido bajo Apache 2.0 para los pesos aprendidos, sujeto a la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Klarka/SEAR-SigLIP2-LoRA
- Paper: https://arxiv.org/abs/2612.35003
- Codigo: https://github.com/klarajanouskova/SEAR-VLM
- Pagina del proyecto: https://klarajanouskova.github.io/SEAR-VLM/
- Dataset STRAP: https://huggingface.co/datasets/vrg-prague/STRAP
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-384
