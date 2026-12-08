# ndemirdemir/BranchOne

## Resumen

BranchOne es un modelo de decisión multimodal publicado por el usuario ndemirdemir en Hugging Face. No es un modelo generativo al uso: recibe una situación, una pregunta y un conjunto de descripciones candidatas (con una imagen opcional) y devuelve una probabilidad por candidato junto con el identificador del candidato seleccionado. Se implementa como un conjunto de adaptadores LoRA y una cabeza de decisión compartida sobre el backbone Qwen3.5-0.8B-Base, que el loader descarga por separado en el primer uso.

El modelo resuelve un problema concreto: la selección entre alternativas discretas en lugar de la generación libre de texto. Esto lo hace adecuado para tareas de clasificación, enrutamiento, desambiguación y elección de acciones en pipelines donde se necesita una salida estructurada y calibrada, no una respuesta abierta. La inclusión de calibración en el paquete y la devolución de probabilidades por candidato apuntan a ese uso en producción.

La relevancia actual del modelo es limitada pero específica: se apoya en un backbone pequeño (0,8B parámetros), se distribuye con licencia Apache 2.0 y con código de inferencia propio que requiere `trust_remote_code=True`. El repositorio tiene un tamaño declarado de 0,0 GB y 42 descargas en el momento de la consulta, lo que indica una adopción muy temprana y escasa validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA y cabeza de decisión compartida sobre backbone transformer Qwen3.5-0.8B-Base (PEFT) |
| Parametros totales | no disponible (el backbone base tiene 0,8B; el adaptador y la cabeza no declaran recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la model card indica que otras precisiones y la cuantización no están cualificadas para esta release |
| Idiomas soportados | no disponible (la model card incluye un ejemplo en castellano, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

BranchOne se construye sobre el backbone Qwen3.5-0.8B-Base mediante adaptadores LoRA y una cabeza de decisión compartida que produce una probabilidad por cada candidato suministrado en la petición. El paquete de release incluye los adaptadores entrenados, la cabeza, el procesador, la calibración y el código de inferencia; el backbone se descarga aparte desde el Hub en el primer uso. La cabeza calcula en FP32 mientras que los pesos del backbone se cargan en FP16 en el entorno de referencia.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona explícitamente que no se requiere repositorio de reproducción, scripts de entrenamiento ni acceso a GitHub, lo que sugiere que el autor no publica el proceso de entrenamiento. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal; la innovación principal es el propio esquema de decisión entre candidatos con salida probabilística calibrada.

## Capacidades

- Selección entre candidatos: dado un estado, una pregunta y dos o más descripciones, devuelve una probabilidad por candidato y el ID seleccionado.
- Clasificación de texto: la pipeline declarada es `text-classification`, con la salida estructurada como distribución de probabilidad sobre las opciones.
- Procesamiento multimodal: acepta una imagen opcional junto con el estado textual y las candidaturas, lo que permite preguntas de elección sobre contenido visual.
- Salida calibrada: el paquete incluye calibración, orientada a que las probabilidades sean utilizables en umbrales de decisión.
- Integración con transformers: se carga con `AutoModel.from_pretrained` y `trust_remote_code=True`, con interfaz `predict` sobre diccionarios.
- No se documentan capacidades de generación de texto libre, tool calling, razonamiento multi-paso ni agentes; el modelo está diseñado para elegir, no para generar.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe la descripción del problema y una lista de colas o equipos candidatos, y devuelve la probabilidad de cada uno; la calibración permite fijar un umbral y derivar a revisión humana cuando la confianza es baja.
- Desambiguación en asistentes conversacionales: ante una frase ambigua del usuario y varias interpretaciones posibles, el modelo selecciona la más probable, lo que reduce respuestas erróneas en sistemas de diálogo con contexto acotado.
- Clasificación de imágenes en control de calidad: con una foto del producto y candidatos como "defecto superficial", "defecto estructural" o "sin defecto", el modelo devuelve la categoría con su probabilidad, aprovechando la entrada multimodal.
- Selección de siguiente acción en automatización: en un flujo con estados conocidos y acciones predefinidas, el modelo elige la acción más probable dado el estado actual, sirviendo como política de decisión ligera.
- Moderación de contenido con categorías cerradas: dado un texto y una taxonomía de motivos, el modelo asigna probabilidades a cada categoría, útil cuando se necesita una salida acotada y auditable en lugar de texto libre.
- Verificación de intención en formularios: el modelo compara la consulta del usuario con descripciones de campos o trámites disponibles y selecciona el más probable, reduciendo errores de enrutamiento en portales de autoservicio.
- Evaluación de opciones en encuestas o experimentos: con un enunciado y varias alternativas, el modelo estima la probabilidad de cada una, lo que puede emplearse como señal auxiliar en estudios de preferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno soportado: Linux x86-64, Python 3.13 y GPU NVIDIA con CUDA. El entorno de referencia usa una A100, PyTorch 2.11.0 con CUDA 12.8, Transformers 5.17.0 y pesos del backbone en FP16.
- VRAM estimada: no disponible de forma numérica; la model card indica dejar varios GB de memoria GPU libres y que los requisitos crecen con la longitud de la entrada. No se proporciona benchmark de memoria máxima.
- GPU recomendadas: A100 como referencia declarada; no se especifican otras GPU cualificadas.
- GPU de consumo: no cualificadas para esta release; la inferencia en CPU, otras precisiones y la cuantización no están soportadas oficialmente.
- Despliegue: carga mediante `transformers` con `trust_remote_code=True`; el instalador crea un entorno aislado con `uv`, instala dependencias bloqueadas y compila `causal-conv1d==1.7.0`, que requiere herramientas de desarrollo de CUDA 12.8.
- Latencia y throughput: no disponibles; la model card incluye un script de medición de tiempos en Colab, pero no publica cifras de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BranchOne | Backbone 0,8B más adaptadores y cabeza (recuento no disponible) | no disponible | Selección entre candidatos con salida probabilística, multimodal | Apache 2.0 | Hugging Face, requiere código remoto |
| Qwen3.5-0.8B-Base | 0,8B | no disponible | Generación de texto base | no disponible en la información | Hugging Face |
| Modelos de clasificación con backbone pequeño | no disponible | no disponible | Clasificación de texto | variable | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de decisión o clasificación con salida calibrada) no está disponible en la información proporcionada; el único punto de referencia claro es el backbone Qwen3.5-0.8B-Base, que BranchOne utiliza como sustrato.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo elige entre las candidaturas proporcionadas, por lo que no sirve para tareas generativas.
- La inferencia en CPU, otras precisiones distintas de FP16 para el backbone y la cuantización no están cualificadas en esta release.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; para despliegues reproducibles se recomienda fijar la revisión por SHA del commit de release.
- El instalador necesita herramientas de desarrollo de CUDA 12.8 y compila `causal-conv1d`, lo que añade complejidad y tiempo de instalación.
- No se declaran idiomas soportados ni sesgos conocidos; la ausencia de evaluación publicada impide estimar el riesgo de alucinación o de calibración deficiente fuera de la distribución de entrenamiento.
- El repositorio tiene 0 likes y 42 descargas, sin benchmarks ni validación externa, lo que desaconseja su uso en producción sin evaluación propia.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del backbone Qwen3.5-0.8B-Base, no detallada en la información disponible.
- No se documentan scripts de entrenamiento ni repositorio de reproducción, lo que limita la auditabilidad del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ndemirdemir/BranchOne
- Backbone base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio de reproducción: no disponible
- Paper: no disponible
- Blog o demo: no disponible
