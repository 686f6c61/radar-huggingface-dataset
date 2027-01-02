# hinsonan/omni-rf-detr-nano

## Resumen

Omni-RF-DETR nano es un modelo de percepcion visual multimodal desarrollado por el usuario hinsonan que combina una unica columna vertebral congelada RF-DETR `seg-nano` con varias cabezas de percepcion intercambiables. El modelo resuelve simultaneamente deteccion de objetos, segmentacion de instancias, estimacion de profundidad relativa y deteccion/segmentacion de vocabulario abierto, todo empaquetado en una carpeta portatil con pesos PyTorch y un grafo ONNX combinado.

Con 42,31 M de parametros totales (34,20 M de base, 6,82 M de la cabeza de profundidad y 1,29 M de la cabeza de prompts) y una resolucion de entrada de 312 x 312 RGB, el modelo esta orientado a despliegue ligero en entornos con recursos limitados. Destaca por integrar un codificador de texto SigLIP 2 (`google/siglip2-base-patch16-224`) que permite deteccion y segmentacion con indicaciones textuales en modo zero-shot.

Su relevancia radica en la unificacion de cuatro tareas de percepcion en un unico modelo con backbone congelado, lo que reduce el coste de entrenamiento y facilita el despliegue en produccion mediante ONNX Runtime y PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer de deteccion) con backbone `seg-nano` congelado y cabezas acopladas de deteccion, segmentacion, profundidad y prompts |
| Parametros totales | 42,31 M (base 34,20 M + profundidad 6,82 M + prompts 1,29 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); entrada 312 x 312 RGB, prompts de texto hasta 64 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

Datos adicionales: parametros de adaptador 8.107.125; resolucion de prompt 576 x 576 (redimensionado en el grafo); resolucion de profundidad 312 x 312; preprocesado con media `[0.485, 0.456, 0.406]`, desviacion estandar `[0.229, 0.224, 0.225]` y redimensionado cuadrado a 312 x 312.

## Arquitectura y entrenamiento

El modelo parte de una columna vertebral RF-DETR `seg-nano` congelada sobre la que se acoplan cabezas de percepcion adicionales: una cabeza de deteccion y segmentacion de instancias, una cabeza de profundidad relativa de 6,82 M de parametros y una cabeza de prompts de 1,29 M de parametros. Para las tareas de vocabulario abierto se emplea el codificador de texto de SigLIP 2 (`google/siglip2-base-patch16-224`) con dimension 768 y hasta 64 tokens, usado unicamente para generar prototipos de texto (sin torre de imagen). La calibracion de prompts utiliza `logit_scale=3.2327475547790527` y `logit_bias=-4.568728923797607`.

El entrenamiento de las cabezas se apoya en los conjuntos de datos `hinsonan/omni-rfdetr-depth-images` y `hinsonan/omni-lvis-v1-ovd-benchmark`. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Deteccion de objetos sobre las categorias conocidas del detector congelado (modo `det`).
- Segmentacion de instancias con mascaras por objeto (modo `seg`).
- Estimacion de profundidad relativa a partir de imagenes RGB (modo `depth`).
- Deteccion de vocabulario abierto (open-vocabulary detection) mediante prompts de texto (modo `prompt_det`).
- Segmentacion de vocabulario abierto (open-vocabulary segmentation) mediante prompts de texto (modo `prompt_seg`).
- Deteccion zero-shot guiada por categorias describibles en lenguaje natural gracias al codificador SigLIP 2.
- Ejecucion en PyTorch y en ONNX Runtime.
- Precomputacion de prototipos de texto una sola vez por lista de clases.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Inventario en retail: usar el modo `det` o `prompt_det` para contar y localizar productos en estanterias, aprovechando el vocabulario abierto para categorias no presentes en el conjunto de clases fijo.
- Segmentacion de imagenes medicas o industriales: emplear el modo `seg` para aislar regiones de interes de forma automatica en flujos de analisis por lotes.
- Estimacion de distancia relativa en robotica movil: usar el modo `depth` para obtener mapas de profundidad relativa a 312 x 312 utiles en navegacion basica y evitacion de obstaculos.
- Anotacion automatica de datasets: combinar `seg` y `prompt_seg` para preetiquetar imagenes a gran escala antes de la revision humana.
- Control de calidad en linea de produccion: desplegar el grafo ONNX combinado en dispositivos de borde para detectar defectos con indicaciones textuales nuevas sin reentrenar.
- Analisis de escenas para conduccion asistida ligera: usar `det` mas `depth` de forma conjunta para obtener cajas, mascaras y profundidad relativa en un unico pase.
- Busqueda visual por descripcion: emplear `prompt_det` con descripciones en texto para recuperar regiones de imagen que coincidan con la consulta en un sistema de indice visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 42,31 M de parametros y entrada 312 x 312, la huella es pequena y compatible con GPU de gama media y CPU.
- GPU recomendadas: no disponibles; el repositorio menciona wheels de CUDA 13.2 para PyTorch y una alternativa CPU-only.
- Compatibilidad con GPU de consumo: presumiblemente si, dado el tamano reducido del modelo, aunque no se detallan modelos concretos.
- Opciones de despliegue: PyTorch (`.pt`), ONNX Runtime (`.onnx` combinado) y el paquete `omni` del repositorio con `load_model_bundle` y `load_omni_checkpoint`. No se documenta soporte directo de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables.

## Limitaciones y advertencias

- No se documentan sesgos conocidos especificos; al tratarse de un modelo entrenado sobre datasets publicos de deteccion, es razonable esperar sesgos heredados de esos datos.
- Riesgo de alucinacion en detecciones y prompts zero-shot: las categorias textuales pueden producir detecciones espurias, especialmente con vocabulario abierto.
- Las resoluciones de entrada (312 x 312) y de prompt (576 x 576) son bajas, lo que limita la precision en objetos pequenos o escenas complejas.
- Los prototipos de texto deben precomputarse una vez por lista de clases, lo que anade un paso de configuracion.
- No se indican idiomas soportados ni cobertura multilingue de los prompts; la tokenizacion usa `lowercase=true`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos derivados (SigLIP 2) y de los datasets asociados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria publica conocida.
- El repositorio ocupa 0,6 GB, por lo que la descarga y el almacenamiento deben planificarse.

## Enlaces

- Hugging Face: https://huggingface.co/hinsonan/omni-rf-detr-nano
- Repositorio GitHub: https://github.com/hinsonan/omni-rfdetr
- Dataset de profundidad: https://huggingface.co/datasets/hinsonan/omni-rfdetr-depth-images
- Dataset LVIS OVD benchmark: https://huggingface.co/datasets/hinsonan/omni-lvis-v1-ovd-benchmark
- ONNX Runtime: https://onnxruntime.ai/
- PyTorch: https://pytorch.org/
- Codificador de texto SigLIP 2: https://huggingface.co/google/siglip2-base-patch16-224
