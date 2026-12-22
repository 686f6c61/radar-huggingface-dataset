# Klarka/SEAR-SigLIP2

## Resumen

SEAR-SigLIP2 es un encoder de regiones del proyecto SEAR-VLM (Semantic Embedding for Any Region Learned with Structured MLLM Annotations), desarrollado por Klara Janouskova y colaboradores (investigacion academica vinculada a AAAI 2027). El modelo toma una imagen, la codifica una sola vez y agrupa (pooling) los tokens de parche almacenados en cache sobre una mascara o caja de consulta, produciendo un embedding de region que se compara con embeddings de texto para reconocimiento de regiones en vocabulario abierto (open-vocabulary).

Se construye como un adaptador sobre el backbone congelado google/siglip2-large-patch16-384 (SigLIP2-L/16 a 384 px). Lo unico entrenado es la cabeza de attention-pooling (MAP) de SigLIP2 junto con el logit scale y el bias; las torres de vision y texto permanecen congeladas. El repositorio publica 12,60 M de parametros aprendidos (13 tensores) en `sear_weights.safetensors`, mas la receta de entrenamiento y las huellas de procedencia de los pesos base.

Es relevante porque propone una alternativa eficiente al reconocimiento de regiones clasico: en lugar de re-codificar cada region recortada, reutiliza los tokens de parche de una unica pasada de imagen y hace pooling sobre la region consultada, habilitando clasificacion zero-shot de regiones con etiquetas de texto arbitrarias. El checkpoint publicado fue seleccionado sobre el conjunto de desarrollo en el paso de entrenamiento 24.875 y alcanza 49,72 de micro top-1 en el subconjunto de 5.000 imagenes de LVIS v1 val (1.203 clases).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre SigLIP2-L/16 (transformer vision-language con attention-pooling MAP); torres de vision y texto congeladas |
| Parametros totales | 12,60 M aprendidos (13 tensores) en el adaptador; el backbone SigLIP2-L/16 congelado se descarga aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada 384 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (etiquetas de texto en vocabulario abierto; idiomas no declarados) |
| Licencia | Apache 2.0 (pesos aprendidos); el modelo base SigLIP2 tiene su propia licencia |
| Formato de pesos | safetensors (`sear_weights.safetensors`) mas `config.yaml` y `sear_release.json` |

## Arquitectura y entrenamiento

SEAR-SigLIP2 es un adaptador de pooling sobre SigLIP2-L/16 a 384 px. La imagen se codifica una vez con la torre de vision congelada; los tokens de parche resultantes se cachean y se agrupan mediante la cabeza de attention-pooling (MAP) de SigLIP2 sobre una mascara booleana o una caja (x1, y1, x2, y2 en pixeles). El embedding de region resultante se compara con embeddings de texto mediante el logit scale y el bias, tambien entrenados. Las torres de vision y texto no se actualizan durante el entrenamiento.

El entrenamiento usa las anotaciones estructuradas region-texto del dataset STRAP (vrg-prague/STRAP) con la receta `conf/finetune/aaai_s1_qwen_large_hn.yaml` del repositorio SEAR-VLM. El checkpoint liberado es el seleccionado sobre el conjunto de desarrollo en el paso 24.875. El repositorio no incluye el modelo base: `from_pretrained` lo descarga de su fuente original, verifica las huellas de los pesos congelados registradas en la exportacion y carga los pesos aprendidos. La innovacion tecnica destacable es el pooling de tokens de parche cacheados para consultas de region arbitrarias, que evita recodificar recortes por region y permite reconocimiento de regiones en vocabulario abierto comparando directamente con texto.

## Capacidades

- Reconocimiento de regiones en vocabulario abierto (open-vocabulary region recognition) mediante comparacion de embeddings de region con embeddings de texto.
- Clasificacion zero-shot de imagenes y regiones (pipeline declarado: zero-shot-image-classification).
- Codificacion de imagen unica con pooling sobre cajas (`encode_boxes`) o mascaras booleanas (`encode_masks`) del tamano de la imagen.
- Comparacion region-texto mediante logits (`model.logits(regions, texts)`).
- Integracion en el ecosistema SEAR-VLM mediante la libreria `sear-vlm`.
- No se declaran capacidades de generacion de texto, tool calling, agentes, vision generativa, audio ni modo de razonamiento.

## Casos de uso

- Reconocimiento de regiones en vocabulario abierto para anotacion automatica: dada una imagen y una caja o mascara, el modelo produce un embedding de region que se compara con una lista de etiquetas de texto arbitrarias, util para pre-etiquetar datasets sin un vocabulario fijo.
- Evaluacion de modelos de grounding y segmentacion: sirve como encoder de region de referencia en benchmarks tipo LVIS (el propio autor reporta micro top-1 en LVIS v1 val) para medir la calidad de propuestas de region.
- Sistemas de recuperacion visual por region: indexar embeddings de regiones de un catalogo de imagenes y consultar con descripciones textuales, aprovechando que la imagen se codifica una sola vez y las regiones se consultan por pooling.
- Etiquetado asistido en pipelines de datos para entrenamiento de modelos de vision: el modelo puede proponer etiquetas de texto para regiones candidatas y un revisor humano las valida, reduciendo el coste de anotacion manual.
- Analisis de imagenes medicas o industriales con vocabulario abierto: al no requerir un clasificador cerrado, se pueden definir etiquetas textuales especificas del dominio y evaluar regiones concretas mediante cajas o mascaras.
- Control de calidad en comercio electronico: localizar y clasificar regiones de producto (por ejemplo, defectos o componentes) comparando el embedding de la region con descripciones textuales de defectos conocidos.
- Investigacion en vision-lenguaje: base para experimentos de alineacion region-texto y para comparar estrategias de pooling sobre tokens de parche frente a enfoques que recodifican recortes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LVIS v1 val (subconjunto de 5.000 imagenes, 1.203 clases, eval/aaai_lvis) | Micro top-1 region recognition (GT masks, readout region_pool) | 49,72 |

El autor indica que el checkpoint completo de entrenamiento obtiene 49,72 bajo las mismas condiciones. No se han publicado en la informacion disponible resultados adicionales de benchmarks ni comparativas numericas con otros modelos.

## Requisitos de hardware

- El adaptador publicado ocupa 0,1 GB (12,60 M de parametros), pero la inferencia requiere cargar el backbone congelado SigLIP2-L/16 a 384 px, que se descarga aparte y domina el consumo de memoria.
- VRAM estimada para inferencia: no disponible de forma explicita; depende del backbone SigLIP2-L/16 y del lote de imagenes. El ejemplo de uso se ejecuta con `device="cuda"`.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo oficial usa CUDA sin especificar modelo de GPU.
- Cabe en GPU consumer: no disponible; depende del backbone y de la cuantizacion, que no se documenta.
- Opciones de despliegue: libreria `sear-vlm` del repositorio SEAR-VLM; el checkpoint se descarga con `hf download Klarka/SEAR-SigLIP2` o mediante `SEAR.from_pretrained("hf://Klarka/SEAR-SigLIP2", device="cuda")`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEAR-SigLIP2 | 12,60 M aprendidos + backbone SigLIP2-L/16 congelado | 384 px | 49,72 micro top-1 en LVIS v1 val (subconjunto 5.000 imagenes) | Apache 2.0 (adaptador); licencia del base aparte | Hugging Face (Klarka/SEAR-SigLIP2) |
| SigLIP2-L/16 (base) | No disponible en la informacion | 384 px | No disponible | Licencia propia de Google | Hugging Face (google/siglip2-large-patch16-384) |
| Otros encoders de region open-vocabulary | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo los pesos aprendidos del adaptador; el backbone SigLIP2-L/16 no esta incluido y debe descargarse de su fuente original, con su propia licencia.
- Las torres de vision y texto estan congeladas: el rendimiento esta acotado por las capacidades del backbone SigLIP2-L/16.
- El modelo esta orientado a reconocimiento de regiones y clasificacion zero-shot; no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- No se declaran idiomas soportados; el comportamiento multilingue de las etiquetas de texto no esta documentado.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto en la informacion disponible.
- La licencia Apache 2.0 cubre los pesos aprendidos; el uso comercial del backbone queda sujeto a la licencia de SigLIP2 de Google.
- El checkpoint fue seleccionado en el paso 24.875 sobre el conjunto de desarrollo; no se documenta el coste computacional de entrenamiento ni la estabilidad fuera de LVIS.
- El ejemplo de evaluacion requiere el repositorio SEAR-VLM y sus dependencias; no es un modelo autocontenido en el formato de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Klarka/SEAR-SigLIP2
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-384
- Paper: https://arxiv.org/abs/2612.35003
- Codigo: https://github.com/klarajanouskova/SEAR-VLM
- Pagina del proyecto: https://klarajanouskova.github.io/SEAR-VLM/
- Dataset de entrenamiento: https://huggingface.co/datasets/vrg-prague/STRAP
- Receta de entrenamiento: https://github.com/klarajanouskova/SEAR-VLM/blob/main/conf/finetune/aaai_s1_qwen_large_hn.yaml
